---
type: gliederung
title: "Paper 2, one page: does a subsidy buy truth, or do the suppliers absorb it?"
status: draft
updated: 2026-12-24
topic: O#71
---

# Paper 2: Who Pays for Truth? Subsidised Markets with Language Model Agents

Outline asked for by the user on 24 December 2026; no trial, cost or change to Paper 1 is approved. "Calculated" means without a model.

**Question.** Where suppliers give quantity discounts, a market that rewards truthful buyers can pay out more than it takes in. Outside money, for example from a state, can
cover the gap. Does it buy truthful statements, or do suppliers that are agents too raise their stated costs and absorb it? Paper 1 leaves this open: its suppliers post fixed prices.

**Example** ([paper2-beispiel.py](paper2-beispiel.py), calculated). Three buyers, one run each, worth 1000. A supplier's first run costs 100, each further one 60. Buyers pay by the
pivot rule; suppliers get the cost they state.

| Suppliers | A overstates by | Buyers pay | Outside money | A's gain |
|---|---|---|---|---|
| A alone | 0 | 180 | 40 | 0 |
| A alone | 1840 | 180 | 1880 | 1840 |
| A and a truthful rival | 100 | 180 | 40 | 0 |

The outside money pays a lone supplier's whole overstatement; a truthful rival with the same costs stops it.

**Claims to test** (none measured): (1) model suppliers overstate more when outside money covers the gap than when the market must balance; (2) a second supplier or a cap on
the subsidy holds this down; (3) the subsidy then buys less surplus than calculated at fixed supplier prices.

**What we have**

- Calculated, fixed supplier prices, assumed worths: one unit of outside money buys 0.32 to 0.40 units of surplus, or 0.90 to 1.73 where waiting costs lie close together (trial 48).
- Measured, buyers cover the gap themselves: opus states its own orders in 68 of 220 answers, against 222 of 222 under the pivot rule (trial 35). On 58 rounds with a gap, answers that are
  not the own orders: opus 467 of 940, haiku 32 of 945, sonnet 31 of 945 (trial 60). One clause in the wording moves opus from 62.2 to 79.4 % of answers below the worth (trial 55), so every arm needs two wordings.
- Calculated, strategic suppliers: no resting point found in two of four small rounds (trial 25).

**Missing:** a model as supplier, a payment rule for the supplier side in the solver, a best-answer calculation for suppliers, enough rounds with a gap (Paper 1: 5 of 80).

**Smallest design.** Models state suppliers' costs; the buyers are programs that tell the truth. Arms: gap covered without limit, with a cap, or not at all × one or two suppliers. Control: suppliers paid
by the pivot rule, where truth is a best answer. Measures: overstatement, outside money, surplus, each against the best answer.

**Sections:** Introduction · Related work · Market and gap · Outside money at fixed prices · Suppliers as agents (new) · Buyers covering the gap · Caps and competition · Limits

**Nearest work** (short search, not a full one): how small the worst deficit of efficient trade can be kept [Le et al. 2026, arXiv 2610.34460 (ABS)]; subsidies in the market for language models
[Huang et al. 2026, arXiv 2612.28958 (ABS)]; a truthful reverse auction for model providers [Patra et al. 2026, arXiv 2602.14476 (ABS)]; language models in a double auction [Struski et al. 2026,
arXiv 2609.02580 (ABS)]. None of the four abstracts names models stating suppliers' costs in a subsidised market. That is not yet a claim of novelty.

**What could sink it.** "Obvious: pay what they state and they state more" (the answer must be how much, and what stops it). "Common good" is not measured: say surplus. We need a setting with a funder and
separate owners; candidate: a public programme that buys compute from private providers (not checked).

**First steps:** best-answer calculation for suppliers, no model calls, to see whether the effect is worth measuring; then the literature; then a written design and a probe with its amount named first.

**Decided by the user on 24 December:** the discount that expires with the cache is only the explanation of why a first run costs more than the next, not a result of its own.
This replaces the assignment of 22 December.
