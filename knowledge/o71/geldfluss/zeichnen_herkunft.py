#!/usr/bin/env python3
"""Wohin der Wert der Aufträge geht, links nach Dringlichkeit geteilt; zwei Fälle nebeneinander auf denselben Runden.

    zeichnen_herkunft.py OUT.svg regeln|wahr MODELL
      regeln  MODELL unter pivot gegen pay-as-bid
      wahr    lauter wahre Meldungen gegen die Meldungen von MODELL, beide unter pivot

Quellen: gruppen.jsonl und runden.jsonl. Wahre Meldungen: die Runden von opus unter pivot; geprüft wird, dass dort jede
Runde ihr Optimum erreicht. Druckt je Fall und Gruppe die Zahlen. Exit 1, wenn Teile nicht aufgehen oder negativ sind.
"""
import json, sys
from pathlib import Path

ORT = Path(__file__).parent
GRUPPEN = [("none", "No hurry"), ("deadline", "Deadline"), ("waiting", "Waiting costs")]
ENDEN = [("buyers", "Buyers keep", "#257de0"), ("exchange", "Exchange keeps", "#e8722c"), ("suppliers", "Suppliers get", "#8a8a8a"),
         ("time", "Lost to time", "#00a383"), ("undone", "Orders not done", "#d2d2d2")]
INK, MUTED = "#191919", "#555555"

def lies(datei):
    return {(z["model"], z["rule"], z["round"]): z for z in map(json.loads, (ORT / datei).read_text().splitlines())}

def fall(runden, gruppen, modell, regel, ids):
    r = [runden[modell, regel, i] for i in ids]; alle = sum(z["all"] for z in r); p = lambda x: 100 * x / alle
    g = {}
    for k, _ in GRUPPEN:
        z = [gruppen[modell, regel, i]["groups"].get(f"urgency:{k}", dict(all=0, done=0, time=0)) for i in ids]
        a, d, t = (sum(x[f] for x in z) for f in ("all", "done", "time"))
        g[k] = {"all": p(a), "left": p(d - t), "time": p(t), "undone": p(a - d)}
    e = {"buyers": p(sum(z["buyers"] for z in r)), "exchange": p(sum(z["paid"] - z["suppliers"] for z in r)), "suppliers": p(sum(z["suppliers"] for z in r)),
         "time": sum(x["time"] for x in g.values()), "undone": sum(x["undone"] for x in g.values())}
    if abs(sum(e.values()) - 100) > 1e-6 or abs(sum(x["left"] for x in g.values()) - e["buyers"] - e["exchange"] - e["suppliers"]) > 1e-6:
        sys.exit(f"herkunft: the parts do not add up: {modell} {regel} {e}")
    if min([*e.values(), *(v for x in g.values() for v in x.values())]) < 0:
        sys.exit(f"herkunft: a part is below zero: {modell} {regel} {e}")
    return g, e, 100 * sum(z["surplus"] for z in r) / sum(z["optimum"] for z in r)

def main():
    if len(sys.argv) != 4 or sys.argv[2] not in ("regeln", "wahr"):
        sys.exit(__doc__)
    runden, gruppen, m = lies("runden.jsonl"), lies("gruppen.jsonl"), sys.argv[3]
    ids = lambda mm, r: {i for a, b, i in runden if (a, b) == (mm, r)}
    if sys.argv[2] == "regeln":
        faelle = [(m, "pivot", "Pivot rule"), (m, "pay-as-bid", "Pay-as-bid")]
    else:
        if any(z["surplus"] != z["optimum"] for (a, b, _), z in runden.items() if (a, b) == ("opus", "pivot")):
            sys.exit("herkunft: opus under the pivot rule is not at the optimum in every round")
        faelle = [("opus", "pivot", "True statements"), (m, "pivot", f"Statements of {m}")]
    gleich = sorted(ids(*faelle[0][:2]) & ids(*faelle[1][:2]))
    print(f"{len(gleich)} rounds in both\n\n| case | orders | share of all worth | of it: not done, % | lost to time, % | left, % |\n|---|---|---|---|---|---|")
    H, TOP, GAP, o = 330, 76, 16, []
    def text(x, y, s, fill=INK, bold=False, size=17):
        o.append(f'<text x="{x}" y="{y:.1f}" font-size="{size}" fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    def band(xa, ya, xb, yb, h, farbe, op):
        c = (xa + xb) / 2
        o.append(f'<path d="M{xa} {ya:.2f} C{c} {ya:.2f} {c} {yb:.2f} {xb} {yb:.2f} L{xb} {yb + h:.2f} C{c} {yb + h:.2f} {c} {ya + h:.2f} {xa} {ya + h:.2f} Z" fill="{farbe}" fill-opacity="{op}"/>')
    for i, (mm, r, titel) in enumerate(faelle):
        g, e, u = fall(runden, gruppen, mm, r, gleich); S = lambda v: H * v / 100
        for k, name in GRUPPEN:
            x = g[k]; print(f"| {titel} | {name} | {x['all']:.1f} | {100 * x['undone'] / x['all']:.1f} | {100 * x['time'] / x['all']:.1f} | {100 * x['left'] / x['all']:.1f} |")
        print(f"| {titel} | all: " + ", ".join(f"{n.lower()} {e[k]:.1f}" for k, n, _ in ENDEN) + f"; surplus {u:.2f} % of the optimum | | | | |")
        x0 = 16 + 490 * i; xm = x0 + 152; x1 = x0 + 238
        text(x0, 26, titel, bold=True, size=20); text(x0, 50, f"surplus reached: {u:.1f} % of the optimum", MUTED)
        ziel, y = {}, TOP                                    # the ends, top to bottom
        for k, name, farbe in ENDEN:
            ziel[k] = y; o.append(f'<rect x="{x1}" y="{y:.2f}" width="12" height="{S(e[k]):.2f}" fill="{farbe}"/>')
            text(x1 + 20, y + S(e[k]) / 2 + 6, f"{name} {e[k]:.1f}", bold=k in ("buyers", "exchange", "time")); y += S(e[k]) + GAP
        pool = TOP + GAP; ym = pool; schrift = []
        lauf = dict(ziel); y = TOP + GAP
        for k, name in GRUPPEN:
            x = g[k]; o.append(f'<rect x="{x0}" y="{y:.2f}" width="14" height="{S(x["all"]):.2f}" fill="{INK}"/>')
            schrift.append((x0 + 22, y + S(x["all"]) / 2 - 3, name, x["all"])); ya = y
            band(x0 + 14, ya, xm, ym, S(x["left"]), "#7d93ab", 0.4); ym += S(x["left"]); ya += S(x["left"])
            for t, farbe, op in (("time", "#00a383", 0.6), ("undone", "#d2d2d2", 0.45)):
                band(x0 + 14, ya, x1, lauf[t], S(x[t]), farbe, op); lauf[t] += S(x[t]); ya += S(x[t])
            y += S(x["all"]) + GAP
        o.append(f'<rect x="{xm}" y="{pool:.2f}" width="8" height="{ym - pool:.2f}" fill="#5b6f86"/>'); ya = pool
        for k, _, farbe in ENDEN[:3]:
            band(xm + 8, ya, x1, ziel[k], S(e[k]), farbe, 0.45); ya += S(e[k])
        for x, yy, name, v in schrift:
            text(x, yy, name); text(x, yy + 20, f"{v:.1f}")
        text(x0, TOP + H + 4 * GAP + 24, "True worth of all orders = 100", MUTED)
    Path(sys.argv[1]).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="510" viewBox="0 0 980 510" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="Where the worth of the orders goes, by urgency: {faelle[0][2]} and {faelle[1][2]}">\n<rect width="980" height="510" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")

main()
