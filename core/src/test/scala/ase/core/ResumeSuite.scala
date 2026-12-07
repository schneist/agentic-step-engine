package ase.core

import ase.core.ExecSupport.*
import ase.core.Resume.ResumeError

/** Fortsetzen (D#114) gegen F[_] = State, ohne Dateisystem und ohne IO: Der fortgesetzte Lauf ist der Lauf, in dem
  * die Frage gleich beantwortet worden wäre; vor der Frage läuft nichts noch einmal; unklare Stände werden abgelehnt.
  */
class ResumeSuite extends munit.FunSuite:
  private val h = Origin.Human
  private val fill = Origin.Model("fill")
  private val check = CheckConfig.default
  private val config = ExecConfig.default
  private val root = Envelope(OpKind.values.toSet - OpKind.Shell, ".", 30, 1, Set.empty)
  private val src = Envelope(Set(OpKind.ReadFile, OpKind.EditFile), "src", 4, 0, Set.empty)
  private val files = Map("src/A.scala" -> "val a = 1\n", "README.md" -> "# x\n")

  private val edit = Term.Seq(List(Term.EditFile("src/A.scala", "1", "2", fill), Term.Done("a ist jetzt 2", fill)), fill)
  private def model(r: FillRequest): ModelReply =
    if r.at == "2" && r.attempt == 1 then ModelReply.Answer(submission(edit), 100) else ModelReply.Failed("keine Antwort im Skript", 0)

  /** Schreiben und ein Agentenschritt vor der Frage, Schritte danach, eine zweite Frage am Ende. */
  private val term = Term.Seq(
    List(
      Term.WriteFile("out.txt", "eins", h),
      Term.Hole("ändere", src, h),
      Term.Ask("weiter?", h),
      Term.If(Pred.LastOutputContains("ja"), Term.WriteFile("nach.txt", "zwei", h), Term.Done("halt", h), h),
      Term.Ask("fertig?", h),
      Term.ReadFile("nach.txt", h)
    ),
    h
  )
  private val approved = approve(term, root, check)

  private def direct(ask: String => Option[String]) =
    Execute.run[W](approved, ports(fakeTools(check.argPolicies), model, ask), config).run(files).value

  /** Zählt, was die echten Ports bei einer Fortsetzung zu tun bekommen. */
  private final class Counted(ask: String => Option[String]):
    var calls = Vector.empty[Call]
    var fills = 0
    var asked = Vector.empty[String]
    var written = Vector.empty[Event]
    private val base = ports[W](fakeTools(check.argPolicies), model, ask)
    val ports_ : Ports[W] = Ports(
      (c, e) => { calls :+= c; base.tools.call(c, e) },
      r => { fills += 1; base.model.fill(r) },
      (q, last) => { asked :+= q; base.ask.ask(q, last) },
      Clock.never[W],
      e => { written :+= e; cats.data.State.pure(()) }
    )

  test("fortgesetzt ist wie gleich beantwortet; vor der Frage läuft kein Werkzeug und kein Modell noch einmal"):
    val (fs1, stopped) = direct(_ => None)
    assertEquals(stopped.outcome, Outcome.Ask("weiter?"))
    assertEquals(Resume.pending(stopped.events), Right(Resume.Pending(StepId(Vector(3)), "weiter?")))
    val live = Counted(_ => None)
    val (fs2, resumed) = Resume.run[W](approved, stopped.events, "ja", live.ports_, config).run(fs1).value
    val (fsDirect, oneGo) = direct(q => Option.when(q == "weiter?")("ja"))
    assertEquals(resumed.map(_.events), Right(oneGo.events))
    assertEquals(fs2, fsDirect)
    // nur der Schritt nach der Frage ging an die echten Werkzeuge; out.txt (nur neu anlegbar) wurde nicht noch einmal geschrieben
    assertEquals(live.calls, Vector[Call](Call.WriteFile("nach.txt", "zwei")))
    assertEquals(live.fills, 0)
    assertEquals(live.asked, Vector("fertig?"))
    // die neue Aufzeichnung ist vollständig und besteht das Replay
    assertEquals(live.written, oneGo.events)
    assertEquals(resumed.flatMap(r => Replay.verify(approved, r.events, config).left.map(ResumeError.Record(_))).map(_.outcome), Right(Outcome.Ask("fertig?")))

  test("eine zweite Frage endet wieder mit ask und lässt sich wieder fortsetzen"):
    val (fs1, first) = direct(_ => None)
    val (fs2, second) = Resume.run[W](approved, first.events, "ja", Counted(_ => None).ports_, config).run(fs1).value
    val events2 = second.fold(e => fail(e.toString), _.events)
    val live = Counted(_ => None)
    val (fs3, done) = Resume.run[W](approved, events2, "gut", live.ports_, config).run(fs2).value
    val (fsDirect, oneGo) = direct(_ => Some("ja"))
    assertEquals(done.map(_.outcome), Right(Outcome.Done))
    assertEquals(live.calls, Vector[Call](Call.ReadFile("nach.txt")))
    assertEquals(fs3, fsDirect)
    // die Antworten stehen im Log; nur der Text der zweiten Antwort unterscheidet die Läufe
    assertEquals(done.map(_.events.collect { case Event.Asked(_, q, a) => q -> a }), Right(Vector("weiter?" -> Some("ja"), "fertig?" -> Some("gut"))))
    assertEquals(done.map(_.events.size), Right(oneGo.events.size))

  test("abgelehnt: Aufzeichnung bricht mitten im Lauf ab, Lauf war beendet, anderer Plan, Eintrag verändert"):
    val (fs1, stopped) = direct(_ => None)
    val live = Counted(_ => None)
    def resume(recorded: Vector[Event], a: ApprovedTerm = approved) =
      Resume.run[W](a, recorded, "ja", live.ports_, config).run(fs1).value
    // Stand unklar: der letzte Eintrag wird genannt
    val cut = stopped.events.dropRight(2)
    assertEquals(resume(cut), (fs1, Left(ResumeError.NotAtAsk(cut.size, cut.lastOption))))
    assert(cut.lastOption.exists(_.isInstanceOf[Event.HoleDone]), cut.lastOption.toString)
    // ein beendeter Lauf
    val (_, finished) = direct(_ => Some("ja"))
    assertEquals(resume(finished.events)._2, Left(ResumeError.NotAtAsk(finished.events.size, finished.events.lastOption)))
    // ein anderer freigegebener Term
    val other = approve(Term.Seq(List(Term.Ask("weiter?", h)), h), root, check)
    assertEquals(resume(stopped.events, other)._2, Left(ResumeError.Record(Replay.ReplayError.HashMismatch(approved.termHash, other.termHash))))
    // ein veränderter Eintrag vor der Frage
    val forged = stopped.events.map {
      case Event.Step(at, Call.WriteFile(p, _), reply) => Event.Step(at, Call.WriteFile(p, "anders"), reply)
      case e                                           => e
    }
    assert(resume(forged)._2.left.exists { case ResumeError.Record(_: Replay.ReplayError.Unexpected) => true; case _ => false }, resume(forged)._2.toString)
    // bei keiner Ablehnung wurde etwas ausgeführt oder geschrieben
    assertEquals((live.calls, live.fills, live.asked, live.written), (Vector.empty[Call], 0, Vector.empty[String], Vector.empty[Event]))

  test("das Zeitlimit zählt ab der Fortsetzung: die echte Uhr wird erst nach der Frage gefragt"):
    val (fs1, stopped) = direct(_ => None)
    var positions = Vector.empty[Int]
    val clock: Clock[W] = pos => { positions :+= pos; cats.data.State.pure(true) }
    val p = Counted(_ => None).ports_.copy(clock = clock)
    val r = Resume.run[W](approved, stopped.events, "ja", p, config).runA(fs1).value
    assertEquals(r.map(_.outcome), Right(Outcome.Aborted(AbortReason.LimitReached(Limit.Time(config.maxDuration.toSeconds)))))
    // die Frage steht an Stelle size-2 der Aufzeichnung; danach erst kommt die Uhr
    assert(positions.nonEmpty && positions.forall(_ >= stopped.events.size - 1), positions.toString)
