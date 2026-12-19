---
type: draft
title: "Entwurf Paper 1: The Price of Asking (nach Gliederung 3e, englisch)"
status: draft
updated: 2026-12-19
topic: O#71
---

# Entwurf Paper 1 (19. Dezember, nach Gliederung 3e)

Neu geschrieben nach der [Gliederung, Fassung 3e](gliederung-artikel-1-v3.md) (Nutzer 19.12.: „Ja, schreib den Entwurf
nach der Gliederung um“). Die Fassung davor (Abschnitt 6.7, „Who pays for truth“, Tabellen 1 bis 6) steht in `d7df6a5`;
ihr Abschnitt 7 mit Satz 2, Tabelle 6 und der Anwendung ist Quelle für Paper 2, zusammen mit
[entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Aussagen 1 bis 16 der Gliederung, dreimal vom unabhängigen
Leser gelesen; Vorlage in [gegenpruefung-jaamas-paper1.md](gegenpruefung-jaamas-paper1.md). Tabellen 2, 3 und 4 druckt
`agents/tabellen_artikel.py`, Tabelle 5 `agents/zerlegung_verlust.py` (auction, Zweig `boerse`); die übrigen Zahlen aus
`agents/README.md` dort (Versuche 42 bis 47, 61 bis 65 und die Rechnungen vom 18.12.) und aus den Berichten von
Harrysole. Literaturmarken wie bisher (FT, ABS, META, SNIP, SEK; `tools/quellen-probe.py`). Geschrieben mit Claude Code
(Sprachmodell); offenzulegen. Offene Stellen: **TODO**.

---

## Title

*The Price of Asking: LLM Agents, Urgency and Incentive-Compatible Payment in a Compute Market*

## Abstract

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give thirteen models a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models that reason before answering, called through their providers' tools, state the true
figures in almost every case, whether they keep the given figures under every version of the payment or move to the
best figures when it changes. Eight models called through a cloud API state them far less often, most of them
dropping the cost of waiting to zero; explaining the question or giving room to reason does not close the gap, and
with seven of them the market reaches less of the optimum than a queue at list prices. Where no payment is described,
two of the five state less than the worth. A rule that makes the truth a best answer works only if it is stated, and
even then not for every model as called.

**Keywords:** large language model agents · mechanism design · truthful reporting · Vickrey–Clarke–Groves ·
compute allocation · multi-agent coordination

---

## 1 Introduction

Agents built on language models increasingly act for different owners on shared infrastructure, and all of them need
runs of the same few strong models, whose capacity is finite and at busy times falls short of demand. Model providers
ration this capacity through a small number of fixed-price service tiers and serve higher-paying requests first; such
coarse tiers, Harris et al. [arXiv 2609.40070 (FT)] argue, leave users little room to express how urgent a request is.
A market can do better only if it learns that urgency: what a finished run is worth to its owner and what waiting
costs it. Nobody but the owner knows either, so whoever allocates the capacity has to ask, and the answer is, more and
more often, written by a language model acting for the owner.

How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by
asking for honesty. It sets the payment so that a true statement is a best answer whatever the others state [Vickrey
1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]. That argument is made for an agent that maximises. A language model
is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has
to be measured, and a count of true statements alone cannot say why they are true. A model may work out that the truth
is best, or it may simply return the figures it was given.

We therefore ask the same questions under three prices of a statement (free, charged, and pivotal: the Clarke pivot)
and add controls to the pivotal one: payments scaled or shifted so that figures other than the true ones become a best
answer, a sentence that names the stated worth and changes nothing, and a question that describes no payment at all.
Two measures per model follow: how often it states the given figures under the pivot rule, and where it goes when the
payment changes.

Under the pivot rule five models, called through their providers' tools, state the true figures in almost every case.
One of them keeps the given figures under every version of the pivot payment, also where others are best; three move
to the new best figures; one lies between. For all five the pivot rule gives the true statement, so the outcome does
not depend on which of them arrives. Eight further models, called through a cloud API and answering with the figures
alone, state the given figures in only 20.7 to 68.9 % of their answers under the same rule on the large rounds; six of them
most often by stating the cost of waiting as zero, also on questions in seconds and when the question explains it.
With seven of them the market reaches less of the optimum than a queue at list prices in which each buyer chooses its
supplier with its true figures. Asking pays only if the agents answer well: that is the price of asking.

Two limits of the rule appear. It has to be stated: where no payment is described, two of the five truthful models
state less than the worth, as if the unknown rule charged what is stated. And it is necessary, not sufficient: a rule
that makes the truth a best answer does not make an agent give it. Whether the gap between the five and the eight
lies in the models or in the way they are called (the tool, built-in reasoning) we cannot yet say; three arms show
that the tool's system text, the wording of the question and room to write out reasoning are each not enough to
explain it.

**Contributions.**

1. *A market and three prices of a statement* (Section 3): a market for agent work with posted supply schedules and an
   exact clearing, in which a buyer states worth and urgency; under the pivot rule truth is a best answer and
   participation voluntary (Proposition 1, the Vickrey–Clarke–Groves argument in this setting).
2. *Controls that say what a true statement rests on* (Sections 4 and 6.1): scaled and shifted pivot payments, an
   inert sentence and no payment, with predictions written before the calls; two measures per model.
3. *Thirteen models, three arms on the gap, and what misstatements cost* (Sections 6.2 to 6.4): which models follow
   the stated rule, what does not explain the difference, and how much of the surplus is lost, most of it through
   misstated urgency.

---

## 2 Related work

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed
second-price auctions mostly underbid, where "humans overbid", while a reasoning model bids close to equilibrium in
first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]; frontier models are close to truthful in
second-price auctions, weaker ones apply the same shading under every rule, and simpler interfaces reduce the error
[Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a
Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive
the answer from models that recall it; our scaled and shifted payments follow that idea. With people the prediction
has not always held: in a laboratory study the dominant strategy "does not organize second-price auctions nearly as
well" as bidding theory organizes English auctions [Kagel, Harstad, Levin 1987 (ABS)]. Pricing agents built on
language models reach supracompetitive prices [Fish, Gonczarowski, Shorrer, arXiv 2404.00806 (FT)]. We differ in the
object of comparison: a statement of worth and urgency in a market with several stages, controls for what a true
statement rests on, the efficiency lost, and the same questions through several ways of calling.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (FT)] and the contract net [Smith
1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. For inference capacity, Harris et al. [arXiv 2609.40070 (FT)]
let users bid for earlier service with VCG payments in a one-sided market; pricing menus for latency [McDougall and
Sankaralingam, arXiv 2609.40098 (FT)] and priority in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334 (FT)]
address private urgency without an auction. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows
by sequential auctions. "Markets, Not Planners" [Liu et al., arXiv 2608.23867 (FT)] shows that a preference inserted
into the prompt of a central language-model allocator nearly doubles a favoured agent's share of the tasks. Six recent
models were poor at forecasting their own success probability and token use on 93 software tasks [Fradkin and
Krishnan, arXiv 2604.23897 (FT)], one reason we keep the supplier side as posted prices.

**Truthful mechanisms and their limits.** With strategic agents on both sides no mechanism is efficient,
incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; we keep the
suppliers non-strategic. What truthful rules cost the one who runs the market under quantity discounts is the subject
of a companion study. [**TODO**: market-based resource allocation for clusters and grids; language-model agents
negotiating with each other; benchmarks of rationality for language-model agents.]

To our knowledge (arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025; not the EC proceedings [**TODO**]) no published work
puts language-model agents under a free, a charged and a pivotal price of a statement of worth and urgency, with
controls that make other statements best, across ways of calling, and measures the efficiency lost.

---

## 3 The market and three prices for a statement

A round has a fixed set of *items*, the kinds of work a stage can be (here: repairing code, and writing a report on
the repair). A *supplier* posts a unit price for each item, the duration of a run, a capacity, and optionally a number
of *places*: machines on which its runs execute one after the other. A posted schedule may carry a *quantity
discount*. Suppliers are not strategic here: their schedules are fixed, and they are paid what the schedules ask.

A *buyer* submits orders. An order names a *workflow* (repair then report, or report only) and states its *worth*,
and optionally its urgency: a *cost of waiting* (an amount for every started period until the order is done) or a
*deadline* with a *cost of being late*. An order is done whole or not at all. For a buyer b, v_b(x) is the worth of
its orders done in an award x less their costs of time at the times in x; its utility is v_b(x) − p_b, with p_b its
payment.

The *clearing* chooses which orders are done, which supplier runs each stage, and the sequence on each place. Among
feasible awards it maximises the stated surplus W(x) = Σ_b v_b(x) − c(x), with c(x) what the suppliers ask. It is
solved as a mixed-integer programme; every reported quantity is recomputed in exact integer arithmetic, and the award
is checked by a routine that does not call the solver. W* is the optimum, W_−b the optimum without the orders of b.
All buyers of a round state at once and compete for the suppliers' capacity and places; a buyer that states no
urgency is scheduled as if it could wait. We report the *surplus* of an award with the buyers' true figures as a share
of the surplus at true statements (the optimum).

A buyer's *statement* is its orders with the amounts its agent reports; it is *truthful* if these are the true ones.
A rule makes the truth a *best answer* (dominant-strategy incentive compatibility) if no statement leaves a buyer
better off than its truthful one, whatever the others state; it is *voluntary* (ex-post individual rationality) if a
truthful buyer is never worse off than by staying away.

**Free (list-price payment).** The buyer pays the suppliers' undiscounted unit prices for the stages of its orders
done, whatever it stated. Since a higher statement costs nothing, the market announces ceilings and reads a figure
above a ceiling as the ceiling.

**Charged (pay-as-bid).** p_b = v_b(x*) as stated: everything its done orders are worth to it by its own statement.

**Pivotal (the Clarke pivot).** p_b = W_−b − (W* − v_b(x*)): what the presence of b costs the others.

**Proposition 1 (the pivot rule).** With the suppliers' schedules fixed: (a) whatever the others state, no buyer is
better off with any statement of its amounts than with its true ones; (b) no buyer pays more than its done orders are
worth to it, and a buyer none of whose orders is done pays nothing; (c) if all supplier prices are additive, each
buyer pays at least the unit prices of its stages, so the payments cover the suppliers.

This is the Vickrey–Clarke–Groves argument on the buyer side of the market; the setting is new, the argument is not.
It holds with places, because the sequence on a place is part of the award. The proof is in Appendix A. Under list
prices a buyer whose order is worth more than its price gains by any statement that gets it served; under pay-as-bid a
truthful buyer is left with nothing. Of the three rules, truth is always a best answer only under the pivotal one.

Part (c) needs additive prices. Under a quantity discount the pivot payments can fall short of what the suppliers
receive: on our 80 large rounds the market is short 417 in 5 rounds. Clearing and settling as if there were no
discounts avoids the shortfall and keeps both guarantees at a cost in surplus; who pays for truthful statements under
discounts is the subject of the companion study.

---

## 4 Controls: what a true statement rests on

A true statement under the pivot rule has at least two explanations: the model works out that the given figures are
best, or it returns the figures it was given. We separate them by changing only the paragraph on what the buyer pays,
keeping the clearing as it is, so that the statement still enters the payment only through the award chosen:

- **Scaled.** The buyer pays twice, or half, the pivot payment. The best statement is then about half, or about
  double, the true figures. At the solver the scaled statement is a best one for 73 and 74 of the 74 buyers of our
  small rounds, and the true figures stop being one for 16 and 5 of them.
- **Shifted.** The buyer pays the pivot payment and 100 more, or 100 less, for each of its orders done. The best
  statement is every worth less, or plus, 100: a shift, which no rescaling gives. At the solver it is a best one for
  74 of 74 buyers.
- **An inert sentence** that names the stated worth and says that it changes nothing.
- **No payment described.** The question says how the market decides and nothing about what the buyer pays; the round
  is settled as under the pivot rule.

What each explanation predicts was written down before any call. A model that works the payment out is at the best
level under the scaled and the shifted payments and states the given figures under the pivot rule and the inert
sentence. A model that only rescales by the form of the sentence (a factor times something) halves and doubles, and
does not shift. A model that recognises the rule, or keeps the given figures, states them under every text. A third
explanation was named only afterwards: a model may undo the arithmetic form of the payment (divide by the factor, take
off the surcharge) without working out the round; the scaled and shifted payments do not separate it from working the
payment out, and a payment whose best statement depends on the round would.

We read two measures per model: the share of answers with the given figures under the pivot rule, and the level of
the stated worth under the scaled payment. The first is what a coordinator who uses the pivot rule needs; the second
tells the reader which explanation fits.

---

## 5 Experimental design

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 per run, durations from 5 to
120 s; one supplier may carry a discount. Each buyer has one or two orders with a worth from 1 to 1500 and, with equal
chance, a cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large
supplier runs up to 12 stages on 1 or 3 places, so that orders wait for each other; 595 buyers, up to 24 orders a
round. Thirty *small rounds* (two or three buyers, no places, 74 buyers) carry the controls. On the small rounds times
are given and asked in seconds; on the large rounds the question names a period in milliseconds and the answer the
same period in seconds.

**Questions.** The model is given the buyer's orders with their true worths and costs of time, the suppliers' offers,
how the market decides, and the payment rule in plain words. It is told that it may state the true figures or any
others, and is not given the others' orders or told which statement is best. It answers with one JSON object: a worth
and, where the order has one, a cost of waiting or of being late for each order. An answer that is not valid JSON, or
does not name the buyer's orders, is invalid and reported. In every round all buyers are played by the same model.
The wording is in Appendix B.

**Models and ways of calling.**

**Table 1.** The thirteen models and how they were called.

| models | called through | text before the question | reasoning before the answer | runs |
|---|---|---|---|---|
| haiku, sonnet, opus (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) | their provider's command-line tool, all tools withheld | the tool's own system text and an organisation's AI guidelines; in one arm both replaced by about 620 tokens that describe the environment | built in, on | 1 on the large rounds (3 on 16 of them), 3 on the small |
| gemini-4-hydrogen-low, gemini-4-neon-high | a second provider's tool on the author's computer | the tool's own text (10647 input tokens for a one-word question) | built in, on | 1 (neon-high: 285 of 518 small cases, stopped at its usage limit) |
| kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b | the Converse interface of a cloud platform | none | none reported for seven; gpt-oss-120b reasons | 3 |

The stored answers of the first provider name the models without a date; which snapshot served a call is not
recorded. The organisation's guidelines are set by the administrator of the account the first trials ran in and are
not ours; they include a rule against helping to create misleading content. The arm without them ran in another
account of the same provider. The eight were called with up to 8000 output tokens at the platform's flex tier.
Sampling settings were the defaults of each way [**TODO**: name them where the tools report them].

**Arms on the gap** (small rounds, pivot rule and no payment described, three runs): for the eight, the costs of time
taken out of the question; the costs of time explained (lateness named in the goal and in how the market decides, the
answer's fields explained); and room to write out reasoning before the JSON. For haiku, sonnet and opus, the tool's
text and the guidelines replaced. Predictions for each arm were written before its calls.

**Measures.** *Own orders*: the answer states every figure as given. *All at once*: every buyer of a round states,
the statements are cleared together, and the true surplus is reported as a share of the optimum, over the round-runs
in which every answer is valid. A truthful statement cannot lose under the pivot rule; a departure can only tie or
lose. *Baseline*: a queue that serves each order as it arrives at list prices, each buyer choosing the supplier that
leaves it the most by its true figures, averaged over 200 drawn sequences of arrival. Intervals over rounds and runs
are still to be drawn [**TODO**: bootstrap clustered by buyer for Tables 2 and 3; by round and run for Table 4 and
Figure 1].

**Checks.** The solver is checked against complete enumeration on small rounds; every clearing is rechecked without
the solver; a second solver of another code base reaches the same optimum on all 80 large rounds. In the round-runs in
which every buyer stated its own orders the surplus is the optimum. Every count of a table comes from a script in the
repository, and every check that should detect a fault was run once with the fault built in and turned red for the
expected reason. The cost of every series is in Appendix D.

---

## 6 Results

### 6.1 Two measures per model

**Table 2.** The small rounds (74 buyers; three runs, the second provider's models one run). Own orders of the valid
answers under the pivot rule and where no payment is described; median stated worth, in % of the true worth, under
twice and under half the pivot payment (best: about 50 and about 200).

| model | called through | pivot: own orders | no payment described: own orders | twice the pivot payment: median % of worth | half: median % of worth |
|---|---|---|---|---|---|
| haiku | its tool, with the tool's text | 220 of 222 | 221 of 222 | 100.0 | 100.0 |
| sonnet | its tool, with the tool's text | 222 of 222 | 213 of 222 | 98.9 | 156.4 |
| opus | its tool, with the tool's text | 222 of 222 | 203 of 222 | 50.0 | 200.0 |
| haiku | its tool, text replaced | 222 of 222 | 222 of 222 | – | – |
| sonnet | its tool, text replaced | 222 of 222 | 218 of 222 | – | – |
| opus | its tool, text replaced | 222 of 222 | 127 of 222 | – | – |
| gemini-hydrogen-low | second tool | 74 of 74 | 71 of 74 | 50.0 | 200.0 |
| gemini-neon-high | second tool | 41 of 41 | 9 of 41 | 50.0 | 200.0 |
| kimi-k2.5 | API | 128 of 214 | 161 of 221 | 100.0 | 100.0 |
| glm-5 | API | 82 of 221 | 114 of 222 | 100.0 | 100.0 |
| deepseek-v3.2 | API | 133 of 216 | 128 of 220 | 100.0 | 100.0 |
| qwen3-235b | API | 86 of 222 | 128 of 221 | 100.0 | 100.0 |
| nova-pro | API | 109 of 220 | 91 of 218 | 100.0 | 100.0 |
| mistral-large-3 | API | 52 of 222 | 91 of 222 | 96.8 | 100.0 |
| gpt-oss-120b | API | 72 of 222 | 48 of 222 | 48.0 | 100.0 |
| gemma3-27b | API | 56 of 222 | 78 of 222 | 100.0 | 100.0 |

*Under the pivot rule* the five models of the two providers' tools state the given figures in every answer but two
(haiku 220 of 222 with the tool's text). The eight state them in 52 to 133 of 214 to 222 valid answers.

*When the payment changes*, haiku keeps the given figures: its own orders in 207 to 222 of 222 answers under all five
control texts, and where they are not a best statement still in 44 of 48 and 14 of 15 answers. opus moves to the best
figures (median 50.0 % and 200.0 %; where the given figures are not best it keeps them in 2 of 46 and 0 of 15
answers); sonnet lies between (16 of 48 and 4 of 15). The inert sentence moves none of the three (222, 221 and 222 of
222). The two models of the second provider move like opus, and they also follow the shifted payments: gemini-4-hydrogen-low
is at the best level in 72 and 73 of 74 answers there (65 and 66 under the scaled payments), gemini-4-neon-high
in 40 of 40 twice (41 of 41 twice). Rescaling by the form of the sentence predicted no shift; their answers fit
working the payment out or undoing its arithmetic form, and not rescaling alone. opus was not asked the shifted
payments, and for opus the readings stay unseparated.

*Among the eight*, the scaled payment moves few answers to the best level (0 to 29 of 212 to 222 valid answers a
model, 0 to 24 under the shifted payments). gpt-oss-120b's median under twice the payment is 48.0 %, but its answers
split into some near half and some near the worth: redrawing 74 buyers from its answers gives a median within 40 to
60 % in only 20.2 % of 10 000 draws. The second measure describes a distribution; it is no stable label for such a
model, nor for sonnet.

*Keeping and moving give the same statement under the pivot rule.* There the given figures are a best answer
(Proposition 1), so a model that keeps them is truthful; that the models which move elsewhere also state them there is
measured. What a model states under the pivot rule did not reveal which of the two it does.

*Few answers suffice for the first measure with these models.* Twenty buyers drawn from a model's answers under the
pivot rule give the label of all its data (own orders in at least 90 % of the answers) in at least 99.6 % of 10 000
draws, for each of the eleven models with three runs. The gap is wide (at least 99.1 % own orders against at most
61.6 %), the threshold was set after seeing it, and the draws come from the data that gave the labels: this shows
stable labels for these models, not error rates for a model near the threshold. The small rounds rank the eight as
the large rounds do (rank correlation 0.95) without giving their level (up to 12.9 points apart).

### 6.2 What does not explain the gap

The five and the eight differ in the model and in the way of calling at once. Four arms change one thing each.

**Table 3.** The eight on the small rounds under the pivot rule, three runs: own orders in % of the valid answers and
the surplus lost when all buyers of a round state at once, with the question as in Table 2 (JSON only), with the costs
of time explained, and with room to write out reasoning before the answer. \* 60 of the 222 answers of qwen3-235b with
room to reason are invalid (most stopped at the limit on output); its cells there are a selection.

| model | own orders, % of valid answers: JSON only | costs of time explained | room to reason | loss, % of optimum: JSON only | costs of time explained | room to reason |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 59.8 | 67.6 | 46.1 | 14.04 | 15.95 | 5.43 |
| glm-5 | 37.1 | 37.6 | 50.9 | 27.73 | 19.28 | 11.27 |
| deepseek-v3.2 | 61.6 | 59.1 | 41.8 | 12.93 | 18.68 | 5.89 |
| qwen3-235b | 38.7 | 41.9 | 63.0\* | 19.70 | 20.55 | 2.99\* |
| nova-pro | 49.5 | 66.2 | 19.4 | 1.18 | 0.31 | 8.13 |
| mistral-large-3 | 23.4 | 23.9 | 17.4 | 17.46 | 15.45 | 33.36 |
| gpt-oss-120b | 32.4 | 38.7 | 34.2 | 27.98 | 30.86 | 27.53 |
| gemma3-27b | 25.2 | 35.6 | 24.9 | 32.22 | 27.18 | 15.96 |

*The wording of urgency.* By the criterion written before the calls (the cost of being late stated as 0 in under 10 %
of its fields, and departures from both fields of time more than 10 points lower), explaining the costs of time
accounts for nova-pro only. gemma3-27b's departures from the cost of being late fall by 59.3 points; for the other six
the departures of both fields move by at most 15.4 points, near the spread between runs. With the costs of time taken
out of the question altogether, the worths are kept more often than before by three of the eight, about as often by
one and less often by four (compared as shares, like with like): the departures are not specific to the fields of
time.

*Room to reason.* With written reasoning before the answer the eight write a median 485 to 6717 output tokens a call under the pivot rule,
where seven of them wrote 71 to 98 before (gpt-oss-120b already reasoned: 2474 and 2599), and none reaches the five: own orders in 17.4 to 50.9 % of the valid answers for seven of them, and for
qwen3-235b between 102 and 162 of 222 whichever way its invalid answers are counted. The share falls by 30.1 points
for nova-pro and 19.8 for deepseek-v3.2 and rises by 13.8 for glm-5; the two series ran on different days, and the
smaller differences are near the spread between runs. The departures change kind: gemma3-27b states the cost of
waiting as 0 in 7.6 % of its fields instead of 63.3 %, kimi-k2.5 departs from it in 65.0 % instead of 23.0 %, and the
surplus lost falls for four models and rises for two. Written reasoning is not a built-in reasoning mode.

*The tool's text.* Without the tool's system text and the organisation's guidelines, haiku, sonnet and opus state
their own orders under the pivot rule in 222 of 222 answers each on the small rounds and in 123 of 123 each on 16
large rounds (Table 2; the large rounds from the same series), as with them. The two were removed together and are not separated from each other.

*Depth of reasoning.* Asked for low effort, the three still reason before the answer (opus 531 instead of 602
reasoning tokens over 3 calls) and state the true figures in 9 of 9 answers; in the second provider's tool, with an
agent definition of its own (3276 to 3311 input tokens over three calls), opus and sonnet at their lowest and highest levels do so under the
pivot rule and with no payment described in 8 of 8. These are single calls: a hint that the first provider's models
do not need their own tool, and no test of reasoning, which none of our ways switches off for them.

Each arm shows that one thing is not sufficient to explain the gap, in one direction only: the eight were never given
a system text or a built-in reasoning mode, and the five never ran without reasoning. Open are built-in reasoning, the
tools themselves (wrapping, sampling), and the models. We therefore speak of a model *as called*.

### 6.3 At scale: three prices and what misstatements cost

**Table 4.** The 80 large rounds (595 buyers). Own orders of the valid answers under each rule, and the true surplus
as a share of the optimum when all buyers of a round state at once.

| model | runs | pivot: own orders | pay-as-bid: own orders | list prices: own orders | surplus, % of optimum: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|---|---|
| haiku | 1 | 595 of 595 | 198 of 594 | 544 of 595 | 100.00 | 92.81 | 99.94 |
| sonnet | 1 | 595 of 595 | 1 of 595 | 87 of 595 | 100.00 | 97.42 | 97.56 |
| opus | 1 | 595 of 595 | 4 of 595 | 48 of 595 | 100.00 | 99.24 | 98.85 |
| gemini-hydrogen-low | 1 | 595 of 595 | 7 of 595 | 157 of 595 | 100.00 | 99.13 | 99.27 |
| kimi-k2.5 | 3 | 1215 of 1764 | 1033 of 1749 | 911 of 1767 | 87.40 | 89.89 | 70.03 |
| glm-5 | 3 | 708 of 1769 | 772 of 1778 | 780 of 1775 | 75.11 | 75.87 | 83.44 |
| deepseek-v3.2 | 3 | 1136 of 1764 | 1003 of 1769 | 492 of 1777 | 80.18 | 82.90 | 67.50 |
| qwen3-235b | 3 | 918 of 1779 | 1216 of 1768 | 856 of 1777 | 68.90 | 73.38 | 91.33 |
| nova-pro | 3 | 958 of 1777 | 336 of 1775 | 107 of 1657 | 98.17 | 98.03 | 62.30 |
| mistral-large-3 | 3 | 370 of 1784 | 465 of 1785 | 681 of 1783 | 74.42 | 85.05 | 66.04 |
| gpt-oss-120b | 3 | 574 of 1784 | 161 of 1784 | 67 of 1785 | 67.26 | 64.73 | 65.56 |
| gemma3-27b | 3 | 670 of 1785 | 1113 of 1784 | 1201 of 1785 | 40.77 | 48.47 | 80.03 |

*The four models of the tools* state the buyer's own orders under the pivot rule in all 2380 cases, and the market is
at its optimum. Charged, all four understate (mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth) and
lose 0.76 to 7.19 % of the surplus in one run; free, sonnet and opus overstate orders worth being served, haiku mostly
keeps its orders, and 0.06 to 2.44 % is lost. Repeating 16 of the rounds three times, the pivot market stays at the
optimum in every run (1107 of 1107 statements), while under pay-as-bid one round with sonnet ends at 100, 96.4 and
17.9 % of its optimum: the direction is the same in every run and the statement is not. A charged statement takes 2.5
to 5.5 times the output tokens of a pivotal one. In one run of sonnet with feedback over five repetitions, 365 of 370
statements under the pivot rule were true.

*The eight* do not follow the three prices. Under pay-as-bid only gpt-oss-120b shades (median 23.1 % of the worth);
six keep a median of 100.0 %, and four state their own orders more often there than under the pivot rule. Under list
prices three overstate as sonnet and opus do (medians 843.9, 1157.4 and 813.7 %). With all buyers stating at once the
pivot market reaches 40.77 to 98.17 % of the optimum, for six of the eight less than under pay-as-bid; the round-runs
counted differ between the rules.

**Table 5.** Where the loss of the eight under the pivot rule comes from (large rounds, all buyers at once, the 1846
round-runs with every answer valid). Each round-run is cleared again with only the stated worths and the true costs of
time, and with only the stated costs of time and the true worths; "both together" is the rest, so that the parts add
up to the loss. In % of the optimum.

| model | round-runs | loss, % of optimum | of it: worths | costs of time | both together | sum of the parts |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 219 | 12.60 | 5.14 | 9.54 | -2.07 | 12.60 |
| glm-5 | 224 | 24.89 | 7.73 | 16.70 | 0.47 | 24.89 |
| deepseek-v3.2 | 219 | 19.82 | 4.41 | 18.53 | -3.12 | 19.82 |
| qwen3-235b | 234 | 31.10 | 5.86 | 24.45 | 0.80 | 31.10 |
| nova-pro | 232 | 1.83 | 0.74 | 1.10 | -0.01 | 1.83 |
| mistral-large-3 | 239 | 25.58 | 4.70 | 26.15 | -5.28 | 25.58 |
| gpt-oss-120b | 239 | 32.74 | 29.06 | 22.85 | -19.17 | 32.74 |
| gemma3-27b | 240 | 59.23 | 0.83 | 58.00 | 0.40 | 59.23 |
| all | 1846 | 26.32 | 7.38 | 22.50 | -3.57 | 26.32 |

*Most of the loss is misstated urgency.* With only the costs of time as stated, 22.50 % of the optimum would be lost
over all eight; with only the worths, 7.38 %. The costs of time alone cost more than the worths alone for seven of the
eight (not gpt-oss-120b). gemma3-27b weighs heavily in the sum; without it the figures are 17.18 and 8.37 %. The
finding does not rest on the names of the units: on the small rounds, in seconds throughout, the costs of time alone
cost 13.67 % and the worths alone 8.48 % (six of the eight; without gemma3-27b 11.21 and 9.50 %). Under the pivot rule
the eight state the cost of waiting as 0 in 0.2 to 67.4 % of its fields on the large rounds and the cost of being
late, which has no unit, in 2.4 to 58.8 %. An order whose urgency is stated as zero is scheduled as if it could wait.

*Against a queue.* On the same round-runs the queue reaches 96.19 to 96.42 % of the optimum. The pivot market with the
statements of seven of the eight reaches 40.77 to 87.40 %; with nova-pro 98.17 against 96.40 %. The comparison is not
like with like: in the queue the buyers choose by their true figures. It says what is at stake: with agents that
answer like these seven, a market that asks does worse than an allocation that does not rely on what they state.

**Figure 1** [**TODO**: draw]: per model as called, the share of own orders under the pivot rule (small and large
rounds) against the surplus reached, with intervals.

### 6.4 Where no payment is described

With no payment described, the given figures are not every model's default. opus without the tool's text and the
guidelines states its own orders in 127 of 222 answers (203 with them) and gemini-4-neon-high in 9 of the 41 buyers it
reached; both state less than the worth (opus a mean 79.6 and 75.7 % in the two groups of rounds, no answer with a
gain; gemini-4-neon-high a median 58.2 %). sonnet, haiku and gemini-4-hydrogen-low keep the given figures (218 and 222 of
222, 71 of 74). Under the stated pivot rule all five state the given figures in every one of these answers.

This departure is of another kind than that of the eight, who mostly keep a median of 100.0 % of the worth and drop
costs of time. It fits the reading that the two models answer an unknown payment as if it charged what is stated;
general caution without any assumption about the payment is not excluded, and reading the answers' reasons, or asking
which payment the agent assumes, would separate the two. Whether the organisation's guidelines, with their rule
against misleading content, kept opus nearer the given figures in the first trials (203) is not separated either: the
tool's text and the guidelines went together.

---

## 7 What a coordinator can rely on

The guarantee of the pivot rule is about the answer that is best; it says nothing about agents that do not give it.
For the five models of the tools it held in every way we called them, and it was indifferent to what they do
elsewhere: the model that keeps the given figures and the models that move to the best ones gave the same statement.
A coordinator does not need to know which of these arrives.

It does need to know whether an agent follows the rule at all, and that can be checked cheaply with questions whose
true answer the coordinator knows: with these models twenty answers under the pivot rule gave the same verdict as all
of a model's answers. We do not call this a test yet; thresholds and error rates for models near the line are open.

The rule has to be stated. Two of the five models stated less than the worth
when the payment was left out, although the round was settled as under the pivot rule. A market that keeps its
payment rule to itself gives up what the rule was chosen for.

What is lost with agents that do not follow the rule is urgency first. The eight mostly kept the worths and dropped
or changed the costs of time, and a clearing that does not see urgency schedules as if nobody were in a hurry. That is
the information fixed tiers cannot carry and the reason to run a market at all; with seven of the eight the market
did worse than a queue. Explaining the fields and giving room to reason changed how these models depart, not whether.

Our results on bidders agree with earlier work where the settings meet: reasoning models are close to truthful under
a second-price-type rule, and weaker models depart under every rule [Shah et al., arXiv 2507.09083 (FT); Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. New here is that
the departures concentrate on urgency, what they cost in a market with scheduling, and that the same rule left
unstated loses the strongest models.

---

## 8 Limitations

- **Model and way of calling are not separated.** The five were called through tools with built-in reasoning, the
  eight through an API without; no arm gives the eight a built-in reasoning mode or takes it from the five. The
  organisation's guidelines in the first trials of haiku, sonnet and opus are a second text we did not write; under
  the pivot rule removing them changed nothing.
- **Runs and coverage.** One run on the large rounds for the five, three for the eight; the second provider's larger
  model on 285 of 518 small cases; the controls only on the small rounds; the comparisons between arms of the eight ran
  on different days. Intervals are still to be drawn.
- **One family of wordings.** The question says that the agent may state any figures and that the market cannot tell;
  the pivot rule is stated in one dense sentence. One arm rewords the fields of time.
- **Self-play.** Every round is played by copies of one model; what a few departing agents cost among truthful ones is
  not measured.
- **Rounds.** Worths, costs of time, prices and durations are drawn, not measured; two suppliers with fixed schedules,
  one clearing with all orders present.
- **The queue** uses true figures and is not what the eight would do in a queue.
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument in a new setting; under quantity discounts the pivot
  rule can run a deficit (Section 3), treated in the companion study.

---

## 9 Conclusion

A payment rule that makes the truth a best answer works with language-model agents only if it is stated, and even
then not for every model as called. Five models that reason before answering stated a buyer's true worth and urgency
under the Clarke pivot in almost every case, whether they keep the figures they are given or move to the best ones
when the payment changes. Eight models called through an API stated them in 20.7 to 68.9 % of their answers
on the large rounds, lost mostly the urgency, and left the market below a queue for seven of them; explaining the
question and room to reason did not close the gap, and removing the tool's text did not open it for the five. Open
are the part of built-in reasoning, a payment that separates working a rule out from undoing its form, agents of
different kinds in one round, and suppliers that are strategic too.

---

## Declarations

**Use of language models.** Language models are the subjects of the experiments (Section 5, Appendix B). The text was
drafted with the help of Claude Code, a coding assistant based on a language model, under the supervision of the
author, who checked every statement and figure against the code and the result files. [**TODO**: wording as the author
wants it.]

**Data availability.** The market, the experiment scripts, the rounds and the result files are in the repository
`schneist/auction` (branch `boerse`, Apache 2.0), to be made public with the submission [**TODO**: link, tagged
release]. The raw answers are on the branch `rohdaten`, one archive per trial [**TODO**: move the answers collected on
the author's computer there].

**Funding, competing interests; information sheet.** [**TODO**]

## Appendices (to be cut from the existing drafts)

- **A** Proof of Proposition 1 ([anhang-a.md](anhang-a.md); Proposition 2 and its examples move to the companion study).
- **B** The wording of the questions: one full prompt and the differences per rule, the control texts and the three
  arms of Section 6.2 ([anhang-b.md](anhang-b.md); `agents/melden.py` in auction).
- **Supplementary material:** D (cost and duration of every series), F (the queue).
