#!/usr/bin/env python3
"""Kosten je Lauf aus einer Auswertung (melden.json von melden.py oder melden_gross.py, auch .gz) und der Betrag, der
für einen weiteren Lauf zu nennen ist: der teuerste Lauf, nie das Mittel (L#96: das Mittel dreier Läufe, 5.557 USD,
lag unter Lauf 1 mit 6.9988 USD, weil spätere Läufe Eingaben aus dem Cache lasen; der Lauf kostete 9.15 USD).

    tools/kosten-aus-laeufen.py MELDEN_JSON [BIDDER ...] [--regel R ...] [--faktor X]

Ohne BIDDER alle. --regel beschränkt auf Regeln (rule), --faktor rechnet den Betrag für X Läufe oder einen Anteil
(etwa 0.5 für die Hälfte der Fälle). Exit 0; 2 Aufruf.
"""
import gzip
import json
import sys
from collections import defaultdict


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__, file=sys.stderr)
        return 2
    pfad, rest = argv[0], argv[1:]
    regeln, faktor, bieter = [], 1.0, []
    i = 0
    while i < len(rest):
        if rest[i] == "--regel":
            regeln.append(rest[i + 1]); i += 2
        elif rest[i] == "--faktor":
            faktor = float(rest[i + 1]); i += 2
        else:
            bieter.append(rest[i]); i += 1
    d = json.load(gzip.open(pfad) if pfad.endswith(".gz") else open(pfad))
    je = defaultdict(float)
    for r in d["rows"]:
        if (bieter and r["bidder"] not in bieter) or (regeln and r["rule"] not in regeln):
            continue
        je[r["run"]] += r.get("costUsd") or 0
    if not je:
        print("keine Zeilen", file=sys.stderr)
        return 2
    for lauf in sorted(je, key=lambda x: int(x.split("-")[1])):
        print(f"{lauf}: {je[lauf]:.4f} USD")
    teuer = max(je, key=je.get)
    print(f"Mittel {sum(je.values()) / len(je):.4f} USD (nicht nennen); teuerster Lauf {teuer} {je[teuer]:.4f} USD; "
          f"zu nennen mal {faktor:g}: {je[teuer] * faktor:.4f} USD")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
