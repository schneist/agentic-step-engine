#!/usr/bin/env python3
"""Hochrechnung fuer zwei weitere B-Arme (B16: Ausgaben auf 16 kB gekuerzt; BT: feste kleine Rundenzahl),
gleicher Aufbau wie die Serie: 4 Varianten x n=5 je Arm. Noch ohne Proben dieser Arme (L#20): Schranken aus der Serie.
  Obere Schranke je Lauf: teuerster B-Lauf der Serie (beide Arme nehmen B nur etwas weg).
  Untere Schranke je Lauf: billigster A-Lauf der Serie nach Tarif 8 (ein Aufruf, gekuerzte Ausgaben).
    bin/hochrechnung_extra.py tokens.tsv
"""
import statistics as st, sys
P = dict(input=4, cacheWrite=8, cacheRead=0.2, output=20)
ARTEN = ["input", "cacheWrite", "cacheRead", "output"]
z = [l.rstrip("\n").split("\t") for l in open(sys.argv[1], encoding="utf-8")][1:]
usd = lambda r: sum(int(r[2 + i]) * P[k] for i, k in enumerate(ARTEN)) / 1e6
a = [usd(r) for r in z if r[1] == "A"]
b = [float(r[7]) for r in z if r[1] == "B"]
arme, var, n = 2, 4, 5
laeufe = arme * var * n
lo, hi, mit = min(a), max(b), st.mean(b)
print(f"Serie: B je Lauf {min(b):.3f} bis {hi:.3f} USD (Mittel {mit:.3f}); A je Lauf {lo:.3f} bis {max(a):.3f} USD")
print(f"Aufbau: {arme} Arme x {var} Varianten x n={n} = {laeufe} Laeufe")
print(f"Proben vorher: {arme} (je Arm einmal auf V174, L#65), hoechstens {arme * hi:.2f} USD")
print(f"Serie: {laeufe * lo:.2f} bis {laeufe * hi:.2f} USD; wenn beide Arme so teuer wie B im Mittel: {laeufe * mit:.2f} USD")
gesamt = laeufe * hi + arme * hi
print(f"Hoechstens mit Proben: {gesamt:.2f} USD; Deckel mit 1.5 x Reserve: {1.5 * gesamt:.2f} USD")
print(f"Dauer: {laeufe // 5} Wellen zu 5 parallel; die erste Serie brauchte 5085 s fuer 8 Wellen")
