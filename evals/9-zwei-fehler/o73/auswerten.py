#!/usr/bin/env python3
"""Auswertung der Serie O#73: je Modell und Arm Läufe, abgenommen, Kosten nach Tarif, Kosten je abgenommenem Lauf,
Ablehnungen je Tor, nicht bestandene Abnahmen, Fills; dazu je Modell die Paare (Lauf i beider Arme): in wie vielen
der zweite Arm billiger war, mit exaktem Vorzeichentest, zweiseitig.
    auswerten.py <serie-verzeichnis> [<arm-ohne> <arm-mit>]     Vorgabe: heute gemeinsam (M#66); D#116: heute sitzung
Liest kosten.tsv (serie.sh) und je Lauf run.json und summary.json. Reihenfolge der Modelle und Arme aus Listen (L#27)."""
import json, sys
from math import comb
from pathlib import Path

MODELLE = ["haiku", "sonnet", "opus"]
ARME = ["heute", "gemeinsam"]

def vorzeichentest(k, n):
    """Zweiseitig, exakt: P(X <= min(k, n-k)) * 2 unter Bin(n, 1/2), höchstens 1."""
    if n == 0:
        return 1.0
    m = min(k, n - k)
    return min(1.0, 2 * sum(comb(n, j) for j in range(m + 1)) / 2 ** n)

def main(d, ARME):
    kosten = {}
    for l in open(d / "kosten.tsv"):
        if l.strip():
            f = l.rstrip("\n").split("\t")
            kosten[f[0]] = float(f[1])
    print("| Modell | Arm | Läufe | abgenommen | Kosten zusammen (USD) | je Lauf | je abgenommenem Lauf | Tor 1 | Tor 2 | Abnahme nicht bestanden | Fills |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    paare = {}
    for m in MODELLE:
        for a in ARME:
            laeufe = sorted((int(k.rsplit("-", 1)[1]), v) for k, v in kosten.items() if k.startswith(f"{m}-{a}-"))
            ok = t1 = t2 = vf = fills = 0
            for i, _ in laeufe:
                r = json.load(open(d / f"{m}-{a}" / f"lauf-{i}" / "run-1" / "run.json"))
                s = json.load(open(d / f"{m}-{a}" / f"lauf-{i}" / "run-1" / "summary.json"))
                ok += r["check"] == "ok"
                t1 += s["gate1Rejections"]; t2 += s["gate2Rejections"]; vf += s["verifyFailures"]; fills += s["fillCalls"]
            summe = sum(v for _, v in laeufe)
            n = len(laeufe)
            je_ok = f"{summe / ok:.4f}" if ok else "–"
            print(f"| {m} | {a} | {n} | {ok} | {summe:.4f} | {summe / n:.4f} | {je_ok} | {t1} | {t2} | {vf} | {fills} |" if n else f"| {m} | {a} | 0 | – | – | – | – | – | – | – | – |")
            paare[(m, a)] = dict(laeufe)
    print()
    for m in MODELLE:
        h, g = paare[(m, ARME[0])], paare[(m, ARME[1])]
        gemeinsame = sorted(set(h) & set(g))
        billiger = sum(g[i] < h[i] for i in gemeinsame)
        gleich = sum(g[i] == h[i] for i in gemeinsame)
        n = len(gemeinsame) - gleich
        sh, sg = sum(h[i] for i in gemeinsame), sum(g[i] for i in gemeinsame)
        ersparnis = f"{100 * (sh - sg) / sh:.1f} %" if sh else "–"
        print(f"{m}: Paare {len(gemeinsame)}, {ARME[1]} billiger in {billiger}, gleich {gleich}, Vorzeichentest p = {vorzeichentest(billiger, n):.4f}; "
              f"Kosten der Paare {ARME[0]} {sh:.4f}, {ARME[1]} {sg:.4f} USD, Ersparnis {ersparnis}")

if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        sys.exit(__doc__)
    main(Path(sys.argv[1]), sys.argv[2:4] if len(sys.argv) == 4 else ARME)
