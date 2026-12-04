package ase.core

/** Tokens nach Art (D#113): Aufteilung im Record-Log (Version 5), ältere Logs bleiben lesbar, Summen nur bei
  * vollständiger Aufteilung. Jeder Test hat eine Gegenprobe (L#10).
  */
class TokenPartsSuite extends munit.FunSuite:
  private val at = StepId(Vector(2))
  private val parts = TokenParts(input = 12, output = 340, cacheWrite = 5000, cacheRead = 21000)

  test("Record-Log: eine Antwort mit Aufteilung kommt unverändert zurück; ohne Aufteilung fehlt das Feld"):
    val withParts = Event.Fill(at, 1, "fill-1", ModelReply.Answer("{}", parts.total, Some(parts)))
    val failed = Event.Fill(at, 2, "fill-2", ModelReply.Failed("zu lang", parts.total, Some(parts)))
    val sumOnly = Event.Fill(at, 3, "fill-3", ModelReply.Answer("{}", 77))
    val text = RecordLog.render(Vector(withParts, failed, sumOnly))
    assertEquals(RecordLog.parse(text), Right(Vector(withParts, failed, sumOnly)))
    val lines = text.linesIterator.toVector
    assert(lines(0).contains("\"parts\":{\"input\":12,\"output\":340,\"cacheWrite\":5000,\"cacheRead\":21000}"), lines(0))
    // Gegenprobe: ohne Aufteilung steht kein Feld parts im Log, und gelesen wird None, nicht eine Aufteilung aus Nullen
    assert(!lines(2).contains("parts"), lines(2))
    assertEquals(RecordLog.parse(lines(2)).map(_.collect { case e: Event.Fill => e.reply.parts }), Right(Vector(None)))

  test("Record-Log: eine Zeile der Version 4 ohne parts bleibt lesbar"):
    val v4 = RecordLog.line(Event.Fill(at, 1, "fill-1", ModelReply.Answer("{}", 77))).replace("{\"v\":5,", "{\"v\":4,")
    assert(v4.startsWith("{\"v\":4,"), v4)
    assertEquals(RecordLog.parse(v4), Right(Vector(Event.Fill(at, 1, "fill-1", ModelReply.Answer("{}", 77)))))
    // Gegenprobe: eine unbekannte Version wird abgelehnt
    assert(RecordLog.parse(v4.replace("{\"v\":4,", "{\"v\":6,")).isLeft)

  test("Record-Log: eine unvollständige Aufteilung ist ein Fehler, kein None"):
    val line = RecordLog.line(Event.Fill(at, 1, "fill-1", ModelReply.Answer("{}", parts.total, Some(parts))))
    assert(RecordLog.parse(line.replace("\"cacheRead\":21000", "\"other\":1")).isLeft)

  test("Kennzahlen: Aufteilung summiert über alle Fills; fehlt sie bei einem, fehlt sie für den Lauf"):
    val a = Event.Fill(at, 1, "fill-1", ModelReply.Answer("{}", parts.total, Some(parts)))
    val b = Event.Fill(at, 2, "fill-2", ModelReply.Failed("x", 3, Some(TokenParts(1, 2, 0, 0))))
    val all = Stats.of(Vector(a, b))
    assertEquals(all.tokenParts, Some(TokenParts(13, 342, 5000, 21000)))
    assertEquals(all.tokenParts.map(_.total), Some(all.tokens))
    // Gegenprobe: ein Fill ohne Aufteilung
    val mixed = Stats.of(Vector(a, Event.Fill(at, 2, "fill-2", ModelReply.Answer("{}", 9))))
    assertEquals(mixed.tokenParts, None)
    assertEquals(mixed.tokens, parts.total + 9)
