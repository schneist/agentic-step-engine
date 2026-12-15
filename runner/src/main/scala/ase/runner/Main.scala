package ase.runner

import ase.core.*
import ase.model.*
import cats.data.NonEmptyList
import cats.effect.{ExitCode, IO, IOApp}
import cats.syntax.all.*
import io.circe.{Json, parser}

import java.nio.charset.StandardCharsets.UTF_8
import java.nio.file.{Files, Path}
import java.security.MessageDigest
import java.time.{LocalDate, LocalDateTime}
import java.time.format.DateTimeFormatter
import scala.jdk.CollectionConverters.*

/** Befehle des CLI, zweiphasig: `plan` prüft und legt den Term ab, `run` prüft neu, gibt frei und führt aus. */
enum Command:
  case Plan(
      envelope: Path,
      task: Option[Path],
      flow: Option[Path],
      values: Map[String, String],
      out: Path,
      config: Option[Path],
      summary: Option[Path] = None,
      /** für die Vorprüfung der Skripte (D#94); ohne sie prüft erst `ase run` */
      workspace: Option[Path] = None
  )
  /** Stufenfolge (D#112): Hülle und Konfiguration stehen je Stufe in der Folge. */
  case PlanFolge(folge: Path, values: Map[String, String], out: Path, workspace: Option[Path] = None)
  case Run(
      plan: Path,
      /** nur für einen einzelnen Plan; bei einer Folge stehen Hülle und Konfiguration je Stufe in der Plan-Datei */
      envelope: Option[Path],
      workspace: Path,
      approve: Option[String],
      record: Option[Path],
      summary: Option[Path],
      noAsk: Boolean,
      config: Option[Path],
      /** Antwort auf die Frage, an der der Lauf in --record endete; setzt ihn fort (D#114) */
      answer: Option[String] = None
  )
  case Stats(paths: List[Path])
  case Tighten(flow: Path, out: Path, runs: List[Path], minCalls: Int, config: Option[Path])
  case SeriesBegin(
      eval: Path,
      flow: Option[Path],
      /** statt Aufgabe oder Flow eine Stufenfolge (D#112) */
      folge: Option[Path],
      commit: String,
      status: Path,
      n: Int,
      parallel: Boolean,
      reference: Option[String],
      config: Option[Path],
      out: Path
  )
  case SeriesEnd(input: Path, out: Path, runs: List[Path])
  case SeriesShow(file: Path)
  case Compare(baseline: Path, candidate: Path)

object Cli:
  val usage: String =
    """ase plan --envelope E (--task T | --flow F [name=wert …]) --out P [--summary S] [--config C] [--workspace W]
      |ase plan --folge F [name=wert …] --out P [--workspace W]
      |ase run  --plan P [--envelope E] --workspace W [--approve HASH] [--record R] [--summary S] [--no-ask] [--config C]
      |ase run  --plan P --envelope E --workspace W [--approve HASH] --record R --answer TEXT [--summary S] [--no-ask] [--config C]
      |ase stats PFAD …
      |ase tighten --flow F --out NEU [--min-calls N] [--config C] PFAD …
      |ase series begin --eval DIR [--flow F | --folge F] --commit C --status S --n N [--parallel] [--reference FP] [--config C] --out I
      |ase series end --input I --out DATENSATZ PFAD …
      |ase series show DATENSATZ
      |ase compare BASIS KANDIDAT
      |
      |Exit-Codes von run: 0 done, 2 ask, 3 aborted, 4 nicht freigegeben, 1 Fehler. plan: 0 geprüft, 2 keine Mehrheit (bestOfN), 3 abgelehnt, 1 Fehler.""".stripMargin

  private val Flags = Set("--no-ask", "--parallel")
  private val Commit = "^[0-9a-f]{7,40}$".r
  private val Hex64 = "^[0-9a-f]{64}$".r

  def parse(args: List[String]): Either[String, Command] =
    def opts(rest: List[String], acc: Map[String, String], flags: Set[String], free: List[String]): Either[String, (Map[String, String], Set[String], List[String])] =
      rest match
        case Nil                                          => Right((acc, flags, free.reverse))
        case f :: tail if Flags(f)                        => opts(tail, acc, flags + f.drop(2), free)
        case k :: v :: tail if k.startsWith("--") && !v.startsWith("--") => opts(tail, acc + (k.drop(2) -> v), flags, free)
        case k :: _ if k.startsWith("--")                 => Left(s"$k braucht einen Wert")
        case a :: tail                                    => opts(tail, acc, flags, a :: free)
    def need(o: Map[String, String], k: String): Either[String, Path] = o.get(k).map(Path.of(_)).toRight(s"--$k fehlt")
    def known(o: Map[String, String], ks: String*): Either[String, Unit] =
      o.keys.find(k => !ks.contains(k)).map(k => s"unbekannte Option --$k").toLeft(())

    args match
      case "plan" :: rest if rest.contains("--folge") =>
        for
          (o, flags, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "folge", "out", "workspace")
          _ <- flags.headOption.map(f => s"unbekannte Option --$f").toLeft(())
          folge <- need(o, "folge")
          out <- need(o, "out")
          values <- free.traverse(a =>
            a.split("=", 2) match
              case Array(k, v) => Right(k -> v)
              case _           => Left(s"unerwartetes Argument „$a“")
          )
        yield Command.PlanFolge(folge, values.toMap, out, o.get("workspace").map(Path.of(_)))
      case "plan" :: rest =>
        for
          (o, _, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "envelope", "task", "flow", "out", "config", "summary", "workspace")
          envelope <- need(o, "envelope")
          out <- need(o, "out")
          _ <- Either.cond(o.contains("task") != o.contains("flow"), (), "genau eines von --task und --flow")
          values <- free.traverse(a =>
            a.split("=", 2) match
              case Array(k, v) if o.contains("flow") => Right(k -> v)
              case _                                 => Left(s"unerwartetes Argument „$a“")
          )
        yield Command.Plan(
          envelope,
          o.get("task").map(Path.of(_)),
          o.get("flow").map(Path.of(_)),
          values.toMap,
          out,
          o.get("config").map(Path.of(_)),
          o.get("summary").map(Path.of(_)),
          o.get("workspace").map(Path.of(_))
        )
      case "run" :: rest =>
        for
          (o, flags, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "plan", "envelope", "workspace", "approve", "record", "summary", "config", "answer")
          answer = o.get("answer").map(_.trim)
          _ <- Either.cond(answer.forall(_.nonEmpty), (), "--answer braucht einen Text")
          _ <- Either.cond(answer.isEmpty || o.contains("record"), (), "--answer braucht --record: die Aufzeichnung des Laufs, der an der Frage endete")
          _ <- (flags - "no-ask").headOption.map(f => s"unbekannte Option --$f").toLeft(())
          _ <- free.headOption.map(a => s"unerwartetes Argument „$a“").toLeft(())
          plan <- need(o, "plan")
          workspace <- need(o, "workspace")
        yield Command.Run(
          plan,
          o.get("envelope").map(Path.of(_)),
          workspace,
          o.get("approve"),
          o.get("record").map(Path.of(_)),
          o.get("summary").map(Path.of(_)),
          flags("no-ask"),
          o.get("config").map(Path.of(_)),
          answer
        )
      case "stats" :: rest =>
        rest match
          case Nil                                     => Left("ase stats braucht mindestens einen Pfad")
          case _ if rest.exists(_.startsWith("--"))    => Left(s"unbekannte Option ${rest.find(_.startsWith("--")).get}")
          case paths                                   => Right(Command.Stats(paths.map(Path.of(_))))
      case "tighten" :: rest =>
        for
          (o, flags, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "flow", "out", "min-calls", "config")
          _ <- flags.headOption.map(f => s"unbekannte Option --$f").toLeft(())
          flow <- need(o, "flow")
          out <- need(o, "out")
          min <- o.get("min-calls").fold(Right(3))(v => v.toIntOption.filter(_ >= 1).toRight(s"--min-calls: „$v“ ist keine Zahl ab 1"))
          _ <- Either.cond(free.nonEmpty, (), "ase tighten braucht mindestens einen Pfad mit Läufen")
        yield Command.Tighten(flow, out, free.map(Path.of(_)), min, o.get("config").map(Path.of(_)))
      case "series" :: "begin" :: rest =>
        for
          (o, flags, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "eval", "flow", "folge", "commit", "status", "n", "reference", "config", "out")
          _ <- Either.cond(!(o.contains("flow") && o.contains("folge")), (), "höchstens eines von --flow und --folge")
          _ <- (flags - "parallel").headOption.map(f => s"unbekannte Option --$f").toLeft(())
          _ <- free.headOption.map(a => s"unerwartetes Argument „$a“").toLeft(())
          eval <- need(o, "eval")
          status <- need(o, "status")
          out <- need(o, "out")
          commit <- o.get("commit").filter(Commit.matches).toRight("--commit erwartet einen Commit-Hash")
          n <- o.get("n").flatMap(_.toIntOption).filter(_ >= 1).toRight("--n erwartet eine Zahl ab 1")
          reference <- o.get("reference").traverse(r => Either.cond(Hex64.matches(r), r, "--reference erwartet einen Fingerprint aus 64 Hex-Zeichen"))
        yield Command.SeriesBegin(eval, o.get("flow").map(Path.of(_)), o.get("folge").map(Path.of(_)), commit, status, n, flags("parallel"), reference, o.get("config").map(Path.of(_)), out)
      case "series" :: "end" :: rest =>
        for
          (o, flags, free) <- opts(rest, Map.empty, Set.empty, Nil)
          _ <- known(o, "input", "out")
          _ <- flags.headOption.map(f => s"unbekannte Option --$f").toLeft(())
          input <- need(o, "input")
          out <- need(o, "out")
          _ <- Either.cond(free.nonEmpty, (), "ase series end braucht mindestens einen Pfad mit Läufen")
        yield Command.SeriesEnd(input, out, free.map(Path.of(_)))
      case "series" :: "show" :: file :: Nil if !file.startsWith("--") => Right(Command.SeriesShow(Path.of(file)))
      case "compare" :: a :: b :: Nil if !a.startsWith("--") && !b.startsWith("--") => Right(Command.Compare(Path.of(a), Path.of(b)))
      case _ => Left(usage)

object Main extends IOApp:
  def run(args: List[String]): IO[ExitCode] =
    Cli.parse(args) match
      case Left(message) => IO.println(message).as(ExitCode(1))
      case Right(cmd) =>
        val go = cmd match
          case p: Command.Plan => plan(p)
          case f: Command.PlanFolge => planFolge(f)
          case r: Command.Run  => read(r.plan).flatMap(t => if FolgePlanFile.isFolge(t) then executeFolge(r, t) else execute(r, t))
          case s: Command.Stats => stats(s)
          case t: Command.Tighten => tighten(t)
          case b: Command.SeriesBegin => seriesBegin(b)
          case e: Command.SeriesEnd => seriesEnd(e)
          case Command.SeriesShow(file) => seriesShow(file)
          case c: Command.Compare => compare(c)
        go.handleErrorWith {
          case ModelUnavailable(e) => IO.println(s"Fehler: ${e.message}").as(ExitCode(1))
          case Failure(message)    => IO.println(s"Fehler: $message").as(ExitCode(1))
          // alles andere unverändert weiter, nicht als MatchError verdeckt (D#98)
          case other               => IO.raiseError(other)
        }

  /** Ein Fehler des Runners, nicht des Modells: Eingaben, Dateien, Konfiguration. */
  final case class Failure(message: String) extends RuntimeException(message)

  private def read(p: Path): IO[String] =
    IO.blocking(Files.readString(p, UTF_8)).adaptError {
      case _: java.nio.file.NoSuchFileException => Failure(s"$p: Datei nicht gefunden")
      case e: java.io.IOException             => Failure(s"$p: $e")
    }

  private def orFail[A](e: Either[String, A]): IO[A] = IO.fromEither(e.leftMap(Failure(_)))

  /** Die Konfiguration samt ihrem Fingerabdruck; der steht auch in der Prüfkonfiguration und geht so in jeden termHash
    * dieses Aufrufs (D#92).
    */
  private def loadConfig(path: Option[Path]): IO[(RunnerConfig, String)] =
    path.traverse(read).flatMap { text =>
      val sha = PlanFile.configSha(text)
      orFail(text.fold(Right(RunnerConfig.default))(RunnerConfig.parse)).map(c => c.copy(check = c.check.copy(configSha = Some(sha))) -> sha)
    }

  /** Verzeichnisse, unter denen das Programm eines CLI-Modells nicht liegen darf und deren PATH-Einträge es nicht
    * sieht (D#93): das Arbeitsverzeichnis des Laufs, das aktuelle Verzeichnis und das Repository der
    * Konfigurationsdatei. Ausgenommen sind / und jedes Verzeichnis, das HOME enthält; sonst wäre auch ~/.local/bin gesperrt.
    */
  private def modelRoots(config: Option[Path], workspace: Option[Path]): IO[List[Path]] = IO.blocking {
    val home = sys.env.get("HOME").filter(_.nonEmpty).map(h => Path.of(h).toAbsolutePath.normalize)
    def repo(p: Path): Option[Path] =
      Iterator.iterate(p.toAbsolutePath.normalize.getParent)(_.getParent).takeWhile(_ != null).find(d => Files.exists(d.resolve(".git")))
    val candidates = workspace.map(_.toAbsolutePath.normalize).toList ++ List(Path.of("").toAbsolutePath.normalize) ++ config.flatMap(repo)
    candidates.filterNot(r => r.getParent == null || home.exists(_.startsWith(r))).distinct
  }

  private def loadEnvelope(path: Path): IO[Envelope] =
    read(path).flatMap(t => orFail(parser.parse(t).leftMap(_.message).flatMap(Codec.decodeEnvelope(_, Location.root).leftMap(_.message))))

  /** Exit-Codes: 0 geprüft, 2 keine Mehrheit unter den Kandidaten (BestOfN, D#63), 3 von Tor 1 abgelehnt oder, mit
    * --workspace und scriptCheck reject, ein Skript fehlt oder ist nicht ausführbar (D#94); dann liegt keine Plan-Datei
    * vor. Die Kennzahlen des Plans gehen mit --summary in jedem dieser Fälle in eine Datei (O#23).
    */
  private def plan(cmd: Command.Plan): IO[ExitCode] =
    for
      (config, sha) <- loadConfig(cmd.config)
      root <- loadEnvelope(cmd.envelope)
      (planned, source, text) <- (cmd.task, cmd.flow) match
        case (Some(task), _) => read(task).flatMap(t => modelRoots(cmd.config, None).flatMap(planTask(t, root, config, _)).map((_, task.toString, t)))
        case (_, Some(flow)) => read(flow).flatMap(t => planFlow(t, cmd.values, root, config).map((_, flow.toString, t)))
        case _               => IO.raiseError(Failure(Cli.usage))
      provenance <- provenanceOf(config, None)
      _ <- cmd.summary.traverse_(p => IO.blocking(Files.writeString(p, PlanSummary.of(planned, Some(provenance)).spaces2 + "\n", UTF_8)))
      code <- planned.checked match
        case Some(checked) =>
          val (candidates, agreeing) = planned.vote match
            case Some(BestOfN.Vote.Majority(_, agreeing, of)) => (of, agreeing)
            case _                                            => (1, 1)
          val file = PlanFile(source, sha, checked.rootEnvelope, checked.params, checked.term, planned.calls, planned.rejections, planned.unusable, planned.tokens, candidates, agreeing, Some(Canonical.sha256Hex(text)), checked.implicits)
          val scripts = ScriptCheck.scripts(checked.term)
          cmd.workspace.traverse(w => IO.blocking(ScriptCheck.problems(w, scripts))).flatMap {
            case Some(problems) if problems.nonEmpty && config.scriptCheck == ScriptCheck.Mode.Reject =>
              IO.println(ScriptCheck.render(config.scriptCheck, problems)).as(ExitCode(3))
            case found =>
              val note = found match
                case Some(Nil) if scripts.nonEmpty => Some(s"skripte   ok (${scripts.size} im Arbeitsverzeichnis)")
                case Some(ps) if ps.nonEmpty       => Some(ScriptCheck.render(config.scriptCheck, ps))
                case None if scripts.nonEmpty      => Some("skripte   nicht geprüft (ohne --workspace; ase run prüft vor der Freigabe)")
                case _                             => None
              // fingerprint: Struktur ohne origin (D#19), für den Vergleich mit einem Referenzflow (playbook/evals.md)
              IO.blocking(Files.writeString(cmd.out, PlanFile.encode(file).spaces2 + "\n", UTF_8)) >>
                IO.println(Explain.render(checked, config.explain)) >>
                note.traverse_(IO.println) >>
                IO.println(s"fingerprint ${Fingerprint.of(checked.term).hex}").as(ExitCode.Success)
          }
        case None if planned.split =>
          IO.println("Keine Mehrheit unter den Plänen; nichts abgelegt. Aufgabe schärfen oder erneut planen.").as(ExitCode(2))
        case None => IO.pure(ExitCode(3))
    yield code

  private def planTask(text: String, root: Envelope, config: RunnerConfig, forbidden: List[Path]): IO[Planned] =
    for
      transport <- JdkTransport.open[IO](config.model, forbidden).flatMap(e => IO.fromEither(e.leftMap(ModelUnavailable(_))))
      model = ModelAdapter[IO](transport, config.model, config.check)
      planned <- Planner.run[IO](model, text, root, config.check, config.planRounds, config.bestOfN)
      _ <- IO.println(planned.log.mkString("\n"))
      _ <- IO.println(s"plan      ${planned.calls} Modellaufrufe · ${planned.rejections} Ablehnungen an Tor 1 · ${planned.tokens} Tokens")
    yield planned

  /** Ein Flow braucht kein Modell. Ein Verstoß an Tor 1 ist eine Ablehnung (Exit 3), auch ein implizites Flag, das
    * schon im Term steht; Fehler beim Binden der Parameter und eine Tabelle impliziter Flags, die nicht zur
    * Konfiguration passt, sind Eingabefehler (Exit 1). Erst elaborieren, dann prüfen (D#87).
    */
  private def planFlow(text: String, values: Map[String, String], root: Envelope, config: RunnerConfig): IO[Planned] =
    for
      bound <- orFail(Flow.parse(text, config.check.nestingLimit).flatMap(Flow.bind(_, values, root)).leftMap(_.toString))
      _ <- orFail(sessionProvider(bound.term, config))
      _ <- orFail(Implicits.check(bound.implicits, config.check))
      checked = Implicits.elaborate(bound.term, bound.implicits, config.check.argPolicies)
        .flatMap(DryRun.plan(_, bound.envelope, config.check, values, bound.implicits))
      planned <- checked match
        case Right(checked) => IO.pure(Planned(Some(checked), 0, 0, 0, 0L, Vector.empty))
        case Left(vs) =>
          val reasons = vs.toList.map(_.render)
          val lines = s"flow     dryrun  rejected  ${reasons.head}" :: reasons.tail.map(" " * 26 + _)
          IO.println(lines.mkString("\n")).as(Planned(None, 0, 1, 0, 0L, Vector.empty))
    yield planned

  /** `ase stats` (D#74). Exit 1, wenn kein Lauf gefunden wurde. */
  private def stats(cmd: Command.Stats): IO[ExitCode] =
    loadRuns(cmd.paths).flatMap { runs =>
      if runs.isEmpty then IO.println("Keine Läufe gefunden (summary*.json mit outcome).").as(ExitCode(1))
      else IO.println(RunStats.render(RunStats.group(runs))).as(ExitCode.Success)
    }

  /** `ase tighten` (D#75): schreibt einen Flow mit engeren Hüllen nach --out und zeigt alt gegen neu; wird nichts
    * enger, schreibt es nichts. Gibt nichts frei; der neue Flow geht durch `ase plan`. Exit 1 ohne passende Läufe oder
    * wenn die Probe scheitert. Schreibt nie über den Flow selbst.
    */
  private def tighten(cmd: Command.Tighten): IO[ExitCode] =
    for
      (config, _) <- loadConfig(cmd.config)
      // auch über Groß/Klein (Windows) und Links hinweg derselbe Flow
      same <- IO.blocking(cmd.out.toAbsolutePath.normalize == cmd.flow.toAbsolutePath.normalize || Files.exists(cmd.out) && Files.isSameFile(cmd.out, cmd.flow))
      _ <- orFail(Either.cond(!same, (), "--out darf nicht der Flow selbst sein"))
      text <- read(cmd.flow)
      flow <- orFail(Flow.parse(text, config.check.nestingLimit).left.map(_.toString))
      runs <- loadRuns(cmd.runs)
      code <- FlowTighten.run(flow, Canonical.sha256Hex(text), runs, cmd.minCalls, config.check) match
        case Left(message) => IO.println(message).as(ExitCode(1))
        case Right(result) if result.proposals.forall(_.change.isEmpty) =>
          IO.println(FlowTighten.render(flow, result)) >> IO.println("nichts enger; nichts geschrieben").as(ExitCode.Success)
        case Right(result) =>
          IO.blocking(Files.writeString(cmd.out, Flow.encode(result.flow).spaces2 + "\n", UTF_8)) >>
            IO.println(FlowTighten.render(flow, result)) >>
            IO.println(s"geschrieben ${cmd.out}; weiter mit ase plan --flow ${cmd.out} … und dem Explain").as(ExitCode.Success)
    yield code

  /** `ase series begin` (D#77): Schlüssel und Bedingungen vor dem ersten Lauf. Liest Hülle, check.sh, Fixture und
    * Aufgabe oder Flow der Eval, Modell, Effort und den System-Prompt aus der Konfiguration, geänderte Dateien aus der Ausgabe von
    * `git status --porcelain` (--status). Führt nichts aus und gibt nichts frei.
    */
  private def seriesBegin(cmd: Command.SeriesBegin): IO[ExitCode] =
    val dir = cmd.eval.toAbsolutePath.normalize
    val fixture = dir.resolve("fixture")
    val (kind, sourcePath) = (cmd.flow, cmd.folge) match
      case (Some(f), _) => (Series.SourceKind.Flow, f)
      case (_, Some(f)) => (Series.SourceKind.Folge, f)
      case _            => (Series.SourceKind.Task, dir.resolve("task.md"))
    val requiredFile = dir.resolve("series.json")
    for
      // eine Folge: Konfiguration und Hüllen je Stufe, Fassung über alle Stufen (D#112)
      (config, sourceSha, envelopeSha) <- cmd.folge match
        case Some(f) => folgeKey(f)
        case None =>
          for
            (config, _) <- loadConfig(cmd.config)
            envelope <- loadEnvelope(dir.resolve("envelope.json"))
            source <- read(sourcePath)
            _ <- orFail(seriesExclude(config))
          yield (config, Canonical.sha256Hex(source), Canonical.sha256Hex(Canonical.print(Codec.envelope(envelope))))
      checkSha <- fileSha(dir.resolve("check.sh"))
      fixtureSha <- fixtureSha(fixture)
      required <- IO.blocking(Files.isRegularFile(requiredFile)).ifM(
        read(requiredFile).flatMap(t => orFail(Series.parseRequired(t))),
        IO.pure(Series.DefaultRequired)
      )
      status <- read(cmd.status)
      m = config.model
      key = Series.Key(
        kind,
        sourcePath.getFileName.toString,
        sourceSha,
        envelopeSha,
        fixtureSha,
        checkSha,
        m.provider.toString,
        m.model,
        m.effort,
        // der System-Prompt hängt nur von der Prüfkonfiguration ab (D#86)
        Some(Provenance.promptSha(config.check))
      )
      // git status --porcelain: zwei Zeichen Status, ein Leerzeichen, dann der Pfad
      dirty = status.linesIterator.map(_.drop(3).trim).filter(_.nonEmpty).toList
      conditions = Series.Conditions(cmd.commit, dirty, cmd.n, required, cmd.parallel, cmd.reference)
      input = Series.Input(dir.getFileName.toString, LocalDate.now.toString, key, conditions, fixture.toString)
      _ <- IO.blocking(Files.writeString(cmd.out, Series.encodeInput(input).spaces2 + "\n", UTF_8))
      _ <- IO.println(s"Serie ${input.eval} · Schlüssel ${key.hash.take(8)} · n=${cmd.n}, verlangt $required" + (if dirty.isEmpty then "" else " · Arbeitsbaum geändert, zählt nicht"))
    yield ExitCode.Success

  /** Schlüssel einer Folge für eine Serie (D#112): sourceSha über die Folge-Datei und je Stufe Name, Flow und
    * Konfiguration, envelopeSha über die Hüllen der Stufen. Modell, Effort und System-Prompt kommen aus den
    * Konfigurationen der Stufen; sind sie verschieden, ist die Folge keine Serie mit einem Modell (Fehler).
    */
  /** Eine Serie vergleicht den Ausgangsstand jedes Laufs mit dem Tree-Hash des Fixtures (D#77); mit Ausschlüssen
    * (workspaceExclude, D#115) wären beide nicht mehr dasselbe Maß. Deshalb lehnt `ase series begin` eine solche
    * Konfiguration ab, statt später still „anderer Ausgangsstand“ zu melden.
    */
  /** Sitzungen hält bisher nur claudecode (D#116); ein Flow mit session wird mit einem anderen Anbieter vor der Freigabe
    * abgelehnt, nicht still ohne Sitzung ausgeführt.
    */
  private[runner] def sessionProvider(term: Term, config: RunnerConfig): Either[String, Unit] =
    def names(t: Term): List[String] = t match
      case Term.Hole(_, e, _, _)        => e.session.toList
      case Term.Seq(steps, _)           => steps.flatMap(names)
      case Term.If(_, a, b, _)          => names(a) ++ names(b)
      case Term.RepeatUntil(b, _, _, _) => names(b)
      case _                            => Nil
    val found = names(term).distinct
    Either.cond(
      found.isEmpty || config.model.provider == Provider.ClaudeCode,
      (),
      s"Sitzungen (${found.mkString(", ")}) hält nur der Anbieter claudecode, nicht ${config.model.provider} (D#116)"
    )

  private def seriesExclude(config: RunnerConfig): Either[String, Unit] =
    Either.cond(
      config.workspaceExclude.isEmpty,
      (),
      s"workspaceExclude (${config.workspaceExclude.map(_.mkString("/")).mkString(", ")}) gilt nur für ase run, nicht für Serien: " +
        "der Ausgangsstand der Läufe wäre mit dem Tree-Hash des Fixtures nicht vergleichbar (D#115)"
    )

  private def folgeKey(path: Path): IO[(RunnerConfig, String, String)] =
    val file = path.toAbsolutePath.normalize
    val dir = Option(file.getParent).getOrElse(Path.of("").toAbsolutePath)
    for
      text <- read(file)
      folge <- orFail(Folge.parse(text).leftMap(_.render))
      stages <- folge.stufen.toList.traverse { s =>
        val config = s.config.map(c => dir.resolve(c).normalize)
        for
          (cfg, cfgSha) <- loadConfig(config)
          flow <- read(dir.resolve(s.flow).normalize)
          envelope <- loadEnvelope(dir.resolve(s.envelope).normalize)
        yield (s.name, cfg, cfgSha, Canonical.sha256Hex(flow), envelope)
      }
      _ <- stages.traverse_((n, c, _, _, _) => orFail(seriesExclude(c).leftMap(e => s"Stufe $n: $e")))
      models = stages.map((_, c, _, _, _) => (c.model.provider.toString, c.model.model, c.model.effort, Provenance.promptSha(c.check))).distinct
      _ <- orFail(Either.cond(models.size == 1, (), s"Folge: Stufen mit verschiedenem Modell, Effort oder System-Prompt (${stages.map(_._1).mkString(", ")}); als Serie nicht messbar"))
      envelopes = Json.arr(stages.map((n, _, _, _, e) => Json.obj("name" -> Json.fromString(n), "envelope" -> Codec.envelope(e)))*)
    yield (stages.head._2, folgeSourceSha(text, stages.map((n, _, cs, fs, _) => (n, fs, cs))), Canonical.sha256Hex(Canonical.print(envelopes)))

  /** Fassung einer Folge (D#112): die Folge-Datei und je Stufe Name, Flow und Konfiguration. Dieselbe in der Plan-Datei,
    * der Summe der Folge und dem Schlüssel einer Serie, damit `ase series end` die Läufe der Fassung zuordnet.
    */
  private def folgeSourceSha(text: String, stages: List[(String, String, String)]): String =
    Canonical.sha256Hex(Canonical.print(Json.obj(
      "folge" -> Json.fromString(Canonical.sha256Hex(text)),
      "stufen" -> Json.arr(stages.map((n, fs, cs) => Json.obj("name" -> Json.fromString(n), "flow" -> Json.fromString(fs), "config" -> Json.fromString(cs)))*)
    )))

  /** `ase series end` (D#77): der Datensatz aus series-input.json und jedem Verzeichnis mit run.json unter den Pfaden.
    * Hasht das Fixture erneut; was nicht zählt, wird markiert. Druckt die M#-Zeile.
    */
  private def seriesEnd(cmd: Command.SeriesEnd): IO[ExitCode] =
    for
      input <- read(cmd.input).flatMap(t => orFail(Series.parseInput(t).leftMap(e => s"${cmd.input}: $e")))
      fixture = Path.of(input.fixtureDir)
      now <- IO.blocking(Files.isDirectory(fixture)).ifM(fixtureSha(fixture), IO.pure("fehlt"))
      dirs <- runDirs(cmd.runs)
      runs <- dirs.traverse(loadSeriesRun)
      record = Series.build(input, now, runs.toVector)
      _ <- IO.blocking(Files.writeString(cmd.out, Series.encode(record).spaces2 + "\n", UTF_8))
      _ <- IO.println(Series.line(Series.idOf(cmd.out.getFileName.toString).getOrElse("M#?"), record))
    yield ExitCode.Success

  private def seriesShow(file: Path): IO[ExitCode] =
    loadRecord(file).flatMap(r => IO.println(Series.line(Series.idOf(file.getFileName.toString).getOrElse("M#?"), r))).as(ExitCode.Success)

  /** `ase compare` (D#77): Exit 1, wenn die Serien nicht vergleichbar sind. */
  private def compare(cmd: Command.Compare): IO[ExitCode] =
    def id(p: Path) = Series.idOf(p.getFileName.toString).getOrElse(p.getFileName.toString)
    (loadRecord(cmd.baseline), loadRecord(cmd.candidate)).tupled.flatMap { (b, c) =>
      Series.Comparison.of(b, c) match
        case Left(why)  => IO.println(why.render).as(ExitCode(1))
        case Right(cmp) => IO.println(Series.renderComparison(id(cmd.baseline), id(cmd.candidate), cmp)).as(ExitCode.Success)
    }

  private def loadRecord(p: Path): IO[Series.Record] = read(p).flatMap(t => orFail(Series.parse(t).leftMap(e => s"$p: $e")))

  /** Verzeichnisse mit run.json unter den Pfaden, run-2 vor run-10. */
  private def runDirs(paths: List[Path]): IO[List[Path]] = IO.blocking {
    paths.flatMap { p =>
      if !Files.isDirectory(p) then throw Failure(s"$p: kein Verzeichnis")
      val s = Files.walk(p)
      try s.iterator.asScala.filter(f => f.getFileName.toString == "run.json" && Files.isRegularFile(f)).map(_.toAbsolutePath.normalize.getParent).toList
      finally s.close()
    }.distinct.sortBy { d =>
      val name = d.getFileName.toString
      (Option(d.getParent).fold("")(_.toString), "\\d+$".r.findFirstIn(name).fold(0)(_.toInt), name)
    }
  }

  /** run.json von series.sh, dazu summary.json oder, wenn nichts lief, plan-summary.json. */
  private def loadSeriesRun(dir: Path): IO[Series.Run] =
    def json(p: Path): IO[Option[Json]] =
      IO.blocking(Files.isRegularFile(p) && Files.size(p) > 0).ifM(
        read(p).flatMap(t => orFail(parser.parse(t).leftMap(e => s"$p: ${e.message}"))).map(Some(_)),
        IO.pure(None)
      )
    for
      result <- json(dir.resolve("run.json")).flatMap(r => orFail(r.toRight(s"$dir: run.json ist leer")))
      summary <- json(dir.resolve("summary.json")).flatMap(_.fold(json(dir.resolve("plan-summary.json")))(j => IO.pure(Some(j))))
      run <- orFail(Series.runOf(result, summary.getOrElse(Json.obj())).leftMap(e => s"$dir: $e"))
    yield run

  /** Tree-Hash des Fixtures (TreeHash, D#77). Ist das Verzeichnis selbst ein Link, zählt sein Ziel; darunter werden
    * Links nicht verfolgt.
    */
  private def fixtureSha(dir: Path): IO[String] =
    IO.blocking(Files.isDirectory(dir)).ifM(IO.blocking(dir.toRealPath()).flatMap(TreeHash.collect(_)), IO.raiseError(Failure(s"$dir: kein Verzeichnis")))

  private def fileSha(p: Path): IO[String] =
    IO.blocking(MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(p)).map(b => f"${b & 0xff}%02x").mkString)
      .adaptError { case _: java.nio.file.NoSuchFileException => Failure(s"$p: Datei nicht gefunden") }

  /** Jede summary*.json unter den Pfaden mit Ausgang eines Laufs; Kennzahlen eines Plans ohne Lauf (planOutcome)
    * zählen nicht. Das Record-Log liegt neben der summary: unter dem Namen aus dem Feld record, sonst das einzige
    * record*.log dort; erst dann der Pfad aus record selbst (ein kopiertes Laufverzeichnis liest sein eigenes Log).
    */
  private def loadRuns(paths: List[Path]): IO[Vector[RunStats.Run]] =
    def files(p: Path): IO[List[Path]] = IO.blocking {
      if Files.isRegularFile(p) then List(p)
      else if Files.isDirectory(p) then
        val s = Files.walk(p)
        try s.iterator.asScala.filter(f => Files.isRegularFile(f) && f.getFileName.toString.matches("summary.*\\.json")).toList.sorted
        finally s.close()
      else throw Failure(s"$p: Datei nicht gefunden")
    }
    def recordOf(summary: Path, json: Json): IO[Option[Path]] = IO.blocking {
      val dir = Option(summary.toAbsolutePath.getParent).getOrElse(Path.of("."))
      val named = json.hcursor.get[String]("record").toOption.map(Path.of(_))
      val beside = named.flatMap(n => Option(n.getFileName)).map(dir.resolve).filter(Files.isRegularFile(_))
      def single: Option[Path] =
        val s = Files.list(dir)
        try s.iterator.asScala.filter(f => f.getFileName.toString.matches("record.*\\.log")).toList match
          case one :: Nil => Some(one)
          case _          => None
        finally s.close()
      beside.orElse(single).orElse(named.filter(Files.isRegularFile(_)))
    }
    def load(summary: Path): IO[Option[RunStats.Run]] =
      read(summary).flatMap { text =>
        // die Summe einer Folge (Feld folge) zählt nicht; ihre Stufen haben eigene Dateien (D#112)
        parser.parse(text).toOption.filter(j => j.hcursor.downField("outcome").succeeded && !j.hcursor.downField("folge").succeeded) match
          case None => IO.pure(None)
          case Some(json) =>
            (recordOf(summary, json).flatMap(_.traverse(read)), IO.blocking(Files.getLastModifiedTime(summary).toMillis)).mapN { (log, modified) =>
              val events = log.flatMap(RecordLog.parse(_).toOption)
              Some(RunStats.Run(Option(summary.toAbsolutePath.getParent).fold(".")(_.toString), json, events, modified))
            }
      }
    paths.flatTraverse(files).flatMap(found => found.distinct.traverse(load).map(_.flatten.toVector))

  private def execute(cmd: Command.Run, text: String): IO[ExitCode] =
    for
      (config, sha) <- loadConfig(cmd.config)
      envelope <- orFail(cmd.envelope.toRight("--envelope fehlt"))
      root <- loadEnvelope(envelope)
      file <- orFail(PlanFile.parse(text, config.check.nestingLimit))
      checked <- recheck(file, root, config, sha, cmd.workspace)
      // vor der Freigabe: Gehört die Antwort zu diesem Plan, dieser Frage und diesem Stand des Arbeitsverzeichnisses (D#114)?
      resuming <- cmd.answer.traverse(resumable(cmd, checked, config, _))
      terminal <- IO.blocking(Terminal.stdin)
      // ohne Menschen (--no-ask, oder keine Eingabe vom Terminal) keine Wirkung nach außen ohne Ask davor (D#103)
      open = if cmd.noAsk || !terminal then Effects.unguarded(checked.term, config.check) else Nil
      code <-
        if open.nonEmpty then IO.println(unattendedRefusal(open)).as(ExitCode(4))
        else
          approve(checked, cmd.approve, terminal, IO.readLine).flatMap {
            case None    => IO.println("nicht freigegeben").as(ExitCode(4))
            case Some(a) => runApproved(a, file, cmd, config, resuming)
          }
    yield code

  /** Eine Aufzeichnung, die an einer Frage steht, mit der Antwort dazu (D#114). */
  private final case class Resuming(record: Path, recorded: Vector[Event], pending: Resume.Pending, answer: String, stand: Stand)

  /** Liest Aufzeichnung und Stand-Datei und zeigt vor der Freigabe, was fortgesetzt wird. Lehnt ab, wenn die
    * Aufzeichnung nicht an einer Frage endet, zu einem anderen Plan gehört oder das Arbeitsverzeichnis sich seit der
    * Frage geändert hat. Die volle Prüfung gegen den freigegebenen Term (Replay) folgt nach der Freigabe.
    */
  private def resumable(cmd: Command.Run, checked: CheckedTerm, config: RunnerConfig, answer: String): IO[Resuming] =
    for
      record <- orFail(cmd.record.toRight("--answer braucht --record"))
      recorded <- read(record).flatMap(t => orFail(RecordLog.parse(t).leftMap(e => s"$record: ${e.message}")))
      refuse = (reason: String) => s"nicht fortgesetzt: $reason"
      pending <- orFail(Resume.pending(recorded).leftMap(e => refuse(Stand.refusal(e))))
      _ <- orFail(recorded.headOption match
        case Some(Event.Start(h, _, _)) if h == checked.termHash => Right(())
        case Some(Event.Start(h, _, _)) => Left(refuse(Stand.refusal(Resume.ResumeError.Record(Replay.ReplayError.HashMismatch(h, checked.termHash)))))
        case _                          => Left(refuse(Stand.refusal(Resume.ResumeError.Record(Replay.ReplayError.NoStart)))))
      standFile = Stand.path(record)
      stand <- IO.blocking(Files.exists(standFile)).flatMap {
        case false => IO.raiseError(Failure(refuse(s"die Stand-Datei $standFile fehlt; ohne sie ist nicht prüfbar, ob das Arbeitsverzeichnis noch der Stand der Frage ist")))
        case true  => read(standFile).flatMap(t => orFail(Stand.parse(t).leftMap(e => refuse(s"$standFile: $e"))))
      }
      tree <- TreeHash.collect(cmd.workspace, config.workspaceExclude)
      _ <- orFail(Stand.check(stand, checked.termHash, pending, tree).leftMap(refuse))
      _ <- IO.println(
        s"\nFortsetzung (D#114): Der Lauf in $record endete am ${stand.time} an Schritt ${pending.at.show} mit der Frage „${pending.question}“.\n" +
          s"  Antwort: „$answer“\n" +
          s"  Die ${recorded.size - 2} Einträge davor kommen aus der Aufzeichnung; kein Schritt davor läuft noch einmal. Das Arbeitsverzeichnis ist unverändert."
      )
    yield Resuming(record, recorded, pending, answer, stand)

  /** Was ase run vor der Freigabe mit einer Plan-Datei tut: dieselbe Konfiguration, die Hülle des Runners nur
    * abgeschwächt, die Tabelle impliziter Flags passend, DryRun neu, Explain, Skripte im Arbeitsverzeichnis (D#11).
    */
  private def recheck(file: PlanFile, root: Envelope, config: RunnerConfig, sha: String, workspace: Path): IO[CheckedTerm] =
    for
      _ <- orFail(Either.cond(file.configSha == sha, (), "Plan und Lauf haben verschiedene Runner-Konfigurationen (D#40)"))
      // die Hülle der Plan-Datei darf die des Runners nur abschwächen (D#22)
      _ <- orFail(Attenuation.check(file.envelope, root, Location.root / "envelope", Attenuation.Mode.Flow) match
        case Nil => Right(())
        case vs  => Left(vs.map(_.render).mkString("\n")))
      // die Plan-Datei trägt den elaborierten Term; ase run elaboriert nicht neu, prüft nur die Tabelle (D#87)
      _ <- orFail(Implicits.check(file.implicits, config.check))
      checked <- orFail(DryRun.plan(file.term, file.envelope, config.check, file.params, file.implicits).leftMap(_.toList.map(_.render).mkString("\n")))
      _ <- orFail(sessionProvider(checked.term, config))
      _ <- IO.println(Explain.render(checked, config.explain))
      // Skripte vor der Freigabe (D#94): reject startet nichts, warn zeigt den Befund und läuft
      problems <- IO.blocking(ScriptCheck.problems(workspace, ScriptCheck.scripts(checked.term)))
      _ <- IO.whenA(problems.nonEmpty)(config.scriptCheck match
        case ScriptCheck.Mode.Reject => IO.raiseError(Failure(ScriptCheck.render(config.scriptCheck, problems)))
        case ScriptCheck.Mode.Warn   => IO.println(ScriptCheck.render(config.scriptCheck, problems)))
    yield checked

  /** Warum ein Lauf ohne Menschen nicht startet (D#103). */
  private[runner] def unattendedRefusal(open: List[Effects.Site]): String =
    s"nicht freigegeben: ohne Menschen (--no-ask oder ohne Terminal) liefe ohne Ask davor: " +
      open.map(s => s"${s.what} (${s.effect.label})").mkString(", ") +
      ". Ein Ask davor in den Flow setzen, am Terminal ohne --no-ask laufen lassen oder den Befehl in der Konfiguration unter unattended erlauben."

  /** Freigabe (D#11, D#38): mit --approve der übergebene Hash, sonst fragt der Runner und bestätigt den gezeigten;
    * fragen nur an einem Terminal, sonst nicht freigegeben (D#95). Ende der Eingabe gilt als Nein.
    */
  private[runner] def approve(checked: CheckedTerm, confirmed: Option[String], terminal: Boolean, answer: IO[String]): IO[Option[ApprovedTerm]] =
    confirmed match
      case Some(hex) =>
        orFail(TermHash.fromHex(hex).toRight(s"--approve: „$hex“ ist kein Hash aus 64 Hex-Zeichen")).flatMap { h =>
          Approval.approve(checked, h) match
            case Right(a) => IO.pure(Some(a))
            case Left(ApprovalError.HashMismatch(expected, got)) =>
              IO.println(s"Freigabe gescheitert: bestätigt ${got.short}, geprüft ist ${expected.short}").as(None)
        }
      case None if !terminal => IO.println(Terminal.refusal).as(None)
      case None =>
        IO.print("\nFreigeben? [y/N] ") >> answer.recover { case _: java.io.EOFException => "" }.map(_.trim.toLowerCase).map {
          case "y" | "j" => Approval.approve(checked, checked.termHash).toOption
          case _         => None
        }

  /** `ase plan --folge` (D#112): jede Stufe wie ein Flow mit ihrer eigenen Hülle und Konfiguration gebunden und
    * geprüft; abgelegt wird nur, wenn alle bestehen, mit einem Hash über alle Stufen. Exit 0 geprüft, 3 eine Stufe
    * abgelehnt oder, mit --workspace und scriptCheck reject, ein Skript fehlt (dann liegt keine Plan-Datei vor), 1 Fehler.
    */
  private def planFolge(cmd: Command.PlanFolge): IO[ExitCode] =
    val path = cmd.folge.toAbsolutePath.normalize
    val dir = Option(path.getParent).getOrElse(Path.of("").toAbsolutePath)
    for
      text <- read(path)
      folge <- orFail(Folge.parse(text).leftMap(_.render))
      bound <- orFail(Folge.bind(folge, cmd.values).leftMap(_.render))
      stages <- bound.traverse { (s, werte) =>
        val flow = dir.resolve(s.flow).normalize
        val envelope = dir.resolve(s.envelope).normalize
        val config = s.config.map(c => dir.resolve(c).normalize)
        for
          _ <- IO.println(s"\n── Stufe ${s.name}: ${s.flow}")
          (cfg, sha) <- loadConfig(config)
          root <- loadEnvelope(envelope)
          flowText <- read(flow)
          planned <- planFlow(flowText, werte, root, cfg)
          ok <- planned.checked.flatTraverse { checked =>
            val scripts = ScriptCheck.scripts(checked.term)
            IO.println(Explain.render(checked, cfg.explain)) >>
              cmd.workspace.traverse(w => IO.blocking(ScriptCheck.problems(w, scripts))).flatMap {
                case Some(ps) if ps.nonEmpty =>
                  IO.println(ScriptCheck.render(cfg.scriptCheck, ps)).as(cfg.scriptCheck != ScriptCheck.Mode.Reject)
                case _ => IO.pure(true)
              }.map { pass =>
                val file = PlanFile(flow.toString, sha, checked.rootEnvelope, checked.params, checked.term, 0, 0, 0, 0L, 1, 1, Some(Canonical.sha256Hex(flowText)), checked.implicits)
                Option.when(pass)(FolgePlanFile.Stufe(s.name, flow.toString, envelope.toString, config.map(_.toString), PlanFile.encode(file)) -> checked)
              }
          }
        yield ok
      }
      code <- stages.sequence match
        case None => IO.println("\nfolge     abgelehnt; nichts abgelegt").as(ExitCode(3))
        case Some(ok) =>
          orFail(CheckedFolge.of(ok.map((s, c) => s.name -> c))).flatMap { checked =>
            val shas = ok.toList.map((st, _) => (st.name, st.plan.hcursor.get[String]("sourceSha").getOrElse(""), st.plan.hcursor.get[String]("configSha").getOrElse("")))
            val file = FolgePlanFile(path.toString, folgeSourceSha(text, shas), cmd.values, ok.toList.map(_._1))
            IO.blocking(Files.writeString(cmd.out, FolgePlanFile.encode(file).spaces2 + "\n", UTF_8)) >>
              IO.println(folgeFooter(checked)).as(ExitCode.Success)
          }
    yield code

  private def folgeFooter(f: CheckedFolge): String =
    s"\nfolge     ${f.stages.size} Stufen: ${f.stages.toList.map(_._1).mkString(" → ")}; die nächste läuft nur nach done\n" +
      s"folge     freigegeben wird die Folge, nicht eine Stufe\nfolge-hash ${f.hash.hex}"

  /** `ase run` mit dem Plan einer Folge (D#112): jede Stufe mit der Hülle und Konfiguration von ihren Pfaden neu
    * geprüft, eine Freigabe über den Hash der Folge, dann Stufe für Stufe; die nächste nur nach done. Record und
    * Summary je Stufe mit dem Namen der Stufe im Dateinamen. Exit-Code der letzten gelaufenen Stufe.
    */
  private def executeFolge(cmd: Command.Run, text: String): IO[ExitCode] =
    for
      _ <- orFail(Either.cond(cmd.envelope.isEmpty && cmd.config.isEmpty, (), "Bei einer Folge stehen Hülle und Konfiguration je Stufe in der Plan-Datei; --envelope und --config entfallen"))
      _ <- orFail(Either.cond(cmd.answer.isEmpty, (), "--answer setzt nur einen einzelnen Plan fort, keine Folge (D#114)"))
      plan <- orFail(FolgePlanFile.parse(text))
      stages <- plan.stufen.traverse { s =>
        for
          _ <- IO.println(s"\n── Stufe ${s.name}: ${s.flow}")
          (cfg, sha) <- loadConfig(s.config.map(Path.of(_)))
          root <- loadEnvelope(Path.of(s.envelope))
          file <- orFail(PlanFile.parse(s.plan.noSpaces, cfg.check.nestingLimit).leftMap(e => s"Stufe ${s.name}: $e"))
          checked <- recheck(file, root, cfg, sha, cmd.workspace)
        yield FolgeStage(s, cfg, file, checked)
      }
      nel <- orFail(NonEmptyList.fromList(stages).toRight("Folge-Plan ohne Stufen"))
      folge <- orFail(CheckedFolge.of(nel.map(st => st.stufe.name -> st.checked)))
      _ <- IO.println(folgeFooter(folge))
      terminal <- IO.blocking(Terminal.stdin)
      // ohne Menschen gilt D#103 für jede Stufe: keine Wirkung nach außen ohne Ask davor
      open = if cmd.noAsk || !terminal then stages.flatMap(st => Effects.unguarded(st.checked.term, st.config.check)) else Nil
      code <-
        if open.nonEmpty then IO.println(unattendedRefusal(open)).as(ExitCode(4))
        else
          approveFolge(folge, cmd.approve, terminal, IO.readLine).flatMap {
            case None    => IO.println("nicht freigegeben").as(ExitCode(4))
            case Some(a) => runFolge(a, stages, cmd, plan)
          }
    yield code

  private final case class FolgeStage(stufe: FolgePlanFile.Stufe, config: RunnerConfig, file: PlanFile, checked: CheckedTerm)

  /** Mit --summary S schreibt jede Stufe ihre summary-<name>.json und die Folge danach S mit den Summen (FolgeSummary),
    * die `ase series end` liest; `ase stats` zählt nur die Stufen.
    */
  private def runFolge(approved: ApprovedFolge, stages: List[FolgeStage], cmd: Command.Run, plan: FolgePlanFile): IO[ExitCode] =
    val record = cmd.record.getOrElse(Path.of("record", LocalDateTime.now.format(DateTimeFormatter.ofPattern("yyyy-MM-dd'T'HH-mm-ss")) + ".log"))
    def go(rest: List[((String, ApprovedTerm), FolgeStage)], ran: List[(String, ExitCode)]): IO[(ExitCode, List[(String, ExitCode)], List[String])] = rest match
      case Nil => IO.println(s"\nfolge     done: alle ${stages.size} Stufen").as((ExitCode.Success, ran.reverse, Nil))
      case ((name, a), st) :: tail =>
        val stageCmd = cmd.copy(config = st.stufe.config.map(Path.of(_)), record = Some(Folge.suffixed(record, name)), summary = cmd.summary.map(Folge.suffixed(_, name)))
        IO.println(s"\n── Stufe $name") >> runApproved(a, st.file, stageCmd, st.config).flatMap { code =>
          if code == ExitCode.Success then go(tail, (name, code) :: ran)
          else
            val notRun = tail.map(_._1._1)
            val rest = if notRun.isEmpty then "" else s"; nicht gelaufen: ${notRun.mkString(", ")}"
            IO.println(s"\nfolge     Stufe $name endete mit ${FolgeSummary.label(code.code)}$rest").as((code, ((name, code) :: ran).reverse, notRun))
        }
    for
      (code, ran, notRun) <- go(approved.stages.toList.zip(stages), Nil)
      _ <- cmd.summary.traverse_ { s =>
        ran.traverse((name, c) =>
          val p = Folge.suffixed(s, name)
          IO.blocking(Files.isRegularFile(p)).ifM(read(p).map(t => parser.parse(t).toOption), IO.pure(None)).map(j => (name, FolgeSummary.label(c.code), j))
        ).flatMap(done => IO.blocking(Files.writeString(s, FolgeSummary.of(plan, approved.hash, done, notRun).spaces2 + "\n", UTF_8)))
      }
    yield code

  /** Freigabe einer Folge (D#112): wie approve, aber über den Hash der Folge; der Hash einer Stufe gibt nichts frei. */
  private[runner] def approveFolge(folge: CheckedFolge, confirmed: Option[String], terminal: Boolean, answer: IO[String]): IO[Option[ApprovedFolge]] =
    confirmed match
      case Some(hex) =>
        orFail(TermHash.fromHex(hex).toRight(s"--approve: „$hex“ ist kein Hash aus 64 Hex-Zeichen")).flatMap { h =>
          Approval.approveFolge(folge, h) match
            case Right(a) => IO.pure(Some(a))
            case Left(ApprovalError.HashMismatch(expected, got)) =>
              IO.println(s"Freigabe gescheitert: bestätigt ${got.short}, geprüft ist die Folge ${expected.short}").as(None)
        }
      case None if !terminal => IO.println(Terminal.refusal).as(None)
      case None =>
        IO.print(s"\nFolge freigeben (${folge.stages.size} Stufen)? [y/N] ") >> answer.recover { case _: java.io.EOFException => "" }.map(_.trim.toLowerCase).map {
          case "y" | "j" => Approval.approveFolge(folge, folge.hash).toOption
          case _         => None
        }

  /** Herkunft für summary.json (D#102); ase.commit setzt bin/ase. */
  private def provenanceOf(config: RunnerConfig, way: Option[Provenance.Way]): IO[Provenance] =
    IO.delay(sys.props.get("ase.commit")).map(c => Provenance(Provenance.promptSha(config.check), Provenance.aseCommit(c), way))

  private def runApproved(approved: ApprovedTerm, file: PlanFile, cmd: Command.Run, config: RunnerConfig, resuming: Option[Resuming] = None): IO[ExitCode] =
    val record = cmd.record.getOrElse(Path.of("record", LocalDateTime.now.format(DateTimeFormatter.ofPattern("yyyy-MM-dd'T'HH-mm-ss")) + ".log"))
    for
      forbidden <- modelRoots(cmd.config, Some(cmd.workspace))
      transport <- JdkTransport.open[IO](config.model, forbidden)
      // ohne Schlüssel läuft ein Term ohne Löcher trotzdem; ein Fill endet dann mit dem Fehler
      model = transport.fold[FillModel[IO]](e => _ => IO.raiseError(ModelUnavailable(e)), t => ModelAdapter[IO](t, config.model, config.check))
      ask = if cmd.noAsk then AskHandler.nonInteractive[IO] else interactiveAsk(IO.readLine)
      // ohne Sandbox die erste Zeile des Laufs (D#88)
      _ <- IO.whenA(config.exec.sandbox == Sandbox.Off)(IO.println(s"sandbox   ${Sandbox.describe(Sandbox.Off)}"))
      _ <- IO.println(s"approved  ${approved.termHash.short}  → $record\n")
      // Fortsetzung (D#114): erst die volle Prüfung gegen den freigegebenen Term, dann wandert die Aufzeichnung bis zur
      // Frage unter einen anderen Namen; die neue, vollständige entsteht unter dem alten. Bricht die Fortsetzung ab,
      // endet die neue nicht an einer Frage und wird nicht noch einmal fortgesetzt.
      resumed <- resuming.traverse { r =>
        for
          _ <- orFail(Resume.check(approved, r.recorded, config.exec).leftMap(e => s"nicht fortgesetzt: ${Stand.refusal(e)}"))
          at <- IO.realTimeInstant.map(_.truncatedTo(java.time.temporal.ChronoUnit.SECONDS).toString)
          kept <- IO.blocking {
            val to = Iterator.from(1).map(Stand.kept(r.record, _)).find(p => !Files.exists(p)).get
            Files.move(r.record, to, java.nio.file.StandardCopyOption.ATOMIC_MOVE)
            Files.move(Stand.path(r.record), Stand.path(to), java.nio.file.StandardCopyOption.ATOMIC_MOVE)
            to
          }
          _ <- IO.println(s"fortgesetzt  $at  Schritt ${r.pending.at.show}, Antwort „${r.answer}“; Aufzeichnung bis zur Frage: $kept\n")
        yield (r, at, kept)
      }
      // Ausgangsstand für ase tighten (D#78); nur mit --summary, und ein Fehler beim Lesen lässt das Feld weg
      start <- cmd.summary.flatTraverse(_ => TreeHash.collect(cmd.workspace, config.workspaceExclude).attempt.map(_.toOption))
      started <- IO.monotonic
      result <- resumed match
        case None => Execute.local[IO](approved, cmd.workspace, model, ask, config.exec, Some(record)).flatMap(e => orFail(e.leftMap(_.message)))
        case Some((r, _, _)) =>
          Execute
            .resumeLocal[IO](approved, cmd.workspace, model, ask, config.exec, Some(record), r.recorded, r.answer)
            .flatMap(e => orFail(e.leftMap(_.message).flatMap(_.leftMap(x => s"Fortsetzung abgebrochen: ${Stand.refusal(x)}"))))
      ended <- IO.monotonic
      checked = approved.checked
      shown = (cmd: String, args: List[String]) => Implicits.stripArgs(cmd, args, checked.implicits, checked.config.argPolicies)
      _ <- IO.println(RunLog.render(result.events, RunLog.Footer(file.rejections, Some(record.toString), file.calls, file.tokens), shown))
      seconds = (ended - started).toMillis / 1000.0
      provenance <- provenanceOf(config, Some(if cmd.approve.isDefined then Provenance.Way.Flag else Provenance.Way.Terminal))
      _ <- cmd.summary.traverse_(p =>
        IO.blocking(Files.writeString(p, Summary.of(file, approved, result, seconds, record.toAbsolutePath.normalize.toString, start, Some(provenance), resumed.map((r, at, kept) => Summary.Resumed(at, r.pending.at.show, r.pending.question, r.answer, r.recorded.size - 2, kept.toAbsolutePath.normalize.toString))).spaces2 + "\n", UTF_8))
      )
      // endet der Lauf an einer Frage, hält die Stand-Datei fest, wozu eine spätere Antwort gehört (D#114); nach
      // summary.json, die im Arbeitsverzeichnis liegen darf und sonst den Tree-Hash änderte
      _ <- result.events.takeRight(2) match
        case Vector(Event.Asked(askedAt, q, None), Event.End(Outcome.Ask(_), _)) =>
          (TreeHash.collect(cmd.workspace, config.workspaceExclude), IO.realTimeInstant.map(_.truncatedTo(java.time.temporal.ChronoUnit.SECONDS).toString)).flatMapN { (tree, now) =>
            IO.blocking(Files.writeString(Stand.path(record), Stand(approved.termHash.hex, askedAt.show, q, tree, now).json.spaces2 + "\n", UTF_8)).void
          }
        case _ => IO.unit
    yield result.outcome match
      case Outcome.Done       => ExitCode.Success
      case Outcome.Ask(_)     => ExitCode(2)
      case Outcome.Aborted(_) => ExitCode(3)

  /** Die Frage am Terminal. Das Ende der Eingabe (`< /dev/null`, geschlossene Pipe) ist keine Antwort, wie eine leere
    * Zeile: der Lauf endet mit dem Ausgang „ask“ und schreibt summary.json (D#98).
    */
  private[runner] def interactiveAsk(read: IO[String]): AskHandler[IO] = (q, last) =>
    IO.print(AskContext.render(last) + s"\nask  $q\n> ") >>
      read.map(Option(_)).recover { case _: java.io.EOFException => None }.map(_.map(_.trim).filter(_.nonEmpty))

/** Was der Mensch vor einer Frage sieht: das Ergebnis des Schritts davor (D#73). Steuerzeichen sichtbar wie im
  * Explain; lange Ausgaben mit Anfang und Ende, die Mitte ausgelassen.
  */
object AskContext:
  val HeadLines = 20
  val TailLines = 60

  def render(last: StepResult): String =
    val code = last.exitCode.map(c => s" (Exit-Code $c)").getOrElse("")
    last.output.filter(_.nonEmpty) match
      case None if last.exitCode.isEmpty => ""
      case None                          => s"\nErgebnis des Schritts davor$code: keine Ausgabe\n"
      case Some(out) =>
        val lines = out.linesIterator.toVector
        val shown =
          if lines.size <= HeadLines + TailLines then lines
          else (lines.take(HeadLines) :+ s"… ${lines.size - HeadLines - TailLines} Zeilen ausgelassen …") ++ lines.takeRight(TailLines)
        s"\nErgebnis des Schritts davor$code, ${lines.size} Zeilen:\n" + shown.map(l => "  │ " + Text.visible(l)).mkString("\n") + "\n"

/** Kennzahlen eines Laufs für Serien (playbook/evals.md) und `ase stats`: Plan und Ausführung zusammen. source,
  * sourceSha, seconds und record seit D#74; sourceSha fehlt bei Plan-Dateien älter als Version 3. workspaceSha seit
  * D#78: Tree-Hash des Arbeitsverzeichnisses vor dem Lauf (TreeHash), fehlt, wenn er nicht lesbar war. promptSha,
  * aseCommit und approval seit D#102 (Provenance).
  */
object Summary:
  /** Eine Fortsetzung nach einer Frage (D#114): wann, an welchem Schritt, mit welcher Antwort; replayed: Einträge aus
    * der Aufzeichnung; from: die Aufzeichnung bis zur Frage. seconds zählt dann nur die Fortsetzung.
    */
  final case class Resumed(time: String, at: String, question: String, answer: String, replayed: Int, from: String):
    def json: Json = Json.obj(
      "time" -> Json.fromString(time),
      "at" -> Json.fromString(at),
      "question" -> Json.fromString(question),
      "answer" -> Json.fromString(answer),
      "replayed" -> Json.fromInt(replayed),
      "from" -> Json.fromString(from)
    )

  def of(
      file: PlanFile,
      approved: ApprovedTerm,
      result: RunResult,
      seconds: Double,
      record: String,
      workspaceSha: Option[String] = None,
      provenance: Option[Provenance] = None,
      resumed: Option[Resumed] = None
  ): Json =
    val s = result.stats
    Json.obj(
      "outcome" -> Json.fromString(result.outcome.label),
      "source" -> Json.fromString(file.source),
      "sourceSha" -> file.sourceSha.fold(Json.Null)(Json.fromString),
      "workspaceSha" -> workspaceSha.fold(Json.Null)(Json.fromString),
      "seconds" -> Json.fromDoubleOrNull(seconds),
      "record" -> Json.fromString(record),
      "resumed" -> resumed.fold(Json.Null)(_.json),
      "termHash" -> Json.fromString(approved.termHash.hex),
      "planFingerprint" -> Json.fromString(Fingerprint.of(file.term).hex),
      "steps" -> Json.fromLong(s.steps),
      "planCalls" -> Json.fromInt(file.calls),
      "planCandidates" -> Json.fromInt(file.candidates),
      "planAgreeing" -> Json.fromInt(file.agreeing),
      "fillCalls" -> Json.fromInt(s.modelCalls),
      "gate1Rejections" -> Json.fromInt(file.rejections),
      "gate2Rejections" -> Json.fromInt(s.gate2Rejections),
      "unusableAnswers" -> Json.fromInt(file.unusable + s.unusableAnswers),
      "runtimeFailures" -> Json.fromInt(s.runtimeFailures),
      "holeRounds" -> Json.fromInt(result.events.count(_.isInstanceOf[Event.HoleRound])),
      "verifyFailures" -> Json.fromInt(s.verifyFailures),
      "asked" -> Json.fromBoolean(result.events.exists(_.isInstanceOf[Event.Asked])),
      "tokens" -> Json.fromLong(file.tokens + s.tokens),
      // Tokens der Fills nach Art (D#113); fehlt, wenn ein Fill nur eine Summe meldete. Ohne die Tokens des Plans.
      "fillTokens" -> s.tokenParts.filter(_ => s.modelCalls > 0).fold(Json.Null)(p =>
        Json.obj(
          "input" -> Json.fromLong(p.input),
          "output" -> Json.fromLong(p.output),
          "cacheWrite" -> Json.fromLong(p.cacheWrite),
          "cacheRead" -> Json.fromLong(p.cacheRead)
        )
      ),
      "changedFiles" -> Json.arr(s.changedFiles.map(Json.fromString)*),
      "fillFingerprints" -> Json.arr(result.events.collect { case e: Event.FillAccepted => Json.fromString(Fingerprint.of(e.term).hex) }*)
    ).dropNullValues.deepMerge(Json.obj(provenance.toList.flatMap(_.fields)*))

/** Kennzahlen des Plans allein (O#23), auch wenn kein Plan Tor 1 bestanden hat oder keine Mehrheit zustande kam.
  * Dieselben Schlüssel wie in Summary, damit series.sh beide gleich liest; planFingerprint fehlt ohne Plan.
  */
object PlanSummary:
  /** provenance ohne approval: geplant ist noch nichts freigegeben (D#102). */
  def of(p: Planned, provenance: Option[Provenance] = None): Json =
    val outcome = if p.checked.isDefined then "checked" else if p.split then "split" else "rejected"
    val (candidates, agreeing) = p.vote match
      case Some(BestOfN.Vote.Majority(_, a, of)) => (of, a)
      case Some(BestOfN.Vote.Split(_, _, of))    => (of, 0)
      case None                                  => (p.candidates, if p.checked.isDefined then 1 else 0)
    Json.obj(
      "planOutcome" -> Json.fromString(outcome),
      "planCalls" -> Json.fromInt(p.calls),
      "planCandidates" -> Json.fromInt(candidates),
      "planAgreeing" -> Json.fromInt(agreeing),
      "gate1Rejections" -> Json.fromInt(p.rejections),
      "unusableAnswers" -> Json.fromInt(p.unusable),
      "tokens" -> Json.fromLong(p.tokens)
    ).deepMerge(Json.obj(p.checked.map(c => "planFingerprint" -> Json.fromString(Fingerprint.of(c.term).hex)).toList*))
      .deepMerge(Json.obj(provenance.toList.flatMap(_.copy(approval = None).fields)*))

/** Kennzahlen einer Folge (D#112) für `ase series end`: dieselben Schlüssel wie Summary, summiert über die gelaufenen
  * Stufen; outcome ist der Ausgang der letzten gelaufenen Stufe (done nur, wenn alle done). Das Feld folge nennt Hash,
  * Ausgang je Stufe und was nicht lief; `ase stats` überspringt Dateien mit diesem Feld und zählt die Stufen selbst.
  */
object FolgeSummary:
  def label(code: Int): String = code match
    case 0 => "done"
    case 2 => "ask"
    case 3 => "aborted"
    case _ => "error"

  private val Sums = List("steps", "planCalls", "fillCalls", "gate1Rejections", "gate2Rejections", "unusableAnswers", "runtimeFailures", "holeRounds", "verifyFailures", "tokens")

  def of(plan: FolgePlanFile, hash: TermHash, stages: List[(String, String, Option[Json])], notRun: List[String]): Json =
    val summaries = stages.flatMap(_._3)
    def sum(f: String): Long = summaries.flatMap(_.hcursor.get[Long](f).toOption).sum
    val first = summaries.headOption.map(_.hcursor)
    val provenance = List("promptSha", "aseCommit", "approval").flatMap(f => first.flatMap(_.get[Json](f).toOption).map(f -> _))
    Json.obj(
      (List(
        "outcome" -> Json.fromString(stages.lastOption.fold("error")(_._2)),
        "source" -> Json.fromString(plan.source),
        "sourceSha" -> Json.fromString(plan.sourceSha),
        "seconds" -> Json.fromDoubleOrNull(summaries.flatMap(_.hcursor.get[Double]("seconds").toOption).sum),
        "termHash" -> Json.fromString(hash.hex)
      ) ++ Sums.map(f => f -> Json.fromLong(sum(f))) ++ List(
        "asked" -> Json.fromBoolean(summaries.exists(_.hcursor.get[Boolean]("asked").getOrElse(false))),
        "changedFiles" -> Json.arr(summaries.flatMap(_.hcursor.get[List[String]]("changedFiles").getOrElse(Nil)).distinct.map(Json.fromString)*),
        "folge" -> Json.obj(
          "hash" -> Json.fromString(hash.hex),
          "stufen" -> Json.arr(stages.map((n, o, _) => Json.obj("name" -> Json.fromString(n), "outcome" -> Json.fromString(o)))*),
          "nichtGelaufen" -> Json.arr(notRun.map(Json.fromString)*)
        )
      ) ++ provenance)*
    )
