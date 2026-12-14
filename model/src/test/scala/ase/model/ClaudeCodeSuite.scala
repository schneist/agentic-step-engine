package ase.model

import ase.core.*
import ase.core.ExecSupport.runIO
import cats.effect.IO
import io.circe.Json

import java.nio.file.{Files, Path}
import java.nio.file.attribute.PosixFilePermissions
import scala.concurrent.duration.*

class ClaudeCodeSuite extends munit.FunSuite:
  private val config = ModelConfig.claudeCode.copy(backoff = 1.millis)
  private val check = CheckConfig.default
  private val h = Origin.Human
  private val root = Envelope(Set(OpKind.ReadFile, OpKind.Hole), ".", 10, 1, Set.empty)
  private val term = Term.Seq(List(Term.ReadFile("a.txt", h), Term.Done("fertig", h)), h)
  private val submission = Json.obj("term" -> Codec.term(term, withOrigin = false))

  private def output(subtype: String, isError: Boolean, structured: Option[Json], result: String = ""): String = Json.obj(
    "type" -> Json.fromString("result"),
    "subtype" -> Json.fromString(subtype),
    "is_error" -> Json.fromBoolean(isError),
    "result" -> Json.fromString(result),
    "structured_output" -> structured.getOrElse(Json.Null),
    "usage" -> Json.obj(
      "input_tokens" -> Json.fromInt(2),
      "output_tokens" -> Json.fromInt(70),
      "cache_creation_input_tokens" -> Json.fromInt(1000),
      "cache_read_input_tokens" -> Json.fromInt(28)
    )
  ).noSpaces

  test("Anfrage: Modell, Effort, eigener System-Prompt, Nutzerprompt getrennt, Term-Schema"):
    val c = ClaudeCode.request(config, "SYS", 4, "hallo").hcursor
    assertEquals(c.downField("model").as[String], Right("claude-opus-5-5"))
    assertEquals(c.downField("effort").as[String], Right("high"))
    assert(c.downField("system").as[String].exists(s => s.startsWith("SYS") && s.contains("submit_term")))
    assertEquals(c.downField("prompt").as[String], Right("hallo"))
    assertEquals(c.downField("schema").focus, Some(Schema.termSchema(4)))

  test("Argumente: keine Werkzeuge, kein MCP, keine Sitzung, System-Prompt aus Datei, Schema als Argument"):
    val a = ClaudeCodeTransport.args("m", "high", "{}")
    assertEquals(a.sliding(2).collectFirst { case List("--tools", v) => v }, Some(""))
    assert(a.containsSlice(List("--system-prompt-file", "system.txt")) && a.containsSlice(List("--json-schema", "{}")))
    assert(a.contains("--strict-mcp-config") && a.contains("--no-session-persistence") && a.containsSlice(List("--effort", "high")))
    assertEquals(a.sliding(2).collectFirst { case List("--setting-sources", v) => v }, Some(""))

  test("Antwort: structured_output ist die Eingabe von submit_term; Tokens aus allen vier usage-Feldern"):
    ClaudeCode.reply(output("success", false, Some(submission))) match
      case Right(ModelReply.Answer(text, tokens, parts)) =>
        assertEquals(tokens, 1100L)
        // D#113: die vier Arten einzeln, Summe gleich tokens
        assertEquals(parts, Some(TokenParts(input = 2, output = 70, cacheWrite = 1000, cacheRead = 28)))
        assertEquals(Submission.decode(text, root, 5, Origin.Model("plan-1")).map(Fingerprint.of), Right(Fingerprint.of(term)))
      case other => fail(other.toString)

  test("Fehlversuche: Erfolg ohne Schema-Antwort, Abbruch an einer Grenze; sonst ModelUnavailable"):
    assert(ClaudeCode.reply(output("success", false, None)).exists { case ModelReply.Failed(r, _, _) => r.contains("Keine Antwort im Schema"); case _ => false })
    assert(ClaudeCode.reply(output("error_max_structured_output_retries", true, None)).exists { case ModelReply.Failed(r, _, _) => r.contains("error_max"); case _ => false })
    ClaudeCode.reply(output("error_during_execution", true, None, "Not logged in")) match
      case Left(ModelError.Status(_, "claude", d)) => assert(d.contains("Not logged in"), d)
      case other                                    => fail(other.toString)

  test("Fabrik: Anbieter claudecode"):
    val t: Transport[IO] = _ => IO.pure(Left("nie"))
    assert(ModelAdapter[IO](t, config, check).isInstanceOf[ClaudeCode[IO]])
    assertEquals(Provider.parse("claudecode"), Some(Provider.ClaudeCode))

  test("Zu große Kommandozeile: 413 ohne Prozess"):
    val c = config.copy(endpoint = "claude-gibt-es-nicht", workDir = Files.createTempDirectory("cc-work").toString)
    val body = Json.obj("schema" -> Json.fromString("x" * CliProcess.MaxArgs)).noSpaces
    assertEquals(runIO(ClaudeCodeTransport[IO](c).post(body)).map(_.status), Right(413))

  private def fake(body: String): Path =
    val p = Files.createTempDirectory("cc-bin").resolve("claude")
    Files.writeString(p, "#!/bin/sh\n" + body)
    Files.setPosixFilePermissions(p, PosixFilePermissions.fromString("rwx------"))
    p

  test("Prozess: System-Prompt als Datei, Nutzerprompt über stdin, leeres Verzeichnis verschwindet danach"):
    assume(Platform.isLinux, s"Fake-Programm als Shell-Skript nur unter Linux, hier ${Platform.current}")
    // gibt den Nutzerprompt (stdin) als Done-Text zurück, wenn system.txt da ist und mit dem System-Prompt beginnt
    val exe = fake(
      """grep -q '^SYS' system.txt || exit 3
        |p=$(cat)
        |printf '{"type":"result","subtype":"success","is_error":false,"structured_output":{"term":{"type":"Done","summary":"%s"}},"usage":{"input_tokens":5}}' "$p"
        |""".stripMargin
    )
    val work = Files.createTempDirectory("cc-work")
    val c = config.copy(endpoint = exe.toString, workDir = work.toString)
    val r = runIO(ClaudeCodeTransport[IO](c).post(ClaudeCode.request(c, "SYS", 4, "hallo").noSpaces))
    assertEquals(r.map(_.status), Right(200))
    assertEquals(r.map(x => ClaudeCode.reply(x.body)), Right(Right(ModelReply.Answer("""{"term":{"type":"Done","summary":"hallo"}}""", 5L, Some(TokenParts(5, 0, 0, 0))))))
    assertEquals(Files.list(work).count(), 0L)

  test("Argumente mit Sitzung (Prototyp O#73): erst --session-id, dann --resume, nie zugleich --no-session-persistence"):
    val start = ClaudeCodeTransport.args("m", "high", "{}", Some(ClaudeCodeTransport.Session.Start("abc")))
    val resume = ClaudeCodeTransport.args("m", "high", "{}", Some(ClaudeCodeTransport.Session.Resume("abc")))
    assert(start.containsSlice(List("--session-id", "abc")) && !start.contains("--no-session-persistence") && !start.contains("--resume"))
    assert(resume.containsSlice(List("--resume", "abc")) && !resume.contains("--no-session-persistence") && !resume.contains("--session-id"))
    assertEquals(start.sliding(2).collectFirst { case List("--tools", v) => v }, Some(""))

  test("Anfrage mit Sitzung: nur Fills tragen session, und nur mit sharedSession"):
    var bodies = Vector.empty[String]
    val t: Transport[IO] = b => IO { bodies :+= b; Right(HttpReply(200, None, output("success", false, Some(submission)))) }
    val env = Envelope(Set(OpKind.ReadFile), ".", 3, 0, Set.empty)
    val fill = FillRequest("fill-1", "2", 1, "x", env, 2, 5, Vector.empty, Vector.empty)
    val plan = PlanRequest("plan-1", 1, "aufgabe", root, 5, Vector.empty)
    def session(b: String) = io.circe.parser.parse(b).toOption.flatMap(_.hcursor.downField("session").as[Boolean].toOption)
    for (shared, expectFill) <- List(true -> Some(true), false -> None) do
      bodies = Vector.empty
      val a = ModelAdapter[IO](t, config.copy(sharedSession = shared), check)
      runIO(a.plan(plan) >> a.fill(fill))
      assertEquals(bodies.map(session), Vector(None, expectFill), s"sharedSession=$shared")

  test("Prozess mit Sitzung: zweiter Fill setzt die Sitzung des ersten im selben Verzeichnis fort; ohne Sitzung wie vorher"):
    assume(Platform.isLinux, s"Fake-Programm als Shell-Skript nur unter Linux, hier ${Platform.current}")
    // schreibt Argumente und Verzeichnis in ein Protokoll außerhalb des Arbeitsverzeichnisses
    val log = Files.createTempFile("cc-log", ".txt")
    val exe = fake(
      s"""echo "$$(pwd) $$*" >> ${log}
         |printf '{"type":"result","subtype":"success","is_error":false,"structured_output":{"term":{"type":"Done","summary":"x"}},"usage":{"input_tokens":5}}'
         |""".stripMargin
    )
    val work = Files.createTempDirectory("cc-work")
    val c = config.copy(endpoint = exe.toString, workDir = work.toString, sharedSession = true)
    val transport = ClaudeCodeTransport[IO](c)
    val body = ClaudeCode.request(c, "SYS", 4, "hallo").deepMerge(Json.obj("session" -> Json.True)).noSpaces
    assertEquals(runIO(transport.post(body)).map(_.status), Right(200))
    assertEquals(runIO(transport.post(body)).map(_.status), Right(200))
    assertEquals(runIO(transport.post(ClaudeCode.request(c, "SYS", 4, "hallo").noSpaces)).map(_.status), Right(200))
    val lines = Files.readAllLines(log).toArray.toList.map(_.toString)
    assertEquals(lines.size, 3)
    val id = "--session-id ([0-9a-f-]{36})".r.findFirstMatchIn(lines(0)).map(_.group(1)).getOrElse(fail(lines(0)))
    assert(lines(1).contains(s"--resume $id") && !lines(1).contains("--session-id"), lines(1))
    assertEquals(lines(0).takeWhile(_ != ' '), lines(1).takeWhile(_ != ' '))
    assertEquals(lines(0).takeWhile(_ != ' '), work.resolve(s"sitzung-$id").toString)
    assert(lines(2).contains("--no-session-persistence") && lines(2).takeWhile(_ != ' ') != lines(0).takeWhile(_ != ' '), lines(2))
    // das Verzeichnis der Sitzung bleibt, ohne die Dateien der Aufrufe; das des Aufrufs ohne Sitzung geht
    assertEquals(Files.list(work).toArray.toList.map(_.toString), List(work.resolve(s"sitzung-$id").toString))
    assertEquals(Files.list(work.resolve(s"sitzung-$id")).count(), 0L)
