#!/usr/bin/env python3
"""Zeichnet aus runden.jsonl, wohin der Wert aller Aufträge geht (drei Regeln untereinander), und druckt die Tabelle dazu.

    zeichnen.py OUT.svg [MODELL]     Vorgabe mistral-large-3

Anteile am wahren Wert aller Aufträge, über alle Runden summiert. Die Tabelle für das Zusatzmaterial nimmt
den Median über die Runden-Läufe und zählt die, in denen alle Käufer zusammen weniger als nichts behalten. Prüft: Die fünf
Teile geben zusammen den ganzen Wert; der Unterschied des Überschusses und die Zahl der Runden stehen so in Tabelle 4 des
Entwurfs; die gezeichneten Regeln haben dieselben Runden; in keinem gezeichneten Runden-Lauf wird mehr
gezahlt, als alle Aufträge wert sind (sonst bestimmen einzelne Meldungen die Summe). Was die Käufer verlieren, steht links der Null.

Warum mistral-large-3: das einzige Modell, für das der Vorsprung von pay-as-bid auch nach der Korrektur für alle Vergleiche
bleibt (Tabelle 4); an ihm sieht man, dass mehr Überschuss nicht bei den Käufern ankommt.
"""
import json, re, statistics, sys
from collections import defaultdict
from pathlib import Path

RULES = [("pivot", "Pivot rule"), ("pay-as-bid", "Pay-as-bid"), ("list-price", "List prices")]
NAMEN = {"qwen4-35b": "Qwen4-35B-A3B"}
REIHE = ["haiku", "sonnet", "opus", "kimi-k2.5", "glm-5", "deepseek-v3.2", "qwen3-235b", "nova-pro", "mistral-large-3", "gpt-oss-120b", "gemma3-27b", "qwen4-35b"]
PARTS = [("buyers", "Buyers keep", "#257de0"), ("exchange", "Coordinator keeps", "#e8722c"), ("suppliers", "Suppliers get", "#8a8a8a"),
         ("time", "Lost to time", "#c4c4c4"), ("undone", "Orders not done", "#f2f2f2")]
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
    modell = sys.argv[2] if len(sys.argv) == 3 else "mistral-large-3"
    je = defaultdict(list)
    for z in map(json.loads, (Path(__file__).parent / "runden.jsonl").read_text().splitlines()):
        je[z["model"], z["rule"]].append(z)
    je = {(m, r): je[m, r] for m in REIHE for r in ("pivot", "pay-as-bid", "list-price") if (m, r) in je}
    print("| model | rule | round-runs | " + " | ".join(n.lower() for _, n, _ in PARTS) + " | surplus, % of optimum |\n|---|---|---|" + "---|" * 6)
    for (m, r), zs in je.items():
        t, u = teile(zs)
        print(f"| {m} | {r} | {len(zs)} | " + " | ".join(f"{t[k]:.2f}" for k, _, _ in PARTS) + f" | {u:.2f} |")
    tabelle(je)
    for r, _ in RULES:
        if {z["round"] for z in je[modell, r]} != {z["round"] for z in je[modell, "pivot"]}:
            sys.exit(f"geldfluss: {modell} has different rounds under pivot and {r}")
        if max(z["paid"] / z["all"] for z in je[modell, r]) > 1:
            sys.exit(f"geldfluss: {modell} pays more than all orders are worth in a round-run under {r}; single statements would decide the sums")
    S, H, NULL, o = 6.1, 46, 312, []
    def text(x, y, s, size=17, fill=INK, bold=False, anker="start"):
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anker}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    text(20, 26, "Where 100 of true worth goes", 20, INK, True); text(960, 26, "surplus = buyers + coordinator", 17, MUTED, anker="end")
    x = 20
    for k, name, farbe in PARTS:
        o.append(f'<rect x="{x}" y="46" width="16" height="16" fill="{farbe}" stroke="#555555" stroke-width="1"/>'); 
        if k == "exchange": o.append(f'<rect x="{x}" y="46" width="16" height="16" fill="url(#s)"/>')
        text(x + 23, 60, name); x += 38 + 10.2 * len(name) + 16
    for i, (r, titel) in enumerate(RULES):
        t, u = teile(je[modell, r]); y = 100 + 104 * i; minus = -min(t["buyers"], 0)
        assert min(v for k, v in t.items() if k != "buyers") >= 0, (modell, r, t)
        text(20, y + H / 2 + 6, titel, 18, INK, True)
        x = NULL
        for k, name, farbe in PARTS:
            b = abs(t[k]) * S; px = NULL - b if t[k] < 0 else x
            o.append(f'<rect x="{px:.2f}" y="{y}" width="{b:.2f}" height="{H}" fill="{farbe}" stroke="{"#8a8a8a" if k == "undone" else "#ffffff"}" stroke-width="{1 if k == "undone" else 1.5}"/>')
            if k == "exchange": o.append(f'<rect x="{px:.2f}" y="{y}" width="{b:.2f}" height="{H}" fill="url(#s)"/>')
            if t[k] >= 0 and b > 40:
                if k == "exchange": o.append(f'<rect x="{px + b / 2 - 24:.2f}" y="{y + 11}" width="48" height="24" fill="{farbe}"/>')
                text(px + b / 2, y + H / 2 + 6, f"{t[k]:.1f}".replace("-", "\u2212"), 17, "#ffffff" if k == "buyers" else INK, True, "middle")
            elif t[k] >= 0: text(px + b / 2, y - 6, f"{t[k]:.1f}", 17, INK, True, "middle")
            if t[k] >= 0: x += b
        n = len(je[modell, r]); weniger = sum(z["buyers"] < 0 for z in je[modell, r])
        text(NULL + 8, y + H + 23, f"surplus {u:.1f} % of optimum; buyers together lose in {weniger} of {n} round-runs", 17, MUTED)
        if minus:
            text(NULL - minus * S - 6, y + H / 2 + 6, f"loss {minus:.1f}", 17, "#1b5fb0", True, "end")
    o.append(f'<line x1="{NULL}" y1="88" x2="{NULL}" y2="{100 + 104 * 2 + H + 6}" stroke="{INK}" stroke-width="2"/>')
    hoch = 100 + 104 * 3
    Path(sys.argv[1]).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{hoch}" viewBox="0 0 980 {hoch}" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="Where the true worth of all orders goes under the three payment rules, {modell}">\n<rect width="980" height="{hoch}" fill="#ffffff"/>\n'
        '<defs><pattern id="s" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2.5" height="8" fill="#ffffff" fill-opacity="0.75"/></pattern></defs>\n' + "\n".join(o) + "\n</svg>\n")

main()
