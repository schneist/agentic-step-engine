package ase.runner

import ase.core.*
import cats.syntax.all.*
import io.circe.{Json, parser}

import java.nio.file.Path

/** Stand eines Laufs, der an einer Frage endete (D#114): liegt neben dem Record-Log und hält fest, wozu eine spätere
  * Antwort gehört. workspaceSha: Tree-Hash des Arbeitsverzeichnisses beim Halt; `ase run --answer` setzt nur fort,
  * wenn er noch stimmt. Die reinen Teile hier, Lesen und Schreiben am Rand in Main.
  */
final case class Stand(termHash: String, at: String, question: String, workspaceSha: String, time: String):
  def json: Json =
    Json.obj(
      "version" -> Json.fromInt(Stand.Version),
      "termHash" -> Json.fromString(termHash),
      "at" -> Json.fromString(at),
      "question" -> Json.fromString(question),
      "workspaceSha" -> Json.fromString(workspaceSha),
      "time" -> Json.fromString(time)
    )

object Stand:
  val Version = 1
  private val Fields = Set("version", "termHash", "at", "question", "workspaceSha", "time")

  /** Die Stand-Datei zu einem Record-Log: derselbe Name mit „.stand.json“. */
  def path(record: Path): Path = record.resolveSibling(record.getFileName.toString + ".stand.json")

  /** Wohin die Aufzeichnung bis zur Frage bei der n-ten Fortsetzung wandert. */
  def kept(record: Path, n: Int): Path = record.resolveSibling(record.getFileName.toString + s".vor-antwort-$n")

  def parse(text: String): Either[String, Stand] =
    for
      json <- parser.parse(text).leftMap(e => s"kein JSON: ${e.message}")
      o <- json.asObject.toRight("kein Objekt")
      _ <- o.keys.find(!Fields(_)).map(k => s"unbekanntes Feld „$k“").toLeft(())
      _ <- Either.cond(o("version").flatMap(_.asNumber).flatMap(_.toInt).contains(Version), (), s"Version ${Version} erwartet")
      field = (k: String) => o(k).flatMap(_.asString).toRight(s"Feld „$k“ fehlt")
      termHash <- field("termHash")
      at <- field("at")
      question <- field("question")
      workspaceSha <- field("workspaceSha")
      time <- field("time")
    yield Stand(termHash, at, question, workspaceSha, time)

  /** Passt der Stand zu Plan, Aufzeichnung und Arbeitsverzeichnis? Sonst der Grund der Ablehnung. */
  def check(stand: Stand, termHash: TermHash, pending: Resume.Pending, workspaceSha: String): Either[String, Unit] =
    if stand.termHash != termHash.hex then Left(s"die Stand-Datei gehört zu einem anderen Plan (${stand.termHash.take(12)}, dieser ist ${termHash.short})")
    else if stand.at != pending.at.show || stand.question != pending.question then
      Left(s"die Stand-Datei nennt eine andere Frage (Schritt ${stand.at}) als die Aufzeichnung (Schritt ${pending.at.show})")
    else if stand.workspaceSha != workspaceSha then
      Left(
        s"das Arbeitsverzeichnis hat sich seit der Frage (${stand.time}) geändert: Tree-Hash ${workspaceSha.take(12)}, beim Halt ${stand.workspaceSha.take(12)}. " +
          "Eine Antwort gilt nur für den Stand, zu dem gefragt wurde; den Lauf neu planen und starten."
      )
    else Right(())

  /** Warum eine Aufzeichnung nicht fortgesetzt wird, für den Menschen. */
  def refusal(e: Resume.ResumeError): String = e match
    case Resume.ResumeError.NotAtAsk(0, _) => "die Aufzeichnung ist leer"
    case Resume.ResumeError.NotAtAsk(n, last) =>
      s"die Aufzeichnung endet nicht an einer unbeantworteten Frage; ihr letzter von $n Einträgen: ${last.fold("keiner")(describe)}. " +
        "Ob ein Schritt danach begonnen hat, steht nicht darin; fortgesetzt wird nur ein Lauf, der mit dem Ausgang „ask“ endete."
    case Resume.ResumeError.Record(err) => s"die Aufzeichnung passt nicht zu diesem Plan: ${replay(err)}"
    case Resume.ResumeError.Prefix(err) => s"der Lauf wich vor der Frage von der Aufzeichnung ab: ${replay(err)}"

  def describe(e: Event): String = e match
    case Event.Step(at, call, _)   => s"Schritt ${at.show} (${call.productPrefix} ${call.target}), beendet"
    case Event.Asked(at, q, a)     => s"Frage an Schritt ${at.show}, ${a.fold("unbeantwortet")(_ => "beantwortet")}"
    case Event.End(outcome, _)     => s"Ende mit Ausgang „${outcome.label}“"
    case other                     => s"${other.productPrefix} ${RecordLog.line(other).take(160)}"

  private def replay(e: Replay.ReplayError): String = e match
    case Replay.ReplayError.NoStart                  => "sie beginnt nicht mit einem Start-Eintrag"
    case Replay.ReplayError.HashMismatch(rec, appr)  => s"sie gehört zu Plan ${rec.short}, freigegeben ist ${appr.short}"
    case Replay.ReplayError.Unexpected(req, rec)     => s"der Plan verlangt „${req.take(120)}“, aufgezeichnet ist „${rec.take(120)}“"
    case Replay.ReplayError.Exhausted(req)           => s"für „${req.take(120)}“ gibt es keinen Eintrag"
    case Replay.ReplayError.Diverged(i, rec, rep)    => s"Eintrag ${i + 1} weicht ab (aufgezeichnet: ${rec.fold("keiner")(describe)}; nach dem Plan: ${rep.fold("keiner")(describe)})"
    case Replay.ReplayError.OutsideEnvelope(call, _) => s"ein aufgezeichneter Aufruf liegt außerhalb der Hülle: ${call.take(120)}"
