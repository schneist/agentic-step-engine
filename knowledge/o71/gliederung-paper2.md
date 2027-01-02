---
type: gliederung
title: "Paper 2, outline: is a market among agents worth it when finding one's value uses the capacity being shared?"
status: draft
updated: 2027-01-02
topic: O#71
---

# Paper 2: Who Pays for Truth? Subsidised Markets with Language Model Agents

Outline asked for by the user on 24 December 2026; no trial, cost or change to Paper 1 is approved. "Calculated" means without a model.

**State on 2 January 2027 (user; nothing measured, no trial or cost approved).** Two reviews of the plan below, by a Gemini model and by Claude on another machine
(branches `harrysole-gemini-plan-paper2-20270102`, commit 2145665, and `harrysole-claude-paper2-gutachten-20270102`, commit d5c3050), reject it as outlined. What they found and we
confirmed is under "Reviews" below. The user keeps the setting inside a firm and moves the question. The title above is the old working title and no longer fits.

**Question now.** Inside a firm, head office sets few rules and divisions act on their own; agents of the divisions both run on the compute platform and bid for it. Paper 1 gave
each agent its true figures and says so: figures an agent must estimate were not tested. Here an agent must find them, by reading documents and by trial runs on the platform
itself, so finding one's value uses the capacity that is being shared. Is a market among such agents still worth it, and from what scarcity on?

**What the user holds, and how far it is backed.** (1) Head office cannot allocate well because it does not know the values: the user's experience, not measured. (2) A plan by
head office would need every value at once, found on the same platform, while a market can ask for more exactness where the allocation depends on it: an argument, not measured.
(3) Whether a few classes (urgent, normal, can wait) are enough depends on the number of jobs relative to the capacity of the platform: an argument, not measured; in Paper 1 the
generator sets the scarcity. (4) Central rules cost on every call, for example a long system prompt: what stands before a question is measured in Paper 1 for its ways of calling.
(5) The worth of a job should be readable from indicators afterwards; that separates an agent that misstates from one that estimates badly. Not part of any trial so far.

**Claims to test** (none measured): (a) with figures the agents must find, the market's lead over the queue shrinks or turns, by the capacity the finding uses and by the errors
it leaves; Paper 1 measured a lead of under 4 percentage points with truthful agents that were given their figures; (b) rough classes first and exact figures only where the
allocation depends on them keep most of the lead at a fraction of the trial runs; (c) a full plan that finds every value at once uses more capacity than the stepwise market
and is no better in surplus; (d) the tighter the capacity, the more the exact figures are worth.

**Three things to keep apart:** what misstating costs (Paper 1), what a wrong estimate costs, what estimating costs.

**Limits set by the user:** budgets of the divisions are given and bind; where they come from is not studied. Suppliers that overstate their costs are no longer the core.

**Nearest work for the new question** (one pass, search excerpts only, nothing read in full): bidders who must compute their values at a cost [Larson and Sandholm 2001 (SNIP)];
auctions that ask for less because they proceed step by step (D. Parkes, "Auction Design with Costly Preference Elicitation"; search excerpt, year not confirmed); language models as proxies that ask a person step by step [Huang et al. 2025, arXiv 2501.14625 (SNIP)];
the token cost of one bidding decision is small against the profit at stake [arXiv 2611.34068 (SNIP)], so the cost that matters here is trial runs and reading, not thinking.
The setting itself, head office and divisions that report truthfully, is old [Groves and Loeb 1979 (META)], doi 10.1287/mnsc.25.3.221; it must be read before anything is claimed.
We found no work in which estimating uses the resource that is auctioned. That is not a claim of novelty.

**Reviews (2 January), checked by us.** Both are right that the example below does not carry the old question: 1840 is not the lone supplier's best overstatement. In
[paper2-beispiel.py](paper2-beispiel.py) an overstatement of 2000 gains the supplier 2000 while the outside money falls from 1880 to 1560, because the buyers then pay 660 instead of
180. Beyond 1840 the supplier takes the buyers' surplus, not the subsidy. Also from the reviews, not checked by us beyond the catalogue entries: the overstatement moves money
inside the firm and leaves the surplus as it is, so head office has no stated reason to stop it; the four means of head office are four small experiments; "agents overstate
little" would mostly measure the wording. Both reviews advise a public programme in place of a firm; the user keeps the firm (above). What both leave open, and a possible
smaller study: two suppliers that are both agents, undercutting or holding prices up.

---

**Earlier plan (24 December 2026, with the firm setting added on 2 January before the reviews). Kept for the record; no longer the core.**

**Question.** Where suppliers give quantity discounts, a market that rewards truthful buyers can pay out more than it takes in. Outside money, for example from a state, can
cover the gap. Does it buy truthful statements, or do suppliers that are agents too raise their stated costs and absorb it? Paper 1 leaves this open: its suppliers post fixed prices.

**Example** ([paper2-beispiel.py](paper2-beispiel.py), calculated). Three buyers, one run each, worth 1000. A supplier's first run costs 100, each further one 60. Buyers pay by the
pivot rule; suppliers get the cost they state.

| Suppliers | A overstates by | Buyers pay | Outside money | A's gain |
|---|---|---|---|---|
| A alone | 0 | 180 | 40 | 0 |
| A alone | 1840 | 180 | 1880 | 1840 |
| A and a truthful rival | 100 | 180 | 40 | 0 |

Corrected on 2 January: the row with 1840 is the largest overstatement the outside money pays in full, not the supplier's best one (see "Reviews" above). A truthful rival with the same costs stops the overstatement in this example.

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
separate owners; candidates: a public programme that buys compute from private providers (not checked), or a firm (below).

**Setting inside a firm** (user, 2 January 2027; nothing measured, no design or cost approved). The funder is the firm's head office, the buyers are its divisions, and the suppliers are
internal IT departments that state their own costs. Three things are easier than in an open market: head office can make the platform mandatory, it can cover a gap because the money is its own,
and the surplus of the whole firm is a stated goal. The question stays the same where an IT department has an interest of its own: does the money of head office buy truthful statements, or does
the department absorb it? What a department wants (load, budget, staff) is not settled by the literature we saw and would be varied in the wording of the role.

Means of head office, to be compared by what truth costs under each:

| Means | What it costs the firm |
|---|---|
| none: the gap is covered without limit | the overstated costs |
| competition: a second IT department | keeping a department that gets few orders |
| audit: stated costs are checked with some probability | the checks |
| cap: an outside price as the limit | little, if a comparable outside price exists |

In the example above one supplier is cheapest (a first run costs 100, each further one 60), and the truthful rival stops the overstatement without getting an order. The example prices
that rival at nothing; in a firm a department without orders still has to be kept. Head office then pays either way, the overstatement or the rival, and that is the title's question. None of
this is measured.

**Nearest work for the firm setting** (one pass on 2 January, abstracts only): internal markets for compute in which teams bid and the operator sets prices
[Stokely et al. 2009, arXiv 2503.17691 (ABS)], [Sivan et al. 2026, arXiv 2607.09802 (ABS)]; neither abstract names suppliers that state costs. Language models as sellers reach prices above the
competitive level, and the wording moves how far [Fish et al. 2024, arXiv 2404.00806 (ABS)]: collusion between two departments is a limit to name, not a contribution. Language models misreport
for gain less often than people in classic dishonesty tasks, more with higher stakes [Ozer et al. 2026, arXiv 2612.08897 (ABS)]: model suppliers may overstate little, which would itself be the
result. Audit policies against misreporting agents exist as theory [Das et al. 2026, arXiv 2604.25085 (ABS)]; we found no measurement of model agents under audit. That is not yet a claim of novelty.

**Objections in the firm setting:** "head office can simply check the costs" (audit is therefore an arm with its cost, not an assumption); two departments of one firm meet again and again
(repeated rounds, or named as a limit); internal money may not bind divisions the way real money does (not addressed by this outline).

**First steps:** best-answer calculation for suppliers, no model calls, to see whether the effect is worth measuring; then the literature; then a written design and a probe with its amount named first.

**Decided by the user on 24 December:** the discount that expires with the cache is only the explanation of why a first run costs more than the next, not a result of its own.
This replaces the assignment of 22 December.
