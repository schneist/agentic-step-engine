#!/usr/bin/env python3
"""Words of the blocks the cut list names (pruefung-entwurf-3.md), counted in the draft. Prints the table; Exit 1 if a block is not found once.

    streichliste.py DRAFT
"""
import re
import sys

t = open(sys.argv[1]).read()
# block, first words, words that follow it, words that shall stay, where the rest goes
B = [
    ("1 the results, from \"Under the pivot rule five models\"", "Under the pivot rule five models, called", "**Contributions.**", 330, "deleted: said again in 6 and 9"),
    ("4 way of calling, dates and settings", "The stored answers of the first provider", "**Arms on the gap**", 90, "S1"),
    ("4 reading the answers", "**Reading the answers.**", "**Checks.**", 80, "S4"),
    ("6.1 the self-hosted model", "*A self-hosted model.*", "![Figure 3]", 70, "S5"),
    ("6.3 stating outside the market", "*Stating outside the market.*", "### 6.4", 35, "S6"),
    ("6.4 the tool's text", "*The tool's text.*", "None of our ways switches", 90, "S8"),
    ("6.4 two models run locally", "*A model without system text", "*Two parts crossed", 100, "S2"),
    ("6.4 two parts crossed, with Table 8", "*Two parts crossed on one day.*", "Each arm shows, in one", 130, "S3, with Table 8"),
    ("6.5.1 the counts without the text", "These counts are with the tool's text.", "The two models of the second provider", 25, "S8"),
    ("6.5.3 repeated in the other account", "B and C were asked once more", "*The eight.* Asked only", 60, "S8"),
    ("6.5.3 the eight", "*The eight.* Asked only", "*The market.* With all", 190, "a part of its own in the supplement"),
    ("6.5.3 against the predictions", "*Against the predictions written", "Read this way, the objection", 25, "a part of its own in the supplement"),
    ("7 what a coordinator can rely on", "## 7 What a coordinator", "## 8 Limitations", 750, "deleted: said again in 6"),
    ("8 limitations", "## 8 Limitations", "## 9 Conclusion", 800, "S1 to S8"),
    ("9 conclusion", "## 9 Conclusion", "## Declarations", 260, "deleted; proposal below"),
]
rows, bad = [], 0
for name, a, b, stay, to in B:
    if t.count(a) != 1 or b not in t[t.find(a):]:
        print("not found once:", name, t.count(a)); bad = 1; continue
    i = t.index(a)
    rows.append((name, len(t[i:t.index(b, i)].split()), stay, to))
print("| block | words now | words left | saved | the rest |\n|---|---|---|---|---|")
for n, w, s, to in rows:
    print(f"| {n} | {w} | {s} | {w - s} | {to} |")
total = len(t.split())
saved = sum(w - s for _, w, s, _ in rows)
body = len(t[t.index("## Abstract"):t.index("## Declarations")].split())
print(f"\nfile {total} words, abstract to conclusion {body}; saved {saved}, left {body - saved}")
text = "\n".join(l for l in t[t.index("## 1 Introduction"):t.index("## Declarations")].split("\n") if not l.startswith("|"))
n = [len(s.split()) for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z*])", text)]
print(f"outside the tables, introduction to conclusion: {len(n)} sentences, {sum(x > 40 for x in n)} over 40 words; {len(re.findall(r'[0-9][0-9.,]*', text))} numbers")
sys.exit(bad)
