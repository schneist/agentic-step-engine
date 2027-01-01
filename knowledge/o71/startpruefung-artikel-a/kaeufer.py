#!/usr/bin/env python3
"""Zählt für beide Rundensätze, wie viele Käufer Wartekosten haben (Klon von auction, Zweig boerse; kein Modell).

    python3 knowledge/o71/startpruefung-artikel-a/kaeufer.py <auction-klon>
"""
import json
import os
import sys
from pathlib import Path

os.chdir(sys.argv[1])
sys.path[:0] = [".", "agents"]
import melden  # noqa: E402
import melden_gross  # noqa: E402

gross = json.loads(Path("agents/round76/angewiesen.json").read_text())
saetze = {"groß": melden_gross.planer.draw_gross(json.loads(Path(gross["round40"]).read_text())),
          "klein": melden.draw(json.loads(Path("agents/round74/spec.json").read_text()))}
for name, runden in saetze.items():
    b = [k["orders"] for r in runden for k in r["orders"]]
    hat = lambda o: o.get("waiting", {}).get("amount", 0) > 0
    alle, erster = sum(any(map(hat, k)) for k in b), sum(hat(k[0]) for k in b)
    print(f"{name}: {len(runden)} Runden, {len(b)} Käufer; mit Wartekosten {alle} ({100 * alle / len(b):.1f} %); "
          f"im ersten Auftrag {erster} ({100 * erster / len(b):.1f} %); je drei Läufe: {3 * alle} und {3 * erster} Antworten; "
          f"Namen der Aufträge {sorted({o['id'] for k in b for o in k})}")
