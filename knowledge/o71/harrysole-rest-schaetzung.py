#!/usr/bin/env python3
"""Kosten und Dauer der 4914 Aufrufe von CLAUDE_O71_20261224.md, aus den gemessenen Aufrufen der Versuche 63 B und 69.

    harrysole-rest-schaetzung.py <63B> <69> <v35>   entpackte Archive: claude-63b.tgz (in harrysole-20261219.tgz),
                                                   ohne-texte-harrysole.tgz, v35.tgz (Zweig rohdaten in auction)
Große Runden: Mittel je Aufruf auf denselben 123 Käufern mal 472. Kleine Runden: Kosten von Versuch 35,
dort mit den Texten vor der Frage, unverändert übernommen (eher zu hoch).
"""
import json, sys
from pathlib import Path
M = ("haiku", "sonnet", "opus")
def lies(wurzel, endung, gross):
    d = {m: [] for m in M}
    for f in Path(wurzel).rglob("result.json"):
        fall = f.parts[-3]
        if "probe" in f.parts or "serie" not in f.parts or not fall.endswith(endung) or fall.startswith(("gross-", "klein-")) != gross:
            continue
        r = json.loads(f.read_text())
        d[next(m for m in M if m in f.parts)].append((r["total_cost_usd"], r["duration_ms"] / 1000))
    return d
b63, b69, v35 = sys.argv[1:]
teile = [("klein-bid", lies(v35, "-pay-as-bid", False), 222, 222), ("rest-pivot", lies(b63, "-pivot", True), 123, 472),
         ("rest-bid", lies(b69, "-pay-as-bid", True), 123, 472), ("rest-liste", lies(b69, "-list-price", True), 123, 472)]
summe = std = probe = 0; aufrufe = 0
print("| Teil | Aufrufe | haiku | sonnet | opus | USD zusammen | Stunden (längstes Modell) |\n|---|---|---|---|---|---|---|")
for name, d, gemessen, neu in teile:
    assert all(len(d[m]) == gemessen for m in M), (name, {m: len(d[m]) for m in M})
    usd = [sum(x for x, _ in d[m]) / gemessen * neu for m in M]
    h = max(sum(s for _, s in d[m]) / gemessen * neu for m in M) / 3600
    print(f"| `{name}` | {3 * neu} | " + " | ".join(f"{u:.2f}" for u in usd) + f" | {sum(usd):.2f} | {h:.1f} |")
    summe += sum(usd); std += h; aufrufe += 3 * neu; probe += sum(usd) / neu
assert aufrufe == 4914
print(f"| zusammen | {aufrufe} | | | | {summe:.2f} | {std:.1f} |")
print(f"Probe, 12 Aufrufe: {probe:.2f} USD; Woche: {summe * 14 / 39.1093:.0f} Punkte (14 Punkte für 39.1093 USD in Versuch 69)")
