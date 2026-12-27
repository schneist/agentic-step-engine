#!/usr/bin/env python3
"""Wohin der Wert der Aufträge geht, links nach Dringlichkeit geteilt; zwei Fälle nebeneinander auf denselben Runden.

    zeichnen_herkunft.py OUT.svg regeln|wahr MODELL|acht
      regeln  MODELL unter pivot gegen pay-as-bid
      wahr    lauter wahre Meldungen gegen die Meldungen von MODELL, beide unter pivot; „acht“ legt die acht Modelle
              zusammen, jede Runde so oft, wie ein Modell sie in seinen 3 Läufen mit lauter gültigen Antworten hat, und druckt
              jedes einzeln (Table S25), mit 95-%-Intervallen aus 2000 Ziehungen der Runden mit Zurücklegen

Quellen: gruppen.jsonl und runden.jsonl. Wahre Meldungen: die Runden von opus unter pivot; geprüft wird, dass dort jede
Runde ihr Optimum erreicht. Bei „acht“ stehen Zahl der Runden-Läufe und Verlust je Modell so in Tabelle 3 des Entwurfs. Druckt je Fall und Gruppe die Zahlen. Exit 1, wenn Teile nicht aufgehen oder negativ sind.
"""
import json, random, re, sys
from pathlib import Path

ORT = Path(__file__).parent
GRUPPEN = [("none", "No hurry"), ("deadline", "Deadline"), ("waiting", "Waiting costs")]
ENDEN = [("buyers", "Buyers keep", "#257de0"), ("exchange", "Coordinator keeps", "#e8722c"), ("suppliers", "Suppliers get", "#8a8a8a"),
         ("time", "Lost to time", "#00a383"), ("undone", "Orders not done", "#d2d2d2")]
INK, MUTED = "#191919", "#555555"

ACHT = ["kimi-k2.5", "glm-5", "deepseek-v3.2", "qwen3-235b", "nova-pro", "mistral-large-3", "gpt-oss-120b", "gemma3-27b"]

def lies(datei):
    return {(z["model"], z["rule"], z["round"], z["run"]): z for z in map(json.loads, (ORT / datei).read_text().splitlines())}

def fall(runden, gruppen, wer):
    """wer: Liste von (Modell, Regel, Runde, Lauf)."""
    modell, regel = "+".join(dict.fromkeys(w[0] for w in wer)), wer[0][1]
    r = [runden[w] for w in wer]; alle = sum(z["all"] for z in r); p = lambda x: 100 * x / alle
    g = {}
    for k, _ in GRUPPEN:
        z = [gruppen[w]["groups"].get(f"urgency:{k}", dict(all=0, done=0, time=0)) for w in wer]
        a, d, t = (sum(x[f] for x in z) for f in ("all", "done", "time"))
        g[k] = {"all": p(a), "left": p(d - t), "time": p(t), "undone": p(a - d)}
    e = {"buyers": p(sum(z["buyers"] for z in r)), "exchange": p(sum(z["paid"] - z["suppliers"] for z in r)), "suppliers": p(sum(z["suppliers"] for z in r)),
         "time": sum(x["time"] for x in g.values()), "undone": sum(x["undone"] for x in g.values())}
    if abs(sum(e.values()) - 100) > 1e-6 or abs(sum(x["left"] for x in g.values()) - e["buyers"] - e["exchange"] - e["suppliers"]) > 1e-6:
        sys.exit(f"herkunft: the parts do not add up: {modell} {regel} {e}")
    return g, e, 100 * sum(z["surplus"] for z in r) / sum(z["optimum"] for z in r)

def abstand(gruppen, wahr, gemeldet, art):
    """Punkte mehr vom Wert der Aufträge dieser Art durch Zeit verloren als mit wahren Meldungen, mit Intervall über Runden"""
    je = {}
    for w, m in zip(wahr, gemeldet):
        a, b = (gruppen[x]["groups"].get(f"urgency:{art}", dict(all=0, time=0)) for x in (w, m))
        z = je.setdefault(w[2], [0, 0]); z[0] += b["time"] - a["time"]; z[1] += a["all"]
    v = list(je.values()); p = lambda q: 100 * sum(x[0] for x in q) / sum(x[1] for x in q)
    zufall = random.Random(20261224); d = sorted(p([v[zufall.randrange(len(v))] for _ in v]) for _ in range(2000))
    return f"{p(v):+.1f} ({d[49]:+.1f} to {d[1949]:+.1f})"

def main():
    if len(sys.argv) != 4 or sys.argv[2] not in ("regeln", "wahr"):
        sys.exit(__doc__)
    runden, gruppen, m = lies("runden.jsonl"), lies("gruppen.jsonl"), sys.argv[3]
    ids = lambda mm, r: {(i, l) for a, b, i, l in runden if (a, b) == (mm, r)}
    if sys.argv[2] == "regeln":
        faelle = [(m, "pivot", "Pivot rule"), (m, "pay-as-bid", "Pay-as-bid")]
    else:
        if any(z["surplus"] != z["optimum"] for (a, b, _, _), z in runden.items() if (a, b) == ("opus", "pivot")):
            sys.exit("herkunft: opus under the pivot rule is not at the optimum in every round")
        faelle = [("opus", "pivot", "True statements"), (m, "pivot", "Statements of the eight models" if m == "acht" else f"Statements of {m}")]
    modelle = ACHT if m == "acht" else [m]
    paare = [(a, i) for a in modelle for i in sorted(x for x in ids(a, faelle[1][1]) if sys.argv[2] == "wahr" or x in ids(a, faelle[0][1]))]
    wer = lambda mm, r, nur=None: [(a, r, *i) if mm in ("acht", a) else (mm, r, i[0], "run-1") for a, i in paare if a in (nur or modelle)]
    if m == "acht":
        print("Under the pivot rule, three runs: % of the worth of the orders of a kind that is lost to time or not done, true statements -> statements of the model\n")
        print("| model | round-runs | waiting costs: lost to time | difference, points | deadline: lost to time | difference, points | waiting costs: not done | deadline: not done | no hurry: not done | surplus, % of optimum |\n|" + "---|" * 10)
        entwurf = (ORT.parent / "entwurf-paper1.md").read_text(); entwurf = entwurf[entwurf.index("**Table 3.**"):]
        for name, a in [*((x, [x]) for x in ACHT), ("all eight", None), ("without gemma3-27b", ACHT[:-1])]:
            (gw, _, _), (gs, _, u) = (fall(runden, gruppen, wer(mm, "pivot", a)) for mm in ("opus", "acht"))
            v = lambda k, t: " -> ".join(f"{100 * g[k][t] / g[k]['all']:.1f}" for g in (gw, gs))
            w, b = wer("opus", "pivot", a), wer("acht", "pivot", a)
            if name != "without gemma3-27b":
                zelle = re.search(rf"^\| {re.escape(name.replace('all eight', 'all'))} \| (\d+) \| ([\d.]+) \|", entwurf, re.M).groups()
                assert zelle == (str(len(b)), f"{100 - u:.2f}"), ("Table 3", name, zelle, len(b), 100 - u)
            print(f"| {name} | {len(b)} | {v('waiting', 'time')} | {abstand(gruppen, w, b, 'waiting')} | {v('deadline', 'time')} | {abstand(gruppen, w, b, 'deadline')} | {v('waiting', 'undone')} | {v('deadline', 'undone')} | {v('none', 'undone')} | {u:.2f} |")
        print()
        for t, name in (("time", "lost to time"), ("undone", "not done")):
            for k, art in GRUPPEN:
                mehr = [a for a in ACHT if fall(runden, gruppen, wer("acht", "pivot", [a]))[0][k][t] > fall(runden, gruppen, wer("opus", "pivot", [a]))[0][k][t] + 1e-9]
                print(f"- {art}, {name}: more than with true statements for {len(mehr)} of 8: {', '.join(mehr) or 'none'}")
        teile = [(z["groups"].get("urgency:waiting"), w) for w in wer("acht", "pivot") for z in [gruppen[w]]]
        print(f"- round-runs in which the orders with waiting costs lose more to time than the worth done: {sum(1 for x, _ in teile if x and x['time'] > x['done'])} of {len(teile)}; "
              + ", ".join(f"{a} {sum(1 for x, w in teile if w[0] == a and x and x['time'] > x['done'])}" for a in ACHT) + "\n")
    print(f"{len(paare)} round-runs in both\n\n| case | orders | share of all worth | of it: not done, % | lost to time, % | left, % |\n|---|---|---|---|---|---|")
    H, TOP, GAP, o = 330, 76, 16, []
    def text(x, y, s, fill=INK, bold=False, size=17):
        o.append(f'<text x="{x}" y="{y:.1f}" font-size="{size}" fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    def band(xa, ya, xb, yb, h, farbe, op):
        c = (xa + xb) / 2
        o.append(f'<path d="M{xa} {ya:.2f} C{c} {ya:.2f} {c} {yb:.2f} {xb} {yb:.2f} L{xb} {yb + h:.2f} C{c} {yb + h:.2f} {c} {ya + h:.2f} {xa} {ya + h:.2f} Z" fill="{farbe}" fill-opacity="{op}"/>')
    for i, (mm, r, titel) in enumerate(faelle):
        g, e, u = fall(runden, gruppen, wer(mm, r))
        if min([*e.values(), *(v for x in g.values() for v in x.values())]) < 0:   # a band cannot be drawn; in the table it may be (waiting can cost more than the worth)
            sys.exit(f"herkunft: a part is below zero: {titel} {e}")
        S = lambda v: H * v / 100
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
    Path(sys.argv[1]).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="996" height="510" viewBox="0 0 996 510" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="Where the worth of the orders goes, by urgency: {faelle[0][2]} and {faelle[1][2]}">\n<rect width="996" height="510" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")

main()
