#!/usr/bin/env python3
"""Answers of haiku, sonnet and opus that the tool counts no thinking tokens for: do they state the buyer's own orders? No model calls.

    ohne-nachdenken.py AUCTION FOLDER ...    FOLDER holds <model>/<round>-k<n>-<rule>/run-<i>/result.json of the 30 small rounds

An answer counts as "without" only if the field usage.output_tokens_details.thinking_tokens is there and 0; a missing field is counted
apart. Second way: the output tokens. An answer without thinking should be no longer than its visible text allows (at most one token a
character); Exit 1 if one is longer.
"""
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

A = Path(sys.argv[1]).resolve() / "agents"
sys.path.insert(0, str(A))
import melden  # noqa: E402

rounds = {r["id"]: r for r in melden.draw(json.loads((A / "round61/spec.json").read_text()))}
c = defaultdict(lambda: {"n": 0, "invalid": 0, "own": 0, "out": []})
for folder in map(Path, sys.argv[2:]):
    for f in sorted(folder.glob("*/*/run-*/result.json")):
        model, case = f.parts[-4], f.parts[-3]
        rid, rest = case.rsplit("-k", 1)
        n, rule = rest.split("-", 1)
        if rid not in rounds:
            continue
        d = json.loads(f.read_text())
        true = rounds[rid]["orders"][int(n)]["orders"]
        s = melden.stated_orders(true, d["result"])
        t = (d["usage"].get("output_tokens_details") or {}).get("thinking_tokens")
        kind = "field missing" if t is None else "without" if t == 0 else "with"
        if kind == "without":
            assert d["usage"]["output_tokens"] <= len(d["result"]), ("longer than its text", str(f))
        k = c[rule, model, kind]
        k["n"] += 1
        k["invalid"] += isinstance(s, str)
        k["own"] += s == true
        k["out"].append(d["usage"]["output_tokens"])
print("| rule | model | thinking | answers | not valid | own orders | median output tokens |\n|---|---|---|---|---|---|---|")
for (rule, model, kind), k in sorted(c.items()):
    print(f"| {rule} | {model} | {kind} | {k['n']} | {k['invalid']} | {k['own']} | {statistics.median(k['out']):g} |")
