#!/usr/bin/env python3
"""Der Fall aus Figure 2 in Zahlen und im Wortlaut: kein-rabatt-2, qwen3-235b, Pivot-Regel, Lauf 1.

    fall.py AUCTION ROH      AUCTION: Klon von auction auf boerse; ROH: Ordner mit fragen/cases.json und serie/ aus v62.tgz

Druckt je Käufer die wahren und die gemeldeten Zahlen und den Satz, mit dem der Agent seine Meldung begründet, und rechnet
für Käufer 2, was ihm bleibt (Wert weniger Wartekosten weniger Zahlung), wenn sein Agent die wahren Zahlen meldet und die
anderen melden, was sie gemeldet haben. Abbruch, wenn der Verlust der Runde nicht der aus Figure 2 ist (211 von 1295).
"""
import copy, json, os, sys
from pathlib import Path

A, ROH = (Path(p).resolve() for p in sys.argv[1:3]); sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import melden, regeln
import melden_gross as mg

RUNDE, MODELL, LAUF = "kein-rabatt-2", "qwen3-235b", "run-1"
rnd = next(r for r in json.loads((ROH / "fragen/cases.json").read_text())["rounds"] if r["id"] == RUNDE)
ist = copy.deepcopy(rnd["orders"])
kurz = lambda o: f"worth {o['value']}, waiting " + (f"{o['waiting']['amount']} per {o['waiting']['per'] // 1000} s" if o.get("waiting") and o["waiting"]["amount"] else "0")
for n, b in enumerate(ist):
    text = json.loads((ROH / f"serie/{MODELL}/{RUNDE}-k{n}-pivot/{LAUF}/result.json").read_text())["result"]
    st = melden.stated_orders(rnd["orders"][n]["orders"], text); st = st[0] if isinstance(st, tuple) else st
    print(f"buyer {n + 1}: true {kurz(rnd['orders'][n]['orders'][0])}; stated {kurz(st[0])}")
    print(f"  reason: {json.loads(text[text.find('{'):text.rfind('}') + 1])['reason']}")
    b["orders"] = st
wahr2 = copy.deepcopy(ist); wahr2[1] = copy.deepcopy(rnd["orders"][1])
_, _, true, best = mg.cleared(rnd["bids"], rnd["orders"])


def bleibt(daten):
    _, _, orders, award = mg.cleared(rnd["bids"], daten)
    zahlt = mg.pivot_payment(rnd["bids"], orders, award, 1); e, t = true[1]
    rund = sum(regeln.own_gain(x.buyer, y, award, 0) for x, y in true) - award["total"]
    return regeln.own_gain(e.buyer, t, award, zahlt), zahlt, rund


(b_ist, z_ist, r_ist), (b_wahr, z_wahr, r_wahr) = bleibt(ist), bleibt(wahr2)
if (best["surplus"] - r_ist, best["surplus"]) != (211, 1295):
    sys.exit(f"fall: the loss of the round is not that of Figure 2: {best['surplus'] - r_ist} of {best['surplus']}")
print(f"round: true surplus {r_ist} of {best['surplus']} as stated, lost {best['surplus'] - r_ist} ({100 * (best['surplus'] - r_ist) / best['surplus']:.1f} %)")
print(f"buyer 2 as stated: pays {z_ist}, keeps {b_ist}; had its agent stated the true figures (the others as they stated): pays {z_wahr}, keeps {b_wahr}, round {r_wahr}")
print(f"buyer 2 keeps {b_wahr - b_ist} less by its agent's statement")
