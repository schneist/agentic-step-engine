#!/usr/bin/env python3
"""Zeichnet aus runden.jsonl, wohin der Wert aller Aufträge geht (zwei Regeln nebeneinander), und druckt die Tabelle dazu.

    zeichnen.py OUT.svg [MODELL]     Vorgabe opus

Anteile am wahren Wert aller Aufträge, über alle Runden summiert. Die Tabelle für das Zusatzmaterial nimmt
den Median über die Runden-Läufe und zählt die, in denen alle Käufer zusammen weniger als nichts behalten. Prüft: Die fünf
Teile geben zusammen den ganzen Wert; der Unterschied des Überschusses und die Zahl der Runden stehen so in Tabelle 4 des
Entwurfs; beide gezeichneten Regeln haben dieselben Runden. Ein negativer Teil lässt sich nicht zeichnen: Exit 1.
"""
import json, re, statistics, sys
from collections import defaultdict
from pathlib import Path

RULES = [("pivot", "Pivot rule"), ("pay-as-bid", "Pay-as-bid")]
NAMEN = {"qwen4-35b": "Qwen4-35B-A3B"}
REIHE = ["haiku", "sonnet", "opus", "kimi-k2.5", "glm-5", "deepseek-v3.2", "qwen3-235b", "nova-pro", "mistral-large-3", "gpt-oss-120b", "gemma3-27b", "qwen4-35b"]
PARTS = [("buyers", "Buyers keep", "#257de0"), ("exchange", "Exchange keeps", "#e8722c"), ("suppliers", "Suppliers get", "#8a8a8a"),
         ("time", "Lost to time", "#b9b9b9"), ("undone", "Orders not done", "#dedede")]
INK, MUTED = "#191919", "#555555"

def teile(zeilen):
    s = {k: sum(z[k] for z in zeilen) for k in ("all", "done", "time", "suppliers", "paid", "buyers", "surplus", "optimum")}
    t = {"buyers": s["buyers"], "exchange": s["paid"] - s["suppliers"], "suppliers": s["suppliers"], "time": s["time"], "undone": s["all"] - s["done"]}
    assert sum(t.values()) == s["all"], ("the parts add up to the worth of all orders", t, s["all"])
    return {k: 100 * v / s["all"] for k, v in t.items()}, 100 * s["surplus"] / s["optimum"]

def mittel(zeilen, f):
    """je Runde das Mittel von f über ihre gültigen Läufe"""
    je = defaultdict(list)
    for z in zeilen:
        je[z["round"]].append(f(z))
    return {k: sum(v) / len(v) for k, v in je.items()}

def tabelle(je):
    """Table S24. Median über die Runden-Läufe, weil einzelne Meldungen in Millionenhöhe jede Summe der acht bestimmen."""
    entwurf = (Path(__file__).parent.parent / "entwurf-paper1.md").read_text()
    print("\n| model | pivot rule: median share, % | below zero | pay-as-bid: median share, % | below zero | pay-as-bid: rounds with less than under the pivot rule | list prices: median share, % | below zero | list prices: rounds with more than under the pivot rule |\n|" + "---|" * 9)
    for m in dict.fromkeys(m for m, _ in je):
        for spalte, r in ((1, "pay-as-bid"), (3, "list-price")):
            x, y, o = mittel(je[m, "pivot"], lambda z: z["surplus"]), mittel(je[m, r], lambda z: z["surplus"]), mittel(je[m, r], lambda z: z["optimum"])
            beide = x.keys() & y.keys()
            zelle = re.search(rf"^\| {re.escape(NAMEN.get(m, m))} \|(.*)\|$", entwurf[entwurf.index("**Table 4.**"):], re.M)[1].split("|")
            soll = f"{100 * sum(y[k] - x[k] for k in beide) / sum(o[k] for k in beide):+.2f}", str(len(beide))
            assert (zelle[spalte - 1].split()[0], zelle[spalte].strip()) == soll, ("Table 4", m, r, zelle, soll)
        zellen = []
        for r in ("pivot", "pay-as-bid", "list-price"):
            zs = je[m, r]
            zellen += [f"{statistics.median(100 * z['buyers'] / z['all'] for z in zs):.2f}", f"{sum(z['buyers'] < 0 for z in zs)} of {len(zs)}"]
            if r != "pivot":
                x, y = (mittel(je[m, q], lambda z: z["buyers"]) for q in ("pivot", r))
                zahl = sum(y[k] < x[k] if r == "pay-as-bid" else y[k] > x[k] for k in x.keys() & y.keys())
                zellen.append(f"{zahl} of {len(x.keys() & y.keys())}")
        print(f"| {NAMEN.get(m, m)} | " + " | ".join(zellen) + " |")
    acht = REIHE[3:11]
    print("\nthe eight together, round-runs in which the buyers end below zero: " + "; ".join(
        f"{r} {sum(z['buyers'] < 0 for m in acht for z in je[m, r])} of {sum(len(je[m, r]) for m in acht)}" for r in ("pivot", "pay-as-bid", "list-price")))
    for r in ("pivot", "pay-as-bid", "list-price"):
        je_modell = sorted((100 * sum(z["buyers"] < 0 for z in je[m, r]) / len(je[m, r]), m) for m in acht)
        print(f"{r}: below zero in {je_modell[0][0]:.1f} ({je_modell[0][1]}) to {je_modell[-1][0]:.1f} % ({je_modell[-1][1]}) of a model's round-runs")
    minus = [z["suppliers"] - z["paid"] for z in je["opus", "pivot"] if z["paid"] < z["suppliers"]]
    print(f"opus, pivot: the exchange is below zero in {len(minus)} of {len(je['opus', 'pivot'])} rounds, together {sum(minus)}")

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    modell = sys.argv[2] if len(sys.argv) == 3 else "opus"
    je = defaultdict(list)
    for z in map(json.loads, (Path(__file__).parent / "runden.jsonl").read_text().splitlines()):
        je[z["model"], z["rule"]].append(z)
    je = {(m, r): je[m, r] for m in REIHE for r in ("pivot", "pay-as-bid", "list-price") if (m, r) in je}
    print("| model | rule | round-runs | " + " | ".join(n.lower() for _, n, _ in PARTS) + " | surplus, % of optimum |\n|---|---|---|" + "---|" * 6)
    for (m, r), zs in je.items():
        t, u = teile(zs)
        print(f"| {m} | {r} | {len(zs)} | " + " | ".join(f"{t[k]:.2f}" for k, _, _ in PARTS) + f" | {u:.2f} |")
    tabelle(je)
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
