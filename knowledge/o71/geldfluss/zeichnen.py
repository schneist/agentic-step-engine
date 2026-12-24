#!/usr/bin/env python3
"""Zeichnet aus runden.jsonl, wohin der Wert aller Aufträge geht (zwei Regeln nebeneinander), und druckt die Tabelle dazu.

    zeichnen.py OUT.svg [MODELL]     Vorgabe opus

Anteile am wahren Wert aller Aufträge, über alle Runden summiert. Prüft: Die fünf Teile geben zusammen den ganzen Wert;
beide gezeichneten Regeln haben dieselben Runden. Ein negativer Teil lässt sich nicht zeichnen: Exit 1.
"""
import json, sys
from collections import defaultdict
from pathlib import Path

RULES = [("pivot", "Pivot rule"), ("pay-as-bid", "Pay-as-bid")]
PARTS = [("buyers", "Buyers keep", "#257de0"), ("exchange", "Exchange keeps", "#e8722c"), ("suppliers", "Suppliers get", "#8a8a8a"),
         ("time", "Lost to time", "#b9b9b9"), ("undone", "Orders not done", "#dedede")]
INK, MUTED = "#191919", "#555555"

def teile(zeilen):
    s = {k: sum(z[k] for z in zeilen) for k in ("all", "done", "time", "suppliers", "paid", "buyers", "surplus", "optimum")}
    t = {"buyers": s["buyers"], "exchange": s["paid"] - s["suppliers"], "suppliers": s["suppliers"], "time": s["time"], "undone": s["all"] - s["done"]}
    assert sum(t.values()) == s["all"], ("the parts add up to the worth of all orders", t, s["all"])
    return {k: 100 * v / s["all"] for k, v in t.items()}, 100 * s["surplus"] / s["optimum"]

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    modell = sys.argv[2] if len(sys.argv) == 3 else "opus"
    je = defaultdict(list)
    for z in map(json.loads, (Path(__file__).parent / "runden.jsonl").read_text().splitlines()):
        je[z["model"], z["rule"]].append(z)
    print("| model | rule | rounds | " + " | ".join(n.lower() for _, n, _ in PARTS) + " | surplus, % of optimum |\n|---|---|---|" + "---|" * 6)
    for (m, r), zs in je.items():
        t, u = teile(zs)
        print(f"| {m} | {r} | {len(zs)} | " + " | ".join(f"{t[k]:.2f}" for k, _, _ in PARTS) + f" | {u:.2f} |")
    print("\n| model | rounds valid under both | pay-as-bid less pivot, points: buyers | exchange | buyers keep less in | exchange keeps more in |\n|---|---|---|---|---|---|")
    for m in dict.fromkeys(m for m, _ in je):
        p, b = ({z["round"]: z for z in je[m, r]} for r, _ in RULES)
        beide = sorted(p.keys() & b.keys()); alle = sum(p[i]["all"] for i in beide)
        kauf = [b[i]["buyers"] - p[i]["buyers"] for i in beide]
        boerse = [b[i]["paid"] - b[i]["suppliers"] - p[i]["paid"] + p[i]["suppliers"] for i in beide]
        print(f"| {m} | {len(beide)} | {100 * sum(kauf) / alle:+.2f} | {100 * sum(boerse) / alle:+.2f} | {sum(x < 0 for x in kauf)} | {sum(x > 0 for x in boerse)} |")
    runden = [{z["round"] for z in je[modell, r]} for r, _ in RULES]
    if runden[0] != runden[1]:
        sys.exit(f"geldfluss: {modell} has different rounds under the two rules")
    H, TOP, GAP, o = 330, 76, 16, []
    def text(x, y, s, size=17, fill=INK, bold=False):
        o.append(f'<text x="{x}" y="{y:.1f}" font-size="{size}" fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    for i, (r, titel) in enumerate(RULES):
        t, u = teile(je[modell, r])
        if min(t.values()) < 0:
            sys.exit(f"geldfluss: a part of {modell} under {r} is below zero: {t}")
        x0 = 20 + 490 * i; x1 = x0 + 200; y0 = TOP + 2 * GAP; y1 = TOP
        text(x0, 26, titel, 20, INK, True); text(x0, 50, f"surplus reached: {u:.1f} % of the optimum", 17, MUTED)
        for k, name, farbe in PARTS:
            h = H * t[k] / 100; m = (x0 + 14 + x1) / 2
            o.append(f'<path d="M{x0 + 14} {y0:.2f} C{m} {y0:.2f} {m} {y1:.2f} {x1} {y1:.2f} L{x1} {y1 + h:.2f} C{m} {y1 + h:.2f} {m} {y0 + h:.2f} {x0 + 14} {y0 + h:.2f} Z" fill="{farbe}" fill-opacity="0.45"/>')
            o.append(f'<rect x="{x1}" y="{y1:.2f}" width="12" height="{h:.2f}" fill="{farbe}"/>')
            fett = k in ("buyers", "exchange")
            text(x1 + 20, y1 + h / 2 + 6, f"{name} {t[k]:.1f}", 17, INK, fett)
            y0 += h; y1 += h + GAP
        o.append(f'<rect x="{x0}" y="{TOP + 2 * GAP}" width="14" height="{H}" fill="{INK}"/>')
        text(x0, TOP + H + 4 * GAP + 22, "True worth of all orders = 100", 17, MUTED)
    Path(sys.argv[1]).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="510" viewBox="0 0 980 510" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="Where the worth of all orders goes under the pivot rule and under pay-as-bid, {modell}">\n<rect width="980" height="510" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")

main()
