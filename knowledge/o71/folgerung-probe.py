#!/usr/bin/env python3
"""Zählt die Folgerung zu den Kontrollzahlungen (anhang-a-paper1.md, A.3) an kleinen erfundenen Fällen vollständig nach.

    python3 knowledge/o71/folgerung-probe.py

Kein Löser: Ein Fall ist eine Liste möglicher Zuschläge, je Zuschlag die erledigten Aufträge des Käufers, ihre Wartezeit
und der Überschuss der anderen S. Der Käufer hat 2 Aufträge (Wert, Wartekosten je Zeitraum). Für jede Zahlung wird jede
ganzzahlige Meldung bis zu einer Schranke gerechnet und mit der Meldung der Folgerung verglichen. Bei Gleichstand der
Räumung zählt der erste Zuschlag der Liste. Exit 1, wenn eine Meldung mehr bringt."""
import itertools, random, sys

AUFSCHLAG = 3  # steht für die 100 im Versuch
FAELLE = 150


def fall(r):
    n = r.randint(4, 7)
    zuschlaege = [((0, 0), (0, 0), r.randint(0, 12))]           # ohne den Käufer
    for _ in range(n):
        d = r.choice([(1, 0), (0, 1), (1, 1)])
        zuschlaege.append((d, tuple(r.randint(1, 2) * x for x in d), r.randint(-14, 10)))
    return zuschlaege


def wert(m, x):
    (w1, c1, w2, c2), (d, t, _) = m, x
    return d[0] * w1 - t[0] * c1 + d[1] * w2 - t[1] * c2


def nutzen(wahr, meldung, F, regel):
    x = max(F, key=lambda y: wert(meldung, y) + y[2])
    ohne = max(y[2] for y in F if y[0] == (0, 0))
    pivot = ohne - x[2]
    faktor, zuschlag = regel
    # mal 2, damit die halbe Zahlung ganzzahlig bleibt
    return 2 * wert(wahr, x) - int(2 * faktor) * pivot - 2 * zuschlag * sum(x[0])


REGELN = {  # Name: (Faktor, Zuschlag je Auftrag), Meldung der Folgerung
    "pivot": ((1, 0), lambda m: m),
    "doppelt": ((2, 0), lambda m: tuple(a // 2 for a in m)),
    "halb": ((0.5, 0), lambda m: tuple(2 * a for a in m)),
    "Aufschlag": ((1, AUFSCHLAG), lambda m: (m[0] - AUFSCHLAG, m[1], m[2] - AUFSCHLAG, m[3])),
    "Nachlass": ((1, -AUFSCHLAG), lambda m: (m[0] + AUFSCHLAG, m[1], m[2] + AUFSCHLAG, m[3])),
}


def main():
    r = random.Random(71)
    raster = list(itertools.product(range(1, 17), range(0, 5), range(1, 17), range(0, 5)))
    raster = r.sample(raster, 700)
    schlecht = {k: 0 for k in REGELN}
    wahr_reicht = {k: 0 for k in REGELN}
    for _ in range(FAELLE):
        F = fall(r)
        wahr = (r.choice([4, 6, 8, 10]), r.choice([0, 2]), r.choice([4, 6, 8, 10]), r.choice([0, 2]))
        for k, (regel, best) in REGELN.items():
            b = nutzen(wahr, best(wahr), F, regel)
            hoechst = max(nutzen(wahr, m, F, regel) for m in raster + [wahr])
            schlecht[k] += hoechst > b
            wahr_reicht[k] += nutzen(wahr, wahr, F, regel) == max(hoechst, b)
    print(f"{FAELLE} Fälle, je {len(raster) + 1} Meldungen")
    for k in REGELN:
        print(f"{k}: Meldung der Folgerung übertroffen in {schlecht[k]} Fällen; wahre Zahlen am besten in {wahr_reicht[k]}")
    if any(schlecht.values()):
        print("FOLGERUNG VERLETZT")
        return 1
    return 0


sys.exit(main())
