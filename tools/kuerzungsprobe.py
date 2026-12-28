#!/usr/bin/env python3
"""Was beim Kürzen oder Ändern eines englischen Texts an Einschränkungen verloren geht (L#110) und welche neuen Sätze
eine Zählung brauchen (L#112).

  tools/kuerzungsprobe.py <alt.md> <neu.md> [<weitere.md> …] [--alle] [--abschnitt <Überschrift>] [--bericht <datei>]
  tools/kuerzungsprobe.py --neu <alt.md> <neu.md …> [--abschnitt <Überschrift>] [--bericht <datei>] [--bericht-alt <datei>]
  tools/kuerzungsprobe.py --ganz <text.md> [--bericht <datei> …]

Erste Form: jeder Satz der alten Fassung mit einem einschränkenden Wort (not, only, but, except, no, unless, although,
however …), dessen Inhaltswörter in keinem Satz der neuen Fassung (und keinem Paar benachbarter Sätze) zu mindestens
70 % wiederkehren; mit --alle jeder solche Satz, auch ohne einschränkendes Wort (vor einer Kürzung um mehr als ein paar
Sätze, denn „A erreicht 64.91, B 67.78“ schränkt auch ohne ein solches Wort ein). Zahlen zählen als Inhaltswörter.
Weitere Dateien (Zusatzmaterial) machen einen Treffer nicht ungültig, sie werden nur genannt („steht in …“): Wer nur
den Artikel liest, sieht die Einschränkung dort nicht.
Zweite Form: jeder Satz der neuen Dateien, der so nicht in der alten steht und only, never, no, none, every, all, always, any,
whatever oder cannot enthält (die letzten drei seit L#142: „gains by any statement that gets it served“ war falsch und stand elf Tage). Er braucht eine Zählung aus einem Skript, bei „only“ auch die des Falls, den er ausschließt.
Dritte Form (L#117): wie die zweite, aber jeder solche Satz des Texts, auch ein alter. „The five never ran without reasoning“
stand vier Tage im Entwurf, weil er älter war als die zweite Form. tools/entwurf-pdf.sh ruft sie vor jedem PDF.
--bericht darf mehrmals stehen. --abschnitt nimmt aus der alten Fassung (Form 1) oder der ersten neuen Datei (Form 2) nur den Abschnitt mit dieser
Überschrift, bis zur nächsten gleicher oder höherer Stufe. Tabellen, Überschriften und Literaturliste zählen nicht.

Form 2 und 3 listen auch Sätze, die Modelle zählen („six of the eight“), denn dieselben Daten geben nach Punkten sechs
und nach Intervallen drei (L#124).

Form 2 listet auch neue Sätze mit einem Größenwort (little, small, cheap, once, less than, far …) ohne Ziffer (L#137): Beim
Kürzen wurde aus „3.19 der 3.76 Punkte“ ein „would lose little“, und weder die Zahlenprobe noch „no, all, every“ sah es.
Mit --bericht-alt (dem Bericht zur alten Fassung) lehnt Form 2 eine Antwort ab, die wortgleich schon dort bei einem anderen
Satz stand, und druckt sie neben den neuen Satz (L#136: „none of these changes … above 75.0 %“ war zum zweiten Mal falsch,
seine übernommene Antwort nahm den Fall, der es falsch machte, ausdrücklich aus). Wer Satz und Antwort nebeneinander gelesen
hat, ergänzt „neu geprüft: <was nachgesehen ist>“.

Jeder Treffer trägt eine Kennung (K-xxxxxx aus seinem Wortlaut). Der Bericht zum Text nennt sie in einer Zeile mit
höchstens 5 Kennungen. Was in der Zeile stehen muss, hängt vom Satz ab:
  Form 1, Satz mit einschränkendem Wort   „trägt: …“ (der Satz oder Abschnitt des Artikels, der die Einschränkung noch
      trägt) oder „entbehrlich: …“ (warum der Artikel sie nicht braucht). „Steht im Zusatzmaterial“ allein reicht nicht:
      Am 23.12. waren 72 solche Sätze mit einer Zeile für 115 Kennungen beantwortet (L#122).
  Form 1 mit --alle, Satz ohne ein solches Wort   irgendeine Antwort, auch in einer längeren Zeile.
  Form 2 und 3, Satz mit only, never, no …   „Umfang: …“, also worüber der Satz spricht und worüber gezählt ist, oder
      warum er keine Zählung ist. „No arm brings any of the eight above 75.0 %“ war mit „Tabellen 6 und 7“ und
      „unverändert“ beantwortet; eine dritte Tabelle zeigte 77.9 % (L#123).
      Nennt der Umfang eine Zahl von Modellen („fünf Modelle“) und spricht der Satz von Modellen oder „others“, ohne eine
      Zahl zu nennen, wird die Antwort abgelehnt (L#131: „Other models state the truth in almost every answer“ galt für
      fünf von dreizehn). Ist die Zahl im Satz nicht nötig: „Zahl im Satz entbehrlich: <Grund>“.
      Sagt ein solcher Satz, welche Meldung die beste ist oder gewinnt (best answer, better off, gains by …), braucht er dazu
      „Gegenbeispiel gesucht: <Skript und Zahl der Fälle, die das Gegenteil hätten zeigen können>“ (in auction
      agents/gegenbeispiele.py) oder „keine Regel: <Grund>“, wenn er von etwas anderem spricht (L#142).
  Form 2 und 3, Satz mit zwei gleichen Zahlen von Modellen („six of the eight …, but with six“)   „dieselben: <Skript>“, „nicht
      dieselben: <Skript>“ oder „keine Modelle: <Grund>“; sind es nicht dieselben, muss der Satz „not the“ enthalten (L#147).
  Form 2 und 3, Satz mit „<Zahl> of the eight“   „Zählweise: …“, also Skript und ob nach Punkten, Intervallen oder anders
      (L#124). Ein Satz mit beidem braucht beides.
  Form 2, Satz mit Größenwort ohne Ziffer   „Maß: <Zahl und woher>“ oder „kein Maß nötig: <Grund>“ (L#137). Ist die Größe nicht
      gemessen, wird der Satz geändert, nicht die Antwort.

Exit 0: kein Treffer, oder jeder hat im Bericht eine Antwort dieser Form. Exit 1: Treffer ohne Antwort. Exit 2:
falscher Aufruf oder Abschnitt nicht gefunden. Grenze: Das Werkzeug vergleicht Wörter, nicht Bedeutung. Ein Satz, der
mit denselben Wörtern das Gegenteil sagt, fällt nicht auf.
"""
import hashlib
import re
import sys
from pathlib import Path

EINSCHRAENKUNG = r"\b(not|no|nor|neither|none|never|only|but|except|unless|although|though|however|without|cannot|whether|less|fewer|merely|alone)\b|n't\b"
ALLAUSSAGE = r"\b(only|never|no|none|every|all|always|any|whatever|cannot)\b"
REGELSATZ = r"\b(best (?:answers?|statements?|choice)|better off|dominant|gains? (?:by|against)|never gains?|leaves? (?:it|a buyer|the buyer) with more)\b"
MODELLZAHL = r"\b(\d+|one|two|three|four|five|six|seven|half|most|some|both) of (the|those|these) (other )?(three|four|five|six|seven|eight|\d+)\b"
GROESSE = r"\b(little|small|cheap(?:ly)?|costly|expensive|far|much|slightly|strongly|hardly|barely|roughly|once|negligible|substantial(?:ly)?|considerabl[ey]|less than|more than|similar|close to|about as)\b"
KEINE_GROESSE = r"\b(?:small|large)(?:er)? (?:rounds?|cases?|ones|models?)\b|\b(?:Sections?|Tables?|Figures?|Box|Appendix) [\w.]+|\b(?:so|as) far as\b|\bat once\b"
ZAHLWORT = r"(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen)"
VON_MODELLEN = r"\b(models?|others?|agents)\b"
ZAHL_DE = r"(?:\d+|einem?|eines|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|dreizehn)"
UMFANG_ZAHL = rf"\b{ZAHL_DE}\b(?: (?:von|der) \w+)?(?: \w+)? Modelle?[ns]?\b|\bdie {ZAHL_DE}\b"
WORTZAHL = r"(two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen)"
ANDERES = r"(?:other )?(?:runs?|rounds?|questions?|answers?|points?|days?|times|rules?|arms?|suppliers?|orders?|buyers?|figures?|sentences?|stages?|sections?|parts?|wordings?|configurations?|cases?)"
JE_ZEILE = 5
SCHWELLE = 0.7
FUELL = set("""a an the and or of in on at to for from by with as is are was were be been it its this that these those they
them their we our us one than then there so if when where which who whose what how has have had do does did not no nor neither
none never only but except unless although though however without cannot whether can could may might would will also more most
such same each both other into about under over between while because section table appendix""".split())


def abschnitt(text, titel):
    zeilen = text.splitlines()
    start = [i for i, z in enumerate(zeilen) if z.startswith("#") and titel in z]
    if len(start) != 1:
        return None
    stufe = len(zeilen[start[0]]) - len(zeilen[start[0]].lstrip("#"))
    ende = next((i for i in range(start[0] + 1, len(zeilen)) if re.match(r"#{1,%d} " % stufe, zeilen[i])), len(zeilen))
    return "\n".join(zeilen[start[0]:ende])


def saetze(text):
    text = re.sub(r"(?m)^#.*$", "\n", re.split(r"\n## References", text)[0])
    out = []
    for p in re.split(r"\n\s*\n|\n(?=[-|#>]|\d+\. )", text):
        p = p.strip()
        if not p or p.startswith(("|", "```", "---", "![")):
            continue
        p = re.sub(r"\s+", " ", re.sub(r"[*`]", "", p))
        p = re.sub(r"\b(et al|e\.g|i\.e|vs|[A-Z])\. ", "\\1.\u00a0", p)
        out += [s.strip().replace("\u00a0", " ") for s in re.split(r"(?<=[.;?!]) (?=\S)", p) if s.strip()]
    return out


def woerter(satz):
    return {re.sub(r"(ing|ed|es|s)$", "", w) if len(w) > 4 else w
            for w in re.findall(r"[a-z][a-z-]+[a-z0-9.-]*[a-z0-9]|\d[\d.,]*\d|\d", satz.lower()) if w not in FUELL}


def kennung(satz):
    return "K-" + hashlib.sha256(satz.encode()).hexdigest()[:6]


def anteil(satz, saetze_dort):
    w, z = woerter(satz), [woerter(s) for s in saetze_dort]
    return max((len(w & y) / len(w) for y in z + [a | b for a, b in zip(z, z[1:])]), default=0)


def verloren(alt, neu, weitere, alle):
    out = []
    for s in alt:
        if len(woerter(s)) < 2 or not (alle or re.search(EINSCHRAENKUNG, s, re.I)):
            continue
        best = anteil(s, neu)
        if best < SCHWELLE:
            dort = [name for name, saetze_dort in weitere if anteil(s, saetze_dort) >= SCHWELLE]
            out.append((s, f"höchstens {100 * best:.0f} % seiner Wörter in einem neuen Satz" + (", steht in " + ", ".join(dort) if dort else "")))
    return out


def groesse(satz):
    """Die Größenwörter der Satzteile (am Doppelpunkt getrennt) ohne Ziffer (L#137): „would lose little here: … 96.81 %“ hat eine Zahl,
    aber nicht für „little“; ohne die Trennung blieb gerade dieser Satz ungenannt."""
    return [x.lower() for teil in re.sub(KEINE_GROESSE, " ", satz, flags=re.I).split(": ") if not re.search(r"\d", teil)
            for x in re.findall(GROESSE, teil, re.I)]


def doppelt(satz):
    """Zahlwörter, die zweimal für Modelle stehen könnten (L#147): ohne die Gesamtheit („of the eight“) und ohne Zahlen vor runs, rules …"""
    rest = re.sub(rf"\b{WORTZAHL}(?= {ANDERES}\b)", " ", satz, flags=re.I)
    rest, gesamt = re.subn(rf"\bof (?:(?:the|our|these|those) )?(?:other )?{WORTZAHL}\b", " ", rest, flags=re.I)
    zahlen = [z.lower() for z in re.findall(rf"\b{WORTZAHL}\b", rest, re.I)]
    return sorted({z for z in zahlen if zahlen.count(z) > 1}) if gesamt or re.search(r"\bmodels?\b", satz, re.I) else []


def regelsatz(satz):
    return bool(re.search(ALLAUSSAGE, satz, re.I) and re.search(REGELSATZ, satz, re.I))


def rumpf(zeile):
    """Eine Antwort ohne Kennungen und Zitate des Satzes, zum Vergleich zweier Berichte (L#136)."""
    return re.sub(r"\s+", " ", re.sub(r"\(„[^“]*“\)", "", re.sub(r"K-[0-9a-f]{6}", "", zeile))).lstrip(" -,;:").strip()


def allaussagen(alt, neu, mass=False):
    bekannt = set(alt)
    return [(s, ", ".join(sorted({x.lower() for x in re.findall(ALLAUSSAGE, s, re.I)}
                                 | {m.group(0).lower() for m in re.finditer(MODELLZAHL, s, re.I)}
                                 | {f"zweimal {z}" for z in doppelt(s)}
                                 | (set(groesse(s)) if mass else set())))) for s in neu
            if s not in bekannt and (re.search(ALLAUSSAGE + "|" + MODELLZAHL, s, re.I) or doppelt(s) or mass and groesse(s))]


def verlangt(satz, form2, mass=False):
    """Je Eintrag eine Menge von Wörtern, von denen eines in der Zeile stehen muss."""
    if not form2:
        return [("trägt:", "entbehrlich:")] if re.search(EINSCHRAENKUNG, satz, re.I) else []
    return [(w,) for w, muster in (("Umfang:", ALLAUSSAGE), ("Zählweise:", MODELLZAHL)) if re.search(muster, satz, re.I)] \
        + ([("Gegenbeispiel gesucht:", "keine Regel:")] if regelsatz(satz) else []) \
        + ([("dieselben:", "keine Modelle:")] if doppelt(satz) else []) \
        + ([("Maß:", "kein Maß nötig:")] if mass and groesse(satz) else [])


def fehlt(satz, zeilen, form2, mass=False, alte=frozenset()):
    """None, wenn eine Zeile des Berichts den Satz beantwortet; sonst, woran es liegt."""
    k, soll = kennung(satz), verlangt(satz, form2, mass)
    da = [z for z in zeilen if k in z]
    if not da:
        return "keine Antwort"
    gleich = [r for z in da if (r := rumpf(z)) in alte]
    if gleich and len(gleich) == len(da):
        return f"wortgleich die Antwort zu einem anderen Satz der alten Fassung, „neu geprüft: …“ fehlt; sie lautet: {gleich[0]}\n     "
    if not soll:
        return None
    kurz = [z for z in da if len(set(re.findall(r"K-[0-9a-f]{6}", z))) <= JE_ZEILE]
    if not kurz:
        return f"nur Sammelantwort für mehr als {JE_ZEILE} Kennungen"
    umfang = [m.group(1) for z in kurz if (m := re.search(r"Umfang:(.*?)(?=Zählweise:|$)", z))]
    if form2 and umfang and re.search(VON_MODELLEN, satz, re.I) and not re.search(rf"\b{ZAHLWORT}\b", satz, re.I) \
            and all(re.search(UMFANG_ZAHL, u, re.I) for u in umfang) and not any("Zahl im Satz entbehrlich: " in z for z in kurz):
        return "der Umfang nennt eine Zahl von Modellen, der Satz nicht"
    if form2 and doppelt(satz) and any("nicht dieselben:" in z for z in kurz) and not re.search(r"\bnot the\b", satz, re.I):
        return "nicht dieselben Modelle, und der Satz sagt es nicht („not the same …“)"
    if mass and groesse(satz) and (m := [z for z in kurz if "Maß:" in z]) and not any(re.search(r"(?<!kein )Maß:[^„]*\d", z) for z in m):
        return "„Maß:“ ohne Zahl"
    offen = [" oder ".join(w) for w in soll if not any(x in z for z in kurz for x in w)]
    return "Antwort ohne „" + "“ und „".join(offen) + "“" if offen else None


def main(argv):
    werte, pfade, form2, ganz, alle, i, berichte, frueher = {}, [], False, False, False, 0, [], []
    while i < len(argv):
        if argv[i] == "--neu":
            form2 = True
        elif argv[i] == "--ganz":
            form2 = ganz = True
        elif argv[i] == "--alle":
            alle = True
        elif argv[i] in ("--abschnitt", "--bericht", "--bericht-alt") and i + 1 < len(argv):
            if argv[i] == "--bericht":
                berichte.append(argv[i + 1])
            elif argv[i] == "--bericht-alt":
                frueher.append(argv[i + 1])
            else:
                werte[argv[i]] = argv[i + 1]
            i += 1
        else:
            pfade.append(argv[i])
        i += 1
    if (len(pfade) != 1 if ganz else len(pfade) < 2) or not all(Path(p).is_file() for p in pfade + berichte + frueher) or frueher and (ganz or not form2):
        print(__doc__, file=sys.stderr)
        return 2
    texte = ([""] if ganz else []) + [Path(p).read_text() for p in pfade]
    if "--abschnitt" in werte:
        k = 1 if form2 else 0
        texte[k] = abschnitt(texte[k], werte["--abschnitt"])
        if texte[k] is None:
            print(f"kuerzungsprobe: „{werte['--abschnitt']}“ steht nicht genau einmal als Überschrift in {pfade[k]}", file=sys.stderr)
            return 2
    alt, *neu = [saetze(t) for t in texte]
    treffer = allaussagen(alt, [s for t in neu for s in t], not ganz) if form2 \
        else verloren(alt, neu[0], [(Path(p).name, t) for p, t in zip(pfade[2:], neu[1:])], alle)
    zeilen = [z for b in berichte for z in Path(b).read_text().splitlines()]
    alte = {rumpf(z) for b in frueher for z in Path(b).read_text().splitlines() if re.search(r"K-[0-9a-f]{6}", z)}
    offen = [(s, g, f) for s, g in treffer if (f := fehlt(s, zeilen, form2, form2 and not ganz, alte))]
    was = ("" if ganz else "neue ") + "Sätze mit only, never, no, none, every, all, always, any, whatever oder cannot oder einer Zahl von Modellen" + ("" if ganz else " oder einem Größenwort ohne Zahl") if form2 else ("Sätze" if alle else "Einschränkungen") + " der alten Fassung ohne ähnlichen Satz in der neuen"
    print(f"kuerzungsprobe: {len(treffer)} {was}, {len(offen)} ohne Antwort im Bericht")
    for s, g, f in offen:
        print(f"  {kennung(s)} ({g}{'; ' + f if f != 'keine Antwort' else ''}): {s}")
    return 1 if offen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
