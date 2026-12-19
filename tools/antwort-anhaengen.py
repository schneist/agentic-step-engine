#!/usr/bin/env python3
"""Einen Abschnitt in eine Anfragedatei einer anderen Sitzung einfügen, ohne deren Text anzutasten (L#80).

    tools/antwort-anhaengen.py <datei> <abschnitt.md> [--platzhalter "<ganze zeile>"]

Ohne --platzhalter wird der Abschnitt ans Ende der Datei gehängt (eine Leerzeile davor). Mit --platzhalter wird eine
Zeile ersetzt, die als ganze Zeile genau einmal vorkommt (etwa „(von der ase-Cloud-Sitzung)“ unter „## Antwort“).
Danach prüft das Werkzeug, dass jede Zeile des bisherigen Textes außer dem Platzhalter unverändert und in derselben
Reihenfolge dasteht und nur eingefügt wurde; sonst schreibt es nichts. Anlass: Am 17.12. setzte ein Skript die Antwort
an Harrysole beim ersten Vorkommen von „## Antwort“ ein, das in Harrysoles eigenem Satz stand; Satzende und Überschrift
gingen verloren (`c8e2bed`, berichtigt in `aa7c918`).
Exit 0: geschrieben; 1: abgelehnt (Grund auf stderr); 2: falscher Aufruf.
"""
import difflib
import sys
from pathlib import Path


def einfuegen(alt, abschnitt, platzhalter=None):
    if platzhalter is None:
        return alt.rstrip("\n") + "\n\n" + abschnitt.strip("\n") + "\n", None
    zeilen = alt.split("\n")
    treffer = [i for i, z in enumerate(zeilen) if z == platzhalter]
    if len(treffer) != 1:
        return None, f"Platzhalter steht {len(treffer)}-mal als ganze Zeile da, nicht genau einmal"
    i = treffer[0]
    return "\n".join(zeilen[:i] + abschnitt.strip("\n").split("\n") + zeilen[i + 1:]), None


def unveraendert(alt, neu, platzhalter=None):
    a, b = alt.split("\n"), neu.split("\n")
    weg = []
    for tag, i1, i2, _, _ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag in ("replace", "delete"):
            weg += a[i1:i2]
    weg = [z for z in weg if z.strip() and z != platzhalter]
    return weg


def main(argv):
    platzhalter = None
    if "--platzhalter" in argv:
        i = argv.index("--platzhalter")
        if i + 1 >= len(argv):
            print(__doc__, file=sys.stderr)
            return 2
        platzhalter = argv[i + 1]
        argv = argv[:i] + argv[i + 2:]
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    datei, abschnitt = Path(argv[0]), Path(argv[1]).read_text()
    alt = datei.read_text()
    neu, fehler = einfuegen(alt, abschnitt, platzhalter)
    if fehler:
        print(f"antwort-anhaengen: {fehler}; nichts geschrieben", file=sys.stderr)
        return 1
    weg = unveraendert(alt, neu, platzhalter)
    if weg:
        print(f"antwort-anhaengen: {len(weg)} Zeilen des bisherigen Textes würden sich ändern, erste: {weg[0]!r}; nichts geschrieben",
              file=sys.stderr)
        return 1
    datei.write_text(neu)
    print(f"antwort-anhaengen: {datei} um {len(neu.split(chr(10))) - len(alt.split(chr(10)))} Zeilen ergänzt, bisheriger Text unverändert")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
