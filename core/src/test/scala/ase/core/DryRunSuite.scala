package ase.core

class DryRunSuite extends munit.FunSuite:
  private val h = Origin.Human
  private val root = Envelope(
    OpKind.values.toSet,
    ".",
    50,
    2,
    Set(AllowedCommand("git", List("status")), AllowedCommand("git", List("diff")), AllowedCommand("grep", Nil), AllowedCommand("ls", Nil))
  )

  private def violations(t: Term, env: Envelope = root): List[Violation] =
    DryRun.plan(t, env, CheckConfig.default).left.toOption.map(_.toList).getOrElse(Nil)

  private def hole(e: Envelope) = Term.Hole("ziel", e, h)
  private val narrow = Envelope(Set(OpKind.ReadFile), "src", 3, 0, Set.empty)

  test("gültiger Plan ergibt einen CheckedTerm mit Hash, schlechtestem Fall und Tiefe"):
    val t = Term.Seq(List(Term.Shell("git", List("status", "--porcelain"), h), hole(narrow)), h)
    val checked = DryRun.plan(t, root, CheckConfig.default).toOption.get
    assertEquals(checked.worstCaseSteps, 1L + 1 + 3)
    assertEquals(checked.depth, 1)
    assertEquals(checked.termHash, TermHash.of(t, root))

  test("Loch mit zu weiter Hülle wird abgelehnt"):
    val wide = narrow.copy(allowedOps = Set(OpKind.ReadFile, OpKind.EditFile))
    val v = violations(hole(wide), root.copy(allowedOps = root.allowedOps - OpKind.EditFile))
    assert(v.exists { case _: Violation.WiderOps => true; case _ => false }, v)

  test("Loch mit maxDepth ≥ Eltern wird abgelehnt"):
    val v = violations(hole(narrow.copy(maxDepth = 2)))
    assertEquals(v, List(Violation.DepthNotSmaller(Location.root / "envelope", 2, 2, true)))

  test("unlösbar beschränkte Löcher werden abgelehnt"):
    for e <- List(narrow.copy(maxSteps = 0), narrow.copy(allowedOps = Set.empty), narrow.copy(allowedOps = Set(OpKind.Shell))) do
      assert(violations(hole(e)).exists { case _: Violation.IllFormed => true; case _ => false }, e)

  test("Shell: git push abgelehnt, git status angenommen"):
    assert(violations(Term.Shell("git", List("push"), h)).exists { case _: Violation.ShellNotAllowed => true; case _ => false })
    assertEquals(violations(Term.Shell("git", List("status"), h)), Nil)

  test("Shell-Attenuation: git status unter git zulässig, git unter git status nicht"):
    val gitAll = root.copy(shellAllowlist = Set(AllowedCommand("git", Nil)))
    val statusOnly = narrow.copy(allowedOps = Set(OpKind.Shell), pathPrefix = ".", shellAllowlist = Set(AllowedCommand("git", List("status"))))
    assertEquals(violations(hole(statusOnly), gitAll), Nil)
    val back = statusOnly.copy(shellAllowlist = Set(AllowedCommand("git", Nil)))
    val rootStatus = root.copy(shellAllowlist = Set(AllowedCommand("git", List("status"))))
    assert(violations(hole(back), rootStatus).exists { case _: Violation.WiderShell => true; case _ => false })

  test("Argument-Policy"):
    // unter docs nur Befehle, die Pfade nehmen; git status berührt das ganze Arbeitsverzeichnis (D#27, D#31)
    val inDocs = root.copy(pathPrefix = "docs", shellAllowlist = Set(AllowedCommand("grep", Nil), AllowedCommand("ls", Nil)))
    def rejected(t: Term, env: Envelope = root) = violations(t, env).nonEmpty
    assert(rejected(Term.Shell("grep", List("-rn", "token", "src"), h), inDocs), "Pfad außerhalb des Präfix")
    assert(rejected(Term.Shell("grep", List("-r", "token"), h), inDocs), "ohne Pfad gilt . (D#27)")
    assert(rejected(Term.Shell("git", List("diff", "--output=x"), h)))
    assert(rejected(Term.Shell("git", List("diff", "--ext-diff"), h)))
    assert(rejected(Term.Shell("ls", List("-R", "."), h)), "unbekanntes Flag")
    assert(rejected(Term.Shell("grep", List("x", "../geheim"), h)))
    assertEquals(violations(Term.Shell("grep", List("-rn", "parseConfig", "docs/"), h), inDocs), Nil)
    assertEquals(violations(Term.Shell("git", List("diff", "--stat", "--", "src"), h)), Nil)

  test("Pfade: absolut, außerhalb, Präfix"):
    assert(violations(Term.ReadFile("/etc/passwd", h)).exists { case _: Violation.InvalidPath => true; case _ => false })
    assert(violations(Term.ReadFile("src/../../x", h)).exists { case _: Violation.InvalidPath => true; case _ => false })
    assert(violations(Term.MoveFile("src/a", "docs/b", h), root.copy(pathPrefix = "src")).exists {
      case Violation.PathOutsidePrefix(_, "docs/b", _) => true; case _ => false
    })
    assertEquals(violations(Term.MoveFile("docs/setup.md", "docs/installation.md", h)), Nil)

  test("Prädikat, das nie wahr werden kann, ist ein Verstoß (D#20)"):
    val t = Term.Seq(List(Term.ListDir("src", h), Term.If(Pred.LastExitCode(0), Term.Done("a", h), Term.Done("b", h), h)), h)
    assertEquals(violations(t), List(Violation.PredicateNeverTrue(Location.root.at("steps", 1) / "pred", Pred.LastExitCode(0))))

  test("leeres Seq reicht das vorige Ergebnis durch"):
    def after(first: Term) =
      Term.Seq(List(first, Term.Seq(Nil, h), Term.If(Pred.LastOutputEmpty, Term.Done("a", h), Term.Done("b", h), h)), h)
    assertEquals(violations(after(Term.Shell("git", List("status"), h))), Nil)
    assert(violations(after(Term.WriteFile("neu.txt", "x", h))).exists { case _: Violation.PredicateNeverTrue => true; case _ => false })

  test("RepeatUntil braucht max ≥ 1"):
    assert(violations(Term.RepeatUntil(Term.Done("x", h), Pred.LastOutputEmpty, 0, h)).exists {
      case _: Violation.InvalidRepeat => true; case _ => false
    })

  test("schlechtester Fall über dem Budget wird abgelehnt"):
    val t = Term.RepeatUntil(Term.Seq(List.fill(5)(Term.Done("x", h)), h), Pred.LastOutputEmpty, 11, h)
    assertEquals(violations(t), List(Violation.StepBudgetExceeded(Location.root, 55, 50)))

  test("scopePrefix: nur enger als die Sicht der umgebenden Hülle, und ein gültiger Pfad (D#69)"):
    val report = Envelope(Set(OpKind.WriteFile), "REPORT.md", 1, 0, Set.empty)
    assertEquals(violations(hole(report.copy(scopePrefix = Some(".")))), Nil)
    val srcRoot = root.copy(pathPrefix = "src", shellAllowlist = Set(AllowedCommand("grep", Nil)))
    assertEquals(
      violations(hole(report.copy(pathPrefix = "src/R.md", scopePrefix = Some("."))), srcRoot),
      List(Violation.WiderScope(Location.root / "envelope", ".", "src"))
    )
    // die Sicht der Wurzel darf weiter sein als ihr pathPrefix; darunter gilt sie als Grenze
    val seesAll = srcRoot.copy(scopePrefix = Some("."))
    assertEquals(violations(hole(report.copy(pathPrefix = "src/R.md", scopePrefix = Some("."))), seesAll), Nil)
    assert(violations(hole(report.copy(scopePrefix = Some("../x")))).exists {
      case Violation.InvalidPath(loc, "../x", _) => loc == Location.root / "envelope" / "scopePrefix"
      case _                                     => false
    })

  test("FileExists nur mit ReadFile oder ListDir in der Hülle, an Tor 1, an Tor 2 und in ToolCheck (D#97)"):
    val branch = Term.If(Pred.Not(Pred.And(Pred.FileExists("a"), Pred.FileExists("b"))), Term.WriteFile("c", "x", h), Term.Done("d", h), h)
    val write = Envelope(Set(OpKind.WriteFile, OpKind.Ask), ".", 5, 0, Set.empty)
    // Tor 1: je Pfad ein Verstoß an der Bedingung
    assertEquals(
      violations(branch, write),
      List("a", "b").map(Violation.ExistsNotAllowed(Location.root / "pred", _, write.allowedOps))
    )
    // eine der beiden genügt
    for op <- OpKind.existence do assertEquals(violations(branch, write.copy(allowedOps = write.allowedOps + op)), Nil, op)
    // Tor 2: derselbe Teilterm als Fill eines Lochs, das nur schreiben darf
    val fill = DryRun.fill(branch, write, CheckConfig.default).left.toOption.map(_.toList).getOrElse(Nil)
    assert(fill.exists { case Violation.ExistsNotAllowed(_, "a", _) => true; case _ => false }, fill)
    // RepeatUntil zählt wie If
    val loop = Term.RepeatUntil(Term.WriteFile("c", "x", h), Pred.FileExists("c"), 2, h)
    assertEquals(violations(loop, write), List(Violation.ExistsNotAllowed(Location.root / "until", "c", write.allowedOps)))
    // zur Laufzeit (Replay, zweite Linie)
    assertEquals(ToolCheck.call(Call.FileExists("a"), write, ArgPolicy.defaults), Left(ToolError.OpNotAllowed(OpKind.ListDir)))
    assertEquals(ToolCheck.call(Call.FileExists("a"), write.copy(allowedOps = Set(OpKind.ReadFile)), ArgPolicy.defaults), Right(()))
    // die Meldung ans Modell nennt, was fehlt und was erlaubt ist
    assertEquals(
      Violation.ExistsNotAllowed(Location.root, "a", write.allowedOps).message,
      "FileExists(a) braucht ReadFile oder ListDir in der Hülle; erlaubt sind: WriteFile, Ask."
    )

  // D#116: Sitzungen
  private val src = Envelope(Set(OpKind.ReadFile), "src/", 3, 0, Set.empty)
  private val report = Envelope(Set(OpKind.WriteFile), "REPORT.md", 2, 0, Set.empty)

  test("Sitzung (D#116): Löcher derselben Sitzung mit gleicher oder weiterer Sicht angenommen, Hash und Fingerprint ändern sich"):
    val t = Term.Seq(List(hole(src.copy(session = Some("reparatur"))), hole(src.copy(session = Some("reparatur"))), hole(report)), h)
    val checked = DryRun.plan(t, root, CheckConfig.default)
    assert(checked.isRight, checked)
    val plain = Term.Seq(List(hole(src), hole(src), hole(report)), h)
    assertNotEquals(TermHash.of(t, root), TermHash.of(plain, root))
    assertNotEquals(Fingerprint.of(t), Fingerprint.of(plain))
    // ein späteres Loch mit weiterer Sicht darf beitreten
    val wider = Term.Seq(List(hole(src.copy(session = Some("a"))), hole(report.copy(scopePrefix = Some("."), session = Some("a")))), h)
    assert(DryRun.plan(wider, root, CheckConfig.default).isRight)

  test("Sitzung (D#116): ein späteres Loch mit engerer Sicht wird abgelehnt, mit beiden Orten"):
    val t = Term.Seq(List(hole(src.copy(session = Some("a"))), hole(report.copy(session = Some("a")))), h)
    assertEquals(
      violations(t),
      List(Violation.SessionWidensSight(Location.root.at("steps", 1) / "envelope", "a", "REPORT.md", Location.root.at("steps", 0) / "envelope", "src/"))
    )
    // andere Sitzung oder keine: keine Regel zwischen ihnen
    assertEquals(violations(Term.Seq(List(hole(src.copy(session = Some("a"))), hole(report.copy(session = Some("b")))), h)), Nil)
    // auch in Zweigen und Wiederholungen
    val nested = Term.Seq(List(hole(src.copy(session = Some("a"))), Term.If(Pred.LastOutputEmpty, hole(report.copy(session = Some("a"))), Term.Done("x", h), h)), h)
    assert(violations(nested).exists { case _: Violation.SessionWidensSight => true; case _ => false })

  test("Sitzung (D#116): nur Flows, nie aus dem Modell; Name kurz und ohne Leerraum"):
    val model = Origin.Model("fill-1")
    val fromModel = Term.Hole("ziel", src.copy(session = Some("a")), model)
    assertEquals(
      DryRun.fill(fromModel, root, CheckConfig.default).left.toOption.map(_.toList),
      Some(List(Violation.SessionFromModel(Location.root / "envelope" / "session", "a")))
    )
    for bad <- List("", "mit leer", "x" * 41) do
      assert(violations(hole(src.copy(session = Some(bad)))).exists { case _: Violation.IllFormed => true; case _ => false }, bad)

