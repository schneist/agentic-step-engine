#!/usr/bin/env python3
"""erster_lauf.py <tokens.tsv> [...]: Kosten je Arm getrennt nach Lauf 1 je Variante und Laeufen 2-5.
Anlass: Der Text an das Modell ist in Arm A je Variante in allen 5 Laeufen gleich; ab Lauf 2 liegt er im Cache
(Cache schreiben 8 USD/MTok ist der Tarif fuer 1 Stunde). Ein Pruefbericht im Gebrauch laeuft einmal je Fassung,
also wie Lauf 1. A nach Tarif 8, die anderen Arme gemessen (total_cost_usd)."""
import statistics as st, sys
P = dict(input=4, cacheWrite=8, cacheRead=0.2, output=20); ARTEN = ["input", "cacheWrite", "cacheRead", "output"]
rows = []
for t in sys.argv[1:]:
    for z in [l.rstrip("\n").split("\t") for l in open(t, encoding="utf-8")][1:]:
        tok = dict(zip(ARTEN, map(int, z[2:6])))
        usd = sum(tok[k] * P[k] for k in ARTEN) / 1e6 if z[1] == "A" else float(z[7])
        rows.append(dict(lauf=z[0], arm=z[1], nr=int(z[0].split("-")[2]), usd=usd, **tok))
erst = {}
for a in ("A", "B", "K", "T"):
    e = [r for r in rows if r["arm"] == a and r["nr"] == 1]; s = [r for r in rows if r["arm"] == a and r["nr"] > 1]
    if not e: continue
    erst[a] = st.mean(r["usd"] for r in e)
    print(f"Arm {a}: Lauf 1 ({len(e)}) {erst[a]:.3f} USD ({min(r['usd'] for r in e):.3f} bis {max(r['usd'] for r in e):.3f}), Cache lesen {st.mean(r['cacheRead'] for r in e):.0f}; "
          f"Laeufe 2-5 ({len(s)}) {st.mean(r['usd'] for r in s):.3f} USD ({min(r['usd'] for r in s):.3f} bis {max(r['usd'] for r in s):.3f}), Cache lesen {st.mean(r['cacheRead'] for r in s):.0f}")
for a in ("B", "K", "T"):
    if a in erst: print(f"Verhaeltnis Lauf 1: {a}/A {erst[a] / erst['A']:.2f}")
