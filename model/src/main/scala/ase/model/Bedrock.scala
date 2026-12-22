package ase.model

import ase.core.*
import cats.effect.Temporal
import io.circe.{Json, JsonObject}
import io.circe.parser

import java.net.URI
import java.time.Instant

/** Ein Modell in Amazon Bedrock über die Converse-Schnittstelle (D#117). Kein Werkzeug, für alle Modelle gleich: Nicht
  * jedes kann Werkzeuge oder eine an ein Schema gebundene Ausgabe. Das Term-Schema steht darum im System-Prompt, und die
  * Antwort ist die Eingabe von submit_term, {"term": …}; nichts erzwingt sie, Tor 1 und Tor 2 prüfen sie wie jede andere.
  */
final class Bedrock[F[_]: Temporal](transport: Transport[F], config: ModelConfig, check: CheckConfig)
    extends CallingAdapter[F](transport, config, check):
  protected def request(nestingLimit: Int, user: String): String = Bedrock.request(config, system, nestingLimit, user).noSpaces
  protected def reply(body: String): Either[ModelError, ModelReply] = Bedrock.reply(body)
  protected def error(status: Int, body: String): ModelError = Bedrock.error(status, body)

object Bedrock:
  /** Name des Dienstes in der Signatur; der Rechner heißt bedrock-runtime. */
  private val service = "bedrock"
  private val contentType = "application/json"

  /** Nur Rechner von Bedrock selbst: Mit der Anfrage geht das Sitzungstoken mit, es soll nirgends sonst ankommen. */
  private val Host = """bedrock-runtime(?:-fips)?\.([a-z]{2}(?:-[a-z]+)+-\d)\.amazonaws\.com""".r

  val serviceTiers: Set[String] = Set("default", "flex", "priority")

  /** Region aus endpoint, etwa https://bedrock-runtime.us-east-1.amazonaws.com; Pfad, Port und Query gibt es dort nicht. */
  def region(endpoint: String): Either[String, String] =
    val uri = try Some(URI.create(endpoint)) catch case _: IllegalArgumentException => None
    uri
      .filter(u => u.getScheme == "https" && u.getPort == -1 && u.getRawUserInfo == null && u.getRawQuery == null && u.getRawFragment == null)
      .filter(u => u.getRawPath.isEmpty || u.getRawPath == "/")
      .flatMap(u => Option(u.getHost))
      .collect { case Host(r) => r }
      .toRight(s"endpoint „$endpoint“ ist nicht https://bedrock-runtime.<region>.amazonaws.com (D#117)")

  /** Adresse des Aufrufs: Das Modell steht im Pfad, kodiert (amazon.nova-pro-v1:0 hat einen Doppelpunkt). */
  def uri(config: ModelConfig): URI =
    URI.create(s"${config.endpoint.stripSuffix("/")}/model/${SigV4.encode(config.model)}/converse")

  def headers(config: ModelConfig, region: String, credentials: AwsCredentials, body: String, now: Instant): List[(String, String)] =
    SigV4.headers(credentials, region, service, uri(config), contentType, body, now)

  /** Der System-Prompt spricht von einem Werkzeug; hier gibt es keins, die Antwort selbst ist der Aufruf. */
  private def noTool(nestingLimit: Int): String =
    s"\n\nHier gibt es kein Werkzeug: Deine ganze Antwort ist die Eingabe von ${Prompt.toolName}, ein JSON-Objekt {\"term\": …} " +
      s"nach diesem JSON-Schema, ohne Text davor oder danach:\n${Schema.termSchema(nestingLimit).noSpaces}"

  /** serviceTier nur, wenn gesetzt: ohne Angabe gilt der Standard von Bedrock. effort und think gibt es hier nicht. */
  def request(config: ModelConfig, system: String, nestingLimit: Int, user: String): Json =
    val tier =
      if config.serviceTier.isEmpty then Json.obj()
      else Json.obj("serviceTier" -> Json.obj("type" -> Json.fromString(config.serviceTier)))
    tier deepMerge Json.obj(
      "system" -> Json.arr(text(system + noTool(nestingLimit))),
      "messages" -> Json.arr(Json.obj("role" -> Json.fromString("user"), "content" -> Json.arr(text(user)))),
      "inferenceConfig" -> Json.obj("maxTokens" -> Json.fromInt(config.maxTokens))
    )

  /** Status 200. Ausgewertet werden nur die Textblöcke, nicht reasoningContent. Abgeschnitten, gefiltert oder leer ist ein
    * Fehlversuch des Modells, kein Fehler des Adapters.
    */
  def reply(body: String): Either[ModelError, ModelReply] =
    for
      o <- parser.parse(body).left.map(e => ModelError.UnreadableResponse(e.message)).flatMap(_.asObject.toRight(ModelError.UnreadableResponse("kein Objekt")))
      content <- Json.fromJsonObject(o).hcursor.downField("output").downField("message").downField("content").focus
        .flatMap(_.asArray).toRight(ModelError.UnreadableResponse("output.message.content fehlt"))
    yield
      val split = parts(o)
      val tokens = split.fold(0L)(_.total)
      val answer = content.flatMap(_.asObject).flatMap(_("text")).flatMap(_.asString).mkString.trim
      o("stopReason").flatMap(_.asString) match
        case Some("max_tokens") | Some("model_context_window_exceeded") =>
          ModelReply.Failed("Die Antwort wurde bei der Längengrenze abgeschnitten; liefere einen kürzeren Term.", tokens, split)
        case Some(r @ ("content_filtered" | "guardrail_intervened")) =>
          ModelReply.Failed(s"Bedrock hat die Antwort zurückgehalten ($r).", tokens, split)
        case _ if answer.isEmpty => ModelReply.Failed(s"Leere Antwort; antworte mit der Eingabe von ${Prompt.toolName}.", tokens, split)
        case _                   => ModelReply.Answer(unfence(answer), tokens, split)

  private val Fenced = """(?s)```(?:json)?[ \t]*\r?\n(.*?)\r?\n?[ \t]*```""".r

  /** Viele Modelle setzen JSON in einen Codeblock, auch wenn sie es nicht sollen. Ist die ganze Antwort genau ein Block,
    * zählt sein Inhalt; alles andere bleibt, wie es ist, und scheitert dann am Decoder mit einer Meldung ans Modell.
    */
  private[model] def unfence(answer: String): String = answer match
    case Fenced(inner) if !inner.contains("```") => inner.trim
    case _                                       => answer

  private val Account = """\b\d{12}\b""".r

  /** Bedrock meldet Fehler als {"message": "…"} (manche Dienste "Message"); die Art steht nur in einer Kopfzeile. Nur die
    * erste Zeile geht weiter: Passt die Signatur nicht, wiederholt AWS darunter die unterschriebene Anfrage samt
    * Sitzungstoken. Kontonummern (in ARNs) werden ersetzt; eine Antwort ohne message wird nicht zitiert.
    */
  def error(status: Int, body: String): ModelError.Status =
    val o = parser.parse(body).toOption.flatMap(_.asObject)
    val message = o.flatMap(j => j("message").orElse(j("Message"))).flatMap(_.asString).flatMap(_.linesIterator.map(_.trim).find(_.nonEmpty))
    ModelError.Status(status, "bedrock", message.fold("Antwort ohne Meldung")(m => Account.replaceAllIn(m, "<konto>").take(500)))

  private def text(s: String): Json = Json.obj("text" -> Json.fromString(s))

  /** usage von Converse: inputTokens ohne Cache, Schreiben und Lesen des Caches getrennt (D#113). */
  private def parts(o: JsonObject): Option[TokenParts] =
    o("usage").flatMap(_.asObject).map { u =>
      def n(k: String): Long = u(k).flatMap(_.asNumber).flatMap(_.toLong).getOrElse(0L)
      TokenParts(n("inputTokens"), n("outputTokens"), n("cacheWriteInputTokens"), n("cacheReadInputTokens"))
    }
