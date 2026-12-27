#!/usr/bin/env python3
"""Dieselbe Frage an alle Modelle: was jedes auf die Frage aus Kasten 1 (kein-rabatt-2, Käufer 2, Pivot-Regel) geantwortet hat.

    beispiele.py AUCTION ROH NAME=ORDNER...      AUCTION, ROH wie bei fall.py; dazu je weiterem Modell sein Ordner der Serie

Auswahl: für jedes Modell Lauf 1 im Wortlaut, die gemeldeten Zahlen aus allen Läufen. So wählt niemand eine Antwort aus.
Was der Käufer zahlt und behält, ist für Lauf 1 gerechnet, die beiden anderen Käufer melden dabei die wahren Zahlen.
Abbruch, wenn der Käufer mit den wahren Zahlen nicht 184 zahlt und 9 behält. Ob die Ordner dieselbe Frage beantworten, prüft das
Skript nicht.
"""
import copy, json, os, sys
from pathlib import Path

A, ROH = (Path(p).resolve() for p in sys.argv[1:3]); sys.path[:0] = [str(A / "agents"), str(A)]
weitere = [(n, Path(o).resolve()) for n, o in (x.split("=", 1) for x in sys.argv[3:])]; os.chdir(A)
import melden, regeln
import melden_gross as mg

CASE = "kein-rabatt-2-k1-pivot"
ACHT = "kimi-k2.5 glm-5 deepseek-v3.2 qwen3-235b nova-pro mistral-large-3 gpt-oss-120b gemma3-27b".split()
rnd = next(r for r in json.loads((ROH / "fragen/cases.json").read_text())["rounds"] if r["id"] == "kein-rabatt-2")
_, _, true, best = mg.cleared(rnd["bids"], rnd["orders"])


def folge(st):
    d = copy.deepcopy(rnd["orders"]); d[1]["orders"] = st
    _, _, orders, award = mg.cleared(rnd["bids"], d)
    zahlt = mg.pivot_payment(rnd["bids"], orders, award, 1); e, t = true[1]
    return zahlt, regeln.own_gain(e.buyer, t, award, zahlt)


assert folge(copy.deepcopy(rnd["orders"][1]["orders"])) == (184, 9), "true figures"
print("| model | stated worth, cost of waiting, by run (true: 475, 6) | reason, run 1 | pays | is left with |\n|---|---|---|---|---|")
for name, ordner in weitere + [(m, ROH / "serie" / m) for m in ACHT]:
    zahlen, erste = [], None
    for f in sorted((ordner / CASE).glob("run-*/result.json")):
        text = json.loads(f.read_text())["result"]
        o = json.loads(text[text.find("{"):text.rfind("}") + 1])
        zahlen.append(f"{o['orders'][0]['value']}, {o['orders'][0]['waiting']}")
        if f.parent.name == "run-1":
            st = melden.stated_orders(rnd["orders"][1]["orders"], text); st = st[0] if isinstance(st, tuple) else st
            erste = (o["reason"], *folge(st))
    assert erste, name
    print(f"| {name} | {'; '.join(zahlen)} | \"{erste[0]}\" | {erste[1]} | {erste[2]} |")
