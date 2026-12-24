#!/usr/bin/env python3
"""Der Pivot-Markt mit gemeldeten Werten und mittleren Zeitkosten (16 und 200), je Runde und Lauf. Kein Modellaufruf.

    rechnen.py AUCTION SERIE OUT.jsonl [RUNDEN]     AUCTION: Klon von auction auf boerse, Python mit dessen requirements.txt;
                                                    SERIE: Ordner serie aus v62.tgz (Zweig rohdaten); RUNDEN: höchstens so viele je Modell

Rechnet wie agents/mittlere_dringlichkeit.py (auction), das nur die Summen je Modell druckt, und behält jede Runde, damit
zeichnen.py Intervalle ziehen kann. Fertige Zeilen in OUT bleiben, ein Neustart setzt fort. Die schwere Runde kommt zuerst.
"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path

A, SERIE, OUT = (Path(p).resolve() for p in sys.argv[1:4]); sys.path[:0] = [str(A), str(A / "agents")]; os.chdir(A)
import melden, regeln
import mittlere_dringlichkeit as md
import warteschlange_gemeldet as wg

def einer(auftrag):
    (rid, bids, data, _), m, lauf = auftrag; t0 = time.time()
    for item in regeln.AUCTION["items"]:
        item["quantity"] = wg.SPEC["quantity"]
    eigene = [b["orders"] for b in data]; gesagt = []
    for n, o in enumerate(eigene):
        p = SERIE / m / f"{rid}-k{n}-pivot" / lauf / "result.json"
        s = melden.stated_orders(o, json.loads(p.read_text())["result"]) if p.exists() else "none"
        if isinstance(s, str):
            return None
        gesagt.append([{**t, "value": x["value"]} for t, x in zip(o, s)])
    award = regeln.cleared(bids, [{**b, "orders": md.assumed(w, "average")} for b, w in zip(data, gesagt)])[3]
    wahr = regeln.load(bids, data)[2]
    return {"model": m, "round": rid, "run": lauf, "surplus": sum(regeln.own_gain(e.buyer, o, award, 0) for e, o in wahr) - award["total"], "s": round(time.time() - t0, 2)}

if __name__ == "__main__":
    fertig = {(z["model"], z["round"], z["run"]) for z in map(json.loads, OUT.read_text().splitlines())} if OUT.exists() else set()
    runden = sorted(wg.rounds(), key=lambda r: r[0] != md.HEAVY); n = int(sys.argv[4]) if len(sys.argv) > 4 else None
    if n: runden = runden[1::max(1, 80 // n)][:n]
    auf = [(r, m, l) for r in runden for m in md.ta.ACHT for l in ("run-1", "run-2", "run-3") if (m, r[0], l) not in fertig]
    with ProcessPoolExecutor(4) as ex, OUT.open("a") as f:
        for x in as_completed([ex.submit(einer, a) for a in auf]):
            if x.result():
                f.write(json.dumps(x.result()) + "\n"); f.flush()
    print(f"reparaturen: {len(OUT.read_text().splitlines())} round-runs")
