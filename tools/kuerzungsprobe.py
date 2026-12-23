#!/usr/bin/env python3
"""Was beim Kürzen oder Ändern eines englischen Texts an Einschränkungen verloren geht (L#110) und welche neuen Sätze
eine Zählung brauchen (L#112).

  tools/kuerzungsprobe.py <alt.md> <neu.md> [<weitere.md> …] [--alle] [--abschnitt <Überschrift>] [--bericht <datei>]
  tools/kuerzungsprobe.py --neu <alt.md> <neu.md …> [--abschnitt <Überschrift>] [--bericht <datei>]
  tools/kuerzungsprobe.py --ganz <text.md> [--bericht <datei> …]

Erste Form: jeder Satz der alten Fassung mit einem einschränkenden Wort (not, only, but, except, no, unless, although,
however …), dessen Inhaltswörter in keinem Satz der neuen Fassung (und keinem Paar benachbarter Sätze) zu mindestens
70 % wiederkehren; mit --alle jeder solche Satz, auch ohne einschränkendes Wort (vor einer Kürzung um mehr als ein paar
Sätze, denn „A erreicht 64.91, B 67.78“ schränkt auch ohne ein solches Wort ein). Zahlen zählen als Inhaltswörter.
Weitere Dateien (Zusatzmaterial) machen einen Treffer nicht ungültig, sie werden nur genannt („steht in …“): Wer nur
den Artikel liest, sieht die Einschränkung dort nicht.
Zweite Form: jeder Satz der neuen Dateien, der so nicht in der alten steht und only, never, no, none, every, all oder
always enthält. Er braucht eine Zählung aus einem Skript, bei „only“ auch die des Falls, den er ausschließt.
Dritte Form (L#117): wie die zweite, aber jeder solche Satz des Texts, auch ein alter. „The five never ran without reasoning“
stand vier Tage im Entwurf, weil er älter war als die zweite Form. tools/entwurf-pdf.sh ruft sie vor jedem PDF.
--bericht darf mehrmals stehen. --abschnitt nimmt aus der alten Fassung (Form 1) oder der ersten neuen Datei (Form 2) nur den Abschnitt mit dieser
Überschrift, bis zur nächsten gleicher oder höherer Stufe. Tabellen, Überschriften und Literaturliste zählen nicht.

Jeder Treffer trägt eine Kennung (K-xxxxxx aus seinem Wortlaut). Der Bericht zum Text nennt sie mit einem Satz:
ergänzt, mit Grund gestrichen, steht anders da, oder das Skript mit der Zählung.

Exit 0: kein Treffer, oder jede Kennung steht in der Datei von --bericht. Exit 1: Treffer ohne Antwort. Exit 2:
falscher Aufruf oder Abschnitt nicht gefunden. Grenze: Das Werkzeug vergleicht Wörter, nicht Bedeutung. Ein Satz, der
mit denselben Wörtern das Gegenteil sagt, fällt nicht auf.
"""
import hashlib
import re
import sys
from pathlib import Path

EINSCHRAENKUNG = r"\b(not|no|nor|neither|none|never|only|but|except|unless|although|though|however|without|cannot|whether|less|fewer|merely|alone)\b|n't\b"
ALLAUSSAGE = r"\b(only|never|no|none|every|all|always)\b"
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


def allaussagen(alt, neu):
    bekannt = set(alt)
    return [(s, ", ".join(sorted({x.lower() for x in re.findall(ALLAUSSAGE, s, re.I)}))) for s in neu
            if s not in bekannt and re.search(ALLAUSSAGE, s, re.I)]


def main(argv):
    werte, pfade, form2, ganz, alle, i, berichte = {}, [], False, False, False, 0, []
    while i < len(argv):
        if argv[i] == "--neu":
            form2 = True
        elif argv[i] == "--ganz":
            form2 = ganz = True
        elif argv[i] == "--alle":
            alle = True
        elif argv[i] in ("--abschnitt", "--bericht") and i + 1 < len(argv):
            if argv[i] == "--bericht":
                berichte.append(argv[i + 1])
            else:
                werte[argv[i]] = argv[i + 1]
            i += 1
        else:
            pfade.append(argv[i])
        i += 1
    if (len(pfade) != 1 if ganz else len(pfade) < 2) or not all(Path(p).is_file() for p in pfade + berichte):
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
    treffer = allaussagen(alt, [s for t in neu for s in t]) if form2 \
        else verloren(alt, neu[0], [(Path(p).name, t) for p, t in zip(pfade[2:], neu[1:])], alle)
    bericht = "\n".join(Path(b).read_text() for b in berichte)
    offen = [(s, g) for s, g in treffer if kennung(s) not in bericht]
    was = ("" if ganz else "neue ") + "Sätze mit only, never, no, none, every, all oder always" if form2 else ("Sätze" if alle else "Einschränkungen") + " der alten Fassung ohne ähnlichen Satz in der neuen"
    print(f"kuerzungsprobe: {len(treffer)} {was}, {len(offen)} ohne Antwort im Bericht")
    for s, g in offen:
        print(f"  {kennung(s)} ({g}): {s}")
    return 1 if offen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
