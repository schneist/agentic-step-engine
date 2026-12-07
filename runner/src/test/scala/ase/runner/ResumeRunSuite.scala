package ase.runner

import ase.core.*
import cats.effect.unsafe.implicits.global
import io.circe.parser

import java.io.{ByteArrayOutputStream, PrintStream}
import java.nio.charset.StandardCharsets.UTF_8
import java.nio.file.{Files, Path}

/** `ase run --answer` (D#114) im Ganzen: Plan, Lauf bis zur Frage, Fortsetzung mit der Antwort; und was abgelehnt
  * wird. Gegenproben nach L#10 in findings.md (D#114).
  */
class ResumeRunSuite extends munit.FunSuite:
  private val env = """{"allowedOps":["ReadFile","WriteFile","Ask"],"pathPrefix":".","maxSteps":10,"maxDepth":0,"shellAllowlist":[]}"""
  private def write(text: String, path: String) = s"""{"type":"WriteFile","path":"$path","content":"$text","origin":"Human"}"""
  private def flow(first: String) =
    val ifJa = s"""{"type":"If","origin":"Human","pred":{"type":"LastOutputContains","text":"ja"},"thenT":${write("zwei", "nach.txt")},"elseT":{"type":"Done","summary":"halt","origin":"Human"}}"""
    val steps = List(write(first, "out.txt"), """{"type":"Ask","question":"weiter?","origin":"Human"}""", ifJa)
    s"""{"description":"d","params":{},"envelope":$env,"term":{"type":"Seq","origin":"Human","steps":[${steps.mkString(",")}]}}"""

  private final case class Setup(dir: Path):
    val ws: Path = Files.createDirectories(dir.resolve("ws"))
    val record: Path = dir.resolve("runs/record.log")
    // summary.json im Arbeitsverzeichnis: Sie darf die Fortsetzung nicht verhindern
    val summary: Path = ws.resolve("summary.json")
    def put(name: String, text: String): Path =
      val p = dir.resolve(name); Files.createDirectories(p.getParent); Files.writeString(p, text, UTF_8); p
    put("envelope.json", env)
    put("ase.json", """{"sandbox": false}""")
    Files.createDirectories(dir.resolve("runs"))

  private def ase(args: String*): (Int, String) =
    val buf = ByteArrayOutputStream()
    val old = System.out
    System.setOut(PrintStream(buf, true, UTF_8))
    try (Main.run(args.toList).unsafeRunSync().code, buf.toString(UTF_8))
    finally System.setOut(old)

  /** Plant den Flow; gibt den Hash zurück. */
  private def plan(s: Setup, first: String = "eins", out: String = "plan.json"): String =
    val f = s.put(s"flow-$first.json", flow(first))
    val (code, text) = ase("plan", "--envelope", s.dir.resolve("envelope.json").toString, "--flow", f.toString, "--out", s.dir.resolve(out).toString,
      "--config", s.dir.resolve("ase.json").toString)
    assertEquals(code, 0, text)
    text.linesIterator.collectFirst { case l if l.startsWith("hash ") => l.drop(5).trim }.getOrElse(fail(text))

  private def run(s: Setup, hash: String, plan: String = "plan.json")(extra: String*): (Int, String) =
    ase(List("run", "--plan", s.dir.resolve(plan).toString, "--envelope", s.dir.resolve("envelope.json").toString, "--workspace", s.ws.toString,
      "--approve", hash, "--record", s.record.toString, "--summary", s.summary.toString, "--config", s.dir.resolve("ase.json").toString, "--no-ask") ++ extra*)

  private def events(p: Path): Vector[Event] = RecordLog.parse(Files.readString(p, UTF_8)).fold(e => fail(e.message), identity)

  /** Ein Lauf bis zur Frage. */
  private def stopped(): (Setup, String) =
    val s = Setup(Files.createTempDirectory("fortsetzen"))
    val hash = plan(s)
    val (code, out) = run(s, hash)()
    assertEquals(code, 2, out)
    assert(Files.isRegularFile(Stand.path(s.record)), "keine Stand-Datei nach einem Lauf, der an der Frage endete")
    assert(!Files.exists(s.ws.resolve("nach.txt")))
    (s, hash)

  test("Lauf endet an der Frage, die Antwort setzt ihn fort: nichts davor läuft neu, Log und summary nennen die Fortsetzung"):
    val (s, hash) = stopped()
    val before = Files.getLastModifiedTime(s.ws.resolve("out.txt"))
    val asked = events(s.record)
    val (code, out) = run(s, hash)("--answer", "ja")
    assertEquals(code, 0, out)
    assertEquals(Files.readString(s.ws.resolve("nach.txt")), "zwei")
    // out.txt lässt sich nur neu anlegen; ein zweiter Lauf des Schritts wäre ein Fehler im Log und kein Exit 0
    assertEquals(Files.getLastModifiedTime(s.ws.resolve("out.txt")), before)
    assert(out.contains("Fortsetzung (D#114)") && out.contains("Schritt 2 mit der Frage „weiter?“") && out.contains("Antwort: „ja“"), out)
    assert(out.linesIterator.exists(l => l.startsWith("fortgesetzt  ") && l.contains("Antwort „ja“")), out)
    // vor der Freigabe gezeigt
    assert(out.indexOf("Fortsetzung (D#114)") < out.indexOf("approved  "), out)
    // die neue Aufzeichnung ist vollständig, die alte liegt daneben
    val full = events(s.record)
    assertEquals(full.dropRight(3), asked.dropRight(2))
    assertEquals(full.collect { case Event.Asked(_, q, a) => q -> a }, Vector("weiter?" -> Option("ja")))
    assertEquals(full.lastOption.collect { case Event.End(o, _) => o }, Some(Outcome.Done))
    assertEquals(events(Stand.kept(s.record, 1)), asked)
    assert(Files.exists(Stand.path(Stand.kept(s.record, 1))) && !Files.exists(Stand.path(s.record)))
    val resumed = parser.parse(Files.readString(s.summary)).toOption.flatMap(_.hcursor.downField("resumed").focus).getOrElse(fail("summary ohne resumed"))
    assertEquals(resumed.hcursor.get[String]("answer").toOption, Some("ja"))
    assertEquals(resumed.hcursor.get[Int]("replayed").toOption, Some(asked.size - 2))
    assertEquals(resumed.hcursor.get[String]("at").toOption, Some("2"))
    // ein beendeter Lauf wird nicht noch einmal fortgesetzt
    val (again, text) = run(s, hash)("--answer", "ja")
    assertEquals(again, 1, text)
    assert(text.contains("nicht fortgesetzt") && text.contains("Ende mit Ausgang „done“"), text)

  test("abgelehnt, wenn sich das Arbeitsverzeichnis seit der Frage geändert hat; mit dem alten Inhalt geht es wieder"):
    val (s, hash) = stopped()
    val log = Files.readString(s.record)
    Files.writeString(s.ws.resolve("out.txt"), "anders")
    val (code, out) = run(s, hash)("--answer", "ja")
    assertEquals(code, 1, out)
    assert(out.contains("nicht fortgesetzt: das Arbeitsverzeichnis hat sich seit der Frage"), out)
    assert(!Files.exists(s.ws.resolve("nach.txt")), "Schritt nach der Frage lief trotz Ablehnung")
    assertEquals(Files.readString(s.record), log)
    Files.writeString(s.ws.resolve("out.txt"), "eins")
    assertEquals(run(s, hash)("--answer", "ja")._1, 0)

  test("abgelehnt: Aufzeichnung bricht vor der Frage ab (der letzte Schritt wird genannt), Stand-Datei fehlt, anderer Plan"):
    val (s, hash) = stopped()
    val log = Files.readString(s.record)
    // Stand unklar: ohne Frage und Ende
    Files.writeString(s.record, log.linesIterator.toVector.dropRight(2).mkString("", "\n", "\n"))
    val (c1, o1) = run(s, hash)("--answer", "ja")
    assertEquals(c1, 1, o1)
    assert(o1.contains("endet nicht an einer unbeantworteten Frage") && o1.contains("Schritt 1 (WriteFile out.txt), beendet"), o1)
    Files.writeString(s.record, log)
    // ein anderer Plan mit derselben Frage
    val other = plan(s, "anders", "plan2.json")
    val (c2, o2) = run(s, other, "plan2.json")("--answer", "ja")
    assertEquals(c2, 1, o2)
    assert(o2.contains("nicht fortgesetzt: die Aufzeichnung passt nicht zu diesem Plan: sie gehört zu Plan"), o2)
    // ohne Stand-Datei
    Files.delete(Stand.path(s.record))
    val (c3, o3) = run(s, hash)("--answer", "ja")
    assertEquals(c3, 1, o3)
    assert(o3.contains("Stand-Datei") && o3.contains("fehlt"), o3)
    assert(!Files.exists(s.ws.resolve("nach.txt")), "Schritt nach der Frage lief trotz Ablehnung")
    assertEquals(Files.readString(s.record), log)

  test("Befehlszeile: --answer braucht --record und einen Text"):
    val base = List("run", "--plan", "p", "--envelope", "e", "--workspace", "w")
    assert(Cli.parse(base ++ List("--answer", "ja")).left.exists(_.contains("--record")))
    assert(Cli.parse(base ++ List("--record", "r", "--answer", " ")).isLeft)
    Cli.parse(base ++ List("--record", "r", "--answer", " plan-ok ")) match
      case Right(r: Command.Run) => assertEquals(r.answer, Some("plan-ok"))
      case other                 => fail(other.toString)

  test("Stand-Datei: Roundtrip, fremde Felder und andere Versionen abgelehnt"):
    val st = Stand("ab" * 32, "2", "weiter?", "cd" * 32, "2026-12-07T08:00:00Z")
    assertEquals(Stand.parse(st.json.noSpaces), Right(st))
    assert(Stand.parse(st.json.deepMerge(io.circe.Json.obj("x" -> io.circe.Json.True)).noSpaces).isLeft)
    assert(Stand.parse(st.json.deepMerge(io.circe.Json.obj("version" -> io.circe.Json.fromInt(2))).noSpaces).isLeft)
