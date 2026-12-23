#!/usr/bin/env python3
"""What a statement other than the true one costs the agent that makes it, under the pivot rule. No model calls.

    kosten-eigener-fehler.py AUCTION     AUCTION: a clone of auction with origin/boerse

Per model the valid answers of the 80 large rounds (trial 62, three runs) that are not the buyer's own orders, each taken alone (the
other buyers state their own orders): how many leave the buyer's result as it was, lower it, or raise it.
Checks: none raises it (the truth is a best answer), and the buyer loses exactly the surplus the market loses. Exit 1 if not.
"""
import gzip
import json
import statistics
import subprocess
import sys

M = "kimi-k2.5 glm-5 deepseek-v3.2 qwen3-235b nova-pro mistral-large-3 gpt-oss-120b gemma3-27b".split()
total = [0, 0]
print("| model | departing answers | cost the agent nothing | cost it something | median cost where it costs |\n|---|---|---|---|---|")
for m in M:
    raw = subprocess.check_output(["git", "-C", sys.argv[1], "cat-file", "blob", f"origin/boerse:agents/round62/large/{m}-v42.json.gz"])
    dev = [r for r in json.loads(gzip.decompress(raw))["rows"] if r["rule"] == "pivot" and "invalid" not in r and not r["honest"]]
    assert all(r["gain"] <= 0 for r in dev), ("a departing answer gains", m)
    assert all(-r["gain"] == r["surplusLost"] for r in dev), ("own loss is not the loss of the market", m)
    loss = [-r["gain"] for r in dev if r["gain"]]
    zero = len(dev) - len(loss)
    total = [total[0] + len(dev), total[1] + zero]
    print(f"| {m} | {len(dev)} | {zero} ({100 * zero / len(dev):.1f} %) | {len(loss)} | {statistics.median(loss):g} |")
print(f"all eight: {total[1]} of {total[0]} ({100 * total[1] / total[0]:.1f} %) cost the agent nothing")
