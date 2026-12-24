#!/usr/bin/env python3
"""Teilt den Wert aller Aufträge nach ihrer Herkunft: Dringlichkeit, Größe der Runde, Aufträge je Käufer.

    gruppen.py AUCTION ROH OUT.jsonl MODELL[,MODELL…]     Aufruf und Quellen wie rechnen.py

Je Runde, Regel und Gruppe: Zahl und wahrer Wert der Aufträge, davon erledigt, und ihre Zeitkosten. Zahlungen hat ein
Käufer, nicht ein Auftrag; sie sind hier nicht verteilt. Bricht ab, wenn die Summen über die Gruppen nicht die Zeile der
Runde in runden.jsonl geben. Ein neuer Lauf schreibt die Datei neu.
"""
import copy, json, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import rechnen as R

def eins(job):
    m, rule, soll = job; rid = soll["round"]; d = R.FR[rule]
    rnd = next(r for r in d["rounds"] if r["id"] == rid); data = copy.deepcopy(rnd["orders"])
    for n in range(len(data)):
        t = json.loads((R.wurzel(m, rule) / f"{rid}-k{n}-{rule}/run-1/result.json").read_text())["result"]
        data[n]["orders"] = R.mg.stated_of(d, rule, rnd["orders"][n]["orders"], t)[0]
    true = {(e.buyer, o.id): o for e, t in R.mg.cleared(rnd["bids"], rnd["orders"])[2] for o in t.orders}
    aw = R.mg.cleared(rnd["bids"], data)[3]
    zeit = {(r["buyer"], r["order"]): R.regeln.waiting_cost(true[r["buyer"], r["order"]], r["millis"]) for r in aw["orders"] if r["accepted"]}
    g = defaultdict(lambda: [0, 0, 0, 0, 0])
    for b in rnd["orders"]:
        for o in b["orders"]:
            k = (b["buyer"], o["id"]); art = "waiting" if "waiting" in o else "deadline" if "deadline" in o else "none"
            for name in (f"urgency:{art}", f"round:{rid.split('-')[0]}", f"buyer:{len(b['orders'])}"):
                z = g[name]; z[0] += 1; z[1] += o["value"]
                if k in zeit: z[2] += 1; z[3] += o["value"]; z[4] += zeit[k]
    for teil in ("urgency", "round", "buyer"):
        s = [sum(z[i] for n, z in g.items() if n.startswith(teil)) for i in (1, 3, 4)]
        assert s == [soll["all"], soll["done"], soll["time"]], (m, rule, rid, teil, s, soll)
    return dict(model=m, rule=rule, round=rid, groups={n: dict(zip(("orders", "all", "ordersDone", "done", "time"), z)) for n, z in g.items()})

if __name__ == "__main__":
    zeilen = map(json.loads, (Path(__file__).parent / "runden.jsonl").read_text().splitlines())
    jobs = [(z["model"], z["rule"], z) for z in zeilen if z["model"] in sys.argv[4].split(",")]
    with ProcessPoolExecutor(4) as ex:
        out = list(ex.map(eins, jobs))
    Path(sys.argv[3]).write_text("".join(json.dumps(x) + "\n" for x in out)); print(len(out), "rounds")
