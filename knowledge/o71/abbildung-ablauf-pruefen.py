#!/usr/bin/env python3
"""Vergleicht jeden Wert in abbildung-ablauf.d2 mit den Rohantworten und dem Löser.

    abbildung-ablauf-pruefen.py AUCTION ROH QUELLE.d2

AUCTION: Klon von auction auf boerse (Python mit dessen requirements.txt); ROH: Ordner mit fragen/cases.json und serie/ aus
v62.tgz (Zweig rohdaten). Exit 1 nennt jede Abweichung.
"""
import copy, json, os, re, sys
from pathlib import Path

A, ROH, QUELLE = (Path(p).resolve() for p in sys.argv[1:4]); sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import melden, regeln

RUNDE, MODELL, LAUF = "kein-rabatt-2", "qwen3-235b", "run-1"
rnd = next(r for r in json.loads((ROH / "fragen/cases.json").read_text())["rounds"] if r["id"] == RUNDE)
data = copy.deepcopy(rnd["orders"]); eigene = 0; soll = {}

def kurz(o):
    w = o.get("waiting"); return f"worth {o['value']}\\nwaiting " + (f"{w['amount']} per {w['per'] // 1000} s" if w and w["amount"] else "0")

for n, b in enumerate(data):
    text = json.loads((ROH / f"serie/{MODELL}/{RUNDE}-k{n}-pivot/{LAUF}/result.json").read_text())["result"]
    st = melden.stated_orders(rnd["orders"][n]["orders"], text); st = st[0] if isinstance(st, tuple) else st
    assert len(b["orders"]) == 1 and isinstance(st, list), (n, st)
    soll[f"true{n + 1}"], soll[f"stated{n + 1}"] = kurz(b["orders"][0]), kurz(st[0])
    eigene += soll[f"true{n + 1}"] == soll[f"stated{n + 1}"]; b["orders"] = st
_, _, true, best = regeln.cleared(rnd["bids"], rnd["orders"]); award = regeln.cleared(rnd["bids"], data)[3]
wahr = sum(regeln.own_gain(e.buyer, t, award, 0) for e, t in true) - award["total"]
zwei = [next(o for o in a["orders"] if o["buyer"] == rnd["orders"][1]["buyer"]) for a in (award, best)]
assert all(o["accepted"] for a in (award, best) for o in a["orders"]), "every order is done in both plans"
plan = lambda a, ohne: [(o["buyer"], o["order"], o["stages"], o["millis"]) for o in a["orders"] if o is not ohne]
assert plan(award, zwei[0]) == plan(best, zwei[1]), ("only order 2 differs", plan(award, zwei[0]), plan(best, zwei[1]))
stufe = {b["bidder"]: b["items"]["bericht"] for b in rnd["bids"]}; hier, dort = (stufe[o["stages"]["bericht"]] for o in zwei)
assert hier["price"] < dort["price"] and hier["attributes"]["millis"] > dort["attributes"]["millis"], "cheaper and slower"
spaeter = zwei[0]["millis"] // 1000 - zwei[1]["millis"] // 1000; w2 = rnd["orders"][1]["orders"][0]["waiting"]; assert w2["per"] == 1000, w2
mehr, billiger = spaeter * w2["amount"], dort["price"] - hier["price"]
satz = f"{spaeter} s later, which costs {mehr}, at a supplier that is {billiger} cheaper, so {best['surplus'] - wahr} of the surplus is lost"
assert mehr - billiger == best["surplus"] - wahr, ("the loss is buyer 2's delay less the lower price", satz)
assert satz in " ".join((QUELLE.parent / "entwurf-paper1.md").read_text().split()), ("caption of Figure 2", satz)
soll["own"] = f"True figures stated?\\n{eigene} of 3 answers"
soll["result"] = f"Result: buyer 2's order goes to the\\ncheaper, slower supplier: done after\\n{zwei[0]['millis'] // 1000} s, at the optimum after {zwei[1]['millis'] // 1000} s"
soll["surplus"] = f"True surplus: {wahr} of {best['surplus']},\\n{100 * wahr / best['surplus']:.1f} % of the optimum"
ist = dict(re.findall(r'^  (\w+): "(.*)"$', QUELLE.read_text(), re.M))
falsch = {k: (ist.get(k), soll.get(k)) for k in ist.keys() | soll.keys() if ist.get(k) != soll.get(k)}
if falsch:
    sys.exit(f"abbildung-ablauf: values differ from the raw data (drawn, computed): {falsch}")
print(f"abbildung-ablauf: {len(soll)} values as in {RUNDE}, {MODELL}, {LAUF}")
