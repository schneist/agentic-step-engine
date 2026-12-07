package ase.core

import cats.Monad
import cats.data.{EitherT, StateT}
import cats.syntax.all.*

/** Fortsetzen (D#114): Ein Lauf, der mit dem Ausgang „ask“ endete, läuft mit der Antwort weiter, ohne dass ein Schritt
  * davor noch einmal läuft. Derselbe Kern wie Execute. Bis zur offenen Frage antworten die Ports aus der
  * Aufzeichnung, wie im Replay; die offene Frage bekommt die Antwort, danach antworten die echten Ports. Am Term und
  * an den Ereignissen ändert sich nichts: Das Ergebnis ist die Ereignisfolge eines Laufs, in dem die Frage gleich
  * beantwortet worden wäre, und lässt sich mit Replay prüfen.
  *
  * Fortgesetzt wird nur, was `check` annimmt: Die Aufzeichnung gehört zu genau diesem freigegebenen Term, sie endet
  * mit der unbeantworteten Frage und dem Ausgang „ask“, und ihr Replay ergibt dieselbe Ereignisfolge. Eine
  * Aufzeichnung, die mitten im Lauf abbricht, wird abgelehnt (Stand unklar).
  */
object Resume:
  enum ResumeError:
    /** Die Aufzeichnung endet nicht mit einer unbeantworteten Frage und dem Ausgang „ask“. last: ihr letzter Eintrag. */
    case NotAtAsk(entries: Int, last: Option[Event])
    /** Die Aufzeichnung passt nicht zum freigegebenen Term oder ist in sich nicht stimmig. */
    case Record(error: Replay.ReplayError)
    /** Der Lauf verlangte vor der offenen Frage etwas anderes als die Aufzeichnung. Nach `check` ausgeschlossen. */
    case Prefix(error: Replay.ReplayError)

  /** Die offene Frage einer Aufzeichnung und ihr Schritt. */
  final case class Pending(at: StepId, question: String)

  def pending(recorded: Vector[Event]): Either[ResumeError, Pending] =
    recorded.takeRight(2) match
      case Vector(Event.Asked(at, q, None), Event.End(Outcome.Ask(end), _)) if q == end => Right(Pending(at, q))
      case _ => Left(ResumeError.NotAtAsk(recorded.size, recorded.lastOption))

  /** Alles, was vor einer Fortsetzung feststehen muss; rein, ohne Dateisystem und ohne Modell. */
  def check(approved: ApprovedTerm, recorded: Vector[Event], config: ExecConfig): Either[ResumeError, Pending] =
    pending(recorded).flatMap(p => Replay.verify(approved, recorded, config).leftMap(ResumeError.Record(_)).as(p))

  /** Noch nicht abgespielte Antworten; live: die offene Frage ist beantwortet, ab jetzt die echten Ports. */
  final case class Cursor(calls: List[(Call, Reply)], fills: List[(String, ModelReply)], asks: List[(String, Option[String])], live: Boolean)

  type Attempt[F[_]] = [A] =>> EitherT[F, ResumeError, A]
  type R[F[_]] = [A] =>> StateT[Attempt[F], Cursor, A]

  /** Setzt den Lauf fort. Der Recorder von `live` bekommt die ganze Ereignisfolge, auch den Teil aus der
    * Aufzeichnung; Werkzeuge, Modell und Uhr von `live` erst nach der offenen Frage.
    */
  def run[F[_]: Monad](approved: ApprovedTerm, recorded: Vector[Event], answer: String, live: Ports[F], config: ExecConfig): F[Either[ResumeError, RunResult]] =
    check(approved, recorded, config) match
      case Left(e) => Monad[F].pure(Left(e))
      case Right(_) =>
        val cursor = Cursor(
          recorded.collect { case Event.Step(_, c, r) => (c, r) }.toList,
          recorded.collect { case Event.Fill(_, _, id, r) => (id, r) }.toList,
          recorded.collect { case Event.Asked(_, q, a) => (q, a) }.toList,
          live = false
        )
        Execute.run[R[F]](approved, ports[F](answer, live), config).runA(cursor).value

  private def ports[F[_]: Monad](answer: String, live: Ports[F]): Ports[R[F]] =
    def lift[A](fa: F[A]): R[F][A] = StateT.liftF[Attempt[F], Cursor, A](EitherT.liftF(fa))
    def step[A](f: Cursor => Either[Replay.ReplayError, (Cursor, A)]): R[F][A] =
      StateT[Attempt[F], Cursor, A](cur => EitherT.fromEither[F](f(cur).leftMap(ResumeError.Prefix(_))))
    // after erst auswerten, wenn es gebraucht wird: bei einem strikten F liefe der echte Port sonst schon beim Aufruf
    def replayed[A](after: => F[A])(f: Cursor => Either[Replay.ReplayError, (Cursor, A)]): R[F][A] =
      StateT.get[Attempt[F], Cursor].flatMap(cur => if cur.live then lift(after) else step(f))
    val tools: Tools[R[F]] = (call, env) =>
      replayed(live.tools.call(call, env)) { cur =>
        cur.calls match
          case (c, reply) :: rest if c == call => Right((cur.copy(calls = rest), reply))
          case (c, _) :: _                     => Left(Replay.ReplayError.Unexpected(call.toString, c.toString))
          case Nil                             => Left(Replay.ReplayError.Exhausted(call.toString))
      }
    val model: FillModel[R[F]] = request =>
      replayed(live.model.fill(request)) { cur =>
        cur.fills match
          case (id, reply) :: rest if id == request.callId => Right((cur.copy(fills = rest), reply))
          case (id, _) :: _                                 => Left(Replay.ReplayError.Unexpected(request.callId, id))
          case Nil                                          => Left(Replay.ReplayError.Exhausted(request.callId))
      }
    val ask: AskHandler[R[F]] = (question, last) =>
      replayed(live.ask.ask(question, last)) { cur =>
        cur.asks match
          // die offene Frage: nichts Aufgezeichnetes ist mehr übrig, sie bekommt die Antwort, danach die echten Ports
          case (q, None) :: Nil if q == question && cur.calls.isEmpty && cur.fills.isEmpty =>
            Right((cur.copy(asks = Nil, live = true), Some(answer)))
          case (q, recordedAnswer @ Some(_)) :: rest if q == question => Right((cur.copy(asks = rest), recordedAnswer))
          case (q, _) :: _                                            => Left(Replay.ReplayError.Unexpected(question, q))
          case Nil                                                    => Left(Replay.ReplayError.Exhausted(question))
      }
    // vor der offenen Frage war das Zeitlimit nicht erreicht (sonst stünde der Lauf nicht an ihr); danach die echte Uhr
    val clock: Clock[R[F]] = position =>
      StateT.get[Attempt[F], Cursor].flatMap(cur => if cur.live then lift(live.clock.expired(position)) else StateT.pure(false))
    val recorder: Recorder[R[F]] = event => lift(live.recorder.write(event))
    Ports(tools, model, ask, clock, recorder)
