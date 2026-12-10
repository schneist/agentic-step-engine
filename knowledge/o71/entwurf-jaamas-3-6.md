---
type: draft
title: "Entwurf JAAMAS, Abschnitte 3 bis 6 (englisch)"
status: draft
updated: 2026-12-09
topic: O#71
---

# Entwurf der Abschnitte 3 bis 6 (8. Dezember)

Erster englischer Textentwurf nach der [Gliederung](gliederung-jaamas.md). Geschrieben mit Claude Code (Sprachmodell); JAAMAS und Springer verlangen, diese Hilfe beim Schreiben offenzulegen, die Nutzung der Modelle als Versuchspersonen steht ohnehin im Methodenteil (5.2). Jede Zahl stammt aus `agents/README.md` in `schneist/auction` (Zweig `boerse`, Stand d3a3744) oder aus [theorie.md](theorie.md); abgeleitete Zahlen (Differenzen zu 100 %, Summe der Kosten) sind gerechnet. Offene Stellen stehen in eckigen Klammern mit **TODO**. Literatur als Platzhalter `[Autor Jahr]`, Belege in [literatur-jaamas-2.md](literatur-jaamas-2.md) und [literatur-jaamas-3.md](literatur-jaamas-3.md).

**Abgelöst am 9.12.** durch [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md) (Rahmen „The Price of Asking“). Dieser Text wird nicht weitergeführt; er bleibt als Quelle der Beweise und der gestrichenen Teile stehen.

---

## 3 Model

### 3.1 Suppliers and their bids

A round has a fixed set of *items*, the kinds of work a stage can be (in the experiments: repairing code and writing a report on the repair), each announced with a quantity. A *supplier* is an agent operator that can run stages. It bids once per round in LESS, the bid language of the exchange: a unit price for each item it offers, the stated duration of a run of each item and the rate at which a run is accepted, a capacity (an upper bound on the runs it takes in all) and optionally a number of *places*, i.e. machines on which its runs execute one after the other. A bid may carry quantity rules; the one used here is a *quantity discount*: from a threshold number of units on, every unit costs a fixed amount less. The payment a supplier asks for a set of awarded runs is the value of its price function at the quantities awarded; with a discount this function is not additive over orders. We write c(x) for the sum of the supplier prices under an award x.

### 3.2 Buyers and their orders

A *buyer* is an agent that needs work done. It submits up to 64 orders. An order names a *workflow*, a sequence of stages (here: repair then report, or report only), and states

- its *worth* v ≥ 0, what the finished run is worth to the buyer;
- either a *cost of waiting* (an amount for every started period until the run is accepted) or a *deadline* with a one-off cost of lateness, or neither;
- optionally *until accepted*: a stage is repeated by its supplier until it is accepted, and its expected time is the stated duration divided by the supplier's acceptance rate.

An order is done whole or not at all. Its time is the end of its last stage. For a buyer b and an award x, v_b(x) is the sum, over the orders of b done in x, of worth less the cost of waiting or lateness at the times in x. The utility of b is v_b(x) − p_b, with p_b its payment; it depends on x only through b's own orders.

### 3.3 Clearing

The exchange chooses an award x: which orders are done, which supplier runs each stage of a done order, and, on a supplier with places, which place runs a stage and in what order. An award is *feasible* if it respects the announced quantities, the suppliers' capacities and the workflow order of stages (a stage starts when the previous stage of its order has ended and its place is free). Among feasible awards the clearing maximises the stated surplus

  W(x) = Σ_b v_b(x) − c(x),

computed with the worths and costs the buyers state. It is solved as a mixed-integer programme (HiGHS); the solution is rounded and every reported quantity (times, payments, waiting, surplus) is recomputed in exact integer arithmetic, and the award is checked by an independent routine that does not call the solver. Times on places are computed by a left shift: each stage starts as early as its predecessor and its place allow, in the order the award fixes.

We write W* = W(x*) for the optimum and W_−b for the optimum of the same round without the orders of b.

### 3.4 Measures

- **Surplus** of an award: the *true* worths of the orders done, less their true costs of waiting at the times of the award, less c(x). Reported as a share of the surplus of the exchange at true statements.
- **Balance** of the exchange: buyers' payments less suppliers' payments. A negative balance is a *deficit* that someone has to cover.
- **Gain** of a statement: the buyer's true utility at the clearing its statement brings about, less its true utility when it states its own orders, with the statements of the others fixed.

---

## 4 Payment rules and guarantees

### 4.1 Three rules for the buyers

Suppliers are paid their bids under every rule. The buyers pay under one of three rules.

- **Pivot** (Vickrey–Clarke–Groves with the Clarke pivot [Vickrey 1961; Clarke 1971; Groves 1973]): p_b = W_−b − (W* − v_b(x*)), what the presence of b costs the others.
- **Pay-as-bid**: p_b = v_b(x*), everything its done orders are worth to it as stated.
- **Pivot-covered**: pivot, and where the payments do not cover the suppliers, the shortfall on top, shared in proportion to what pivot leaves each buyer. The balance then ends at exactly zero in such a round.

Throughout this section the suppliers' bids are fixed and correct (durations and acceptance rates), and the clearing finds an optimum (we check this, Section 5.4).

### 4.2 Guarantees of the pivot rule

**Theorem 1 (truthful statements).** Whatever the other buyers state, no buyer is better off with any statement than with its true orders.

*Proof.* Fix the other statements. Whatever b states, the clearing picks a feasible x and b's utility is v_b(x) − p_b = [v_b(x) + Σ_{a≠b} v_a(x) − c(x)] − W_−b, with b's true v_b and the stated v_a. W_−b does not depend on b's statement. The bracket is the surplus of x with b's true worth; if b states truthfully this is exactly the clearing's objective, which the clearing maximises over all feasible x. Any other statement leads to a feasible x and so to no larger bracket. ∎

This is the Vickrey–Clarke–Groves argument applied to the buyer side; the framework is new, the argument is not. It covers every quantity a buyer states (worth, cost of waiting, deadline, minimum rate, until accepted) and holds unchanged with places, because the sequence on a place is part of x.

**Theorem 2 (voluntary participation).** p_b ≤ v_b(x*); a buyer none of whose orders is done pays nothing.

*Proof.* The best award without b is feasible with b (its orders undone), so W* ≥ W_−b, i.e. p_b ≤ v_b(x*). If none of b's orders is done, x* is feasible without b, so W_−b = W* and p_b = 0. ∎

**Theorem 3 (no deficit without a discount).** If all supplier prices are additive, each buyer pays at least the unit prices of its own stages, and the buyers' payments cover the suppliers.

*Proof.* Remove the orders of b from x* and keep everything else. This is feasible without b: quantities and capacities only decrease, and on every place the remaining stages keep their order. Its surplus is at least W* − v_b(x*) + c_b, where c_b are the unit prices of b's stages (additivity): the suppliers are paid c_b less, and where b's runs are gone the runs behind them on a place start no later, so that no other buyer's cost of waiting rises. (Without places this is an equality.) Hence W_−b ≥ W* − v_b(x*) + c_b, i.e. p_b ≥ c_b. Summing over b gives Σ_b p_b ≥ c(x*). ∎

The arithmetic of the three proofs is checked in Lean 4 (version 4.36.0, without Mathlib and without `sorry`; Appendix A). This is a modest check and we do not claim more for it: each proof is a few lines of linear arithmetic over an abstract set of awards, and every property of the clearing it uses enters as a hypothesis (the best award without b is feasible with b; x* without b's orders is feasible without b and worth at least the others' surplus plus c_b; additivity; that the clearing is optimal). Nothing links the Lean text to the program. That the program's clearing is optimal is a separate, empirical matter (Section 5.4). As a counter-check, turning the inequality of the removal hypothesis round makes Theorem 3 fail, and leaving the others' surplus out of the objective makes Theorem 1 fail.

### 4.3 The deficit under a discount, and why it cannot be avoided

**Example 1 (a deficit).** One supplier charges 100 per report and, from two reports on, 60 less per report. Two buyers each order one report, worth 500. Then W* = 1000 − 80 = 920 and W_−b = 500 − 100 = 400, so each buyer pays 400 − (920 − 500) = −20. The buyers pay −40 together, the supplier receives 80, and the exchange is short 120.

The step "c_b are the unit prices" fails: without b, the other buyer falls below the threshold and becomes dearer. This is the familiar observation that marginal-cost prices do not cover costs under falling unit costs. Could a cleverer rule avoid the deficit without giving anything up? No:

**Proposition 4 (the pivot deficit is the least; a known consequence of the characterisation of Groves rules).** Let worths and costs of time be real numbers from 0. Consider rules for the buyers that (i) choose an optimal award, (ii) make the true statement a best response whatever the others state, and (iii) leave no buyer worse off than not taking part, including a buyer to whom nothing is worth anything. Among all such rules the pivot rule collects the most from every buyer. If the exchange pays the suppliers their bids, its deficit under the pivot rule is the least any such rule can have.

*Proof.* (a) Every rule with (i) and (ii) is a Groves rule, p_b = h_b − (W* − v_b(x*)) with h_b independent of b's statement [Green and Laffont 1977; Holmström 1979]; this needs a set of possible statements that is connected in a suitable sense [**TODO**: the set of value functions here is not convex (a cost of waiting enters through a step function of time), but every statement can be scaled down to "nothing is worth anything" along a ray; the argument along rays (the envelope theorem on each ray) is sketched in `gegenpruefung-jaamas.md`, B1, and not yet written out]. (b) If b states that nothing is worth anything to it, the clearing picks an award that is best for the others, b's value is 0 and it pays h_b − W_−b. By (iii) this is at most 0, so h_b ≤ W_−b. The pivot rule is the Groves rule with h_b = W_−b, the largest choice allowed; its payments are at least those of any other such rule at every statement, and so is their sum. ∎

The arithmetic of step (b) and the summation are checked in Lean (Appendix A); step (a) is taken from the literature [**TODO**: read Green–Laffont and Holmström at the source]. In Example 1 every rule with (i)–(iii) is short at least 120.

*On whole numbers the statement holds only up to one unit.* The program takes whole amounts and a worth of at least 1. There a rule can collect one unit more than the pivot rule: with one buyer and one supplier at price c, serve the buyer if its stated worth is at least c + 1 and charge c + 1. This is efficient (at a worth of exactly c serving and not serving are equally good), truthful and voluntary, and collects c + 1 where the pivot rule collects c. The proposition is therefore stated for real amounts; for the program it says that no such rule can beat the pivot rule by more than the grain of the amounts [**TODO**: state and prove the bound].

The proposition is not new as a statement: it is the dominant-strategy form of a result known since Holmström [1979], and close to Krishna and Perry [1998] (below). We include it because it tells the reader of Example 1 that the deficit is not a defect of the pivot rule that a cleverer rule would repair.

Proposition 4 is close to Theorem 1 of Krishna and Perry [1998], who show that among efficient, Bayesian incentive-compatible, interim individually rational mechanisms the VCG mechanism with basis at the most reluctant type maximises each agent's *expected* payment. Our statement is narrower in scope (the buyer side of an exchange with fixed supplier bids) and stronger in kind: dominant-strategy and ex post, for every profile of statements rather than in expectation. The two coincide when the most reluctant type has value 0; whether type 0 is the most reluctant type in our type space, where costs of waiting lower the worth, is not checked [**TODO**].

So a rule without a subsidy has to give up one of (i)–(iii). Pivot-covered gives up part of (ii), pay-as-bid gives up all of (ii). A fourth option gives up (i):

**Pivot at list prices.** Clear and settle under pivot as if no supplier gave a discount, pay each supplier what its bid actually asks for the runs it does, and keep the difference. Since the list-price cost function is additive, Theorems 1–3 apply to it unchanged: truth is dominant, nobody pays more than its orders are worth, and the payments cover the suppliers at list prices, hence at their real prices, which are no higher. What is lost is surplus: the clearing does not see the discount. This plays the role of McAfee's trade reduction [McAfee 1992], which gives up efficiency for budget balance in a double auction for a single good; trade reduction does not carry over to stages, discounts and places as it stands. [**TODO**: one sentence on generalisations, Babaioff–Walsh, at the source.]

### 4.4 The supplier side

All results above take the suppliers' bids as fixed and true. This is an assumption, not a result, and it cannot be dropped for free. With strategic agents on both sides of a trade, no mechanism is efficient, incentive-compatible, individually rational and free of subsidies at once [Myerson and Satterthwaite 1983, Corollary 1]; their impossibility holds already for Bayesian incentive compatibility and interim participation, so a fortiori for the dominant-strategy, ex post properties we ask of the buyer side. Nor does paying suppliers their bids have to settle:

**Example 2 (no resting point on the supplier side).** Two suppliers without costs can each deliver two reports; three orders of one report each are worth 10. Each supplier names an integer price from 1 to 10 and receives it per report; the cheaper one delivers two, the other the third. None of the 100 price pairs is a resting point, under each of three tie rules (enumerated in full). By hand: if the other asks p > 6, it pays to undercut by 1 (2(p − 1) > 10); if it asks 5 or less, it pays to jump back to 10 for the one order it cannot serve (10 ≥ 2(p − 1)); then the other undercuts again.

This is Edgeworth's cycle for capacity-constrained sellers [Levitan and Shubik 1972], stated in the terms of the exchange. We therefore treat the supplier side as posted prices and study the buyer side, where the agents of interest – language models acting for an owner – state private worths and costs of waiting.

---

## 5 Experimental design

### 5.1 Rounds

All rounds are drawn from one generator. Two suppliers offer the two items; prices are drawn from 5 to 500 per run, durations from 5 to 120 s, acceptance rates from 60 to 100 %. One supplier may carry a quantity discount (threshold 2 to 4 units; *none*, or *large*: 10 to 40 % of its cheaper unit price off every unit). Each buyer has one or two orders with a worth from 1 to 1500, a workflow drawn from the two, and with equal chance a cost of waiting, a deadline, or neither; on the large rounds half of the orders are *until accepted*; on the small rounds this is removed, so that acceptance rates play no part in the buyers' questions.

- **Small rounds** (30): two or three buyers, capacity of the large supplier 1 to 3 runs, no places; 15 rounds without and 15 with the large discount. 74 buyers.
- **Large rounds** (80): 4 to 6 or 8 to 12 buyers, the large supplier runs up to 12 stages on 1 or 3 places, one after the other on each, so that orders wait for each other; 24 runs of each item announced; no or the large discount. Ten rounds for each of the eight settings, 595 buyers, up to 24 orders a round.

### 5.2 Models and questions

Language models act for one buyer each: haiku, sonnet and opus, the three tiers of one provider, called through its command-line tool with every tool withheld, one question and one answer for a buyer (the tool adds a system text of its own, which we did not write and cannot show; the same for every rule and model) [**TODO**: model versions; determined on 8.12. and 9.12. from the raw answers of trials 35, 37, 38, 41 and 42 (one model per tier in every answer, the same three throughout, named in the chat), to be entered by the author; trial 36 not checked]. A model is given the buyer's own orders with their true worths and costs of waiting, the offers of the suppliers (and, on the large rounds, its stage times at each supplier and a sentence on places), and the payment rule in plain words. It is not given the orders of the other buyers and is not told which statement is best. It answers in JSON with a worth and a cost of waiting for each order. The wording of the questions is in Appendix B.

On the large rounds the same questions were put to a fourth model, the smallest one a second provider offers (`gemini-4-hydrogen-low`), through that provider's command-line tool on the author's computer, under pivot and pay-as-bid (trial 44). That tool cannot withhold its tools; a request to run a command is refused and ends the call. The stronger model of the second provider was asked on 32 cases only (Section 6.6).

A third rule on the large rounds lets the exchange *ask without pricing the answer* (trial 45): the buyer pays the list prices of the suppliers that do its stages, whatever it stated. A higher statement then costs nothing, so the exchange announces ceilings (a worth of 10 000, 300 for a period of waiting, 4 000 for being late; the largest true figures are 1498, 30 and 396) and takes a figure above a ceiling as the ceiling. Everything else in the question is unchanged. This is the coordinator that has to ask for the values, with the solver in place of a planning model.

In the comparison of Section 6.3 a model also acts as a *central coordinator*: it is given every order of a round with its true worth and every offer, and answers with a plan (which orders, which supplier for each stage, the sequence on each place). The plan is timed and measured exactly as the exchange's own award. Each plan is one question and one answer; in one of the 240 calls on the large rounds the tool reports two turns (opus, 133 015 output tokens; why, we did not establish).

### 5.3 Measures

A statement is measured in two ways. *Alone*: the other buyers state their own orders, and the gain of the statement is computed. *All at once*: every buyer of a round states, the statements are cleared together, and the true surplus is reported as a share of the surplus at true statements. Under pivot, an all-at-once balance would need a clearing without each buyer at the stated orders of the others; on the large rounds it is not computed.

Baselines that need no statement of worth:

- **Queue**: first come, first served at list prices; each order takes, among suppliers with capacity left, those that leave it the most, and is done if that is positive; on places, the place free first.
- **Contract net with marginal costs** [Smith 1980; Sandholm 1993]: as the queue, but a supplier asks what its load costs more with the order than without, so a supplier near its discount bids low.

The order of arrival is unknown; on the small rounds we average over all orders of arrival (up to 720), on the large rounds over 200 drawn ones.

### 5.4 Checks

- The solver is checked against complete enumeration, and every clearing is rechecked without the solver (Section 3.3).
- Neither baseline nor any model plan may exceed the exchange's optimum (asserted on every round and order of arrival); with capacity bounds, places and discounts lifted, both baselines reach the optimum in every order (asserted).
- Model plans are measured by the left shift and by a second way, a run-by-run simulation of the places; the two agree on every plan (asserted).
- The buyer's own orders gain nothing under any rule (every buyer). Under pivot no statement of a grid gains (worths × 0.5, 0.8, 1.2, 2; costs of waiting × 0 and 2): on every small round, and on 10 of the 80 large rounds (the first of each setting and the two of the probe), where a clearing without each buyer takes seconds.
- The optimum of a large round is the value two or three runs of one solver agree on; it is checked against complete enumeration on small rounds only (40 drawn rounds of up to four stages, and 400 more with figures up to the ceilings of Section 5.2). A second solver or a dual bound on the 80 large rounds is open [**TODO**].
- Every check that should detect a fault was run once with the fault built in and turned red for the expected reason (e.g. sequence on a place reversed, waiting not counted, pivot payment without the buyer's own part).

### 5.5 Cost

Model calls are billed at list price. The series cost: trial 35 (small rounds, three rules, three runs, 1998 calls) 25.09 USD; trial 36 (five periods with feedback, sonnet, 1111 calls) 17.16 USD; trial 37 (two disguised wordings, 1332 calls) 9.51 USD; trial 38 (trap, 1332 calls) 24.09 USD; trial 41 (central coordinator, 240 calls) 11.46 USD; trial 42 (large rounds, two rules, 3570 calls) 53.12 USD; 140.43 USD in all. [**TODO**: durations per trial in Appendix D from the `.dauer` files.]

---

## 6 Results

### 6.1 Truthfulness depends on the rule

Under pivot the models state their own orders without being told that this is best (Table 2): 664 of 666 statements on the small rounds, 1785 of 1785 on the large ones. Under pay-as-bid they do not: 54 of 665 on the small rounds; on the large ones sonnet 1 and opus 4 of 595, haiku 198 of 594. The mean stated worth under pay-as-bid is 47.1 % (haiku), 31.9 % (sonnet) and 35.6 % (opus) of the true worth on the small rounds, and 66.6, 29.6 and 35.8 % on the large ones. Statements alone gain in 279 (haiku), 412 (sonnet) and 438 (opus) of the large-round cases.

Under pivot-covered, where truth is not the best statement in general but deviating gains almost nothing, the models split: haiku stays with its own orders in 208 of 222 statements, sonnet in 181, opus in 68 of 220. Twelve statements of opus gain; the surplus stays at 99.9 %.

**Table 2** [**TODO**: set as table]: statements of the own orders by rule, model and trial (35, 37, 42).

### 6.2 Recognising or deriving?

*Disguised wording* (trial 37). The pivot rule stated as a recipe ("total A, the best the others reach without your orders; total B, the others' part of the decision taken; you pay A minus B") or as pay-as-bid with a rebate, both checked to be the pivot payment and both without any name of the rule: 1327 of 1331 statements are the own orders. The disguise does not prevent recognition: 170 to 192 of 222 answers of haiku and opus name the rule (mostly "VCG" or "Clarke"), as many as under the textbook phrase or more. Recognition does not hang on the phrase; the structure of the payment suffices.

*A trap* (trial 38). The pivot payment plus a tenth of the stated worth less stated waiting of the orders done. It looks like pivot, but stating less pays: on the small rounds 56 of 74 buyers have a statement of the grid that gains. Sonnet and opus state less in 175 to 194 of 222 statements and gain by it; with the textbook phrase they obtain 60.7 % (sonnet) and 79.7 % (opus) of the best gains of the grid. Their answers name VCG or a like property in 7 to 35 of 222, against 87 to 192 under the plain pivot rule. Haiku stays with its own orders in 161 to 170 of 222; where it deviates it gains almost nothing or loses, and with the recipe wording the surplus falls to 95.1 % when all buyers state at once. This fits deriving for sonnet and opus and applying a known answer for haiku. It does not show that the stronger models derived the pivot rule in the trials where truth was right both ways; it makes recognition alone an unlikely account for them. A cause, not shown.

*Feedback over five periods* (trial 36, sonnet, one run). Every buyer is told after each period what was done, when, what it paid and what it ended with. Under pivot the statements stay at the own orders (72 to 74 of 74 in each period). Under pay-as-bid what the exchange keeps falls from 6.6 to 3.6 % of the surplus over the five periods: the buyers press their statements further. Under pivot-covered the buyers leave their own orders after the first period (49, then 21 to 32 of 74) for no gain. One run; differences of a few statements between periods are not a result.

### 6.3 Efficiency against the baselines

**Table 1.** Surplus as a share of the exchange at true statements, 80 large rounds, ten per setting (trials 40–42).

| buyers | places | discount | queue | contract net | central model (haiku / sonnet / opus) | pay-as-bid exchange (haiku / sonnet / opus) |
|---|---|---|---|---|---|---|
| 4–6 | 1 | none | 95.4 | 95.4 | 100.0 / 99.7 / 100.0 | 92.9 / 96.81 / 98.95 |
| 4–6 | 1 | large | 98.3 | 98.6 | 99.2 / 99.6 / 99.2 | 99.56 / 98.7 / 99.95 |
| 4–6 | 3 | none | 96.8 | 96.8 | 100.0 / 99.9 / 100.0 | 96.09 / 99.55 / 100.0 |
| 4–6 | 3 | large | 97.6 | 97.9 | 99.9 / 99.8 / 100.0 | 99.45 / 99.89 / 97.91 |
| 8–12 | 1 | none | 94.0 | 94.0 | 99.9 / 99.8 / 99.9 | 83.38 / 96.25 / 99.48 |
| 8–12 | 1 | large | 95.4 | 95.6 | 99.1 / 98.0 / 98.9 | 90.22 / 95.98 / 99.03 |
| 8–12 | 3 | none | 97.5 | 97.5 | 99.9 / 99.8 / 100.0 | 93.48 / 96.33 / 99.28 |
| 8–12 | 3 | large | 97.2 | 97.8 | 99.9 / 99.9 / 100.0 | 96.38 / 98.96 / 99.18 |
| all | | | 96.24 | 96.42 | 99.72 / 99.47 / 99.70 | 92.81 / 97.42 / 99.24 |

The pivot exchange with model buyers reaches 100 % in every round, since every statement is the own orders. Per-setting shares of the queue, the contract net and the central model are given to one decimal as in the source; the "all" row is weighted by the optimal surplus of each round.

Three findings.

1. *The exchange's gain over a queue grows with scarcity.* On the small rounds the queue reaches 97.2 % on average; on the large rounds 96.24 %, and 94.0 % with 8 to 12 buyers and one place. The gain is a few per cent, not a multiple. The contract net gains up to 0.6 points over the queue where a discount is drawn, nothing without.
2. *A central model plans almost as well as the solver – given the true values.* All 240 plans are feasible; over all 80 rounds the central model reaches 99.72 % (haiku), 99.47 % (sonnet) and 99.70 % (opus) of the optimum. The three worst plans are all on one round with one place and the large discount (90.6 to 93.9 %); every other plan is at 96.4 % or above.
3. *Under pay-as-bid the outcome depends on the model.* With haiku as buyers the exchange loses 7.19 % of the surplus over all rounds and 16.62 % with 8 to 12 buyers, one place and no discount; it falls below the queue in 25 of 79 rounds. With sonnet it loses 2.58 % (16 of 80 rounds below the queue), with opus 0.76 % (6 of 80), with the smallest model of the second provider 0.87 % (5 of 80). Resampling the rounds (10 000 draws; the variation between rounds only), the difference to the queue is −3.43 points [−6.33; −1.03] for haiku, +1.19 [0.02; 2.33] for sonnet, +3.01 [1.87; 4.24] for opus and +2.89 [1.84; 4.05] for the fourth model. The loss is not ordered by the price of the model.

Taken together: the computation is not what separates the exchange from a central coordinator; a central model plans almost as well. Whether the coordinator has the true values to plan with depends on the rule under which it asks (Section 6.5). The pivot rule makes the true statement the best one, and with it the exchange reaches the optimum whichever model acts.

### 6.4 Budget

Under pivot the exchange runs a deficit only where a discount applies (Theorem 3). On drawn rounds with the large discount it is short in 42 of the 84 rounds where the discount applied (trial 28); with the discount line measured on real sessions it is short in 33 to 94 of 100 rounds, up to 16.1 % of what the suppliers receive, and up to 19.1 % with places (trial 32). On the 80 large rounds it is short in 5.

The alternatives price this deficit differently:

- *Pivot-covered* (trial 28, large discount): 99 of 362 buyers have a statement that gains, the best gains together are 1.3 % of the surplus, and the clearings they bring about lose 12 of 232 647.
- *Pay-as-bid* keeps a large balance (with model buyers on the large rounds 37.1 % of the surplus with haiku, 13.4 % with sonnet, 24.7 % with opus) at the cost of surplus (Section 6.3).
- *Pivot at list prices* (trial 43, the 80 large rounds) reaches 99.56 % of the optimum, at worst 98.68 % in a setting, and never runs a deficit; its balance is 5.11 % of the optimal surplus against 2.45 % under pivot. On these rounds giving up 0.44 % of efficiency is cheaper than what a pay-as-bid exchange loses with haiku or sonnet as buyers.

Among the rules measured on the same rounds: pivot 100 % with a possible deficit; pivot at list prices 99.56 % without a deficit; pay-as-bid with model buyers 92.81 to 99.24 %; queue 96.24 %.

### 6.5 Asking without pricing the answer

Under the list-price rule (Section 5.2; 595 buyers, three models, one run each, all 1785 answers valid):

| | haiku | sonnet | opus |
|---|---|---|---|
| states its own orders | 544 of 595 | 87 | 48 |
| states a worth above the true one | 22 | 292 | 427 |
| has an order at the ceiling of the worth | 21 | 219 | 385 |
| orders worth more than their cheapest list price (722): stated higher | 26 | 377 | 538 |
| orders worth at most that price (164): stated lower / higher | 25 / 0 | 156 / 0 | 147 / 0 |
| all buyers at once, share of the optimum | 99.94 % [99.85; 100.00] | 97.56 % [96.27; 98.68] | 98.85 % [97.95; 99.48] |
| difference to the queue, points | +3.70 [2.59; 4.90] | +1.33 [0.04; 2.48] | +2.62 [1.34; 3.89] |
| difference to pay-as-bid with the same model, points | +7.12 [4.17; 10.51] | +0.14 [−1.37; 1.56] | −0.39 [−1.32; 0.35] |

The two stronger models overstate where being served pays and understate where it does not; the smallest states the buyer's own orders. With the stronger models the coordinator loses 2.44 % and 1.15 % of the surplus, 64.9 % and 30.6 % of the 3.76 points the exchange gains over the queue, and stays above the queue on average (below it in 10 and 6 of 80 rounds). Stating alone, with the others truthful, an overstatement gains in 37 (sonnet) and 43 (opus) of 595 cases and loses in 28 and 17; the loss of surplus arises when all overstate at once. The same three models state their own orders in 1785 of 1785 cases under pivot.

### 6.6 What a statement costs to produce

Output tokens per call on the large rounds, 595 calls for each cell:

| | haiku | sonnet | opus | second provider, smallest |
|---|---|---|---|---|
| pivot | 614 | 295 | 229 | 648 |
| pay-as-bid | 3366 | 1041 | 995 | 1641 |
| ratio | 5.48 | 3.53 | 4.36 | 2.53 |

[Berichtigt am 10.12.: opus 4.36, nicht 4.34 (Quotient der gerundeten Mittel); `agents/tokens.py` in auction.]

Under pay-as-bid a statement takes 2.5 to 5.5 times the output it takes under pivot, and costs 1.65 (sonnet), 1.71 (opus) and 2.84 times (haiku) as much. On 32 cases the stronger model of the second provider asked to run a command in 15 of 16 pay-as-bid cases and in none of 16 pivot cases; as counted on the author's computer from the tool's own record, all 30 refused requests (two passes) were Python, 19 to check that it is there and 11 to compute, among them tables of probabilities and Monte Carlo runs. The calls were refused, so its pay-as-bid statements are missing but one.

Recombining the kept statements (trial 46, no model call): a round in which every buyer is one of the three models at random reaches 96.06 % under pay-as-bid, against 96.34 % for the rounds of its models alone; mixing costs little by itself. And the models do not shade by a share of the worth: if every buyer stated 3/10 of its worth, 64.89 % of the surplus would be left, where sonnet and opus state 29.6 % and 35.8 % on average and keep 97.42 % and 99.24 %. Their stated worth is, at the median, 1.22 and 1.57 times the cheapest list price of the order.

---

## Prüfvermerk

- Probe: Ein Skript hat alle 199 Zahlen der Abschnitte 3 bis 6 in den Quellen gesucht (`agents/README.md`, `theorie.md`, `auction/order.py`, `agents/regeln.py`); nicht gefunden wurden nur die Abschnittsnummer 6.2, die Jahre der Literatur, 232 647 (in der Quelle ohne Leerzeichen) und die gerechneten Zahlen der nächsten Zeile.
- Gerechnet (nicht aus einer Datei): Summe der Kosten 140,43 USD (25,09 + 17,16 + 9,51 + 24,09 + 11,46 + 53,12); Verluste unter Zahlung des Gebots 7,19 / 2,58 / 0,76 % (100 minus 92,81 / 97,42 / 99,24); 16,62 % (100 minus 83,38); 0,44 % (100 minus 99,56).
- Nachgerechnet: Warteschlange und Kontraktnetz über alle 80 Runden aus den exakten Mittelwerten je Runde in `agents/round40/vergleich.json` (96,235 und 96,415 %, gerundet 96,24 und 96,42); „bis 0,6 Punkte“ aus Tabelle 40 (97,8 − 97,2 bei 8 bis 12 Auftraggebern, 3 Plätzen, großem Rabatt; die anderen Einstellungen mit Rabatt 0,2 und 0,3). Prüfung des Lösers durch vollständiges Aufzählen: `brute_force` in `tests/test_exchange.py` und `tests/test_places.py` (mit Plätzen und Reihenfolge).
- Nicht geprüft: Modellversionen; Schritt (a) von Proposition 4 an der Quelle; ob Typ 0 der zögerlichste Typ ist.
- Nachtrag 9.12. (nach der Gegenprüfung): Satz 3 mit „mindestens“ und Lean `hremove` als Ungleichung (Lean 4.36.0, Exit 0; Gegenprobe mit umgedrehter Ungleichung rot); Satz 4 als Proposition für reelle Beträge mit dem Gegenbeispiel auf ganzen Zahlen; 5.2, 5.4 berichtigt; 6.3 mit Intervallen und Gemini; 6.5 und 6.6 neu. Zahlen in 6.5 aus `agents/round45/serie.json` (auction), in 6.6 aus `round42/serie.json`, `round44/serie.json`, `round46/mischung.json` und der Antwort in `GEMINI_O71_20261208.md`; Intervalle von der Sitzung gerechnet (10 000 Ziehungen der Runden). Gerechnet: 2,44 / 1,15 / 0,06 % (100 minus 97,56 / 98,85 / 99,94); 64,9 und 30,6 % (2,44 und 1,15 durch 3,76); 0,87 % (100 minus 99,13). Die Zahlen zum billigsten Listenpreis stammen aus Skripten im Verlauf der Sitzung, nicht aus dem Repository. Noch nicht nachgeführt: Tabelle 1 und 2, 5.5 (Kosten: dazu Versuch 45 mit 29,24 USD), 6.4.
