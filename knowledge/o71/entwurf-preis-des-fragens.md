---
type: draft
title: "Entwurf des Artikels im Rahmen „The Price of Asking“ (englisch, ganzer Text)"
status: draft
updated: 2026-12-10
topic: O#71
---

# Entwurf: The Price of Asking (9. Dezember; Schlussteil „wer zahlt“ neu am 10. Dezember)

Umbau der beiden Entwürfe vom 8.12. ([1, 2, 7 bis 9](entwurf-jaamas-1-2-7-9.md), [3 bis 6](entwurf-jaamas-3-6.md)) auf den Rahmen, den der Nutzer am 9.12. gewählt hat („1 wie empfohlen“: „Preis des Fragens“; [Durchsicht der Geschichte](gegenpruefung-jaamas-geschichte.md)). Die alten Entwürfe bleiben als Quelle der gestrichenen Teile stehen und werden nicht weitergeführt. Geschrieben mit Claude Code (Sprachmodell); offenzulegen. Zahlen aus `agents/README.md` und den Ergebnisdateien in `schneist/auction` (Zweig `boerse`, d0e9900; Versuch 50 und der Schlussteil vom 10.12. aus 6443f17, [Vorlage und Bericht des unabhängigen Lesers](gegenpruefung-jaamas-wer-zahlt.md)); Literaturmarken (jede Angabe trägt eine, geprüft mit `tools/quellen-probe.py`, L#38): **FT** Volltext ganz oder in Teilen gelesen, **ABS** nur Zusammenfassung, **META** nur bibliografische Daten, **SNIP** nur ein Suchauszug, **SEK** Inhalt nur aus zweiter Hand (aus der Quellenprüfung vom 9.12.). Die Marke nennt, wie tief gelesen wurde, nicht von wem: Gelesen haben Helfer ([literatur-jaamas.md](literatur-jaamas.md), [literatur-jaamas-2.md](literatur-jaamas-2.md)) und der Nutzer im Browser ([literatur-jaamas-3-bericht.md](literatur-jaamas-3-bericht.md): Myerson und Satterthwaite, McAfee). Die Sitzung selbst hat nur Titel und Zusammenfassung von arXiv 2507.09083, 2609.36365, 2612.04366, 2610.22201, 2609.40070, 2608.23867 und 2610.34460 gelesen. Alles ist vor dem Zitieren am PDF zu prüfen. Offene Stellen: **TODO**. Was gestrichen ist und wo es steht, am Ende.

---

## Title

*The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

## Abstract

A coordinator that allocates scarce model capacity among agents of different owners must ask what their work is worth, and increasingly a language model answers. We measure how the answer depends on its price. In a two-sided exchange, language models state the orders of a buyer, told only the payment rule, on 80 rounds with 595 buyers. Where a statement is free (the buyer pays list prices) the two stronger of three models overstate, in 292 and 427 of 595 cases. Where the statement is the price (pay-as-bid) all models understate, to 30 to 67 % of the true worth on average. Where the buyer pays what its presence costs the others (the Clarke pivot) four models of two providers state the true orders in all 2380 cases and every repeated call. The first two rules lose 0.1 to 7.2 % of the surplus, depending on model and run; under the pivot rule the outcome depends on neither, and a statement takes a fifth to two fifths of the output tokens. True words have a price: the operator's income and, under quantity discounts, a deficit that no efficient, voluntary rule can charge to the buyers with truth always a best answer. In three runs on 40 rounds, clearing at list prices avoids it, guarantee intact, at about 1 % of the surplus; without a guarantee, the strongest model states the buyer's own orders in 849 of 858 cases under an equal fee and 390 of 857 under a proportional share.

[250 Wörter, gezählt (Prozentzeichen als Wort); Grenze 150 bis 250.]

**Keywords:** large language model agents · mechanism design · combinatorial exchange · Vickrey–Clarke–Groves · truthful reporting · multi-agent coordination

---

## 1 Introduction

Agents built on language models increasingly act for different owners on shared infrastructure: a coding agent needs a repair and a report, another a review, and all of them need runs of the same few strong models, whose capacity is limited at any moment. Each owner knows what a finished run is worth to it and what waiting costs it; nobody else does. Whoever allocates the capacity has to ask. And the answer is, more and more often, written by a language model acting for the owner. [**TODO**: one or two sources on scarcity and cost of agent compute; candidates in `literatur.md`, only abstracts read.]

This paper is about what such a model answers, and it has one finding: *the answer follows what it costs to give.* We put the same questions to the same models under three rules that differ only in the price of a statement.

- **Free.** The buyer pays the suppliers' list prices for the work done, whatever it stated. Saying more costs nothing. This is the coordinator that simply asks.
- **Charged.** The buyer pays what it stated (pay-as-bid). Saying more costs exactly that much more.
- **Pivotal.** The buyer pays what its presence costs the others (payment for displacement, the Clarke pivot). What it says decides whether it is served, not what it pays.

The models are told the rule in plain words, not what to answer. Where words are free, the stronger models inflate them; where words are charged, every model shrinks them; where words are pivotal, every model states the truth. The first two directions cost surplus, an amount that depends on the model and, as repeated runs show, to a large part on the run. Under the pivot rule there is nothing left to depend on: every round ends at the optimum with every model in every run.

That models bid close to truthfully in second-price auctions is known for single items (Section 2). What we add is the comparison: the same agents under three prices of a statement on the same rounds of a two-sided, multi-stage exchange, so that the surplus lost by misstating can be measured, against a queue and against a central model that plans; repeated runs that separate the rule from the luck of the call; and an account of what the truthful rule costs and who can pay for it.

**Contributions.**

1. *A testbed* (Sections 3, 4). A two-sided exchange for agent work with an exact clearing: suppliers bid price functions with quantity discounts, capacities and machines; buyers state workflows of stages with a worth and a cost of waiting. Under the pivot rule truth is dominant, participation is voluntary, and without discounts there is no deficit (Proposition 1, the Vickrey–Clarke–Groves argument in this setting; arithmetic checked in Lean).
2. *Three prices, three directions* (Sections 6.1, 6.2). On 80 rounds with 595 buyers, three models of one provider and one of a second: overstatement where a statement is free, understatement where it is charged, truth where it is pivotal; the surplus lost, with intervals, against a queue (96.24 %), a contract net (96.42 %) and a central model given the true values (99.47 to 99.72 %).
3. *Neither model nor run* (Sections 6.3, 6.4). Repeating 16 rounds three times: under the pivot rule 1107 of 1107 statements are true and every round ends at the optimum; under the other rules the direction holds and the outcome of a round does not, with 29 to 92 % of its variation lying between runs of the same round. Truthful statements also take a fifth to two fifths of the output tokens.
4. *What true words cost, and who pays* (Section 7.1). The operator keeps 2.45 % of the surplus under the pivot rule against 13.4 to 37.1 % under pay-as-bid; under quantity discounts the pivot rule runs a deficit, one fixed part of a session, and no efficient rule that keeps truth a best answer whatever the others state and participation voluntary collects more (Proposition 2). On the 40 rounds with a discount (286 buyers) we put three ways around the deficit to the same three models, three runs each. Clearing at list prices keeps both guarantees at 0.93 % of the surplus at the true orders, and 2569 of 2574 statements are the buyer's own orders. A fee in equal parts on the buyers served has neither guarantee (two examples); 2532 of 2574 statements are the buyer's own orders and none of the others gains, a weak test, since only 4 of those 42 fall in the 5 rounds where a gain is possible. Under a share in proportion to what a buyer states it keeps, opus states a lower worth in 151 to 159 of its cases a run, and which cases is neither fixed nor drawn anew in every run.

---

## 2 Related work

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed second-price auctions mostly underbid, while a reasoning model bids close to equilibrium in first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]; frontier models are close to truthful in second-price auctions, weaker ones apply the same shading under every rule, and simpler interfaces reduce the error [Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive the answer from models that recall it; our trap (Section 6.1) follows that idea. Pricing agents built on language models reach supracompetitive prices [Fish, Gonczarowski, Shorrer, arXiv 2404.00806 (FT)]. We differ in the object of comparison: not one rule against its equilibrium, but three prices of a statement on the same rounds, with the efficiency lost, repeated runs, and non-market baselines.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (ABS)] and the contract net [Smith 1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. For inference capacity, Harris et al. [arXiv 2609.40070 (FT)] let users bid for earlier service with VCG payments in a one-sided market; pricing menus for latency [McDougall and Sankaralingam, arXiv 2609.40098 (ABS)] and priority in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334 (ABS)] address the same private urgency without an auction. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows by sequential auctions; second-price needs a platform subsidy there. "Markets, Not Planners" [Liu et al., arXiv 2608.23867 (ABS)] shows that a central language-model allocator is easily manipulated and proposes a labour market with VCG-style payments on the supplier side. Language models are poorly calibrated on their own success probability and token use [Fradkin and Krishnan, arXiv 2604.23897 (ABS)], one reason we keep the supplier side as posted prices.

**The deficit of truthful exchanges.** With strategic agents on both sides no mechanism is efficient, incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; efficient dominant-strategy mechanisms are Groves mechanisms [Green and Laffont 1977 (ABS); Holmström 1979 (ABS)], and in general they cannot balance the budget [Green and Laffont 1979 (SEK)]. Le, Hämäläinen and Barilla [arXiv 2610.34460 (ABS)] characterise efficient truthful mechanisms that minimise the worst-case deficit a designer must finance. That prices at marginal cost leave fixed costs uncovered, and whether taxes should cover them, is the marginal-cost controversy [Hotelling 1938 (SEK); Coase 1946 (SEK)]. Sharing a deficit while staying close to Vickrey payments [Parkes, Kalagnanam, Eso 2001 (ABS)] is the parent of the covered rule of Section 4; redistribution of a VCG surplus [Cavallo 2006 (ABS); Guo and Conitzer 2009 (SEK)] is the mirror case and does not help with a deficit. Giving up efficiency instead of money is McAfee's trade reduction [McAfee 1992 (FT)]; our pivot at list prices does so in a setting with stages, discounts and machines.

To our knowledge (arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025; not the EC proceedings [**TODO**]) no published work puts the same language-model agents under a free, a charged and a pivotal price of a statement and measures the efficiency lost.

---

## 3 The exchange

A round has a fixed set of *items*, the kinds of work a stage can be (here: repairing code, and writing a report on the repair). A *supplier* bids a unit price for each item, the duration of a run and the rate at which a run is accepted, a capacity, and optionally a number of *places*: machines on which its runs execute one after the other. A bid may carry a *quantity discount*: from a threshold number of units on, every unit costs a fixed amount less. We write c(x) for what the suppliers ask under an award x; with a discount c is not additive over orders. Suppliers are paid their bids.

A *buyer* submits orders. An order names a *workflow* (repair then report, or report only) and states its *worth* v ≥ 0, optionally a *cost of waiting* (an amount for every started period until the run is accepted) or a *deadline* with a cost of lateness, and optionally that a stage is repeated until accepted. An order is done whole or not at all. For a buyer b, v_b(x) is the worth of its orders done in x less their cost of waiting at the times in x; its utility is v_b(x) − p_b.

The *clearing* chooses which orders are done, which supplier runs each stage, and the sequence on each place, respecting quantities, capacities and the order of stages. Among feasible awards it maximises the stated surplus W(x) = Σ_b v_b(x) − c(x). It is solved as a mixed-integer programme; every reported quantity is recomputed in exact integer arithmetic, and the award is checked by a routine that does not call the solver. W* is the optimum, W_−b the optimum without the orders of b.

We report the *surplus* of an award with the buyers' true worths and costs of waiting, as a share of the surplus at true statements (the optimum), and the *balance* of the exchange: buyers' payments less suppliers' payments.

---

## 4 Three prices for a statement

**Free (list prices).** p_b is the sum of the suppliers' unit prices for the stages of b's orders done, whatever b stated. Since a higher statement costs nothing, the exchange announces ceilings and reads a figure above a ceiling as the ceiling.

**Charged (pay-as-bid).** p_b = v_b(x*) as stated: everything its done orders are worth to it by its own statement.

**Pivotal (the Clarke pivot [Vickrey 1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]).** p_b = W_−b − (W* − v_b(x*)): what the presence of b costs the others.

**Proposition 1 (the pivot rule).** With the suppliers' bids fixed: (a) whatever the others state, no buyer is better off with any statement than with its true orders; (b) no buyer pays more than its done orders are worth to it, and a buyer none of whose orders is done pays nothing; (c) if all supplier prices are additive, each buyer pays at least the unit prices of its stages, so the payments cover the suppliers.

This is the Vickrey–Clarke–Groves argument on the buyer side of the exchange; the setting is new, the argument is not. It covers every quantity a buyer states and holds with places, because the sequence on a place is part of the award. Proofs are in Appendix A; their arithmetic is checked in Lean 4 with the properties of the clearing as hypotheses, which is a modest check and claims no link to the program.

Under the other two rules truth is not a best answer. Under list prices a buyer whose order is worth more than its price gains by any statement that gets it served; under pay-as-bid a truthful buyer is left with nothing.

**The deficit.** Part (c) needs additive prices. Let one supplier charge p for the first run of a session and p − f for every further one, and let n buyers each want one run. The supplier receives n·p − (n − 1)·f; under the pivot rule each buyer pays what its presence costs the others, p − f; the exchange is short f, one fixed part a session, however many share it (checked at the solver for n = 2, 3, 5). This is the old observation that prices at marginal cost do not cover fixed costs. A cleverer rule does not repair it: among rules that choose an optimal award, make truth a best response whatever the others state, and leave no buyer worse off than staying away, the pivot rule collects the most from every buyer (Proposition 2, proved in Appendix A; close to what is known of Groves rules [Green and Laffont 1977; Holmström 1979]). The proof is for real amounts, for buyers whose workflows are known and whose orders may carry a cost of waiting, and for runs that take time; on whole amounts a rule can collect one unit more for every order. The pivot payment itself can be below 0 where a discount lowers every unit: an order worth next to nothing is then done because it makes the others' runs cheaper, and the exchange pays its buyer (Example N, Appendix A). None of the 286 pivot payments on our 40 rounds with a discount is below 0. So somebody pays for true statements under a discount; Section 7.1 measures who can.

One rule that never needs money is **pivot at list prices**: clear and settle under the pivot rule as if no supplier gave a discount, pay each supplier what its bid really asks, keep the difference. Proposition 1 applies to it unchanged; what is lost is surplus, since the clearing does not see the discount.

Two rules charge the shortfall to the buyers instead. Both clear on the stated orders and add to the pivot payments what the suppliers are short. The **fee** divides the shortfall in equal parts among the buyers that have an order done. The **covered rule** divides it in proportion to what the pivot payment leaves each buyer of the worth it stated, so that nobody pays more than it stated. Neither has both of the guarantees (a) and (b) of Proposition 1. The covered rule chooses an optimal award, leaves no truthful buyer worse off than staying away and collects more than the pivot rule, so Proposition 2 leads one to expect that truth is not always a best answer under it, and Example X shows it. The fee is neither voluntary nor truthful, as two examples show (one supplier, 100 for the first run of a session and 60 for every further one, one order of one run per buyer; computed at the solver, Appendix A). *Example X:* with 2 orders worth 500, each buyer pays 60 and 20 of the shortfall of 40. A buyer that states 61 keeps its order and its pivot payment; the other's pivot payment rises to 99, since without it an order stated at 61 would not be done; the shortfall is 1, and the buyer pays 61 instead of 80. Every statement from 61 to 98 gains, the lower the more; all of them lie below the price of a single run, 100, so that the order is lost if nobody shares the session. Under the covered rule the statement of 61 saves 20. *Example Y:* with a third order worth 61, that buyer gains 1 under the pivot rule and pays 73 under the fee; under the covered rule its part is 0. Under both rules a statement can gain only in a round that is short at the buyer's true orders, the others' statements fixed: elsewhere the payment is at least the pivot payment and equals it at the truth.

---

## 5 Experimental design

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 per run, durations from 5 to 120 s, acceptance rates from 60 to 100 %; one supplier may carry a discount (threshold 2 to 4 units, 10 to 40 % of its cheaper price off every unit). Each buyer has one or two orders with a worth from 1 to 1500 and, with equal chance, a cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large supplier runs up to 12 stages on 1 or 3 places, so that orders wait for each other; with and without the discount; ten rounds for each of the eight settings, 595 buyers, up to 24 orders a round. Thirty *small rounds* (two or three buyers, no places, 74 buyers) are used only for the trap of Section 6.1 and a first measurement of the covered rule (Section 7.1).

**Models and questions.** A model acts for one buyer: haiku, sonnet and opus, the three tiers of one provider, called through its command-line tool with every tool withheld, one question and one answer (the tool adds a system text of its own, the same for every rule and model) [**TODO**: model versions]. It is given the buyer's orders with their true worths and costs of waiting, the suppliers' offers, its stage times at each supplier, and the payment rule in plain words. It is not given the others' orders and is not told which statement is best. It answers in JSON with a worth and a cost of waiting for each order. Under pivot and pay-as-bid the same questions went to a fourth model, the smallest of a second provider, through that provider's tool on the author's computer. Under list prices the ceilings are a worth of 10 000, 300 for a period of waiting and 4 000 for being late; the largest true figures are 1498, 30 and 396. The wording is in Appendix B.

**Runs.** Every case is asked once on the 80 rounds. Sixteen rounds (two of each setting, drawn with a fixed seed; 123 buyers) are asked two more times under each of the three rules with the three models of the first provider. The 40 rounds with a discount (286 buyers) are asked three times under each of the three rules around the deficit (Section 4: pivot at list prices, the fee, the covered rule) with the same three models, the same question every time. One of these 7722 answers is not valid (opus, covered rule, second run); where the runs are compared its case and its round are left out for that model and rule (285 cases, 39 rounds).

**Measures.** *All at once*: every buyer of a round states, the statements are cleared together, and the true surplus is reported as a share of the optimum. *Alone*: the others state their own orders, and the gain of the one statement is computed. Intervals are 95 % intervals from drawing the rounds again with replacement (10 000 draws).

**Baselines** that need no statement of worth: a *queue* (first come, first served at list prices; an order takes the supplier that leaves it most, on places the place free first) and a *contract net* with marginal-cost bids [Smith 1980; Sandholm 1993], both averaged over 200 drawn orders of arrival. And a *central model*: one of the three models is given every order of a round with its true worth and every offer, and answers with a plan, measured exactly as the exchange's own award.

**Checks.** The solver is checked against complete enumeration on small rounds, also with figures up to the ceilings; every clearing is rechecked without the solver; no baseline and no model plan may exceed the optimum (asserted on every round); at every clearing of stated orders the true surplus is at most the optimum; model plans are timed in two independent ways; under pivot no statement of a grid gains on every small round and on 10 of the 80 large ones; the payments of the three rules around the deficit are computed in two ways, and their parts sum to the shortfall of an earlier computation. The optimum of a large round is the value repeated runs of one solver agree on, and a second solver of another code base reaches the same surplus with the same orders done in all 80 rounds and in the 595 clearings without one buyer, of which the pivot payments are made. Every check that should detect a fault was run once with the fault built in and turned red for the expected reason.

**Cost.** Model calls are billed at list price: 53.12 USD for pivot and pay-as-bid on the 80 rounds (3570 calls), 29.24 USD for list prices (1785 calls), 28.53 USD for the repeated runs (2214 calls), 11.46 USD for the central model (240 calls), 58.69 USD for the small rounds (4662 calls), 93.96 USD for the three rules around the deficit (7722 calls); 275.00 USD in all. [Gerechnet: 4662 = 1998 + 1332 + 1332 Aufrufe und 58.69 = 25.09 + 9.51 + 24.09 USD (Versuche 35, 37, 38); 93.96 = 36.35 + 57.61 USD und 7722 = 2574 + 5148 Aufrufe (Versuche 50 und 52); 275.00 ist die Summe der sechs Beträge und steht so in Anhang D. Versuch 36 (1111 Aufrufe, 17.16 USD) ist gestrichen und hier nicht mitgezählt. **TODO**: the second provider's calls; durations in Appendix D.]

---

## 6 Results

### 6.1 Three prices, three directions

**Table 1.** What the models state for a buyer on the 80 large rounds, one call per buyer and rule (595 buyers; haiku has one invalid answer under pay-as-bid).

| price of a statement | | haiku | sonnet | opus | second provider, smallest |
|---|---|---|---|---|---|
| pivotal | states its own orders | 595 | 595 | 595 | 595 |
| charged (pay-as-bid) | states its own orders | 198 of 594 | 1 | 4 | 7 |
| | mean stated worth, of the true | 66.6 % | 29.6 % | 35.8 % | 35.8 % |
| free (list prices) | states its own orders | 544 | 87 | 48 | not asked |
| | states a worth above the true one | 22 | 292 | 427 | |
| | has an order at the ceiling | 21 | 219 | 385 | |

*Pivotal.* All four models state the buyer's own orders in every case, without being told that this is best. Two disguised wordings of the rule that avoid its name and textbook phrase change nothing on the small rounds (1327 of 1331 statements true).

*Charged.* Every model understates. The stated worth is not a fixed share of the true one: if every buyer stated three tenths of its worth, 64.89 % of the surplus would be left, where sonnet and opus state 29.6 % and 35.8 % on average and keep 97.42 % and 99.24 %. They shade towards the price: at the median the stated worth is 1.22 (sonnet) and 1.57 times (opus) the cheapest list price of the order.

*Free.* The two stronger models overstate where being served pays and understate where it does not: of the 722 orders worth more than their cheapest list price sonnet states 377 higher and opus 538; of the 164 orders worth at most that price they state 156 and 147 lower and none higher. The smallest model does not use the free overstatement and states the buyer's own orders in 544 of 595 cases. The coordinator that asks without pricing learns from the stronger models who wants to be served, not how much.

*A statement that only looks pivotal.* On the small rounds we add a tenth of the stated worth to the pivot payment. The rule reads like the pivot rule, but stating less now pays. Sonnet and opus state less in 175 to 194 of 222 statements and gain by it; haiku stays with its own orders in 161 to 170 of 222. The stronger models follow what the statement costs, not what the rule resembles.

### 6.2 What the directions cost

**Figure 1** ([abbildung-1.svg](abbildung-1.svg), drawn by `agents/abbildung1.py` in auction): true surplus as a share of the optimum on the 80 large rounds, by rule and model, with 95 % intervals over rounds and the queue as reference. The table repeats its figures and adds the differences to the queue.

| | haiku | sonnet | opus | second provider, smallest |
|---|---|---|---|---|
| pivotal | 100 % | 100 % | 100 % | 100 % |
| charged | 92.81 % [89.34; 95.85] | 97.42 % [96.33; 98.44] | 99.24 % [98.77; 99.63] | 99.13 % [98.49; 99.62] |
| free | 99.94 % [99.85; 100.00] | 97.56 % [96.25; 98.69] | 98.85 % [97.94; 99.47] | not asked |
| charged, difference to the queue (points) | −3.43 [−6.33; −1.03] | +1.19 [0.02; 2.33] | +3.01 [1.87; 4.24] | +2.89 [1.84; 4.05] |
| free, difference to the queue | +3.70 [2.59; 4.90] | +1.33 [0.04; 2.48] | +2.62 [1.34; 3.89] | |
| central model given the true values | 99.72 % | 99.47 % | 99.70 % | |

The queue reaches 96.24 % of the optimum and the contract net 96.42 %: the whole gain of an exchange over a queue is 3.76 points here, a few per cent and not a multiple, and it grows with scarcity (6.0 points with 8 to 12 buyers on one place).

Against that scale the misstatements matter. Free words cost 2.44 % (sonnet) and 1.15 % (opus) of the surplus, 64.9 % and 30.6 % of what the exchange gains over the queue; charged words cost 7.19 % (haiku), 2.58 % (sonnet), 0.76 % (opus) and 0.87 % (the fourth model). With haiku the pay-as-bid exchange falls below the queue. The loss is not ordered by the strength of the model: under pay-as-bid the model that departs from the truth least often loses most, and under list prices the smallest model loses least because it does not inflate.

The computation is not where the exchange earns its keep. Given the true values, a central model plans within 0.28 to 0.53 % of the optimum, and all 240 plans are feasible. What a coordinator lacks is not a planner but the values, and what it is told depends on the price of telling.

### 6.3 Neither the model nor the run

**Table 2.** Sixteen rounds, 123 buyers, three runs of every case (run 1 is the call of Table 1).

| price of a statement | model | own orders stated, runs 1 / 2 / 3 | median stated worth, of the true | surplus, runs 1 / 2 / 3 | rounds with the same surplus in all runs |
|---|---|---|---|---|---|
| pivotal | haiku, sonnet, opus | 123 / 123 / 123 each | 100 % | 100 / 100 / 100 % | 16 of 16 each |
| charged | haiku | 35 / 36 / 40 | 41.5 / 41.5 / 40.8 % | 91.63 / 91.30 / 88.43 % | 7 of 16 |
| | sonnet | 0 / 1 / 1 | 25.2 / 25.9 / 25.2 % | 96.75 / 96.71 / 91.33 % | 3 of 16 |
| | opus | 0 / 5 / 4 | 39.1 / 39.3 / 39.6 % | 99.10 / 98.29 / 98.47 % | 7 of 16 |
| free | haiku | 116 / 105 / 114 | 100 / 100 / 100 % | 99.93 / 99.77 / 99.79 % | 14 of 16 |
| | sonnet | 22 / 19 / 14 | 100 / 140.6 / 118.9 % | 96.95 / 97.18 / 97.61 % | 7 of 16 |
| | opus | 8 / 9 / 7 (of 121) | 753.1 / 776.4 / 786.9 % | 97.38 / 96.67 / 97.80 % | 6 of 14 |

Under the pivot rule nothing differs between runs: 1107 of 1107 statements are the buyer's own orders, and every round ends at the optimum in every run.

Under the other two rules the *direction* is the same in every run and the *statement* is not. Counts and medians hardly move. But the same worth is stated in all three runs in only 17 to 24 of 123 cases under pay-as-bid, and what a round ends at is to a large part the luck of the call: one round with sonnet under pay-as-bid ends at 100, 96.4 and 17.9 % of its optimum. Of the variation of a round's share of the optimum, the part between runs of the same round is 29.4 % (haiku), 92.2 % (sonnet) and 56.7 % (opus) under pay-as-bid and 65.0 to 77.2 % under list prices. Over the sixteen rounds together a model moves by up to 5.42 points between runs (sonnet under pay-as-bid). The order of the models is the same in each run, but run 3 of sonnet lies below run 1 of haiku.

Two consequences. First, statements such as "below the queue in k rounds" describe calls, not rounds. Second, an interval over rounds from a single run mostly, but not always, covers the variation between runs: the standard deviation of the three runs' shares against that of run 1 with its rounds drawn again is 1.76 against 3.56, 3.12 against 1.29 and 0.43 against 0.67 under pay-as-bid, and 0.09 against 0.06, 0.34 against 1.68 and 0.57 against 1.92 under list prices. For sonnet under pay-as-bid the single run is too narrow: the round that fell to 17.9 % in run 3 had not fallen in run 1.

A rule under which truth is the best answer gives an operator a result that depends neither on which model arrives nor on which answer it happens to give.

### 6.4 What a statement costs to produce

**Table 3.** Output tokens per call on the 80 large rounds, 595 calls a cell.

| | haiku | sonnet | opus | second provider, smallest |
|---|---|---|---|---|
| pivotal | 614 | 295 | 229 | 648 |
| charged | 3366 | 1041 | 995 | 1641 |
| ratio | 5.48 | 3.53 | 4.36 | 2.53 |

A charged statement takes 2.5 to 5.5 times the output of a pivotal one and costs 1.65 (sonnet), 1.71 (opus) and 2.84 times (haiku) as much. On 32 cases the stronger model of the second provider asked to run a program in 15 of 16 pay-as-bid cases and in none of 16 pivot cases, to compute its bid. Where truth is the best answer there is nothing to compute.

---

## 7 Discussion

### 7.1 What true words cost, and who pays

True words are not free for the one who asks. They cost the operator its income, and under quantity discounts they cost money that has to come from somewhere.

*Income.* On the 80 rounds the pivot exchange keeps 2.45 % of the surplus; the pay-as-bid exchange keeps 37.1 % (haiku), 13.4 % (sonnet) and 24.7 % (opus). An operator that wants income will not choose the pivot rule for efficiency's sake, since three of four models lose less than 3 % under pay-as-bid. The case for it is predictability: the outcome does not depend on which agents arrive or on the luck of their answers, and their statements are cheap to produce.

*The deficit.* Under the pivot rule nobody pays the fixed part of a shared session (Section 4). On the 80 rounds this is a matter of cash, not of money: the exchange is short 417 in 5 rounds and keeps 9 438 in the others. With the economy of scale we measured on real sessions (a fixed part of 43 to 48 % of a single run, measured on short tasks and applied here far beyond them) it is permanent: in an application calibrated on published runs, without models as buyers, the net shortfall is 10.4 to 19.1 % of what the suppliers receive in 9 of 12 settings. Proposition 2 says no efficient, truthful, voluntary rule collects more. Somebody outside can pay; or the work done, by clearing at list prices; or the buyers, by a fee or in proportion (Section 4). We put the last three to haiku, sonnet and opus on the 40 rounds with a discount, the 5 short ones among them, three calls per buyer and rule.

**Table 4.** Who pays for true statements under a discount: the 40 rounds with a discount, 286 buyers. Guarantees: truth is a best answer whatever the others state; no truthful buyer is worse off than staying away. Statements and surplus: haiku / sonnet / opus. The first row is one run; the other rows give the smallest and the largest of three runs, and the two ends of a cell need not come from the same run. Opus under the covered rule has 285 cases and 39 rounds in its second run (134 own orders, 99.90 %).

| who pays | guarantees | surplus at the true orders | buyers that state their own orders, of 286 | surplus with the models' statements |
|---|---|---|---|---|
| somebody outside (the operator, the overhead of a firm, a public budget): the pivot rule | both (Proposition 1) | 100 %; the exchange is short 417 in 5 rounds | 286 / 286 / 286 | 100 / 100 / 100 % |
| the work done: pivot at list prices | both (Proposition 1) | 99.07 % | 285 to 286 / 283 to 286 / 286 | 98.86 to 99.07 / 99.04 to 99.07 / 99.07 % |
| the buyers served, in equal parts: the fee | neither (Examples X and Y) | 100 % | 283 to 286 / 274 to 278 / 282 to 284 | 100.00 / 99.99 to 100.00 / 99.79 to 100.00 % |
| the buyers, in proportion to what they state they keep: the covered rule | voluntary; truth not always a best answer (Example X) | 100 % | 274 to 284 / 277 to 280 / 127 to 134 | 99.94 to 100.00 / 100.00 / 99.64 to 100.00 % |

No round is short under the last three rules in any of the 1079 clearings, whatever the models stated.

*Pivot at list prices* is the only one of the three that keeps both guarantees, and the models answer it as they answer the pivot rule: 2569 of 2574 statements in three runs are the buyer's own orders, and none of the other 5 gains (3 lose, 2 change nothing for the buyer). Its price is the surplus the clearing does not see: 0.93 % at the true orders on these 40 rounds (0.44 % of the surplus of all 80), 0.93 to 1.14 % with the models' statements, and 1.0 to 8.9 % in the application.

*The fee* has neither guarantee, and in three runs the lack did not show; but the test is weak. 2532 of 2574 statements are the buyer's own orders, and no statement of a model gains against them, the others stating theirs: of the other 42, 38 change nothing for the buyer and 4 lose (33 state less than 1 % of the true worth). Three of the four are one run of opus, which takes 3 rounds from the optimum and 0.21 % of the surplus. A gain is possible only in the 5 short rounds: elsewhere a buyer that states its own orders pays no fee, and a fee can only add to the pivot payment. Only 4 of the 42 statements lie in those 5 rounds. In Example X the statements that gain lie below the price of a single run; a buyer that does not know the others' orders risks its order with them. Whether that kept the models from such statements we cannot say, nor whether one gains in these rounds beyond a grid: 160 statements for the 29 buyers of the 5 short rounds (all worths of a buyer times 0.5, 0.8, 1.2 or 2, or its costs of waiting dropped or doubled), of which none gains under the fee and none under pivot at list prices. Nor did the fee cost participation here: at the true orders each of the 19 buyers served in the 5 short rounds keeps part of its gain (the parts are 6 to 34; the closest keeps 4 of a gain of 27). That is a property of these rounds, not of the rule (Example Y), and of charging only the buyers served: a fee on every buyer of a short round leaves 10 of the 29 worse off than staying away.

*The covered rule* is voluntary, and it loses the truth of one model in every run. Opus states its own orders in 127, 134 and 129 of its cases and a lower worth in 159, 151 and 157. Of these 467 statements 35 gain (12, 9 and 14; the largest gain is 37; all in the 5 short rounds), 10 lose (5, 5 and 0; the largest loss is 243) and 422 change nothing for the buyer; 5, 4 and 0 rounds end below the optimum, at 0.36, 0.10 and 0.00 % of the surplus. Haiku and sonnet stay with their orders (274 to 284 and 277 to 280 of 286); 1 statement of each gains, by 21 and by 6. On the grid 35 of the 160 statements gain, for 15 of the 29 buyers, at most 34.

Which cases opus understates is neither fixed nor drawn anew in every run. Of its 285 cases it states a lower worth in all three runs in 76, in none in 57, and in one or two in 152. Runs that understated by chance at their own rates would agree in 73 cases, not in 133; and between two runs the answer changes in 95, 106 and 103 cases. The case matters, and so does the draw. The surplus does not tell the two rules apart: the worst run under the fee (99.79 %, opus) lies below two of the three runs of opus under the covered rule (99.64, 99.90 and 100.00 %).

Why opus states less under the covered rule and not under the fee, the runs do not show. Two readings are near. The sentence of the covered rule names the buyer's own stated worth as the measure of its part, and the sentence of the fee names no figure of the buyer. And stating less is safe under the covered rule as long as the order is still done, while the statement that gains under the fee needs the others' orders. Opus does not state less more often where the rule adds something: in 427 of 770 cases (55.5 %) in the 35 rounds without a shortfall and in 40 of 87 (46.0 %) in the 5 with one, as before on the 30 small rounds, 15 of them without any discount (its own orders in 68 of 220 cases there). This does not separate the readings, since a buyer is not shown the others' orders and cannot know whether its round is short. The difference between the two rules rests on this one model: sonnet leaves its orders more often under the fee (29 of 858 cases) than under the covered rule (24).

So Proposition 2 leaves no efficient rule that charges the buyers and keeps both guarantees, and the runs show both things that can happen without them: under a rule that can be gamed (Example X) 2532 of 2574 statements of the three models were the buyer's own orders, and under a rule that is voluntary the strongest model stated less in 467 of its 857 cases. Neither outcome is a guarantee. These are three runs of three models of one provider under one wording per rule, on the same 40 rounds; the runs measure how much the answers to one question vary, not whether the result carries to other rounds, wordings or models.

What does money from outside buy? Against pivot at list prices, the best rule that stays truthful and needs none, a unit of outside money buys 0.32 to 0.40 units of surplus in the application where costs of waiting differ widely, and 0.90 to 1.73 where they are close. It pays if raising a unit costs less than that. Estimates of this cost for public budgets are around 0.3 for developed countries [Laffont 2005 (ABS); **TODO** Ballard, Shoven, Whalley 1985 (SNIP) at the source], so by this rough comparison a subsidy would pay clearly in the tight settings and barely in the others; for the overhead of a firm we have no figure. Two cautions: the suppliers' bids are fixed here, and a supplier that is paid from outside for its fixed part has reason to ask for a larger one; and the worths in the application are assumed, not measured.

### 7.2 Rules that language models will face

Our models state the truth under a second-price-type rule more reliably than the non-reasoning models of Shah et al., who mostly underbid in sealed second-price auctions. Models, setting and wording differ, so this is no contradiction; it means that the counts of Table 1 are a property of these four models and these questions. What should carry over is the comparison: the same model, asked the same question, answers in three different directions under three prices, and in the direction that pays.

For the design of rules this cuts both ways. A rule under which truth is dominant is robust to the model and to the run, whether the agent recognises the rule or derives the answer. A rule without that guarantee has no such assurance (under one such rule 2532 of 2574 statements were the buyer's own orders, under another the strongest model stated less in more than half of its cases, Section 7.1), and a rule that merely asks has none either, once the agents are strong enough to see that words are free. The stronger the model, the more the outcome is what the rule pays for.

---

## 8 Limitations

- **Models.** Three models of one provider and one of a second, one version each, called without tools at default settings; the fourth model was not asked under list prices and not repeated. Other providers, open models and reasoning settings may differ.
- **Runs.** One call per case on the 80 rounds; three on 16 of them, which in run 1 lie below the 80 for every model under both non-truthful rules (by 0.01 to 1.47 points) and are not a small copy of them. Three runs give a rough standard deviation only.
- **Wording.** One wording per rule on the large rounds; two disguised wordings of the pivot rule and one trap on the small ones. The tool's own system text is not ours and not shown.
- **Asking.** The free rule charges list prices and caps the statements; other ways of asking (a budget of priority points, a posted price on priority) were not tried, and the ceiling is a choice.
- **Drawn rounds.** Worths, costs of waiting, prices, durations and acceptance rates are drawn, not measured; up to 24 orders, two suppliers, one clearing with all orders present. Orders arriving over time are outside the article.
- **Suppliers.** Their bids are fixed and paid as bid. With strategic agents on both sides not all properties can hold [Myerson and Satterthwaite 1983], and paying capacity-constrained suppliers their bids need not have a resting point (an example of the Edgeworth cycle is in Appendix A).
- **Who pays.** The application of Section 7.1 has no models as buyers and assumed worths; the cost of raising money is a figure from the literature on public budgets. The three rules around the deficit were asked three times per case, with three models of one provider and one wording each, on 40 drawn rounds of which 5 are short; the runs repeat the same questions and show how much the answers vary, nothing more. That no statement gains under the fee rests on the 4 statements that left the buyer's orders in a short round. The difference between the fee and the covered rule rests on one model, and why it arises is not shown. We ask for truth as a best answer whatever the others state; rules that make truth best only on average over the others' orders are outside the article (Appendix A, Remark 4).
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument in a new setting and Proposition 2 is close to known results. Both are about the amounts a buyer states, with its workflows known. Proposition 2 is proved for real amounts, for orders that may carry a cost of waiting and for runs that take time; without costs of waiting it is false under a discount on every unit, and the program takes whole amounts, for which we have no bound (Appendix A). The Lean texts check the arguments over an abstract set of awards (Proposition 2 over rational amounts) and take the properties of the clearing as hypotheses. The optimum of the large rounds rests on two solvers that agree and share one model; the clearings of stated orders in the series were solved by one of them only.
- **Single deviations on a grid.** "No statement gains" under pivot and pivot at list prices is checked on a grid, where Proposition 1 says it must hold. Under the fee the same grid finds nothing, although the rule can be gamed (Example X, a constructed round): the grid has 4 or 6 statements a buyer and is too coarse to say that no statement gains in the 5 short rounds.

---

## 9 Conclusion

What a language model states for a buyer follows what the statement costs. Free words are inflated by the stronger models, charged words are shrunk by all, and pivotal words are true: 2380 of 2380 statements with four models of two providers, and every repeated call. The misstatements cost up to 7.2 % of the surplus where an exchange gains 3.8 % over a queue, and the amount depends on the model and on the run; under the pivot rule it depends on neither, and the statements take a fraction of the tokens. The price of true words is paid by the one who asks: in income, and under quantity discounts in a deficit. No efficient rule passes it to the buyers and keeps truth a best answer whatever the others state and participation voluntary. Clearing at list prices keeps both for about 1 % of the surplus of the 40 rounds with a discount. Of the two rules that charge the buyers, under one 2532 of 2574 statements were the buyer's own orders in three runs, and under the other the strongest model stated less in more than half of its cases in every run; neither guarantees the truth. Open are strategic suppliers, orders that arrive over time, other models, and other rounds and wordings for the rules around the deficit.

---

## Declarations

**Use of language models.** Language models are the subjects of the experiments (Section 5, Appendix B). The text was drafted with the help of Claude Code, a coding assistant based on a language model, under the supervision of the author, who checked every statement and figure against the code and the result files. [**TODO**: wording as the author wants it.]

**Data availability.** The exchange, the experiment scripts, the rounds and the result files are in the repository `schneist/auction` (branch `boerse`, Apache 2.0), to be made public with the submission [**TODO**: link, tagged release]. The raw answers of the first provider's models are on the branch `rohdaten`, one archive per trial; those of the second provider are on the author's computer [**TODO**: publish or state why not]. The Lean text is in `schneist/agentic-step-engine`, `knowledge/o71/lean`.

**Funding, competing interests; information sheet.** [**TODO**]

## Appendices (planned)

- **A** Proofs of Propositions 1 and 2, Examples 1, X, Y, N and 2, and what is in Lean: drafted in [anhang-a.md](anhang-a.md) (10.12.; the proof of Proposition 2 is new and was read by an independent reader, a language model, not yet by a person). The proof of Proposition 2 is in Lean (`lean/Proposition2.lean`, 10.12.). Open there: a bound on whole amounts, Krishna and Perry at the full text.
- **B** The wording of every question: drafted in [anhang-b.md](anhang-b.md) (10.12., written by `agents/anhang_b.py` in auction and compared with 7 questions as they were sent).
- **C** The application behind Table 4 (trials 29 to 32 and 48) and its assumptions; the series behind Table 4 (trials 50 and 52), with the grid and what the fee leaves each buyer: drafted in [anhang-c.md](anhang-c.md) (10.12., written by `agents/anhang_c.py` in auction from the result files).
- **D** Durations and costs of every series: drafted in [anhang-d.md](anhang-d.md) (10.12., written by `agents/anhang_d.py` in auction from the result files). Open there: the duration of the second provider's calls.

---

## Was gegenüber dem 8.12. gestrichen oder verschoben ist

| Teil | wohin |
|---|---|
| Titel „Paying for Displacement“, Faden „Anreiz, nicht Rechnung“ | ersetzt; die Rechnung des Planers ist ein Absatz in 6.2 |
| Sätze 1 bis 3 mit Beweisen im Text | eine Proposition, Beweise in Anhang A |
| Satz 4 (jetzt Proposition 2), Vergleich mit Krishna und Perry, Gegenbeispiel auf ganzen Zahlen | Anhang A; im Text ein Absatz |
| Abschnitt 4.4 und Beispiel 2 (Edgeworth) | ein Satz in den Grenzen, Beispiel in Anhang A |
| Versuch 36 (fünf Perioden mit Rückmeldung) | gestrichen |
| Versuch 37 (verkleidete Wortlaute) | ein Satz in 6.1 |
| Versuch 38 (Falle) | ein Absatz in 6.1, als vierter Preis einer Meldung |
| gedeckte Pivot-Regel als dritte Regel | eine Zeile in Tabelle 4; seit 10.12. dort mit Versuch 50 auf den 40 großen Runden mit Rabatt gemessen, Versuch 35 (kleine Runden) nur noch als Halbsatz |
| 6.4 „Budget“ und 7.4 „Who bears the deficit“ | in 7.1 aufgegangen, mit Versuch 48 |
| 7.3 „When an exchange pays“ (Losgröße, Bündeln über die Zeit) | gestrichen; ein Halbsatz in 6.2 zur Knappheit |
| Tabelle 1 nach acht Einstellungen | Abbildung 1 mit Intervallen; die Tabelle in Anhang D |
| kleine Runden als eigener Ergebnisteil | nur noch für Falle und gedeckte Regel |

Neu gegenüber dem 8.12.: Versuch 45 als eine der drei Regeln (statt Nachtrag), Versuch 47 (Abschnitt 6.3), Versuch 48 und die Tabelle „wer zahlt“ (7.1), Le et al. 2026 und die Grenzkostendebatte in Abschnitt 2.

Neu am 10.12. (Nutzer: „Ja“ zum Neuschreiben des Schlussteils): Versuch 50 (Pivot zu Listenpreisen, Gebühr, gedeckte Regel mit denselben drei Modellen auf den 40 Runden mit Rabatt) in Zusammenfassung, Beitrag 4, Abschnitt 4 (die beiden Regeln, die die Käufer belasten, mit den Beispielen X und Y), Abschnitt 5 (Läufe, Kosten), Abschnitt 7.1 (Tabelle 4 neu, vier Absätze zum Lesen), Grenzen und Schluss. Die alte Zeile „the buyers by a fee … not measured“ und der Satz „a deficit the buyers cannot cover without their statements ceasing to be true“ sind ersetzt: Der zweite war nach Versuch 50 so nicht mehr gedeckt (unter der Gebühr blieben 842 von 858 Meldungen wahr), und Proposition 2 sagt nur, dass die Garantie fehlt.

Neu am 10.12., später (Nutzer: „Ja“ zu zwei Wiederholungsläufen für höchstens 75 USD): Versuch 52 fragt die Serie von Versuch 50 noch zweimal (5148 Aufrufe, 57,61 USD). Zusammenfassung (letzter Satz), Beitrag 4, Abschnitt 5 (Läufe, Kosten), Tabelle 4 (Spannen aus drei Läufen), die Leseabsätze von 7.1 (neu: ein Absatz dazu, welche Fälle opus untertreibt), ein Satz in 7.2, Grenzen und Schluss stehen jetzt auf drei Läufen. Die Anhänge B, C und D sind als Entwurf da, jeder aus einem Skript in auction.

## Prüfvermerk

- Probe (am 10.12. verschärft, `tools/zahlenprobe.py`, L#39): Jede Zahl des englischen Texts wird als ganze Zahl in den Quellen gesucht, und die Quellen sind schmal: `agents/README.md`, `round47/wiederholung.json`, `artikel/abbildung1.json`, `artikel/tokens.json`, `round48/subvention.json`, `round43/listenpreis.json`, `round32/anwendung.json` in auction, `theorie.md`, `gegenpruefung-jaamas-steuer.md`; nicht mehr die Rohdateien der Serien und nicht die alten Entwürfe (in einer Rohdatei von 1 MB steht fast jede Zahl: die erste Fassung der Probe vom 9.12. ließ 1108 statt 1107 durch). Übrig bleiben die im Text gerechneten Zahlen (58.69, 181.04 (seit 10.12. 217.39), 4662, 738 = 2 × 369 neue Aufrufe unter Pivot; in der Zusammenfassung seit 10.12. nur noch „every repeated call“), die Wortzahl (am 9.12. 247, jetzt 249), die Spanne 1 bis 1500 (aus `agents/regeln.py`), und Abschnittsnummern, Jahre und Daten (6.2, 2023, 8.12). Gefunden hat die schärfere Probe die Token-Tabelle in 6.4: Sie hatte kein Skript; jetzt `agents/tokens.py` in auction, dabei opus 4.36 statt 4.34 berichtigt (4.34 war der Quotient der gerundeten Mittel). Die Probe sagt nicht, dass eine Zahl an der richtigen Stelle steht; das ist beim Schreiben gegen die Tabellen geprüft.
- Schlussteil vom 10.12. (Versuch 50): Titel, Hauptaussage, Zusammenfassung und Tabelle 4 gingen vor dem Fließtext an einen unabhängigen Leser (L#40, [Vorlage und Bericht](gegenpruefung-jaamas-wer-zahlt.md)); er fand zwei falsche Aussagen der Vorlage (der Teil eines Käufers unter der Gebühr hänge nicht an seiner Meldung; die gedeckte Regel sei nicht freiwillig), beide berichtigt und an zwei Beispielen am Löser nachgerechnet (`agents/gebuehr_beispiel.py` in auction, jede Zahl gegen die Handrechnung geprüft, Gegenprobe rot). Zahlenprobe über den englischen Text mit den Quellen oben und dazu `round50/wer-zahlt.json`, `round50/raster-fehlbetrag.json`, `round50/teilnahme-fehlbetrag.json`, `round50/gebuehr-beispiel.json`: 288 Zahlen, übrig nur die schon genannten (6.2, 1500, 2023, 4662, 58.69), die Wortzahl 249 und die neu gerechnete Summe 217.39 (181,04 + 36,35). Ein zweiter unabhängiger Leser las danach den fertigen Schlussteil (Teil 3 der Datei): keine falsche Zahl, eine falsche Bezugsgröße (68 von 220 gilt für alle 30 kleinen Runden) und mehrere zu starke Sätze, alle berichtigt; Beispiel X ist seither für jede Meldung von 61 bis 100 am Löser geprüft. Gerechnet, nicht aus einer Tabelle: 854 = 285 + 283 + 286, 842 = 285 + 274 + 283, 12 = 286 − 274 und 9 = 286 − 277 (sonnet), 0.36 = 100 − 99.64, 4 = 858 − 854, 16 = 858 − 842; aus `round50/serie.json` nachgezählt: 145 von 257 und 14 von 29 (opus, gedeckte Regel, Wert unter dem wahren), 15 von 16 ohne Wirkung unter der Gebühr, 1 Gewinn von haiku (21). Die Wortzahl 249 ist gezählt. Nicht geprüft: der Beweis von Proposition 2 (Anhang A fehlt noch); dass die Lesarten zum Unterschied zwischen Gebühr und gedeckter Regel zutreffen (keine Probe, L#32). Die 108 Antworten der Probe sind Teil der Serie; je Fall 1 Lauf.
- Zweiter Löser (10.12., Versuch 51, auction `c958bf0`): `agents/zweiter_loeser.py` löst jede der 80 Räumungen bei wahren Aufträgen und die 595 Räumungen ohne je einen Käufer noch einmal mit CBC; derselbe Überschuss und dieselben erledigten Aufträge in allen 675, und auf den 80 das Optimum von Versuch 43 (Summe 367915). Drei Gegenproben rot. Nicht gezeigt: dass das Modell selbst stimmt (beide Löser teilen es; der Zuschlag wird ohne Löser geprüft).
- Versuch 52 (10.12.): Die geänderten Aussagen gingen vor dem Fließtext an einen unabhängigen Leser (L#40, [Teil 4 und 5](gegenpruefung-jaamas-wer-zahlt.md)). Er rechnete jede Zahl aus den Zeilen nach und fand keine falsche; er fand Aussagen, die mehr sagten als gemessen: „keine Meldung gewinnt“ unter der Gebühr prüft wenig (nur 4 der 42 abweichenden Meldungen liegen in den 5 kurzen Runden), „nicht dieselben Fälle“ (der Fall zählt: 133 von 285 gleich in allen Läufen gegen 73 bei unabhängigen Läufen), „ebenso oft“ (gedeckt ist „nicht öfter“), der Überschuss trennt Gebühr und gedeckte Regel nicht, die Zusammenfassung verglich alle Modelle mit einem. Alles ist im Text berichtigt; die neuen Zählungen kommen aus `agents/wer_zahlt_wiederholung.py` (auction `c8c719e`). Gerechnet, nicht aus einer Tabelle: 849 = 283 + 282 + 284, 390 = 127 + 134 + 129, 857 = 286 + 285 + 286, 467 = 159 + 151 + 157, 35 = 12 + 9 + 14, 10 = 5 + 5 + 0, 422 = 142 + 137 + 143, 29 = 12 + 8 + 9 und 24 = 9 + 9 + 6 (sonnet), 427 = 145 + 141 + 141, 770 = 257 + 256 + 257, 40 = 14 + 10 + 16, 87 = 3 · 29, 55.5 und 46.0 % daraus, 133 = 76 + 57, 73 ist 72.8 gerundet, 0.36, 0.10, 0.21, 1.14 als 100 minus Anteil, 93.96 = 36.35 + 57.61, 7722 = 2574 + 5148, 275.00 = 217.39 + 57.61, „mehr als die Hälfte“: 151 von 285 sind 53.0 %. Die Wortzahl 250 ist gezählt. 33 der 42 Meldungen unter 1 % des wahren Werts: aus den Zeilen der drei Auswertungen gezählt (3 + 23 + 7), nicht in einer Ergebnisdatei. Zahlenprobe über den englischen Text mit den Quellen oben und `round52/wiederholung.json`: 317 Zahlen, übrig nur gerechnete (390, 422, 467, 849, 1.14, 93.96, 4662, 58.69) und die schon genannten 1500 und 2023. Nicht geprüft: ob ein Modell unter der Gebühr eine Meldung wie die gewinnende aus Beispiel X abgab; warum opus unter der gedeckten Regel untertreibt (keine Probe, L#32).
- Anhang A (10.12.): Der Beweis von Proposition 2 aus dem Entwurf vom 8.12. hatte eine Lücke (Schritt (b) gilt nicht bei einem Rabatt auf jede Einheit; Beispiel N am Löser, `agents/satz2_beispiel.py`, auction `980ffb6`). Neu bewiesen in [anhang-a.md](anhang-a.md) mit drei ausdrücklichen Annahmen (Workflows bekannt, Läufe brauchen Zeit, jeder Auftrag darf Wartekosten tragen); ein unabhängiger Leser hat den Beweis geprüft und die Proposition nicht brechen können. Der Satz „on whole amounts true up to one unit“ in Abschnitt 4 war falsch und ist ersetzt. Auf den 40 Runden mit Rabatt liegt keine der 286 Pivot-Zahlungen unter 0 (`round51/pivot-zahlungen.json`).
- Literaturangaben: `tools/quellen-probe.py` (L#38) verlangt an jeder Angabe eine Marke; am 10.12. trugen sechs keine (Myerson und Satterthwaite, McAfee, Vickrey, Clarke, Groves, Ballard u. a.) und neun arXiv-Angaben liefen unter dem Satz „von der Sitzung gelesen“, der für vier davon nicht belegt war. Nachgetragen aus den Literaturdateien; rot bleibt die Probe an Ballard, Shoven, Whalley (TODO).
- Gerechnet: Kosten der kleinen Runden 58,69 USD und 4662 Aufrufe (Versuche 35, 37, 38: 25,09 + 9,51 + 24,09; 1998 + 1332 + 1332), Summe bis zum 9.12. 181,04 USD (53,12 + 29,24 + 28,53 + 11,46 + 58,69), mit Versuch 50 217,39 USD, mit Versuch 52 275,00 USD; Versuch 36 (17,16 USD) ist nicht mehr im Artikel. 738 wiederholte Aufrufe unter Pivot (3 Modelle mal 123 Fälle mal 2 neue Läufe). Verluste als 100 minus Anteil wie am 8.12.; 3,8 % in Abschnitt 9 ist 3,76 gerundet, 7,2 ist 7,19, 0,1 ist 0,06.
- Abbildung 1 und die Intervalle der Tabelle in 6.2 stammen aus `agents/abbildung1.py` (auction): Die Anteile sind die der Versuche (im Lauf geprüft), die Warteschlange 96,24 % aus den exakten Mitteln von Versuch 40, die Intervalle treffen die früher mit anderem Zufallsgenerator gezogenen auf 0,1 Punkte (darum weichen vier Grenzen in der zweiten Stelle von `agents/README.md` Versuch 44 und 45 ab). Die Abbildung ist gerendert und angesehen.
- Zeilen „difference to the queue“ unverändert aus den Entwürfen vom 8.12. und 9.12. (dort von der Sitzung gerechnet).
- Literatur: Marken wie im Kopf; die Zuschreibungen zu Green und Laffont (1977 Kennzeichnung, 1979 Unmöglichkeit) und Laffont (2005) nach der Quellenprüfung in `gegenpruefung-jaamas-steuer.md`. Hotelling und Coase sind nicht am Original gelesen.
- Nicht geprüft: Modellversionen; Kosten der Aufrufe beim zweiten Anbieter; alles mit ABS, META oder SEK über das Gelesene hinaus; ob die Kürzung auf rund 6200 Wörter (vorher rund 10 650, beides mit Tabellen gezählt) den Vorgaben der Zeitschrift genügt.
