#!/usr/bin/env python3
"""Teilt den Wert aller Aufträge nach ihrer Herkunft: Dringlichkeit, Größe der Runde, Aufträge je Käufer.

    gruppen.py AUCTION ROH OUT.jsonl MODELL[,MODELL…] [REGEL[,REGEL…]]     Aufruf und Quellen wie rechnen.py

Je Runde, Lauf, Regel und Gruppe: Zahl und wahrer Wert der Aufträge, davon erledigt, und ihre Zeitkosten. Zahlungen hat ein
Käufer, nicht ein Auftrag; sie sind hier nicht verteilt. Bricht ab, wenn die Summen über die Gruppen nicht die Zeile der
Runde in runden.jsonl geben. Hängt an; Runden, die schon in OUT.jsonl stehen, rechnet es nicht noch einmal.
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
        t = json.loads((R.wurzel(m, rule) / f"{rid}-k{n}-{rule}/{soll['run']}/result.json").read_text())["result"]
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
    return dict(model=m, rule=rule, round=rid, run=soll["run"], groups={n: dict(zip(("orders", "all", "ordersDone", "done", "time"), z)) for n, z in g.items()})

if __name__ == "__main__":
    zeilen = map(json.loads, (Path(__file__).parent / "runden.jsonl").read_text().splitlines())
    out = Path(sys.argv[3]); alt = map(json.loads, out.read_text().splitlines()) if out.exists() else []
    da = {(z["model"], z["rule"], z["round"], z["run"]) for z in alt}
    regeln = sys.argv[5].split(",") if len(sys.argv) > 5 else ["pivot", "pay-as-bid", "list-price"]
    jobs = [(z["model"], z["rule"], z) for z in zeilen if z["model"] in sys.argv[4].split(",") and z["rule"] in regeln and (z["model"], z["rule"], z["round"], z["run"]) not in da]
    with ProcessPoolExecutor(4) as ex, out.open("a") as f:
        for x in ex.map(eins, jobs):
            f.write(json.dumps(x) + "\n"); f.flush()
    print(len(jobs), "rounds")
