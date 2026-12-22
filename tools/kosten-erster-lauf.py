#!/usr/bin/env python3
"""Kosten je Arm getrennt nach Lauf 1 je Gruppe und den späteren Läufen (L#102).

    tools/kosten-erster-lauf.py [--basis ARM] [--muster REGEX] <kosten.tsv> [...]

Liest Zeilen <Name>TAB<USD>. Der Name heißt <Gruppe>-<Arm>-<Nummer>, etwa R-B-1 (Variante R, Arm B, Lauf 1) oder
haiku-heute-3; ein anderer Aufbau mit --muster und den Gruppen gruppe, arm, nr. Druckt je Arm Mittel, kleinsten und
größten Betrag für Lauf 1 und für die späteren, und je Arm das Verhältnis zu --basis (Vorgabe: der erste Arm nach Namen),
für Lauf 1 und über alle Läufe. Laufen die beiden um mehr als ein Zehntel auseinander, sagt es das: Dann gilt ein
Kostenverhältnis nur mit der Angabe, für welchen Lauf.
Anlass: Ein Arm mit festem Text liest ihn ab Lauf 2 aus dem Cache, ein Einsatz mit einem Lauf je Fassung nie; im Replay an
ducktest wurden aus 2.83 für die Serie 1.17 für Lauf 1.
Lauf 1 ist nur dann ein Lauf ohne Cache, wenn die Gruppe davor nicht lief, auch nicht als Probe (L#65); das prüft es nicht.
Exit 0; 1: kein Lauf 1 für einen Arm, oder ein Name doppelt mit anderem Betrag; 2: falscher Aufruf oder unlesbare Zeile.
"""
import re
import statistics as st
import sys
from pathlib import Path


def main(argv):
    args, wahl = list(argv), {"--basis": None, "--muster": r"(?P<gruppe>.+)-(?P<arm>[^-]+)-(?P<nr>\d+)"}
    for name in wahl:
        if name in args:
            i = args.index(name)
            if i + 1 >= len(args):
                print(__doc__, file=sys.stderr)
                return 2
            wahl[name] = args[i + 1]
            del args[i:i + 2]
    if not args or not all(Path(a).is_file() for a in args):
        print(__doc__, file=sys.stderr)
        return 2
    laeufe = {}
    for a in args:
        for zeile in Path(a).read_text().splitlines():
            if not zeile.strip():
                continue
            spalten = zeile.split("\t")
            m = re.fullmatch(wahl["--muster"], spalten[0])
            try:
                usd = float(spalten[1])
            except (IndexError, ValueError):
                m = None
            if not m:
                print(f"kosten-erster-lauf: Zeile nicht lesbar in {a}: {zeile!r}", file=sys.stderr)
                return 2
            schluessel = (m["gruppe"], m["arm"], int(m["nr"]))
            if laeufe.setdefault(schluessel, usd) != usd:
                print(f"kosten-erster-lauf: {spalten[0]} zweimal mit verschiedenem Betrag", file=sys.stderr)
                return 1
    arme = sorted({arm for _, arm, _ in laeufe})
    basis = wahl["--basis"] or (arme[0] if arme else None)
    if basis not in arme:
        print(f"kosten-erster-lauf: Arm {basis} kommt nicht vor (Arme: {', '.join(arme) or 'keine'})", file=sys.stderr)
        return 2
    erst, alle = {}, {}
    for arm in arme:
        eins = [u for (_, a, n), u in laeufe.items() if a == arm and n == 1]
        rest = [u for (_, a, n), u in laeufe.items() if a == arm and n > 1]
        if not eins:
            print(f"kosten-erster-lauf: Arm {arm} hat keinen Lauf 1", file=sys.stderr)
            return 1
        erst[arm], alle[arm] = st.mean(eins), st.mean(eins + rest)
        teile = [f"{was} ({len(x)}) {st.mean(x):.3f} USD ({min(x):.3f} bis {max(x):.3f})" for was, x in (("Lauf 1", eins), ("spätere", rest)) if x]
        print(f"Arm {arm}: " + "; ".join(teile))
    for arm in arme:
        if arm != basis:
            v1, va = erst[arm] / erst[basis], alle[arm] / alle[basis]
            print(f"Verhältnis {arm}/{basis}: Lauf 1 {v1:.2f}, alle Läufe {va:.2f}" + ("; nur mit Angabe des Laufs nennen" if abs(v1 / va - 1) > 0.1 else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
