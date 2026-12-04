package ase.model

import ase.core.*
import ase.core.ExecSupport.runIO
import cats.effect.IO
import io.circe.parser

import scala.concurrent.duration.*

class AnthropicSuite extends munit.FunSuite:
  private val config = ModelConfig.default.copy(backoff = 1.millis)
  private val check = CheckConfig.default
  private val h = Origin.Human
  private val root = Envelope(Set(OpKind.ReadFile, OpKind.Hole), ".", 10, 1, Set.empty)
  private val term = Term.Seq(List(Term.ReadFile("a.txt", h), Term.Done("fertig", h)), h)

  private def plan(adapter: Anthropic[IO]): IO[ModelReply] =
    adapter.plan(PlanRequest("plan-1", 1, "Lies a.txt", root, check.nestingLimit, Vector.empty))

  test("Anfrage: ein Tool, strict, tool_choice auto ohne parallele Aufrufe, Effort, Cache-Marke, kein thinking"):
    val body = Messages.request(config, Prompt.system(check), 5, "hallo")
    val c = body.hcursor
    assertEquals(c.downField("model").as[String], Right("claude-opus-5-5"))
    assertEquals(c.downField("tools").values.map(_.size), Some(1))
    val tool = c.downField("tools").downArray
    assertEquals(tool.downField("name").as[String], Right("submit_term"))
    assertEquals(tool.downField("strict").as[Boolean], Right(true))
    assertEquals(tool.downField("input_schema").focus, Some(Schema.termSchema(5)))
    assertEquals(c.downField("tool_choice").downField("type").as[String], Right("auto"))
    assertEquals(c.downField("tool_choice").downField("disable_parallel_tool_use").as[Boolean], Right(true))
    assertEquals(c.downField("output_config").downField("effort").as[String], Right("high"))
    assertEquals(c.downField("system").downArray.downField("cache_control").downField("type").as[String], Right("ephemeral"))
    assert(c.downField("thinking").focus.isEmpty)

  test("Antwort mit submit_term: Eingabe als Text, Tokens inklusive Cache"):
    val reply = Messages.reply(FakeApi.submit(term)).fold(e => fail(e.message), identity)
    reply match
      case ModelReply.Answer(text, tokens, _) =>
        assertEquals(tokens, 3120L)
        assertEquals(Submission.decode(text, root, 5, Origin.Model("plan-1")).map(Fingerprint.of), Right(Fingerprint.of(term)))
      case other => fail(other.toString)

  test("Fehlversuche des Modells: kein Werkzeug, fremdes Werkzeug, max_tokens, refusal"):
    def failed(body: String): String = Messages.reply(body) match
      case Right(ModelReply.Failed(reason, tokens, _)) => assertEquals(tokens, 3120L); reason
      case other                                    => fail(other.toString)
    assert(failed(FakeApi.message("end_turn", FakeApi.text("Hier ist mein Plan …"))).contains("ohne submit_term"))
    assert(failed(FakeApi.message("tool_use", FakeApi.toolUse("bash", io.circe.Json.obj()))).contains("Unbekanntes Werkzeug"))
    assert(failed(FakeApi.message("max_tokens", FakeApi.text("…"))).contains("max_tokens"))
    assert(failed(FakeApi.message("refusal")).contains("refusal"))

  test("429 und 529 werden wiederholt, dann kommt die Antwort"):
    val (reply, seen) = runIO(
      for
        (t, seen) <- FakeApi.scripted(List(Right(FakeApi.error(429, "rate_limit_error")), Right(FakeApi.error(529, "overloaded_error")), Right(HttpReply(200, None, FakeApi.submit(term)))))
        r <- plan(Anthropic[IO](t, config, check))
        s <- seen.get
      yield (r, s)
    )
    assert(reply.isInstanceOf[ModelReply.Answer], reply)
    assertEquals(seen.size, 3)
    assertEquals(seen.distinct.size, 1)

  test("400 wird nicht wiederholt und endet als ModelUnavailable, nicht als Fehlversuch"):
    val result = runIO(
      for
        (t, seen) <- FakeApi.scripted(List(Right(FakeApi.error(400, "invalid_request_error"))))
        r <- plan(Anthropic[IO](t, config, check)).attempt
        s <- seen.get
      yield (r, s.size)
    )
    assertEquals(result._2, 1)
    result._1 match
      case Left(ModelUnavailable(ModelError.Status(400, "invalid_request_error", _))) => ()
      case other                                                                     => fail(other.toString)

  test("Wiederholungen erschöpft: der letzte Status"):
    val replies = List.fill(config.retries + 1)(Right(FakeApi.error(529, "overloaded_error")))
    val r = runIO(FakeApi.scripted(replies).flatMap((t, _) => Anthropic[IO](t, config, check).attempt(5, "x")))
    assertEquals(r.left.map { case ModelError.Status(c, _, _) => c; case e => -1 }, Left(529))

  test("Fill-Prompt: Ziel, Hülle als JSON, Restbudget, sichtbare Ergebnisse, frühere Fehler"):
    val env = Envelope(Set(OpKind.WriteFile), "TODO.md", 2, 0, Set.empty)
    val text = Prompt.fill(FillRequest("fill-1", "2", 2, "Schreibe TODO.md", env, 2, 5, Vector(ScopeLine("1", "shell grep", "src/a.scala:3: // TODO x")), Vector("abgelehnt: y")))
    assert(text.contains("Ziel: Schreibe TODO.md"))
    assert(text.contains(Codec.envelope(env).spaces2))
    assert(text.contains("Verbleibende Schritte (für alle Runden zusammen): 2"))
    assert(text.contains("src/a.scala:3: // TODO x"))
    assert(text.contains("abgelehnt: y"))
    assert(text.contains("was deine eigenen Schritte lesen, siehst du erst in der nächsten Runde"), text)
    // eine Runde: das ist die letzte
    assert(text.contains("letzte Runde") && text.contains("schreibe nichts blind"), text)
    val first = Prompt.fill(FillRequest("fill-1", "2", 1, "x", env, 2, 5, Vector.empty, Vector.empty, 1, 3))
    assert(first.contains("# Loch 2, Runde 1 von 3") && first.contains("beende den Teilterm ohne Done"), first)

  test("Fill-Prompt: nicht bestandene Abnahme als eigener Abschnitt, nicht als Versuch (D#80)"):
    val env = Envelope(Set(OpKind.EditFile), "src", 3, 0, Set.empty)
    val note = "Abnahme nach Durchlauf 1 von 2 nicht bestanden"
    val text = Prompt.fill(FillRequest("fill-3", "1", 1, "behebe", env, 3, 5, Vector.empty, Vector("abgelehnt: y"), 1, 3, Vector(note)))
    assert(text.contains(s"# Abnahme nach dem Durchlauf davor\n$note"), text)
    assert(text.contains("Versuch 1:\nabgelehnt: y"), text)
    assert(!Prompt.fill(FillRequest("fill-1", "1", 1, "x", env, 3, 5, Vector.empty, Vector.empty)).contains("# Abnahme"))
    assert(Prompt.system(check).contains("Hole(goal, envelope, verify)"))

  test("Lesen vor dem Loch: System- und Plan-Prompt (D#51, D#53)"):
    assert(Prompt.system(check).contains("stehen deshalb nie im selben Term"))
    val plan = Prompt.plan(PlanRequest("plan-1", 1, "x", Envelope(Set(OpKind.Hole), ".", 5, 1, Set.empty), 5, Vector.empty))
    assert(plan.contains("stehen vor dem Loch, das ihr Ergebnis\nverarbeitet"), plan)
    assert(plan.contains("WriteFile überschreibt nie"), plan)
    // fester Done-Text nur nach Prüfung durch feste Schritte, sonst Programm, If und Ask (D#85)
    assert(plan.contains("behauptet nur, was feste Schritte davor geprüft haben"), plan)
    assert(plan.contains("bei\nErfolg Done, sonst Ask"), plan)

  test("Skripte mit Pfaden im System-Prompt nur, wenn die Konfiguration eines nennt; sonst der Text wie vor D#100"):
    val before = "- ./skript (ein Skript im Arbeitsverzeichnis): ohne Argumente.\nOhne Pfadargument"
    assert(Prompt.system(check).contains(before))
    val noArgs = check.copy(argPolicies = check.argPolicies :+ ArgPolicy.script("./run-tests.sh"))
    assert(Prompt.system(noArgs).contains(before))
    val paths = check.copy(argPolicies = check.argPolicies :+ ArgPolicy.scriptAs("./ase/pruefen.sh", Positional.Paths))
    val s = Prompt.system(paths)
    assert(s.contains("- ./ase/pruefen.sh: Flags keine; dann Pfade."), s)
    assert(s.contains("ohne Argumente, außer wo oben „dann Pfade“ steht; ein Skript berührt auch mit Pfaden das ganze\n  Arbeitsverzeichnis \".\"."), s)

  test("Wirkung im System-Prompt nur, wenn ein Befehl eine hat; sonst der Text wie vorher (D#103)"):
    val plain = Prompt.system(check)
    assert(!plain.contains("Wirkung"), plain)
    val start = ArgPolicy("aws", List("ec2", "run-instances"), Set.empty, Set.empty, Set.empty, Positional.NoArgs, effect = Effect.Costs)
    val put = ArgPolicy("aws", List("s3api", "put-object"), Set.empty, Set.empty, Set.empty, Positional.NoArgs, effect = Effect.Irreversible)
    val withEffects = check.copy(argPolicies = check.argPolicies ++ List(start, put), unattended = List(AllowedCommand("aws", List("s3api"))))
    val s = Prompt.system(withEffects)
    assert(s.contains("- aws ec2 run-instances: Flags keine; keine weiteren Argumente. Wirkung: kostet Geld."), s)
    assert(s.contains("- aws s3api put-object: Flags keine; keine weiteren Argumente. Wirkung: nicht umkehrbar, ohne Frage erlaubt."), s)
    assert(s.contains("Ohne Menschen (--no-ask) startet ein Term nur, wenn auf jedem Weg vor einem solchen Befehl ein Ask\n  steht"), s)
    // ohne Wirkung dieselben Policies Zeichen für Zeichen wie vorher
    val noEffect = check.copy(argPolicies = check.argPolicies ++ List(start, put).map(_.copy(effect = Effect.Reversible)))
    assert(!Prompt.system(noEffect).contains("Wirkung"))

  test("Werkzeugskript im System-Prompt nur an seiner Policy; ohne eines der Text wie vorher (D#101)"):
    val plain = Prompt.system(check)
    assert(!plain.contains("aus und berührt damit"), plain)
    val zeige = ArgPolicy("python3", List("ase/kette.py", "zeige"), Set.empty, Set.empty, Set.empty, Positional.PatternThenPaths)
    val s = Prompt.system(check.copy(argPolicies = check.argPolicies :+ zeige))
    assert(s.contains("- python3 ase/kette.py zeige: Flags keine; dann ein Muster, dann Pfade. Führt ase/kette.py aus und berührt damit das ganze Arbeitsverzeichnis \".\"."), s)
    assertEquals(s.replace("\n- python3 ase/kette.py zeige: Flags keine; dann ein Muster, dann Pfade. Führt ase/kette.py aus und berührt damit das ganze Arbeitsverzeichnis \".\".", ""), plain)

  test("Muster für das erste Positionsargument im System-Prompt nur an seiner Policy; ohne der Text wie vorher (D#105)"):
    val plain = Prompt.system(check)
    val sync = ArgPolicy("aws", List("s3", "sync"), Set.empty, Set.empty, Set.empty, Positional.PatternThenPaths, Map.empty,
      Effect.Reversible, Some("^s3://b/p/$"))
    val line = "\n- aws s3 sync: Flags keine; dann ein Text nach Muster ^s3://b/p/$, dann Pfade."
    val s = Prompt.system(check.copy(argPolicies = check.argPolicies :+ sync))
    assert(s.contains(line), s)
    assertEquals(s.replace(line, ""), plain)
    val ohne = Prompt.system(check.copy(argPolicies = check.argPolicies :+ sync.copy(firstPattern = None)))
    assert(ohne.contains("\n- aws s3 sync: Flags keine; dann ein Muster, dann Pfade."), ohne)

  test("Pflicht-Flags im System-Prompt nur, wenn es welche gibt; implizite Flags in der Fill-Anfrage nur für erlaubte Programme (D#87)"):
    assert(!Prompt.system(check).contains("Pflicht-Flags"))
    val required = check.copy(required = Map("aws" -> Set("--region", "--profile")))
    val s = Prompt.system(required)
    assert(s.contains("- Pflicht-Flags: jeder Aufruf von aws trägt --profile und --region genau einmal, auch in verify."), s)
    assert(s.contains("Nennt die Anfrage eines Lochs sie als implizit, setzt die Engine sie\n  selbst ein; dann schreibst du sie nicht."), s)
    val implicits = Implicits(Map("aws" -> Map("--region" -> "eu-central-1")))
    val awsEnv = Envelope(Set(OpKind.Shell), ".", 3, 0, Set(AllowedCommand("aws", List("ec2"))))
    val text = Prompt.fill(FillRequest("fill-1", "1", 1, "x", awsEnv, 3, 5, Vector.empty, Vector.empty, implicits = implicits))
    assert(text.contains("# Implizite Flags\nDiese setzt die Engine in jeden Aufruf ein, auch in verify; schreibe sie nicht:\n- aws: --region eu-central-1"), text)
    val noAws = Envelope(Set(OpKind.ReadFile), ".", 3, 0, Set.empty)
    assert(!Prompt.fill(FillRequest("fill-1", "1", 1, "x", noAws, 3, 5, Vector.empty, Vector.empty, implicits = implicits)).contains("Implizite"))

  test("System-Prompt nennt jede Argument-Policy"):
    val s = Prompt.system(check)
    check.argPolicies.foreach(p => assert(s.contains("- " + (p.binary :: p.prefixArgs).mkString(" ") + ":"), p))
    assert(parser.parse(Messages.request(config, s, 5, "x").noSpaces).isRight)
