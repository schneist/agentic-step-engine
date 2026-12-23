#!/usr/bin/env python3
"""Mixed markets under all three payment rules, from the answers of trial 62. No model calls. Goes with gemischte-maerkte.py.

    gemischte-maerkte-regeln.py AUCTION SERIE OUT [ROUND ...]   one file a round in OUT; a second start does what is missing
    gemischte-maerkte-regeln.py AUCTION SERIE OUT tabelle

  mixed      every buyer one of the eight models, drawn; the SAME draws of models under each rule, each with its answer to that rule
             from a run drawn once (valid under all three rules), so the rules are compared on the same markets
  pure       the markets of one model: its first run with every answer valid (a round without one is left out for that model)
  truthful   pay-as-bid and list prices: about 1/4, 1/2, 3/4 of the buyers of such a market state their true orders instead. No model does
             that under these rules in every answer; it shows what true figures would be worth
  bystander  pay-as-bid and list prices: a buyer that states its true orders in a mixed market, against the same buyer among truthful ones:
             what its orders done are worth to it before paying, and what it keeps. Under pay-as-bid it keeps nothing, by the rule
Checks: a pure market gives the surplus stored for trial 62; no surplus above the optimum; all truthful gives the optimum; under
pay-as-bid a truthful buyer keeps 0. Exit 1 if not.
"""
import gzip
import json
import random
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

A, SERIE, OUT = Path(sys.argv[1]).resolve() / "agents", Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve()
sys.path.insert(0, str(A))
import melden  # noqa: E402
import melden_gross  # noqa: E402
import planer  # noqa: E402
import regeln  # noqa: E402

M = "kimi-k2.5 glm-5 deepseek-v3.2 qwen3-235b nova-pro mistral-large-3 gpt-oss-120b gemma3-27b".split()
RULES = ("pivot", "pay-as-bid", "list-price")
RUNS = ("run-1", "run-2", "run-3")
SPEC = json.loads((A / "round40/spec.json").read_text())
CAP = json.loads((A / "round45/spec.json").read_text())["cap"]
DRAWS = 3


def one_round(rnd):
    for item in regeln.AUCTION["items"]:
        item["quantity"] = SPEC["quantity"]
    rng = random.Random("regeln " + rnd["id"])
    entries = regeln.load(rnd["bids"], rnd["orders"])[2]
    true, N, cache = rnd["orders"], len(rnd["orders"]), {}

    def clear(data):
        key = json.dumps(data, sort_keys=True)
        if key not in cache:
            cache[key] = regeln.cleared(rnd["bids"], data)[2:]
        return cache[key]

    def surplus(data):
        award = clear(data)[1]
        s = sum(regeln.own_gain(e.buyer, o, award, 0) for e, o in entries) - award["total"]
        assert s <= optimum, ("above the optimum", rnd["id"], s, optimum)
        return s

    def buyer(data, n, rule):
        """of a buyer that states its true orders: worth of its orders done less waiting, and what it keeps"""
        orders, award = clear(data)
        worth = regeln.own_gain(entries[n][0].buyer, entries[n][1], award, 0)
        pays = melden_gross.payment(rnd, n, rule, award, orders)
        assert rule != "pay-as-bid" or worth == pays, ("under pay-as-bid a truthful buyer keeps nothing", rnd["id"], n)
        return [worth, worth - pays]

    optimum = clear(true)[1]["surplus"]
    assert surplus(true) == optimum, ("all truthful is the optimum", rnd["id"])
    said = {}
    for m in M:
        for rule in RULES:
            for n, b in enumerate(true):
                for run in RUNS:
                    f = SERIE / m / f"{rnd['id']}-k{n}-{rule}" / run / "result.json"
                    s = melden.stated_orders(b["orders"], json.loads(f.read_text())["result"]) if f.exists() else "none"
                    if not isinstance(s, str):
                        said[m, rule, n, run] = dict(b, orders=melden.capped(s, CAP)[0] if rule == "list-price" else s)
    out = {"round": rnd["id"], "optimum": optimum, "mixed": [], "pure": {}, "truthful": {}, "bystander": {r: [] for r in RULES[1:]}}
    alone = {r: [buyer(true, n, r) for n in range(N)] for r in RULES[1:]}
    for _ in range(DRAWS):
        who = [rng.choice([(m, run) for m in M for run in RUNS if all((m, r, n, run) in said for r in RULES)]) for n in range(N)]
        data = {r: [said[m, r, n, run] for n, (m, run) in enumerate(who)] for r in RULES}
        out["mixed"].append({r: surplus(data[r]) for r in RULES})
        for r in RULES[1:]:
            for n in range(N):
                out["bystander"][r].append(alone[r][n] + buyer(data[r][:n] + [true[n]] + data[r][n + 1:], n, r))
    for m in M:
        stored = {(j["rule"], j["run"]): j["surplus"] for k in ("v42", "v45")
                  for j in json.loads(gzip.decompress((A / f"round62/large/{m}-{k}.json.gz").read_bytes()))["joint"] if j["round"] == rnd["id"]}
        order = rng.sample(range(N), N)
        for r in RULES:
            run = next((x for x in RUNS if all((m, r, n, x) in said for n in range(N))), None)
            if run is None:
                continue
            data = [said[m, r, n, run] for n in range(N)]
            s = surplus(data)
            assert s == stored[r, run], ("the surplus stored for trial 62", m, rnd["id"], r, run)
            out["pure"][f"{m} {r}"] = s
            if r != "pivot":
                out["truthful"][f"{m} {r}"] = [surplus([true[n] if n in order[:round(q * N / 4)] else data[n] for n in range(N)]) for q in (1, 2, 3)]
    (OUT / f"{rnd['id']}.json").write_text(json.dumps(out))
    return rnd["id"]


def tabelle():
    R = [json.loads(f.read_text()) for f in sorted(OUT.glob("*.json"))]
    rng = random.Random(71)
    draws = [rng.choices(range(len(R)), k=len(R)) for _ in range(4000)]

    def ratio(a, b):
        v = sorted(100 * sum(a[i] for i in w) / sum(b[i] for i in w) for w in draws)
        return f"{100 * sum(a) / sum(b):.2f} ({v[100]:.2f} to {v[3899]:.2f})"
    opt = [r["optimum"] for r in R]
    mix = {q: [sum(d[q] for d in r["mixed"]) / DRAWS for r in R] for q in RULES}
    print(f"rounds: {len(R)} of 80; {DRAWS} mixed draws a round, the same under each rule\n")
    print("| rule | mixed market, % of optimum | mean of the markets of one model | mixed less that mean, points | mixed less mixed under pivot, points | rounds with all eight |\n|---|---|---|---|---|---|")
    for q in RULES:
        voll = [i for i, r in enumerate(R) if all(f"{m} {q}" in r["pure"] for m in M)]
        pure = [sum(v for k, v in r["pure"].items() if k.endswith(" " + q)) / sum(k.endswith(" " + q) for k in r["pure"]) for r in R]
        print(f"| {q} | {ratio(mix[q], opt)} | {ratio(pure, opt)} | {ratio([a - b for a, b in zip(mix[q], pure)], opt)} | "
              + ("–" if q == "pivot" else ratio([a - b for a, b in zip(mix[q], mix["pivot"])], opt)) + f" | {len(voll)} |")
    print("\n| rule | truthful buyer among the eight: worth of its orders done, % of that among truthful buyers | what it keeps, % | better off / as before / worse off | below nothing |\n|---|---|---|---|---|")
    for q in RULES[1:]:
        b = [r["bystander"][q] for r in R]
        flat = [x for y in b for x in y]
        keeps = "nothing, by the rule" if q == "pay-as-bid" else ratio([sum(x[3] for x in y) for y in b], [sum(x[1] for x in y) for y in b])
        z = f"{sum(x[3] > x[1] for x in flat)} / {sum(x[3] == x[1] for x in flat)} / {sum(x[3] < x[1] for x in flat)}"
        print(f"| {q} | {ratio([sum(x[2] for x in y) for y in b], [sum(x[0] for x in y) for y in b])} | {keeps} | {z} | {sum(x[3] < 0 for x in flat)} of {len(flat)} (among truthful buyers {sum(x[1] < 0 for x in flat)}) |")
    for q in RULES[1:]:
        print(f"\n{q}:\n\n| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |\n|---|---|---|---|---|---|")
        for m in M:
            k = f"{m} {q}"
            x = [r for r in R if k in r["pure"]]
            o = sum(r["optimum"] for r in x)
            print(f"| {m} | {100 * sum(r['pure'][k] for r in x) / o:.2f} | " + " | ".join(f"{100 * sum(r['truthful'][k][i] for r in x) / o:.2f}" for i in range(3)) + f" | {len(x)} |")


if __name__ == "__main__":
    if sys.argv[4:] == ["tabelle"]:
        tabelle()
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        todo = [r for r in planer.draw_gross(SPEC) if (not sys.argv[4:] or r["id"] in sys.argv[4:]) and not (OUT / f"{r['id']}.json").exists()]
        todo.sort(key=lambda r: (r["id"] != "gross-1p-grosser-rabatt-3", -len(r["orders"])))  # the slowest round first
        with ProcessPoolExecutor(4) as ex:
            for rid in ex.map(one_round, todo):
                print(rid, flush=True)
