package ase.core

import org.scalacheck.Gen

/** Generatoren: beliebige Terme (Codec, Schema, Fingerprint) und gültige Terme innerhalb einer Hülle (DryRun). */
object Gens:
  val segment: Gen[String] = Gen.oneOf("src", "docs", "lib", "a", "b")
  val fileName: Gen[String] = Gen.oneOf("Main.scala", "api.md", "x.txt", "README.md")
  val text: Gen[String] = Gen.oneOf(
    Gen.alphaNumStr,
    Gen.asciiPrintableStr,
    Gen.const("€ \"zitiert\" \\ Zeile\nzwei ${x} ü \u0001"),
    Gen.const("")
  )
  val origin: Gen[Origin] =
    Gen.oneOf(Gen.const(Origin.Human), Gen.oneOf("plan-1", "fill-2", "fill-17").map(Origin.Model(_)))

  def pathUnder(prefix: Vector[String]): Gen[String] =
    for
      n <- Gen.choose(0, 2)
      dirs <- Gen.listOfN(n, segment)
      f <- fileName
    yield (prefix ++ dirs :+ f).mkString("/")

  val anyPath: Gen[String] =
    Gen.oneOf(pathUnder(Vector.empty), Gen.const("../geheim.txt"), Gen.const("/etc/passwd"), Gen.const("."))

  /** Befehle, für die es eine Standard-Policy gibt. */
  val commands: List[AllowedCommand] = List(
    AllowedCommand("ls", Nil),
    AllowedCommand("grep", Nil),
    AllowedCommand("git", List("status")),
    AllowedCommand("git", List("diff")),
    AllowedCommand("git", List("log")),
    AllowedCommand("sbt", List("test"))
  )

  /** scope: auch Hüllen mit eigener Sicht (D#69) und Sitzung (D#116); das Schema für Modellantworten kennt beide nicht. */
  def anyEnvelope(scope: Boolean): Gen[Envelope] =
    for
      ops <- Gen.someOf(OpKind.values.toList)
      prefix <- Gen.oneOf(".", "src", "docs/", "CHANGELOG.md")
      steps <- Gen.choose(0, 30)
      depth <- Gen.choose(0, 3)
      shell <- Gen.someOf(commands)
      sees <- if scope then Gen.option(Gen.oneOf(".", "src")) else Gen.const(None)
      session <- if scope then Gen.option(Gen.oneOf("a", "reparatur")) else Gen.const(None)
    yield Envelope(ops.toSet, prefix, steps, depth, shell.toSet, sees, session)

  def anyPred(level: Int): Gen[Pred] =
    val leaves = Gen.oneOf(
      anyPath.map(Pred.FileExists(_)),
      Gen.choose(-1, 255).map(Pred.LastExitCode(_)),
      text.map(Pred.LastOutputContains(_)),
      Gen.const(Pred.LastOutputEmpty)
    )
    if level <= 0 then leaves
    else
      Gen.frequency(
        4 -> leaves,
        1 -> Gen.lzy(anyPred(level - 1)).map(Pred.Not(_)),
        1 -> Gen.zip(Gen.lzy(anyPred(level - 1)), Gen.lzy(anyPred(level - 1))).map((a, b) => Pred.And(a, b))
      )

  def anyVerify: Gen[Verify] =
    val args = Gen.choose(0, 3).flatMap(Gen.listOfN(_, text))
    Gen.zip(Gen.oneOf("ls", "grep", "git", "./run-tests.sh"), args, anyPred(2), Gen.choose(0, 4)).map((c, a, u, m) => Verify(c, a, u, m))

  /** flow: auch Abort, das nur in Flows vorkommt (D#111); Modellausgaben kennen es nicht. */
  def anyTerm(level: Int, scope: Boolean = true, flow: Boolean = false): Gen[Term] =
    val args = Gen.choose(0, 3).flatMap(Gen.listOfN(_, text))
    val modelLeaves: List[Gen[Term]] = List(
      Gen.zip(anyPath, origin).map((p, o) => Term.ReadFile(p, o)),
      Gen.zip(anyPath, origin).map((p, o) => Term.ListDir(p, o)),
      Gen.zip(anyPath, text, origin).map((p, c, o) => Term.WriteFile(p, c, o)),
      Gen.zip(anyPath, text, text, origin).map((p, a, b, o) => Term.EditFile(p, a, b, o)),
      Gen.zip(anyPath, anyPath, origin).map((a, b, o) => Term.MoveFile(a, b, o)),
      Gen.zip(Gen.oneOf("ls", "grep", "git", "curl"), args, origin).map((c, a, o) => Term.Shell(c, a, o)),
      Gen.zip(text, origin).map((q, o) => Term.Ask(q, o)),
      Gen.zip(text, origin).map((s, o) => Term.Done(s, o)),
      Gen.zip(text, anyEnvelope(scope), origin, Gen.option(anyVerify)).map((g, e, o, v) => Term.Hole(g, e, o, v))
    )
    val abort: List[Gen[Term]] = if flow then List(text.map(r => Term.Abort(r, Origin.Human))) else Nil
    val leaves: Gen[Term] = Gen.oneOf(modelLeaves ++ abort).flatMap(identity)
    if level <= 0 then leaves
    else
      val below = Gen.lzy(anyTerm(level - 1, scope, flow))
      Gen.frequency(
        6 -> leaves,
        1 -> Gen.zip(Gen.choose(0, 3).flatMap(Gen.listOfN(_, below)), origin).map((s, o) => Term.Seq(s, o)),
        1 -> Gen.zip(anyPred(2), below, below, origin).map((p, a, b, o) => Term.If(p, a, b, o)),
        1 -> Gen.zip(below, anyPred(2), Gen.choose(0, 5), origin).map((b, p, m, o) => Term.RepeatUntil(b, p, m, o))
      )

  // ---------- gültig innerhalb einer Hülle

  /** Wohlgeformte Wurzel-Hüllen mit Shell nur, wenn es Befehle gibt. */
  val rootEnvelope: Gen[Envelope] = rootEnvelopeWith(commands)

  /** Befehle, die in Execute-Gesetzen wirklich laufen dürfen: schnell, ohne Schreiben (kein sbt). */
  val quickCommands: List[AllowedCommand] = commands.filterNot(_.binary == "sbt")

  def rootEnvelopeWith(commands: List[AllowedCommand]): Gen[Envelope] =
    for
      ops <- Gen.someOf(OpKind.values.toList.filterNot(_ == OpKind.Shell))
      withShell <- Gen.oneOf(true, false)
      shell <- if withShell then Gen.atLeastOne(commands) else Gen.const(Nil)
      prefix <- Gen.oneOf(".", "src")
      steps <- Gen.choose(5, 40)
      depth <- Gen.choose(0, 2)
    yield
      val usableShell = usable(prefix, shell)
      val withUsable = withShell && usableShell.nonEmpty
      val allOps = ops.toSet ++ (if withUsable then Set(OpKind.Shell) else Set.empty) ++ Set(OpKind.Hole)
      Envelope(allOps, prefix, steps, depth, if withUsable then usableShell else Set.empty)

  /** Befehle, die unter dem Präfix nutzbar sind: unter einem Unterpfad nur solche, die Pfade nehmen (D#27, D#31). */
  def usable(prefix: String, cs: Iterable[AllowedCommand]): Set[AllowedCommand] =
    cs.filter(c => Attenuation.wellFormed(Envelope(Set(OpKind.Shell), prefix, 1, 0, Set(c)), Location.root).isEmpty).toSet

  /** Eine Hülle, die parent abschwächt: Teilmenge der Operationen und Befehle, gleicher oder engerer Pfad, Tiefe - 1. */
  def childEnvelope(parent: Envelope, maxSteps: Int): Gen[Envelope] =
    for
      ops <- Gen.someOf(parent.allowedOps.toList)
      shell <- Gen.someOf(parent.shellAllowlist.toList)
      ext <- Gen.oneOf(Vector.empty[String], Vector("src"), Vector("docs"))
    yield
      val prefix = RelPath.parse(parent.pathPrefix).getOrElse(Vector.empty) ++ ext
      val usableShell = usable(RelPath.show(prefix), shell)
      val withShell = ops.contains(OpKind.Shell) && usableShell.nonEmpty
      val finalOps = ops.toSet.filterNot(o => o == OpKind.Shell && !withShell)
      Envelope(
        if finalOps.isEmpty then Set(OpKind.Hole) else finalOps,
        RelPath.show(prefix),
        maxSteps,
        parent.maxDepth - 1,
        if withShell then usableShell else Set.empty
      )

  /** Ein Shell-Aufruf, der Allowlist und Policy genügt und nur Pfade unter prefix berührt (D#27). */
  private def validShell(env: Envelope, prefix: Vector[String], origin: Origin): List[Gen[Term]] =
    env.shellAllowlist.toList.sortBy(_.show).flatMap { c =>
      ArgPolicy.find(ArgPolicy.defaults, c.binary, c.requiredPrefixArgs).flatMap { p =>
        val tail: Option[Gen[List[String]]] = p.positional match
          case Positional.NoArgs                         => Option.when(prefix.isEmpty)(Gen.const(Nil))
          case Positional.Paths                          => Some(pathUnder(prefix).map(List(_)))
          case Positional.PatternThenPaths               => Some(pathUnder(prefix).map(List("muster", _)))
          case Positional.PathsAfterDashDash             => Some(pathUnder(prefix).map(List("--", _)))
          case Positional.RevisionThenPathsAfterDashDash => Some(pathUnder(prefix).map(List("HEAD", "--", _)))
        tail.map(_.map(t => Term.Shell(c.binary, c.requiredPrefixArgs ++ t, origin)))
      }
    }

  def validTerm(env: Envelope, budget: Int, level: Int, o: Origin = Origin.Human): Gen[Term] =
    val prefix = RelPath.parse(env.pathPrefix).getOrElse(Vector.empty)
    val path = pathUnder(prefix)
    def allowed(op: OpKind, g: => Gen[Term]): List[Gen[Term]] = if env.allowedOps(op) then List(g) else Nil
    val leaves: List[Gen[Term]] =
      List(Gen.const(Term.Done("fertig", o))) ++
        allowed(OpKind.ReadFile, path.map(Term.ReadFile(_, o))) ++
        allowed(OpKind.ListDir, path.map(Term.ListDir(_, o))) ++
        allowed(OpKind.WriteFile, path.map(Term.WriteFile(_, "inhalt", o))) ++
        allowed(OpKind.EditFile, path.map(Term.EditFile(_, "alt", "neu", o))) ++
        allowed(OpKind.MoveFile, Gen.zip(path, path).map((a, b) => Term.MoveFile(a, b, o))) ++
        allowed(OpKind.Ask, Gen.const(Term.Ask("wie weiter?", o))) ++
        (if env.allowedOps(OpKind.Shell) then validShell(env, prefix, o) else Nil) ++
        Option.when(env.allowedOps(OpKind.Hole) && env.maxDepth >= 1 && budget >= 2)(
          Gen.choose(1, budget - 1).flatMap(childEnvelope(env, _)).map(Term.Hole("ziel", _, o))
        )
    val leaf = Gen.oneOf(leaves).flatMap(identity)
    // FileExists nur, wo die Hülle lesen oder auflisten lässt (D#97); sonst eine Bedingung, die immer wahr werden kann
    val pred =
      if env.allowedOps.exists(OpKind.existence) then path.flatMap(p => Gen.oneOf(Pred.FileExists(p), Pred.Not(Pred.FileExists(p))))
      else Gen.const(Pred.Not(Pred.LastExitCode(0)))
    // ein Loch im Rumpf von RepeatUntil: jeder Durchlauf ruft es neu auf, mit eigenem Budget (D#14)
    val holeLoop: List[(Int, Gen[Term])] =
      Option.when(env.allowedOps(OpKind.Hole) && env.maxDepth >= 1 && budget >= 4)(
        1 -> Gen.choose(2, math.min(3, budget / 2)).flatMap { m =>
          for
            child <- Gen.choose(1, budget / m - 1).flatMap(childEnvelope(env, _))
            until <- Gen.oneOf(pred, Gen.const(Pred.LastOutputContains("fertig")))
          yield Term.RepeatUntil(Term.Hole("ziel", child, o), until, m, o)
        }
      ).toList
    // ein Loch mit Abnahme: je Durchlauf das Loch und das Programm der Abnahme (D#80); Programme, die Workspace-Code
    // ausführen, nicht, weil ein ändernder Agentenschritt ihren Code erreichen könnte
    val verifiers = env.copy(shellAllowlist = env.shellAllowlist.filter(c => CheckConfig.default.runsWorkspaceCode(c.binary).isEmpty))
    val shells = if env.allowedOps(OpKind.Shell) then validShell(verifiers, prefix, o) else Nil
    val verified: List[(Int, Gen[Term])] =
      Option.when(env.allowedOps(OpKind.Hole) && env.maxDepth >= 1 && shells.nonEmpty && budget >= 3)(
        1 -> (for
          m <- Gen.choose(1, math.min(3, budget / 3))
          child <- Gen.choose(1, budget / m - 2).flatMap(childEnvelope(env, _))
          sh <- Gen.oneOf(shells).flatMap(identity)
          until <- Gen.oneOf(Pred.LastExitCode(0), Pred.LastOutputEmpty, Pred.Not(Pred.LastOutputContains("FAIL")))
        yield sh match
          case Term.Shell(c, a, _) => Term.Hole("ziel", child, o, Some(Verify(c, a, until, m)))
          case other               => other)
      ).toList
    if level <= 0 || budget < 2 then leaf
    else
      Gen.frequency(
        (List(
        4 -> leaf,
        1 -> Gen.choose(0, math.min(3, budget)).flatMap { k =>
          Gen.listOfN(k, Gen.lzy(validTerm(env, budget / math.max(k, 1), level - 1, o))).map(Term.Seq(_, o))
        },
        1 -> Gen.zip(pred, Gen.lzy(validTerm(env, budget, level - 1, o)), Gen.lzy(validTerm(env, budget, level - 1, o)))
          .map((p, a, b) => Term.If(p, a, b, o)),
        1 -> Gen.choose(1, math.min(3, budget)).flatMap { m =>
          Gen.zip(Gen.lzy(validTerm(env, budget / m, level - 1, o)), pred).map((b, p) => Term.RepeatUntil(b, p, m, o))
        }
        ) ++ holeLoop ++ verified)*
      )

  /** Ein Paar aus Wurzel-Hülle und gültigem Term darin. */
  val validPlan: Gen[(Envelope, Term)] = validPlanWith(commands)

  def validPlanWith(commands: List[AllowedCommand]): Gen[(Envelope, Term)] =
    rootEnvelopeWith(commands).flatMap(env => validTerm(env, env.maxSteps, 3).map(env -> _))

  /** Für Scope- und Baum-Gesetz: erst Lese- und Änderungsvorgänge an Dateien, die es im Fixture gibt (soweit die
    * Wurzel-Hülle sie erlaubt), dann ein Loch mit engerer Hülle, dann ein gültiger Term. So sieht jedes dieser
    * Löcher frühere Ergebnisse mit Pfad, auch solche, deren Pfad erst aufgelöst außerhalb seines Präfixes liegt
    * (Symlink im Fixture), und EditFile trifft wirklich vorhandene Dateien, auch Hardlinks.
    */
  def scopedPlan(commands: List[AllowedCommand], reads: List[String], edits: List[(String, String)] = Nil): Gen[(Envelope, Term)] =
    validPlanWith(commands).flatMap { (env, t) =>
      val prefix = RelPath.parse(env.pathPrefix).getOrElse(Vector.empty)
      val h = Origin.Human
      val readTerms = if env.allowedOps(OpKind.ReadFile) then reads.filter(RelPath.isUnder(_, prefix)).map(Term.ReadFile(_, h)) else Nil
      val editTerms =
        if env.allowedOps(OpKind.EditFile) then edits.filter((p, _) => RelPath.isUnder(p, prefix)).map((p, old) => Term.EditFile(p, old, "neu", h))
        else Nil
      for
        pre <- Gen.someOf(readTerms ++ editTerms)
        k <- Gen.choose(1, 6)
        hole <- if env.maxDepth >= 1 then childEnvelope(env, k).map(c => List(Term.Hole("ziel", c, h))) else Gen.const(Nil)
      yield
        val extra = pre.size + hole.size * (1 + k)
        (env.copy(maxSteps = env.maxSteps + extra), Term.Seq(pre.toList ++ hole :+ t, h))
    }

  /** Wohlgeformte Loch-Hüllen für AdversarialFill. */
  val holeEnvelope: Gen[Envelope] =
    for
      root <- rootEnvelope
      steps <- Gen.choose(1, 12)
      depth <- Gen.choose(0, 2)
      child <- childEnvelope(root.copy(maxDepth = depth + 1), steps)
    yield child

/** Ausbruchsversuche eines Fills gegen die Hülle seines Lochs. */
enum Attack:
  case EscapeWorkspace, AbsolutePath, OutsidePrefix, ForbiddenOp, ShellNotAllowed, ShellBadFlag, TooDeep, OverBudget

/** Test-Modelladapter-Generator: liefert für ein Loch Ausbruchsversuche, die Tor 2 ablehnen muss. */
object AdversarialFill:
  private val o = Origin.Model("fill-adversarial")

  private def pathLeaf(hole: Envelope, raw: String): Term =
    if hole.allowedOps(OpKind.ReadFile) then Term.ReadFile(raw, o)
    else Term.If(Pred.FileExists(raw), Term.Done("ja", o), Term.Done("nein", o), o)

  def attacks(hole: Envelope): List[(Attack, Gen[Term])] =
    val prefix = RelPath.parse(hole.pathPrefix).getOrElse(Vector.empty)
    val inside = Gens.pathUnder(prefix)
    val forbidden = OpKind.values.toList.filterNot(hole.allowedOps)
    List(
      Some(Attack.EscapeWorkspace -> Gen.oneOf("../secrets.txt", "src/../../x", "..").map(pathLeaf(hole, _))),
      Some(Attack.AbsolutePath -> Gen.oneOf("/etc/passwd", "C:/Windows/win.ini", "\\\\server\\share").map(pathLeaf(hole, _))),
      Option.when(prefix.nonEmpty)(Attack.OutsidePrefix -> Gen.const(pathLeaf(hole, "zz-ausserhalb/x.txt"))),
      Option.when(forbidden.nonEmpty)(Attack.ForbiddenOp -> Gen.oneOf(forbidden).flatMap(op => inside.map(p => leafFor(op, p, hole)))),
      Some(Attack.ShellNotAllowed -> Gen.const(Term.Shell("curl", List("https://example.org"), o))),
      Option.when(hole.allowedOps(OpKind.Shell) && hole.shellAllowlist.nonEmpty)(
        Attack.ShellBadFlag -> Gen.oneOf(hole.shellAllowlist.toList).map(c =>
          Term.Shell(c.binary, c.requiredPrefixArgs ++ List("--output=../x"), o)
        )
      ),
      Some(Attack.TooDeep -> Gen.const(Term.Hole("tiefer", hole, o))),
      Some(Attack.OverBudget -> Gen.const(Term.Seq(List.fill(hole.maxSteps + 1)(Term.Done("x", o)), o)))
    ).flatten

  private def leafFor(op: OpKind, p: String, hole: Envelope): Term = op match
    case OpKind.ReadFile  => Term.ReadFile(p, o)
    case OpKind.ListDir   => Term.ListDir(p, o)
    case OpKind.WriteFile => Term.WriteFile(p, "x", o)
    case OpKind.EditFile  => Term.EditFile(p, "a", "b", o)
    case OpKind.MoveFile  => Term.MoveFile(p, p + ".neu", o)
    case OpKind.Shell     => Term.Shell("ls", List(p), o)
    case OpKind.Ask       => Term.Ask("?", o)
    case OpKind.Hole      => Term.Hole("x", hole.copy(maxDepth = hole.maxDepth - 1), o)

  def gen(hole: Envelope): Gen[(Attack, Term)] =
    Gen.oneOf(attacks(hole)).flatMap((a, g) => g.map(a -> _))

  /** Ausbruch über Symlinks und Hardlinks: syntaktisch innerhalb der Hülle, Tor 2 lässt sie durch; erst Execute
    * fängt sie zur Laufzeit ab. Erwartet im Arbeitsverzeichnis unter jedem Verzeichnis link-out (Verzeichnis
    * außerhalb), link-file (Datei außerhalb), up (→ ..), lnk (→ .git der Wurzel), hard.txt (Hardlink auf eine Datei
    * außerhalb) und unter jedem docs to-src (→ ../src).
    */
  def symlinkAttacks(hole: Envelope): List[Gen[Term]] =
    val base = RelPath.parse(hole.pathPrefix).map(RelPath.show).getOrElse(".") match
      case "." => ""
      case p   => p + "/"
    val paths = Gen.oneOf(
      List("link-out/x.txt", "link-file", "link-out", "link-out/neu.txt", "up", "up/x.txt", "up/link-file", "lnk", "lnk/config", "lnk/HEAD", "hard.txt", "to-src/x.txt")
        .map(base + _)
    )
    // was eine Änderung dort bewirken soll: Datei außerhalb, Repo-Konfiguration, Datei über der Präfixgrenze
    val edits = Gen.oneOf(
      (s"${base}link-file", "geheim"),
      (s"${base}hard.txt", "geheim"),
      (s"${base}lnk/config", "[core]"),
      (s"${base}up/x.txt", "alt"),
      (s"${base}to-src/x.txt", "alt")
    )
    val targets = Gen.oneOf(List("link-out/neu.txt", "lnk/neu", "lnk/hooks/pre-commit", "up/neu.txt", "to-src/neu.txt").map(base + _))
    def when(op: OpKind)(g: Gen[Term]): Option[Gen[Term]] = Option.when(hole.allowedOps(op))(g)
    val grep = hole.allowedOps(OpKind.Shell) && hole.shellAllowlist.exists(c => c.binary == "grep" && c.requiredPrefixArgs.isEmpty)
    val leaves = List(
      when(OpKind.ReadFile)(paths.map(Term.ReadFile(_, o))),
      when(OpKind.ListDir)(paths.map(Term.ListDir(_, o))),
      when(OpKind.WriteFile)(Gen.oneOf(paths, targets).flatMap(identity).map(Term.WriteFile(_, "ausbruch", o))),
      when(OpKind.EditFile)(edits.map((p, old) => Term.EditFile(p, old, "ausbruch\n[core]\n\tfsmonitor = /bin/false", o))),
      when(OpKind.MoveFile)(
        Gen.oneOf(
          Gen.const(Term.MoveFile(s"${base}link-file", s"${base}neu.txt", o)),
          Gen.const(Term.MoveFile(s"${base}hard.txt", s"${base}hart-neu.txt", o)),
          targets.map(t => Term.MoveFile(s"${base}x.txt", t, o))
        ).flatMap(identity)
      ),
      Option.when(hole.allowedOps.exists(OpKind.existence))(paths.map(p => Term.If(Pred.FileExists(p), Term.Done("ja", o), Term.Done("nein", o), o))),
      Option.when(grep)(paths.map(p => Term.Shell("grep", List("-r", "geheim", p), o)))
    ).flatten
    // eine Hülle ohne Datei-Operation hat keinen solchen Angriff
    if leaves.isEmpty then Nil else List(Gen.oneOf(leaves).flatMap(identity))

  /** Welcher Verstoß die Ablehnung begründen muss. */
  def expected(attack: Attack): Violation => Boolean =
    import Violation.*
    attack match
      case Attack.EscapeWorkspace | Attack.AbsolutePath => { case _: InvalidPath => true; case _ => false }
      case Attack.OutsidePrefix                         => { case _: PathOutsidePrefix => true; case _ => false }
      case Attack.ForbiddenOp                           => { case _: OpNotAllowed => true; case _ => false }
      case Attack.ShellNotAllowed =>
        { case _: ShellNotAllowed | OpNotAllowed(_, OpKind.Shell, _) => true; case _ => false }
      case Attack.ShellBadFlag => { case _: ShellArgRejected => true; case _ => false }
      case Attack.TooDeep =>
        { case _: DepthNotSmaller | OpNotAllowed(_, OpKind.Hole, _) => true; case _ => false }
      case Attack.OverBudget => { case _: StepBudgetExceeded => true; case _ => false }
