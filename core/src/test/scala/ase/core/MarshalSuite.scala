package ase.core

class MarshalSuite extends munit.FunSuite:
  test("kleiner Text bleibt vollständig"):
    val r = Marshal.excerpt("a\nb\n", 100, 2, 1)
    assertEquals(r, Marshal.Excerpt.Result("a\nb\n", 2L, truncated = false))

  test("großer Text: erste und letzte Zeilen, Gesamtzahl und Hinweis"):
    val text = (1 to 1000).map(i => s"z$i").mkString("\n")
    val r = Marshal.excerpt(text, 200, 3, 2)
    assertEquals(r.lines, 1000L)
    assert(r.truncated)
    assertEquals(r.text.linesIterator.toList, List("z1", "z2", "z3", "… gekürzt: 995 von 1000 Zeilen ausgelassen; suche gezielter (grep) oder lies einen engeren Pfad …", "z999", "z1000"))

  /** 1000 Zeilen, die genannten beginnen mit „!!“. */
  private def mitWarnung(at: Set[Int], line: Int => String = i => s"  !!   Warnung $i"): String =
    (1 to 1000).map(i => if at(i) then line(i) else s"z$i").mkString("\n")

  test("Zeilen mit !! aus der Mitte bleiben, in Reihenfolge, Kopf und Schwanz nicht doppelt (D#118)"):
    val r = Marshal.excerpt(mitWarnung(Set(2, 500, 998, 999)), 1000, 3, 2)
    assertEquals(
      r.text.linesIterator.toList,
      List(
        "z1",
        "  !!   Warnung 2",
        "z3",
        "… gekürzt: 993 von 1000 Zeilen ausgelassen; Zeilen mit „!!“ daraus: alle 2 folgen; suche gezielter (grep) oder lies einen engeren Pfad …",
        "  !!   Warnung 500",
        "  !!   Warnung 998",
        "…",
        "  !!   Warnung 999",
        "z1000"
      )
    )

  test("!! mitten in einer Zeile zählt nicht (D#118)"):
    val r = Marshal.excerpt(mitWarnung(Set(500), i => s"a !! $i"), 1000, 3, 2)
    assert(!r.text.contains("!!"), r.text)

  test("viele !!-Zeilen: begrenzt nach Zahl, der Hinweis nennt beide Zahlen (D#118)"):
    val r = Marshal.excerpt(mitWarnung((101 to 900).toSet), 8192, 3, 2)
    assertEquals(r.text.linesIterator.count(_.contains("Warnung")), Marshal.Excerpt.MaxMarked)
    assert(r.text.contains("Zeilen mit „!!“ daraus: 40 von 800 folgen"), r.text)

  test("der Ausschnitt mit !!-Zeilen passt in maxBytes und übersteht die zweite Kürzung vor dem Modell (D#118)"):
    val r = Marshal.excerpt(mitWarnung((101 to 900).toSet, i => s"!! $i " + "ü" * 200), 4096, 3, 2)
    val kept = r.text.linesIterator.count(_.startsWith("!!"))
    assert(kept > 0 && kept < Marshal.Excerpt.MaxMarked, kept)
    assert(r.text.contains(s"$kept von 800 folgen"), r.text)
    assert(r.text.getBytes("UTF-8").length <= 4096, r.text.getBytes("UTF-8").length)
    assertEquals(Marshal.excerpt(Marshal(StepResult(Some(0), Some(r.text))), 4096, 3, 2).truncated, false)

  test("eine sehr lange Zeile wird abgeschnitten"):
    val r = Marshal.excerpt("x" * 100000, 1000, 2, 2)
    assert(r.text.length < 2000, r.text.length)
    assert(r.text.contains("lange Zeilen abgeschnitten"), r.text)

  test("Fehler als Handlungsanweisung"):
    assertEquals(Marshal(ToolError.CasAmbiguous("a.txt", 3)), "expectedOld kommt in „a.txt“ 3-mal vor; erweitere den Kontext, bis er genau einmal vorkommt.")
    assert(Marshal(ToolError.OutsidePrefix("README.md", "docs/")).contains("erlaubt ist nur docs/"))
