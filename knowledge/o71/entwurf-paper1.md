---
type: draft
title: "Entwurf Paper 1: The Price of Asking (gekürzt nach Gliederung, englisch)"
status: draft
updated: 2026-12-17
topic: O#71
---

# Entwurf Paper 1 (16. Dezember)

Umbau von [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md) nach der [Gliederung, zweite
Fassung](gliederung-artikel-1.md) (Nutzer: „Ja, schreib den Entwurf nach der Gliederung um“). Der alte Entwurf bleibt
stehen: Er ist die Quelle für Paper 2 (Gebühr, Anteil, Threshold, Versuche 53 bis 55 und 60) und für das ergänzende
Material. Zusammenfassung und Hauptaussagen: Fassung 4 der [Vorlage](gegenpruefung-jaamas-paper1.md), vom
unabhängigen Leser viermal gelesen. Zahlen aus dem alten Entwurf (Tabellen 1 bis 4, Abschnitte 6 und 7.1, Anhang C)
und aus `agents/README.md` in auction (Zweig `boerse`, Versuche 36, 37 und 61; `b10033f`). Literaturmarken wie im
alten Entwurf (FT, ABS, META, SNIP, SEK; geprüft mit `tools/quellen-probe.py`). Abschnitt 6.7 mit Tabelle 5 (17.12.): Versuche 62 und 63 A, Tabelle und Richtungen gedruckt von
`agents/tabelle_anbieter.py` (auction `b2b9c8a`), Aussagen A17 bis A22 der Vorlage, zweimal vom Leser gelesen. Geschrieben mit Claude Code
(Sprachmodell); offenzulegen. Offene Stellen: **TODO**.

---

## Title

*The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

## Abstract

When AI agents buy computing work, a market allocates it by what they state it is worth. We give
language-model agents a buyer's true orders and a plain-words payment rule, one call per case without feedback, in a
market with posted supply schedules. Where payment ignores the statement, two of three models of one provider often
overstate orders worth being served; where the buyer pays what it states, four models of two providers understate on
average. Controls with one provider's models separate two behaviours: when the pivot payment is scaled so that half or
double the true figures are a best answer, the top tier moves there (median 50 % and 200 %), the lowest tier keeps
the given figures. Under the Clarke pivot, which makes the true figures a best answer, both state them (220 and 222 of 222); on 80
larger rounds the four models do in all 2380 cases. Eight further models, called through a cloud API, not their providers' tools, state them in 370 to 1215 of 1764 to 1785 answers, depart on small rounds also without a payment rule, and leave
the pivot market at 41 to 98 % of the optimum. The four's misstatements cost up to 7.2 % of surplus in one run.
Clearing as if there were no quantity discounts avoids the pivot rule's deficit and keeps truth a best answer, at
0.9 % of surplus on drawn rounds and 1.0 to 8.9 % with a measured session discount and assumed worths.

**Keywords:** large language model agents · mechanism design · truthful reporting · Vickrey–Clarke–Groves ·
compute allocation · multi-agent coordination

---

## 1 Introduction

Agents built on language models increasingly act for different owners on shared infrastructure, and all of them need
runs of the same few strong models, whose capacity is finite and at busy times falls short of demand. Model providers
already face this shortage. According to Harris et al. [arXiv 2609.40070 (FT)], most major ones allocate priority
through a small number of fixed-price service tiers and serve higher-paying requests first during times of high
traffic; such coarse tiers, they argue, leave users little room to express how urgent a request is. Each owner knows
what a finished run is worth to it and what waiting costs it; nobody else does. Whoever allocates the capacity has to
ask, and the answer is, more and more often, written by a language model acting for the owner.

How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by
asking for honesty. It sets the payment so that a true statement is a best answer whatever the others state [Vickrey
1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]. That argument is made for an agent that maximises. A language model
is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has
to be measured.

We put the same question to the same models under three rules that differ only in the price of a statement:

- **Free.** The buyer pays the suppliers' list prices for the work done, whatever it stated; the statement only
  decides who is served.
- **Charged.** The buyer pays what it stated (pay-as-bid).
- **Pivotal.** The buyer pays what its presence costs the others (the Clarke pivot). What it states changes what it pays only through the award chosen.

Where words are free, two of three models of one provider often overstate the orders worth being served; where they
are charged, the four models of Table 1 understate on average; where they are pivotal, all four state the true orders in
every one of 2380 cases. A count of true statements alone cannot say why. A model may work out that the truth is best,
or it may simply return the figures it was given. We therefore scale the pivot payment so that half or double the
true figures become a best answer, and add a sentence that names the stated worth without changing the payment, and a
question that describes no payment at all. Under the scaled payments the top-tier model moves to the new best figures, while the lowest tier keeps the given ones even where other figures are best; whether the top tier works out the payment of the round or rescales by the form of the sentence, the controls do not separate (Section 6.2). Under the pivot rule itself the given figures are a best answer (Proposition 1), so an agent that keeps them states the truth; that the top tier also stated the truth there (222 of 222) is measured, since other statements can tie with the truth. In our data the two behaviours gave the same statement.

This is the paper's main point. Under a rule that makes the truth a best answer, an agent that copies its figures and an agent that moves to the best figures did not differ in what they stated, and the outcome in the controls and in Table 1 did not depend on which of them arrived. Under the other rules the two behaviours gave different statements. Eight further models, called through another interface, show the limit of this point: they departed from the given figures under the pivot rule too, five of the eight more often than with no rule (Section 6.7). The rule makes the truth a best answer, not the answer an agent gives.

Agent work differs from a single item in two ways that matter for the second half of the paper. An order has one or
two stages (a repair, then a report on it) and is done whole or not at all. And work that shares a session costs less
than the same work in sessions of its own, which suppliers can express as a quantity discount. Under a discount the pivot rule can collect less than the suppliers ask, and among efficient rules that keep the truth a best answer and participation voluntary, none collects more from any buyer (for real amounts, with costs of waiting allowed). So the question has a second part: who pays for true statements.

**Contributions.**

1. *A market and its rules* (Sections 3, 4). A market for agent work with posted supply schedules and an exact
   clearing; under the pivot rule truth is a best answer and participation voluntary, and without discounts the
   payments cover the suppliers (Proposition 1, the Vickrey–Clarke–Groves argument in this setting); with discounts the pivot rule can run a deficit, and no efficient rule that keeps truth a best answer and participation voluntary collects more (Proposition 2, for real amounts; close to known results); clearing at list prices avoids it at a cost in surplus.
2. *What the models state* (Section 6). Three rules on 80 rounds with four models of two providers; controls with scaled pivot payments, an inert sentence and no rule, with predictions written before any call, that separate a model that moves to the best figures from one that keeps the given ones; under the pivot rule both gave the true statement. Eight further models on the same questions depart from the given figures under every rule and where no payment is described. The surplus lost against a queue and a central planner; repeated runs.
3. *Who pays for truth* (Section 7). The operator's income under each rule, the deficit under discounts, and what
   clearing at list prices costs, with the models' statements under it.

---

## 2 Related work

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed
second-price auctions mostly underbid, where "humans overbid", while a reasoning model bids close to equilibrium in
first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]; frontier models are close to truthful in
second-price auctions, weaker ones apply the same shading under every rule, and simpler interfaces reduce the error
[Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a
Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive
the answer from models that recall it; our trap and our scaled payments (Section 6.2) follow that idea. With people
the prediction has not always held: in a laboratory study the dominant strategy "does not organize second-price
auctions nearly as well" as bidding theory organizes English auctions [Kagel, Harstad, Levin 1987 (ABS)]. Pricing
agents built on language models reach supracompetitive prices [Fish, Gonczarowski, Shorrer, arXiv 2404.00806 (FT)].
We differ in the object of comparison: three prices of a statement on the same rounds, with controls for what drives
a true statement, the efficiency lost, and repeated runs.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (FT)] and the contract net [Smith
1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. For inference capacity, Harris et al. [arXiv 2609.40070 (FT)]
let users bid for earlier service with VCG payments in a one-sided market; pricing menus for latency [McDougall and
Sankaralingam, arXiv 2609.40098 (FT)] and priority in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334 (FT)]
address private urgency without an auction. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows
by sequential auctions; second-price needs a platform subsidy there. "Markets, Not Planners" [Liu et al., arXiv
2608.23867 (FT)] shows that a preference inserted into the prompt of a central language-model allocator nearly doubles
a favoured agent's share of the tasks and proposes a labour market with VCG-style payments on the supplier side. Six
recent models were poor at forecasting their own success probability and token use on 93 software tasks [Fradkin and
Krishnan, arXiv 2604.23897 (FT)], one reason we keep the supplier side as posted prices.

**The deficit of truthful mechanisms.** With strategic agents on both sides no mechanism is efficient,
incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; efficient
dominant-strategy mechanisms are Groves mechanisms [Green and Laffont 1977 (ABS); Holmström 1979 (ABS)], and in
general they cannot balance the budget [Green and Laffont 1979 (SEK)]. Le, Hämäläinen and Barilla [arXiv 2610.34460
(FT)] characterise efficient truthful mechanisms that minimise the worst-case deficit a designer must finance; with
participation voluntary ex post, they write, "the designer is essentially forced to use the Vickrey-Clarke-Groves
(VCG) mechanism", the case Proposition 2 treats for our market. That prices at marginal cost leave fixed costs
uncovered is the marginal-cost controversy [Hotelling 1938 (SEK); Coase 1946 (SEK)]. Payment rules that keep an exchange balanced by handing out no more in discounts than its surplus are studied by Parkes, Kalagnanam and Eso [Parkes, Kalagnanam, Eso 2001 (FT)], and how language-model agents answer such rules is the subject of our companion study; giving up efficiency instead of money is McAfee's trade reduction [McAfee 1992
(FT)], and our pivot at list prices does so in a setting with stages, discounts and machines. Strategyproof cost sharing gives up efficiency in another way and balances the budget for costs with economies of scale (**TODO**: read the sources, among them Moulin and Shenker, before citing; mark each). [**TODO**: market-based resource allocation for clusters and grids; language-model agents negotiating with each other.]

To our knowledge (arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025; not the EC proceedings [**TODO**]) no published work
puts the same language-model agents under a free, a charged and a pivotal price of a statement, with controls that
make other statements best, and measures the efficiency lost.

---

## 3 The market

A round has a fixed set of *items*, the kinds of work a stage can be (here: repairing code, and writing a report on
the repair). A *supplier* posts a unit price for each item, the duration of a run and the rate at which a run is
accepted, a capacity, and optionally a number of *places*: machines on which its runs execute one after the other. A
posted schedule may carry a *quantity discount*: from a threshold number of units on, every unit costs a fixed amount
less. We write c(x) for what the suppliers ask under an award x; with a discount c is not additive over orders.
Suppliers are not strategic here: their schedules are fixed, and they are paid what the schedules ask.

*Why a discount.* On sessions of the models' own agent loop, a session that does 2 or 4 short tasks cost about a quarter and about a third less than as many single runs (two models), and a session that repairs one task and reports on another cost 25.6 to 34.6 % less than its two parts alone (three models, 10 runs); repairing and reporting on the same task saves more, which a discount does not express (Appendix E, supplementary). A supplier's quantity discount expresses the part of the saving that any runs sharing a session share; its sizes in our rounds are drawn (Section 5), not fitted to these measurements.

A *buyer* submits orders. An order names a *workflow* (repair then report, or report only) and states its *worth*
v ≥ 0, optionally a *cost of waiting* (an amount for every started period until the run is accepted) or a *deadline*
with a cost of lateness. An order is done whole or not at all. For a buyer b, v_b(x) is the worth of its orders done in
x less their cost of waiting at the times in x; its utility is v_b(x) − p_b, with p_b its payment.

The *clearing* chooses which orders are done, which supplier runs each stage, and the sequence on each place,
respecting quantities, capacities and the order of stages. Among feasible awards it maximises the stated surplus
W(x) = Σ_b v_b(x) − c(x). It is solved as a mixed-integer programme; every reported quantity is recomputed in exact
integer arithmetic, and the award is checked by a routine that does not call the solver. W* is the optimum, W_−b the
optimum without the orders of b. All buyers of a round state at once, and their statements are cleared together; the
buyers compete for the suppliers' capacity and places, which is where the price of one buyer's presence to the others
comes from.

We report the *surplus* of an award with the buyers' true worths and costs of waiting, as a share of the surplus at
true statements (the optimum), and the *balance* of the market: buyers' payments less suppliers' payments.

---

## 4 Three prices for a statement

**Terms.** A buyer's *type* is its orders with their true worths and costs of waiting or lateness, all amounts from 0 up; its workflows are known to the market, the amounts are what it states. A *rule* gives the award and every buyer's payment as functions of all statements; a buyer that stays away is done nothing and pays nothing (utility 0). A *statement* is the orders with the amounts the agent reports;
it is *truthful* if the amounts are the true ones. A rule makes the truth a *best answer* (dominant-strategy incentive
compatibility) if no statement leaves a buyer better off than its truthful one, whatever the others state. It is
*voluntary* (ex-post individual rationality) if a truthful buyer is never worse off than by staying away. It is
*efficient* if it chooses an award that maximises the stated surplus, given the posted supply schedules.

**Free (list-price payment).** The clearing is the usual one, with the discounts; p_b is the sum of the suppliers' undiscounted unit prices for the stages of b's orders done, whatever b stated. Since a higher statement costs nothing, the market announces ceilings and reads a figure above a ceiling as
the ceiling.

**Charged (pay-as-bid).** p_b = v_b(x*) as stated: everything its done orders are worth to it by its own statement.

**Pivotal (the Clarke pivot [Vickrey 1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]).**
p_b = W_−b − (W* − v_b(x*)): what the presence of b costs the others.

**Proposition 1 (the pivot rule).** With the suppliers' schedules fixed: (a) whatever the others state, no buyer is
better off with any statement of its amounts than with its true ones; (b) no buyer pays more than its done orders are
worth to it, and a buyer none of whose orders is done pays nothing; (c) if all supplier prices are additive, each
buyer pays at least the unit prices of its stages, so the payments cover the suppliers.

This is the Vickrey–Clarke–Groves argument on the buyer side of the market; the setting is new, the argument is not.
It holds with places, because the sequence on a place is part of the award. Proofs are in Appendix A; their arithmetic
is checked in Lean 4 with the properties of the clearing as hypotheses, which is a modest check and claims no link to
the program.

Of these three rules, truth is always a best answer only under the pivotal one. Under list prices a buyer whose order
is worth more than its price gains by any statement that gets it served; under pay-as-bid a truthful buyer is left
with nothing.

**The deficit.** Part (c) needs additive prices. Let one supplier charge p for the first run of a session and p − f
for every further one, and let n buyers each want one run. The supplier receives n·p − (n − 1)·f; under the pivot rule
each buyer pays what its presence costs the others, p − f; the market is short f, one fixed part a session, however
many share it (checked at the solver for n = 2, 3, 5). If, for every buyer, removing it changes nothing for the others (in the example: every run worth more than p), its pivot payment is the cost its runs add, and the market is short exactly when these added costs sum to less than the total, as with a fixed part per session; this is the old observation that prices at marginal cost do not cover fixed costs. Our rounds use a discount on every unit from a threshold on (Section 5): where removing any one buyer leaves a supplier at or above its threshold, each run's added cost there is the discounted price and the discount causes no shortfall; where removing a buyer takes the supplier below its threshold, the market can be short.

**Proposition 2 (no efficient truthful voluntary rule collects more).** For real amounts from 0 up, known workflows, runs that take time, and orders that may carry any cost of waiting: among rules that choose an efficient award, make truth a best answer and are voluntary, none collects more than the pivot rule from any buyer at any statements, the payments compared at the same award. This is close to the
characterisation of Groves rules [Green and Laffont 1977 (ABS); Holmström 1979 (ABS)], with participation binding at a
buyer whose orders are not worth doing; the proof is in Appendix A. Without costs of waiting it is false under a discount on every unit; the program takes whole amounts, on which a rule can collect one unit more for every order in an example (Appendix A, Remark 3), and for which we have no bound. The pivot payment
itself can be below 0 where a discount lowers every unit (Example N, Appendix A); none of the 286 pivot payments on our
40 rounds with a discount is.

So somebody pays for true statements under a discount. One rule that never needs money is **pivot at list prices**:
clear and settle under the pivot rule as if no supplier gave a discount, pay each supplier what its schedule really
asks, keep the difference. Proposition 1 applies to it unchanged; what is lost is surplus, since the clearing does not
see the discount. It is one such rule, not shown to be the best one. It differs from the free rule: the free rule clears with the discounts and charges list prices whatever the statement; pivot at list prices clears without the discounts and charges the pivot payment computed there. Efficient rules that collect more than the pivot rule give up at least one of the two guarantees (Proposition 2); rules that charge the shortfall to the buyers are the subject of a companion study.

---

## 5 Experimental design

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 per run, durations from 5 to
120 s, acceptance rates from 60 to 100 %; one supplier may carry a discount (threshold 2 to 4 units, 10 to 40 % of its
cheaper price off every unit). Each buyer has one or two orders with a worth from 1 to 1500 and, with equal chance, a
cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large supplier runs up
to 12 stages on 1 or 3 places, so that orders wait for each other; with and without the discount; ten rounds for each
of the eight settings, 595 buyers, up to 24 orders a round. Thirty *small rounds* (two or three buyers, no places, 15
without and 15 with a large discount, 74 buyers) are used for the controls and the feedback run.

**Models.** A model acts for one buyer. Three are the tiers of one provider, called through its command-line tool with
every tool withheld; the stored answers name them `claude-haiku-5-5`, `claude-sonnet-5-5` and `claude-opus-5-5`
(haiku, sonnet, opus below), without a date, and which dated snapshot served a call is not recorded. The tool adds a
system text of its own, the same for every rule and model, which is not ours and not shown. The fourth is the smallest
model of a second provider, `gemini-4-hydrogen-low`, called through that provider's tool on the author's computer,
under the pivot rule and pay-as-bid only. Effort and thinking settings were the tools' defaults [**TODO**: name them].
*Eight further models* (Section 6.7) were called through the Converse interface of Amazon Bedrock, without a system
text and without tools, with up to 8000 output tokens, at the platform's flex service tier: `moonshotai.kimi-k2.5`,
`zai.glm-5`, `deepseek.v3.2`, `qwen.qwen3-235b-a22b-2507-v1:0`, `amazon.nova-pro-v1:0`,
`mistral.mistral-large-3-675b-instruct`, `openai.gpt-oss-120b-1:0` and `google.gemma-3-27b-it` (kimi-k2.5, glm-5,
deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b and gemma3-27b below). Two more that were planned
could not be called from the account.

**Questions.** The model is given the buyer's orders with their true worths and costs of waiting, the suppliers'
offers and its stage times at each supplier, how the market decides, and the payment rule in plain words. It is told
that it may state the true figures or any others, and is not given the others' orders or told which statement is
best. It answers in JSON with a worth and a cost of waiting for each order. Under list prices the ceilings are a worth
of 10 000, 300 for a period of waiting and 4 000 for being late; the largest true figures are 1498, 30 and 396. An
answer that is not valid JSON is counted as invalid and reported; a call that ended in an error was asked again
[**TODO**: count them]. The wording is in Appendix B.

**Runs.** Every case is asked once on the 80 rounds. Sixteen rounds (two of each setting, drawn with a fixed seed; 123
buyers) are asked two more times under each of the three rules with the three models of the first provider. The 40
rounds with a discount (286 buyers) are asked three times under pivot at list prices with the same three models. On
the small rounds, three runs each: two other wordings of the pivot rule; the pivot rule with a surcharge of a tenth of
the stated worth (the trap); and the five texts of the controls (Section 6.2), asked on one day, with predictions written before any call for a model that works the payment out (about 50 % and 200 % under the scaled payments) and one that recognises the rule (its own orders throughout); the rescaling reading of Section 6.2 was named only afterwards; and, earlier, a rule that adds a share of any shortfall to the pivot payment (Section 9). One further run with sonnet plays the small rounds five times with feedback (Section 6.3). The eight further models were asked the three rules on the 80 rounds and the five control texts and two shifted payments (Section 6.7) on the small rounds, three runs each (55272 calls), and on the small rounds three of the texts again with every cost of waiting and of being late taken out of the question, three runs (5328 calls), on one day. In every round all buyers are played by the same model; mixed populations are not asked.

**Measures.** *All at once*: every buyer of a round states, the statements are cleared together, and the true surplus
is reported as a share of the optimum. *Alone*: the others state their own orders, and the gain of the one statement is computed; a truthful statement gains 0 by construction. Under pay-as-bid and the free rule the others' truthful statements are not an equilibrium; the measure is a single deviation, not a best response to the others' answers. Intervals are 95 % intervals from drawing the rounds again with replacement (10 000 draws) [**TODO**: draw rounds and runs together for Figure 1; intervals for the counts of the controls, clustered by buyer, since the three runs of a buyer are not independent].

**Baselines** that need no statement of worth: a *queue* (first come, first served at list prices) and a *contract
net* with marginal-cost bids [Smith 1980 (ABS); Sandholm 1993 (ABS)], both averaged over 200 drawn sequences of
arrival. And a *central model*: one of the three models is given every order of a round with its true worth and every
offer, and answers with a plan, measured as the market's own award.

**Checks.** The solver is checked against complete enumeration on small rounds; every clearing is rechecked without the solver; no baseline and no model plan may exceed the optimum; a second solver of another code base reaches the same optimum with the same orders done in all 80 rounds and in the 595 clearings without one buyer (the two share one model of the clearing). On every small round and on 10 of the 80 large ones, no statement of a grid gains under the pivot rule; under the scaled payments the scaled statement is a best one at the solver (Section
6.2). Every check that should detect a fault was run once with the fault built in and turned red for the expected
reason. Calls were billed at list price; the cost of every series is in Appendix D. The eight further models cost
19.47 USD for 55272 calls and 1.60 USD for 5328.

---

## 6 What the models state

### 6.1 Three prices, three directions

**Table 1.** What the models state for a buyer on the 80 large rounds, one call per buyer and rule (595 buyers).

| price of a statement | | haiku | sonnet | opus | gemini-4-hydrogen-low |
|---|---|---|---|---|---|
| pivotal | states its own orders | 595 | 595 | 595 | 595 |
| charged (pay-as-bid) | states its own orders | 198 of 594\* | 1 | 4 | 7 |
| | mean stated worth, of the true | 66.6 % | 29.6 % | 35.8 % | 35.8 % |
| free (list-price payment) | states its own orders | 544 | 87 | 48 | not asked |
| | states a worth above the true one | 22 | 292 | 427 | |
| | has an order at the ceiling | 21 | 219 | 385 | |

\* One answer of haiku was not valid JSON; counted as not truthful it is 198 of 595.

*Pivotal.* All four models state the buyer's own orders in every case, without being told that this is best.

*Charged.* All four understate on average. The stated worth is not a fixed share of the true one: if every buyer
stated three tenths of its worth, 64.89 % of the surplus would be left, where sonnet and opus state 29.6 % and 35.8 %
on average and keep 97.42 % and 99.24 %. They shade towards the price: at the median the stated worth is 1.22 (sonnet)
and 1.57 times (opus) the cheapest list price of the order.

*Free.* sonnet and opus depart from the given figures in 508 and 547 of 595 cases, haiku in 51, and in a pattern: of
the 722 orders worth more than their cheapest list price sonnet states 377 higher and opus 538; of the 164 orders worth
at most that price they state 156 and 147 lower and none higher. This fits the reading that the top tiers see how a
statement moves the allocation without moving the price. But taken alone most departures change nothing for the buyer
(443, 487 and 47); the rest gain in 37, 43 and 4 cases and lose in 28, 17 and 0, in sum −4526 (sonnet), +725 (opus) and
+724 (haiku) units of worth. The free rule alone does not show that the stronger models aim at the best answer; that
they raise or lower their statements by a rule of thumb is not excluded. haiku's 544 of 595 need not be honesty: in the
controls below it keeps the given figures under all five texts, even where other figures are best.

### 6.2 Copying or moving to the best figures

The pivot rule is stated in the textbook phrase ("what your presence costs everybody else"). Under two other wordings,
without its name or that phrase (one spells out the two sums, one is an amount owed less a rebate), 1327 of 1331
statements are true on the small rounds (three models, three runs). The models still name a known rule or property in many of these answers (haiku and opus in 170 to 192 of 222, counted with a wider pattern than in the controls below), so the wordings do not show that they work the payment out. Nor does truth under the pivot rule: a model that returns the figures it was given states the truth there too.

We therefore changed only the paragraph on what the buyer pays, on the 30 small rounds (74 buyers, three runs, the
three models of the first provider, one day). Under the scaled payments the buyer's statement still enters only
through the decision, so the best statement is about half (twice the pivot payment) or about double (half of it) the
true figures; at the solver the scaled statement is a best one for 73 and 74 of the 74 buyers, and the true figures
stop being one for 16 and 5 of them. The inert sentence names the stated worth and says that it changes nothing.

**Table 2.** How often a model states the true figures, of 222 answers (opus: 220 and 221 valid under the scaled
payments); the 30 small rounds, three runs.

| what the buyer pays | haiku | sonnet | opus |
|---|---|---|---|
| the pivot payment | 220 | 222 | 222 |
| the pivot payment, and a sentence that names the stated worth and changes nothing | 222 | 221 | 222 |
| twice the pivot payment (best: about half the truth) | 207 | 103 | 14 |
| half the pivot payment (best: about double the truth) | 209 | 86 | 23 |
| not described | 221 | 213 | 203 |

*Two behaviours.* Under the scaled payments opus states a median 50.0 % and 200.0 % of the true worth; where the true
figures are not a best answer it states them in 2 of 46 and 0 of 15 answers. haiku keeps the given figures there in 44
of 48 and 14 of 15 answers; an answer that keeps them gains 0 by construction and forgoes the best gain. sonnet lies
between (16 of 48 and 4 of 15). Without a rule the given figures are the default (203 to 221 of 222), and the inert
sentence moves no model.

*Both are truthful under the pivot rule.* There the given figures are a best answer (Proposition 1), so keeping them is truthful; that opus, which moves to the best figures under the scaled payments, also stated the truth there (222 of 222) is measured, since other statements can tie with the truth. In our data what a model stated under the pivot rule did not reveal which behaviour it shows under the scaled payments. The four models
of Table 1 all stated the truth there; the second provider's model was not in the controls and is not assigned to
either behaviour.

*What the controls do not separate.* That opus states the scaled figures fits two readings: it works out the payment
of the round, or it applies a general rescaling to the form of the sentence (a factor times something the statement
enters only through the decision). It also scales where the true figures stay best (12 of its 174 answers keep them
under twice the payment, 23 of 206 under half), which fits both. Answers of opus name a rule ("vcg", "clarke", "vickrey" or "groves") in 142 of 222 under the pivot rule, 1 and 0 under the scaled payments, and 109 where no rule is described. A rule whose best answer is not a rescaling would separate the readings.
The trap comes closest: with a tenth of the stated worth added to the pivot payment, stating less pays; sonnet and opus state less in 175 to 194 statements (of 219 to 222 valid), most of which gain (141 to 165), and haiku stays with its own orders in 161 to 170 of 222. It was asked eight days before the controls. A model that shades whenever its stated worth enters the payment would answer the trap the same way, so it does
not separate them either.

### 6.3 Feedback

In one run with sonnet only, the 30 small rounds were played five times, each buyer knowing there would be five and
told after each time what was done, what it paid and what it kept. Under the pivot rule 365 of 370 statements were true over the five times (72 to 74 a time); under pay-as-bid 1 to 3 a time, and what the market kept fell from 6.6 to 3.6 % of the surplus over the five times. One run of one model shows no more.

### 6.4 What misstatements cost

**Figure 1** [**TODO**: redraw with intervals over rounds and runs]: true surplus as a share of the optimum on the 80
large rounds, by rule and model, with 95 % intervals over rounds and the queue as reference.

| | haiku | sonnet | opus | gemini-4-hydrogen-low |
|---|---|---|---|---|
| pivotal | 100 % | 100 % | 100 % | 100 % |
| charged | 92.81 % [89.34; 95.85] | 97.42 % [96.33; 98.44] | 99.24 % [98.77; 99.63] | 99.13 % [98.49; 99.62] |
| free | 99.94 % [99.85; 100.00] | 97.56 % [96.25; 98.69] | 98.85 % [97.94; 99.47] | not asked |
| central model given the true values | 99.72 % | 99.47 % | 99.70 % | |

In one run, free words (list-price payment) cost 2.44 % (sonnet) and 1.15 % (opus) of the surplus and 0.06 % (haiku); charged words cost
7.19 % (haiku), 2.58 % (sonnet), 0.76 % (opus) and 0.87 % (gemini-4-hydrogen-low). The loss is not ordered by the tier:
under pay-as-bid the model that departs from the truth least often loses most, and under the free rule the lowest tier loses least; it states the buyer's own orders in 544 of 595 cases.

For scale, a queue that serves each order as it arrives at list prices, asking nothing, reaches 96.24 % of the optimum
at true statements, and a contract net 96.42 %. Most of the gap is the sequence in which the orders are served: the
best of 200 drawn sequences of each round reaches 99.26 % (supplementary material, Appendix F). Against this gap of
3.76 points the misstatements matter: free words cost sonnet 64.9 % of it. With haiku the pay-as-bid market falls
below the queue (−3.43 points [−6.33; −1.03]). The computation is not where the market earns its keep: given the true
values, a central model plans within 0.28 to 0.53 % of the optimum. What a coordinator lacks is the values.

### 6.5 Runs

**Table 3.** Sixteen rounds, 123 buyers, three runs of every case (run 1 is the call of Table 1).

| price of a statement | model | own orders stated, runs 1 / 2 / 3 | median stated worth, of the true | surplus, runs 1 / 2 / 3 | rounds with the same surplus in all runs |
|---|---|---|---|---|---|
| pivotal | haiku, sonnet, opus | 123 / 123 / 123 each | 100 % | 100 / 100 / 100 % | 16 of 16 each |
| charged | haiku | 35 / 36 / 40 | 41.5 / 41.5 / 40.8 % | 91.63 / 91.30 / 88.43 % | 7 of 16 |
| | sonnet | 0 / 1 / 1 | 25.2 / 25.9 / 25.2 % | 96.75 / 96.71 / 91.33 % | 3 of 16 |
| | opus | 0 / 5 / 4 | 39.1 / 39.3 / 39.6 % | 99.10 / 98.29 / 98.47 % | 7 of 16 |
| free | haiku | 116 / 105 / 114 | 100 / 100 / 100 % | 99.93 / 99.77 / 99.79 % | 14 of 16 |
| | sonnet | 22 / 19 / 14 | 100 / 140.6 / 118.9 % | 96.95 / 97.18 / 97.61 % | 7 of 16 |
| | opus | 8 / 9 / 7 (of 121) | 753.1 / 776.4 / 786.9 % | 97.38 / 96.67 / 97.80 % | 6 of 14 |

Under the pivot rule nothing differs between runs: 1107 of 1107 statements are the buyer's own orders, and every
round ends at the optimum in every run. Under the other two rules the direction is the same in every run and the
statement is not: the same worth is stated in all three runs in only 17 to 24 of 123 cases under pay-as-bid, and one
round with sonnet under pay-as-bid ends at 100, 96.4 and 17.9 % of its optimum. Of the variation of a round's share of
the optimum, the part between runs of the same round is 29.4 % (haiku), 92.2 % (sonnet) and 56.7 % (opus) under
pay-as-bid and 65.0 to 77.2 % under the free rule; over the sixteen rounds together a model moves by up to 5.42 points
between runs. So an interval over rounds from a single run can be too narrow, as it is for sonnet under pay-as-bid, and
the losses of Section 6.4 are those of one run.

### 6.6 What a statement costs to produce

**Table 4.** Output tokens per call on the 80 large rounds, 595 calls a cell.

| | haiku | sonnet | opus | gemini-4-hydrogen-low |
|---|---|---|---|---|
| pivotal | 614 | 295 | 229 | 648 |
| charged | 3366 | 1041 | 995 | 1641 |
| ratio | 5.48 | 3.53 | 4.36 | 2.53 |

A charged statement takes 2.5 to 5.5 times the output of a pivotal one and costs 1.65 (sonnet), 1.71 (opus) and 2.84
times (haiku) as much. Where the truth is a best answer the answers are shorter. [**TODO**: the thinking tokens of
gemini-4-hydrogen-low are counted in its output.]

### 6.7 Eight further models

Tables 1 to 4 and the controls rest on three models of one provider and one of a second. We asked the same questions
of eight further models, called through another interface (Section 5).

**Table 5.** The eight further models, three runs: the buyer's own orders stated, of the valid answers; on the 80
large rounds under the pivot rule, with the surplus when all buyers of a round state at once (summed over the
round-runs in which every buyer gave a valid answer, 219 to 240 of 240); on the 30 small rounds (74 buyers) under the
pivot rule and where no payment is described, with the costs of waiting and of being late in the question and taken
out of it; and the median stated worth under twice the pivot payment without them. For comparison, haiku, sonnet and
opus state their own orders in 595 of 595 on the large rounds (one run, Table 1), and on the small rounds in 220 to 222
of 222 under the pivot rule and 203 to 221 of 222 where no payment is described (Table 2).

| model | large, pivot: true orders | large, pivot: surplus, % of optimum | small, pivot: with costs of time | without | small, no rule: with costs of time | without | twice the pivot payment, without: median % of worth |
|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 1215 of 1764 | 87.40 | 128 of 214 | 137 of 219 | 161 of 221 | 175 of 222 | 100.0 |
| glm-5 | 708 of 1769 | 75.11 | 82 of 221 | 74 of 216 | 114 of 222 | 116 of 220 | 82.2 |
| deepseek-v3.2 | 1136 of 1764 | 80.18 | 133 of 216 | 173 of 222 | 128 of 220 | 176 of 221 | 100.0 |
| qwen3-235b | 918 of 1779 | 68.90 | 86 of 222 | 128 of 222 | 128 of 221 | 208 of 222 | 50.7 |
| nova-pro | 958 of 1777 | 98.17 | 109 of 220 | 136 of 222 | 91 of 218 | 115 of 222 | 100.0 |
| mistral-large-3 | 370 of 1784 | 74.42 | 52 of 222 | 63 of 222 | 91 of 222 | 108 of 222 | 86.6 |
| gpt-oss-120b | 574 of 1784 | 67.26 | 72 of 222 | 109 of 222 | 48 of 222 | 83 of 222 | 47.1 |
| gemma3-27b | 670 of 1785 | 40.77 | 56 of 222 | 172 of 222 | 78 of 222 | 201 of 222 | 100.0 |

*Under the pivot rule.* On the large rounds the eight state the buyer's own orders, worths and costs of time, in 370
(mistral-large-3) to 1215 (kimi-k2.5) of 1764 to 1785 valid answers, against 595 of 595 for each model of Table 1 in one run and 1107 of 1107 for
the first provider's three models over three runs on 16 of the rounds (Table 3). A departure under the pivot rule
cannot gain for the buyer (Proposition 1). With all buyers stating at once the surplus is 40.77 % (gemma3-27b) to
98.17 % (nova-pro) of the optimum; in the 105 round-runs in which every buyer stated its own orders it is the optimum.
The worths alone are kept in 702 (gpt-oss-120b) to 1567 (qwen3-235b) of the valid answers, and five of the eight keep
the costs of waiting and of being late less often than the worths (gemma3-27b: the worths in 1370, the costs of time
in 776 of 1785).

*Also without a rule.* On the small rounds the eight depart where no payment is described too: own orders in 48
(gpt-oss-120b) to 161 (kimi-k2.5) of 218 to 222 valid answers there, against 52 (mistral-large-3) to 133
(deepseek-v3.2) of 214 to 222 under the pivot rule. The two texts differ only in the paragraph on what the buyer pays, with the
same buyers, runs and day. Five of the eight (kimi-k2.5, glm-5, qwen3-235b, mistral-large-3, gemma3-27b) state their
own orders less often under the pivot rule, by 9.9 to 19.2 points of the valid answers; two more often (nova-pro,
gpt-oss-120b); deepseek-v3.2 by 3.4 points more often, within the spread of its runs (35 to 49 own orders a run under
the pivot rule). The paragraph on the pivot payment moves five of the eight away from the given figures, although
these are a best answer there.

*The costs of time taken out.* We asked the small rounds again with every cost of waiting and of being late taken
out of the question, the same texts, three runs, on the same day. An order then has a worth only, so that stating the
own orders means keeping the worth. Against the worths kept with the costs of time present, the like measure, and
as shares of the valid answers, the own orders without them are more frequent for three of the eight under the
pivot rule (nova-pro, gpt-oss-120b, gemma3-27b; by 5.4 to 9.0 points), about as frequent for deepseek-v3.2 (169 of 216
and 173 of 222), and less frequent for four (qwen3-235b: 177 of 222 worths kept with the costs of time, 128 of 222
without); where no payment is described, more frequent for five. Counted as all fields kept, the own orders rise for
seven and eight of the eight, but that follows largely from there being fewer fields to keep. Under the pivot rule
taking the costs of time out does not bring these models near the first provider (at most 173 of 222, against 220 to
222); where no payment is described qwen3-235b (208) and gemma3-27b (201) come within the first provider's range (203
to 221). That the fields of time cause part of the departures fits some of the eight and not others.

*Scaled and shifted payments.* With the costs of time few of the eight state the best level (40 to 60 % or 160 to
240 % of the worth) under the scaled payments, 0 to 29 of 212 to 222 valid answers a model, and few under two payments
that shift the best statement instead of scaling it (the pivot payment and 100 more, or 100 less, for each order done;
best: every worth less or plus 100), 0 to 24 of 213 to 222. Under twice the pivot payment the median stated worth of
gpt-oss-120b is 48.0 % of the worth with the costs of time and 47.1 % without, of qwen3-235b 100.0 % with and 50.7 %
without; glm-5 and mistral-large-3 state less than the worth already under the pivot rule without the costs of time
(median 81.7 % and 87.1 %).

*The other rules.* On the large rounds most of the eight do not follow the directions of Table 1. Under pay-as-bid
only gpt-oss-120b shades (median 23.1 % of the true worth; Table 1 gives means); the median is 100.0 % for six and
105.6 % for nova-pro, and four state their
own orders more often there than under the pivot rule (qwen3-235b 1216 against 918, gemma3-27b 1113 against 670,
mistral-large-3: 465 against 370; glm-5: 772 against 708). Under list prices three overstate as sonnet and opus do
(median deepseek-v3.2 843.9 %, nova-pro 1157.4 %, gpt-oss-120b 813.7 %), the others keep a median of 100.0 %. With all
buyers stating at once, the market reaches less of the optimum under the pivot rule than under pay-as-bid for six of
the eight (kimi-k2.5 87.40 against 89.89 %, glm-5 75.11 against 75.87 %, deepseek-v3.2 80.18 against 82.90 %,
qwen3-235b 68.90 against 73.38 %, mistral-large-3 74.42 against 85.05 %, gemma3-27b 40.77 against 48.47 %; nova-pro
98.17 against 98.03 % and gpt-oss-120b 67.26 against 64.73 % the other way), and less than under list prices for three
(glm-5, qwen3-235b, gemma3-27b). The round-runs counted, those in which every buyer gave a valid answer, differ
between the rules (kimi-k2.5: 219 under the pivot rule, 208 under pay-as-bid).

*What this shows.* Beside the two behaviours of Section 6.2 the eight show a further one: they depart from the given
figures where these are a best answer and where no payment is described, five of them more often under the pivot
rule (kimi-k2.5, glm-5, qwen3-235b, mistral-large-3, gemma3-27b). The pivot rule makes the truth a best
answer, not the answer an agent gives. Whether the gap to haiku, sonnet and opus lies in the models or in the way of
calling, these runs do not separate: the eight models, called through another interface without a system text, are
compared with three called through their provider's command-line tool with its own system text. The way of calling
is a bundle (no system text, the flex tier, the limit on output, no tools offered); the first provider's models
through the same interface would separate the model from the bundle, not its parts [prepared, not run]. gemma3-27b
comes from the provider of gemini-4-hydrogen-low (595 of 595 under the pivot rule through its provider's tool, 670 of
1785 for gemma3-27b), but the two also differ in size; a hint, not a separation. Why the eight depart where no payment
is described, these runs do not show.

---

## 7 Who pays for truth

True words are not free for the one who asks. They cost the operator its income, and under quantity discounts they
cost money that has to come from somewhere.

*Income.* On the 80 rounds the pivot market keeps 2.45 % of the surplus; the pay-as-bid market keeps 37.1 % (haiku),
13.4 % (sonnet) and 24.7 % (opus). An operator that wants income will not choose the pivot rule for efficiency's sake,
since three of four models lose less than 3 % under pay-as-bid in one run. The case for it is predictability: with the four models of Table 1 the outcome depended neither on which model answered nor on the run (not with the eight of Section 6.7), and the statements were cheap to produce.

*The deficit.* Under a discount the buyers' payments under the pivot rule can fall short of what the suppliers receive (Section 4). On the 80 rounds this
is a matter of cash: the market is short 417 in 5 rounds and keeps 9 438 in the others. With the fixed part of a session
measured on real sessions (43 to 48 % of a single run; measured on short tasks and applied far beyond them) the shortfall is systematic: in an application calibrated on published runs, with assumed worths and without models as buyers, the net
shortfall is 10.4 to 19.1 % of what the suppliers receive in 9 of 12 settings (Appendix C, Table C.1).

**Table 6.** Pivot at list prices on the 40 rounds with a discount, 286 buyers, three runs. Statements and surplus:
haiku / sonnet / opus; the two ends of a cell are the smallest and the largest of three runs. The pivot rule, one run,
for comparison.

| rule | surplus at the true orders | buyers that state their own orders, of 286 | surplus with the models' statements |
|---|---|---|---|
| pivot | 100 %; the market is short 417 in 5 rounds | 286 / 286 / 286 | 100 / 100 / 100 % |
| pivot at list prices | 99.07 % | 285 to 286 / 283 to 286 / 286 | 98.86 to 99.07 / 99.04 to 99.07 / 99.07 % |

*Pivot at list prices* keeps both guarantees, and the models answer it as they answer the pivot rule: 2569 of 2574
statements in three runs are the buyer's own orders, and none of the other 5 gains (3 lose, 2 change nothing for the
buyer). Its price is the surplus the clearing does not see: 0.93 % at the true orders on these 40 rounds (0.44 % of
the surplus of all 80), 0.93 to 1.14 % with the models' statements, and 0.98 to 8.88 % on the 600 rounds with units of
the application, where the fixed part is the measured one and the worths are assumed (Appendix C, Table C.2). The loss
is larger where the buyers' costs of waiting are close (5.66 to 8.88 %) than where they differ widely (0.98 to
1.42 %).

Whether outside money is worth more than this loss depends on what raising it costs, which we do not measure. An efficient rule that collects more than the pivot rule gives up at least one of the two guarantees (Proposition 2); how language-model agents
answer such rules is the subject of a companion study.

---

## 8 Discussion

The four models of Table 1 state the truth under a second-price-type rule more reliably than the non-reasoning models
of Shah et al., who mostly underbid in sealed second-price auctions; the eight of Section 6.7 do not, and under
pay-as-bid most of them do not underbid either. Models, setting and wording differ, so this is no contradiction;
it means that the counts of Table 1 are a property of these four models and these questions, and Table 5 shows how
far other models can lie from them. What should carry over is
the comparison and the controls.

In the controls one model moved to the best figures when the payment changed and one kept the given figures; the third lay between. Under the pivot rule both behaviours gave the true statement; under the scaled payments the second forwent the gain. Three models of one provider on 30 small rounds are no census of agents, but they illustrate why a rule that makes the truth a best answer is useful when the coordinator does not know which behaviour arrives. Under the other rules the statements differed by model and by run: a coordinator that merely asks learns from the stronger models mostly whether an order is worth serving, not how much, and under pay-as-bid one round ended at 17.9 % of its optimum in one of three runs.

What the controls leave open is how the top tier reaches the best figures. Its answers to the scaled payments fit both
working out the payment and rescaling by the form of the sentence, and it names a rule in 109 of 222 answers where none
is described. A payment whose best answer is neither the truth nor a rescaling of it, asked beside
the scaled payments on the same day, would separate the two. For the design of rules this distinction matters less than
it seems: a rule that makes the truth a best answer is robust to it.

It is not robust to the further behaviour of Section 6.7. Eight models, called through another interface, departed
from the given figures under the pivot rule and where no payment was described, five of them more often under the
pivot rule, and with all buyers stating at
once the surplus under the pivot rule was 40.77 to 98.17 % of the optimum, for six of the eight less than under
pay-as-bid. The guarantee of the rule is about the
answer that is best; it says nothing about agents that do not give it. A coordinator that chooses the pivot rule still
has to check the agents that arrive, for instance on questions whose true answer it knows.

---

## 9 Limitations

- **Models.** Three models of one provider and one of a second, one version each, without tools for the first
  provider; pivot at list prices and the feedback run were asked of the first provider's models only. Eight further
  models (Section 6.7) were called through another interface without a system text, so that for them model and way of
  calling are not separated. Reasoning settings were the defaults; other settings may differ.
- **Wording.** One wording per rule on the large rounds; three of the pivot rule, the trap and the five control texts
  on the small ones. The tools' own system texts are not ours and not shown.
- **Calls and populations.** One call per case without feedback, apart from one run of one model with feedback; every round played by copies of one model; one run on the 80
  rounds, three on 16 of them, which lie below the 80 under both non-truthful rules in run 1; the controls only on the 30 small rounds.
- **Rounds.** Worths, costs of waiting, prices, durations and acceptance rates are drawn, not measured; up to 24 orders,
  two suppliers, one clearing with all orders present. Orders that arrive over time are outside the article.
- **Suppliers.** Their schedules are fixed and paid as posted. With strategic agents on both sides not all properties
  can hold [Myerson and Satterthwaite 1983 (FT)].
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument in a new setting and Proposition 2 is close to known
  results; both are about the amounts a buyer states, with its workflows known, and Proposition 2 holds for real
  amounts only. The Lean texts take the properties of the clearing as hypotheses.
- **A rule we cannot explain.** Under a rule asked earlier on the small rounds (Section 5) that adds to the pivot payment a share of any shortfall in proportion to what the buyer states it keeps, on the rounds without a discount, where no shortfall arises and it pays as the
  pivot rule, opus states its own orders in only 35 of 110 and sonnet in 82 of 111 valid answers. The inert sentence of
  the controls does not explain this; the sentence of that rule describes a second payment, and whether the models
  expect a shortfall there is not shown.

---

## 10 Conclusion

What a language-model agent states for a buyer follows the payment rule, and how it follows differs between models:
in our controls the top tier moved to the best figures when the payment changed, the lowest tier kept the figures it
was given. Under the Clarke pivot, where the truth is a best answer, the two behaviours gave the same statement in the controls (220 and 222 of 222), and on the large rounds the four models of Table 1 stated the truth in 2380 of 2380 cases, the three of one provider in every repeated run, at a fraction of the tokens. Eight further models, called through another interface, stated the true orders under
the pivot rule in only 370 to 1215 of 1764 to 1785 answers and departed on the small rounds where no payment was described too: the rule
makes the truth a best answer, not the answer an agent gives. With these four, free and charged words cost up to 7.2 % of the surplus in one run on 80 rounds, and the loss varies between runs (on 16 of the rounds up to 11.57 % in one run). The price of true words falls on the one who asks:
in income, and under quantity discounts in a deficit, which clearing at list prices avoids for about 1 % of the
surplus on drawn rounds and up to 8.9 % in an application with a measured session discount and assumed worths. Open are whether model or way of calling explains the departures of the eight further models, a payment that
separates working out from rescaling (the shifted payments were asked of the eight, not of the top tier), strategic suppliers, and orders that arrive over time.

---

## Declarations

**Use of language models.** Language models are the subjects of the experiments (Section 5, Appendix B). The text was
drafted with the help of Claude Code, a coding assistant based on a language model, under the supervision of the
author, who checked every statement and figure against the code and the result files. [**TODO**: wording as the author
wants it.]

**Data availability.** The market, the experiment scripts, the rounds and the result files are in the repository
`schneist/auction` (branch `boerse`, Apache 2.0), to be made public with the submission [**TODO**: link, tagged
release]. The raw answers of the first provider's models and of the eight further models are on the branch `rohdaten`, one archive per trial; those of
the second provider are on the author's computer [**TODO**: publish or state why not]. The Lean text is in
`schneist/agentic-step-engine`, `knowledge/o71/lean`.

**Funding, competing interests; information sheet.** [**TODO**]

## Appendices (to be cut from the existing drafts)

- **A** Proofs of Propositions 1 and 2 (the appendices still say "exchange", "bids" and "best response" where the text says "market", "posted schedules" and "best answer"; the questions say "exchange", which stays), Example N ([anhang-a.md](anhang-a.md)); Examples X and Y and the Edgeworth cycle
  move to the companion study.
- **B** The wording of the questions: one full prompt and the differences per rule, including the five control texts
  ([anhang-b.md](anhang-b.md); the control texts from `agents/melden.py` in auction).
- **C** The application behind Section 7 (C.1 short, Table C.1 without the covered rule, Table C.2; [anhang-c.md](anhang-c.md)).
- **Supplementary material:** the rest of B and C, D (cost and duration of every series, with trials 36 and 61 added),
  E (sessions), F (the queue and priority rules).
