#!/usr/bin/env python3
"""Handbeispiel zu gliederung-paper2.md: wer zahlt, wenn ein Anbieter seinen festen Teil zu hoch nennt?

n Auftraggeber mit je einem Lauf im Wert v; der erste Lauf beim selben Anbieter kostet p, jeder weitere p - f.
Der Anbieter nennt p + d und f + d (nur der erste Lauf wird teurer). Auftraggeber zahlen nach der Pivot-Regel.
Gerechnet durch Aufzählen aller Zuteilungen, ohne den Löser; die Fälle mit d = 0 sind die aus
gegenpruefung-jaamas-steuer.md (dort am Löser: Zahlung 60, Saldo -40). Aufruf ohne Argumente; Exit 1 bei Abweichung.
"""
from itertools import product

N, V, P, F = 3, 1000, 100, 40


def kosten(k, d):
    return 0 if k == 0 else (P + d) + (k - 1) * (P - F)


def beste(kaeufer, anbieter):
    """Größter Überschuss nach den genannten Kosten: (Wert, Zuteilung je Käufer: None oder Name des Anbieters)."""
    best = (0, dict.fromkeys(kaeufer))
    for z in product([None, *sorted(anbieter)], repeat=len(kaeufer)):
        w = V * sum(a is not None for a in z) - sum(kosten(z.count(a), d) for a, d in anbieter.items())
        if w > best[0]:
            best = (w, dict(zip(kaeufer, z)))
    return best


def abrechnung(anbieter, regel):
    """regel: 'genannt' = Anbieter erhalten die genannten Kosten, 'pivot' = dazu ihren Beitrag zum Überschuss."""
    kaeufer = list(range(N))
    w, z = beste(kaeufer, anbieter)
    von_kaeufern = sum(V * (z[b] is not None) - (w - beste([k for k in kaeufer if k != b], anbieter)[0]) for b in kaeufer)
    an = {}
    for a, d in anbieter.items():
        an[a] = kosten(sum(x == a for x in z.values()), d)
        if regel == "pivot":
            an[a] += w - beste(kaeufer, {k: x for k, x in anbieter.items() if k != a})[0]
    a_menge = sum(x == "A" for x in z.values())
    return von_kaeufern, sum(an.values()), sum(an.values()) - von_kaeufern, an["A"] - kosten(a_menge, 0)


print(f"n={N}, v={V}, p={P}, f={F}; Anbieter A nennt den ersten Lauf um d teurer, B (wenn da) nennt die Wahrheit")
print("| Anbieter | Regel für Anbieter | d | Auftraggeber zahlen | Anbieter erhalten | Geld von außen | Gewinn von A |")
print("|---|---|---|---|---|---|---|")
erg = {}
for namen, regel, ds in (("A", "genannt", (0, 100, 500, 1840, 1841, 2000)), ("AB", "genannt", (0, 1, 100)),
                         ("A", "pivot", (0, 100)), ("AB", "pivot", (0, 100))):
    for d in ds:
        r = erg[namen, regel, d] = abrechnung({n: d if n == "A" else 0 for n in namen}, regel)
        print(f"| {' und '.join(namen)} | {regel} | {d} | " + " | ".join(map(str, r)) + " |")
assert erg["A", "genannt", 0] == (180, 220, 40, 0), "d = 0 muss Zahlungen von je 60 und 40 von außen geben"
assert erg["A", "pivot", 0][3] == erg["A", "pivot", 100][3], "unter der Pivot-Regel darf Übertreiben A nichts bringen"
