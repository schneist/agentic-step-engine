package ase.model

import ase.core.*
import ase.core.ExecSupport.runIO
import cats.effect.IO
import com.sun.net.httpserver.HttpServer
import io.circe.Json

import java.net.{InetAddress, InetSocketAddress, URI}
import java.nio.charset.StandardCharsets.UTF_8
import java.util.concurrent.atomic.AtomicReference
import scala.concurrent.duration.*

class BedrockSuite extends munit.FunSuite:
  private val config = ModelConfig.bedrock.copy(backoff = 1.millis)
  private val check = CheckConfig.default
  private val h = Origin.Human
  private val root = Envelope(Set(OpKind.ReadFile, OpKind.Hole), ".", 10, 1, Set.empty)
  private val term = Term.Seq(List(Term.ReadFile("a.txt", h), Term.Done("fertig", h)), h)
  private val submission = Json.obj("term" -> Codec.term(term, withOrigin = false)).noSpaces

  private def text(s: String): Json = Json.obj("text" -> Json.fromString(s))

  private def converse(stop: String, content: Json*): String = Json.obj(
    "output" -> Json.obj("message" -> Json.obj("role" -> Json.fromString("assistant"), "content" -> Json.arr(content*))),
    "stopReason" -> Json.fromString(stop),
    "usage" -> Json.obj(
      "inputTokens" -> Json.fromInt(900),
      "outputTokens" -> Json.fromInt(100),
      "totalTokens" -> Json.fromInt(1030),
      "cacheReadInputTokens" -> Json.fromInt(20),
      "cacheWriteInputTokens" -> Json.fromInt(10)
    )
  ).noSpaces

  private def failed(body: String, part: String): Unit = Bedrock.reply(body) match
    case Right(ModelReply.Failed(r, 1030L, Some(_))) => assert(r.contains(part), r)
    case other                                       => fail(other.toString)

  test("Anfrage: Schema im System-Prompt, kein Werkzeug, Länge; Modell nur in der Adresse; serviceTier nur, wenn gesetzt"):
    val j = Bedrock.request(config, "SYS", 4, "hallo")
    val c = j.hcursor
    val sys = c.downField("system").downN(0).downField("text").as[String].getOrElse("")
    assert(sys.startsWith("SYS") && sys.endsWith(Schema.termSchema(4).noSpaces), sys.take(200))
    assertEquals(c.downField("messages").downN(0).downField("role").as[String], Right("user"))
    assertEquals(c.downField("messages").downN(0).downField("content").downN(0).downField("text").as[String], Right("hallo"))
    assertEquals(c.downField("inferenceConfig").downField("maxTokens").as[Int], Right(8000))
    assertEquals(c.keys.map(_.toSet), Some(Set("system", "messages", "inferenceConfig")))
    val flex = Bedrock.request(config.copy(serviceTier = "flex"), "SYS", 4, "x").hcursor
    assertEquals(flex.downField("serviceTier").downField("type").as[String], Right("flex"))
    assertEquals(
      Bedrock.uri(config.copy(model = "amazon.nova-pro-v1:0")).toString,
      "https://bedrock-runtime.us-east-1.amazonaws.com/model/amazon.nova-pro-v1%3A0/converse"
    )

  test("Antwort: Textblöcke ohne reasoningContent sind die Eingabe von submit_term; Tokens nach Art"):
    val reasoning = Json.obj("reasoningContent" -> Json.obj("reasoningText" -> text("erst {denken}")))
    Bedrock.reply(converse("end_turn", reasoning, text(submission))) match
      case Right(ModelReply.Answer(t, tokens, parts)) =>
        assertEquals((tokens, parts), (1030L, Some(TokenParts(900, 100, 10, 20))))
        assertEquals(Submission.decode(t, root, 5, Origin.Model("plan-1")).map(Fingerprint.of), Right(Fingerprint.of(term)))
      case other => fail(other.toString)

  test("Codeblock: nur wenn die ganze Antwort genau einer ist"):
    List(s"```json\n$submission\n```", s"```\n$submission\n```", s"```json\r\n$submission```").foreach(a =>
      assertEquals(Bedrock.unfence(a), submission, a)
    )
    List(submission, s"Hier:\n```json\n$submission\n```", s"```json\n$submission\n```\n```json\n$submission\n```").foreach(a =>
      assertEquals(Bedrock.unfence(a), a)
    )
    val prose = Bedrock.unfence(s"Hier:\n```json\n$submission\n```")
    assert(Submission.decode(prose, root, 5, Origin.Model("plan-1")).isLeft)

  test("Fehlversuche des Modells: abgeschnitten, gefiltert, leer, nur Nachdenken"):
    failed(converse("max_tokens", text("{\"term\":")), "abgeschnitten")
    failed(converse("model_context_window_exceeded", text(submission)), "abgeschnitten")
    failed(converse("content_filtered", text(submission)), "content_filtered")
    failed(converse("guardrail_intervened", text(submission)), "guardrail_intervened")
    failed(converse("end_turn", text("  ")), "Leere Antwort")
    failed(converse("end_turn", Json.obj("reasoningContent" -> Json.obj())), "Leere Antwort")

  test("Antwort ohne output: nicht lesbar, kein Fehlversuch"):
    assert(Bedrock.reply("{}").left.exists(_.isInstanceOf[ModelError.UnreadableResponse]))
    assert(Bedrock.reply("<html>").left.exists(_.isInstanceOf[ModelError.UnreadableResponse]))

  test("Fehler: 403 nicht wiederholt, als ModelUnavailable; 429 und 503 wiederholt"):
    val body = """{"message":"The security token included in the request is expired"}"""
    val (r, calls) = runIO(
      FakeApi.scripted(List(Right(HttpReply(403, None, body)), Right(HttpReply(200, None, converse("end_turn", text(submission))))))
        .flatMap((t, seen) => Bedrock[IO](t, config, check).plan(PlanRequest("plan-1", 1, "x", root, 5, Vector.empty)).attempt.product(seen.get.map(_.size)))
    )
    assertEquals(calls, 1)
    r match
      case Left(ModelUnavailable(ModelError.Status(403, "bedrock", m))) => assert(m.contains("expired"), m)
      case other                                                       => fail(other.toString)
    val again = runIO(
      FakeApi.scripted(List(Right(HttpReply(429, None, "{}")), Right(HttpReply(503, None, "{}")), Right(HttpReply(200, None, converse("end_turn", text(submission))))))
        .flatMap((t, _) => Bedrock[IO](t, config, check).attempt(5, "x"))
    )
    assert(again.exists(_.isInstanceOf[ModelReply.Answer]), again)

  test("Fehlermeldung ohne Geheimnisse: nur die erste Zeile, keine Kontonummer, kein fremder Text"):
    def detail(message: String): String = Bedrock.error(403, Json.obj("message" -> Json.fromString(message)).noSpaces).message
    val echoed = detail("The request signature we calculated does not match.\n\nThe Canonical String should have been\nx-amz-security-token:GEHEIM")
    assert(echoed.endsWith("The request signature we calculated does not match."), echoed)
    val arn = detail("User: arn:aws:sts::123456789012:assumed-role/r/s is not authorized")
    assert(arn.contains("arn:aws:sts::<konto>:assumed-role") && !arn.contains("123456789012"), arn)
    assert(!Bedrock.error(502, "x-amz-security-token:GEHEIM").message.contains("GEHEIM"))

  test("endpoint: nur Rechner von Bedrock über https, die Region steht darin"):
    assertEquals(Bedrock.region("https://bedrock-runtime.us-east-2.amazonaws.com"), Right("us-east-2"))
    assertEquals(Bedrock.region("https://bedrock-runtime.eu-central-1.amazonaws.com/"), Right("eu-central-1"))
    List(
      "http://bedrock-runtime.us-east-1.amazonaws.com",
      "http://localhost:8080",
      "https://bedrock-runtime.us-east-1.amazonaws.com.example.com",
      "https://example.com/bedrock-runtime.us-east-1.amazonaws.com",
      "https://x@bedrock-runtime.us-east-1.amazonaws.com",
      "https://bedrock-runtime.us-east-1.amazonaws.com:8443",
      "https://bedrock-runtime.us-east-1.amazonaws.com/model/x",
      "https://bedrock.us-east-1.amazonaws.com",
      "kein endpoint"
    ).foreach(e => assert(ModelConfig.checkEndpoint(config.copy(endpoint = e)).isLeft, e))

  test("Fabrik: Anbieter aus der Konfiguration; eine Sitzung lehnt er ab"):
    val t: Transport[IO] = _ => IO.pure(Left("nie"))
    assertEquals(Provider.parse("bedrock"), Some(Provider.Bedrock))
    assertEquals(ModelConfig.of(Provider.Bedrock).provider, Provider.Bedrock)
    assert(ModelAdapter[IO](t, config, check).isInstanceOf[Bedrock[IO]])

  test("JdkTransport: Kopfzeilen je Aufruf aus genau dem gesendeten Text; Adresse bleibt kodiert, host wie unterschrieben"):
    val seen = AtomicReference[(String, String, Option[String], Option[String], String)]()
    val server = HttpServer.create(InetSocketAddress(InetAddress.getLoopbackAddress, 0), 0)
    server.createContext("/", { x =>
      val head = x.getRequestHeaders
      seen.set((
        x.getRequestURI.getRawPath,
        String(x.getRequestBody.readAllBytes(), UTF_8),
        Option(head.getFirst("x-probe")),
        Option(head.getFirst("content-type")),
        head.getFirst("host")
      ))
      val out = "ok".getBytes(UTF_8)
      x.sendResponseHeaders(200, out.length)
      x.getResponseBody.write(out)
      x.close()
    })
    server.start()
    try
      val base = s"127.0.0.1:${server.getAddress.getPort}"
      val uri = URI.create(s"http://$base/model/amazon.nova-pro-v1%3A0/converse")
      val transport = JdkTransport[IO](uri, (body, _) => List("x-probe" -> body.length.toString), 10.seconds)
      assertEquals(runIO(transport.post("für")), Right(HttpReply(200, None, "ok")))
      assertEquals(seen.get, ("/model/amazon.nova-pro-v1%3A0/converse", "für", Some("3"), Some("application/json"), base))
    finally server.stop(0)
