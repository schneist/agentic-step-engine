#!/usr/bin/env python3
"""Markets with different agents in one round, put together from the answers of trial 62 under the pivot rule. No model calls.

    gemischte-maerkte.py AUCTION SERIE OUT           one file a round in OUT; a second start does what is missing
    gemischte-maerkte.py AUCTION SERIE OUT tabelle

A question names the number of the other buyers and says that their orders are not known; nothing on who answers for them. So an answer
can stand beside the answers of other models. AUCTION, SERIE: as kosten-eigener-fehler-gemeinsam.py. The 80 large rounds:
  mixed      every buyer one of the eight models and one of its runs, drawn (only valid answers), DRAWS a round
  truthful   of the buyers of one model (run drawn a buyer), 1/4, 1/2, 3/4 or none replaced by one that states its true orders (as the
             four models of the tools do in every answer here)
  bystander  in the mixed draws: what a buyer that states its true orders gets there, less what it gets among truthful buyers
Checks: all truthful gives the optimum; no surplus above it; the table compares what a buyer gets among truthful buyers with the value
trial 62 stored for it (honestGain). Exit 1 if not.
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
import planer  # noqa: E402
import regeln  # noqa: E402

M = "kimi-k2.5 glm-5 deepseek-v3.2 qwen3-235b nova-pro mistral-large-3 gpt-oss-120b gemma3-27b".split()
SPEC = json.loads((A / "round40/spec.json").read_text())
DRAWS, SHARES = 3, (0, 1, 2, 3)


def one_round(rnd):
    for item in regeln.AUCTION["items"]:
        item["quantity"] = SPEC["quantity"]
    rng = random.Random("gemischt " + rnd["id"])
    entries = regeln.load(rnd["bids"], rnd["orders"])[2]
    cache = {}

    def clear(data):
        key = json.dumps(data, sort_keys=True)
        if key not in cache:
            _, _, orders, award = regeln.cleared(rnd["bids"], data)
            cache[key] = orders, award
        return cache[key]

    def surplus(data):
        """with the true figures"""
        award = clear(data)[1]
        s = sum(regeln.own_gain(e.buyer, o, award, 0) for e, o in entries) - award["total"]
        assert s <= optimum, ("above the optimum", rnd["id"], s, optimum)
        return s

    def result(data, n):
        """of a buyer n that states its true orders"""
        rest = data[:n] + data[n + 1:]
        return clear(data)[1]["surplus"] - (clear(rest)[1]["surplus"] if rest else 0)

    true = rnd["orders"]
    optimum = clear(true)[1]["surplus"]
    assert surplus(true) == optimum, ("all truthful is the optimum", rnd["id"])
    said = {}
    for m in M:
        for n, b in enumerate(true):
            for run in ("run-1", "run-2", "run-3"):
                f = SERIE / m / f"{rnd['id']}-k{n}-pivot" / run / "result.json"
                s = melden.stated_orders(b["orders"], json.loads(f.read_text())["result"]) if f.exists() else "none"
                if not isinstance(s, str):
                    said.setdefault((m, n), []).append(dict(b, orders=s))
    out = {"round": rnd["id"], "optimum": optimum, "mixed": [], "own": {}, "truthful": {}, "bystander": []}
    N = len(true)
    alone = [result(true, n) for n in range(N)]
    for _ in range(DRAWS):
        who = [rng.choice([m for m in M if (m, n) in said]) for n in range(N)]
        data = [rng.choice(said[m, n]) for n, m in enumerate(who)]
        out["mixed"].append({"who": who, "surplus": surplus(data)})
        for n in range(N):
            d = data[:n] + [true[n]] + data[n + 1:]
            out["bystander"].append([alone[n], result(d, n)])
    for m in M:
        have = [n for n in range(N) if (m, n) in said]
        if len(have) < N:
            continue
        data, order = [rng.choice(said[m, n]) for n in range(N)], rng.sample(range(N), N)
        out["truthful"][m] = []
        for q in SHARES:
            k = round(q * N / 4)
            out["truthful"][m].append([k, N, surplus([true[n] if n in order[:k] else data[n] for n in range(N)])])
    (OUT / f"{rnd['id']}.json").write_text(json.dumps(out))
    return rnd["id"]


def tabelle():
    R = [json.loads(f.read_text()) for f in sorted(OUT.glob("*.json"))]
    stored = {}
    for m in M:
        for r in json.loads(gzip.decompress((A / f"round62/large/{m}-v42.json.gz").read_bytes()))["rows"]:
            if r["rule"] == "pivot" and "invalid" not in r:
                stored[r["case"]] = r["honestGain"]
    for r in R:
        N = len(r["bystander"]) // DRAWS
        for i, (a, _) in enumerate(r["bystander"]):
            assert a == stored[f"{r['round']}-k{i % N}-pivot"], ("the stored result among truthful buyers", r["round"], i)
    rng = random.Random(71)
    draws = [rng.choices(range(len(R)), k=len(R)) for _ in range(4000)]

    def ratio(a, b):
        v = sorted(100 * sum(a[i] for i in w) / sum(b[i] for i in w) for w in draws)
        return f"{100 * sum(a) / sum(b):.2f} ({v[100]:.2f} to {v[3899]:.2f})"
    opt = [r["optimum"] for r in R]
    print(f"rounds: {len(R)} of 80; {DRAWS} mixed draws a round")
    full = [r for r in R if len(r["truthful"]) == len(M)]
    mix = [sum(d["surplus"] for d in r["mixed"]) / DRAWS for r in R]
    pure = [sum(v[0][2] for v in r["truthful"].values()) / max(1, len(r["truthful"])) for r in R]
    print("mixed, % of optimum:", ratio(mix, opt))
    print("mean of the pure markets of the eight, % of optimum:", ratio(pure, opt))
    print("mixed less that mean, points:", ratio([a - b for a, b in zip(mix, pure)], opt), f"; rounds with all eight pure markets: {len(full)}")
    b = [[x for x in r["bystander"]] for r in R]
    print("a truthful buyer among the eight: its result there, % of its result among truthful buyers:",
          ratio([sum(y for _, y in x) for x in b], [sum(a for a, _ in x) for x in b]))
    flat = [x for y in b for x in y]
    print(f"cases: {len(flat)}; better off {sum(y > a for a, y in flat)}, as before {sum(y == a for a, y in flat)}, worse off {sum(y < a for a, y in flat)}; below nothing {sum(y < 0 for _, y in flat)}")
    print("\n| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 |\n|---|---|---|---|---|")
    for m in M:
        x = [r for r in R if m in r["truthful"]]
        print(f"| {m} | " + " | ".join(f"{100 * sum(r['truthful'][m][q][2] for r in x) / sum(r['optimum'] for r in x):.2f}" for q in SHARES) + " |")


if __name__ == "__main__":
    if sys.argv[4:] == ["tabelle"]:
        tabelle()
    else:
        OUT.mkdir(parents=True, exist_ok=True)
        todo = [r for r in planer.draw_gross(SPEC) if not (OUT / f"{r['id']}.json").exists()]
        todo.sort(key=lambda r: (r["id"] != "gross-1p-grosser-rabatt-3", -len(r["orders"])))  # the slowest round first
        with ProcessPoolExecutor(4) as ex:
            for rid in ex.map(one_round, todo):
                print(rid, flush=True)
