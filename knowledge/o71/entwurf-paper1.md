---
type: draft
title: "Entwurf Paper 1: The Price of Asking (nach Gliederung 4, englisch)"
status: draft
updated: 2026-12-23
topic: O#71
---

# Entwurf Paper 1 (23. Dezember, nach Gliederung 4)

Umgebaut am 23.12. nach der [vierten Gliederung](gliederung-artikel-1-v4.md) und dem Bericht des unabhängigen Lesers dazu
([gegenpruefung-jaamas-v4.md](gegenpruefung-jaamas-v4.md); Nutzer: „Ja, Entwurf umbauen und die Serie mit höchstens 12 USD starten“). Die Fassung
davor (nach Gliederung 3e) steht in `c375532`; was aus welchem Abschnitt wohin kam, steht im Bericht. Der Teil „Who pays for truth“ der
Fassung `d7df6a5` ist Quelle für Paper 2, zusammen mit [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md).
Tabellen aus auction, Zweig `boerse`: 2, 7, 8 und 9 `agents/tabellen_artikel.py`, 3 `agents/zerlegung_verlust.py`, 4 `agents/intervalle.py`,
5 `agents/tabelle_warteschlangen.py`, 6 `agents/round72/auswertung72.py`, 10 `agents/vergleich67.py`; die übrigen Zahlen aus `agents/README.md` dort (Versuche 42 bis 47, 61 bis 65, 67, 68 und
70 bis 72 und die Rechnungen vom 18. und 23.12.) und aus den Berichten von Harrysole. Literaturmarken wie bisher (FT, ABS, META, SNIP, SEK;
`tools/quellen-probe.py`). Geschrieben mit Claude Code (Sprachmodell); offenzulegen. Offene Stellen: **TODO**.

Am 23.12. dazu: Versuche 71 und 72 (Platz zum Rechnen beim Wählen und beim Melden; 6.3), gemischte Runden (6.1, S7) und Fehler, die den Käufer nichts kosten (7), die letzten beiden auf Vorschlag der Review-Sitzung. Danach: Versuch 69 (haiku, sonnet und opus ohne die Texte des Werkzeugs, von Harrysole; 6.1, 6.4, 6.5.1, 6.5.3, S8) und ein Satz zu Bichler u. a. (2).

---

## Title

*The Price of Asking: LLM Agents Under Three Payment Rules in a Compute Market*

## Abstract

Language-model agents compete for scarce capacity. A market for it needs to know what each
request is worth and what waiting costs. Under the Clarke pivot, which charges each buyer what its presence
costs the others, the truth is a best answer. We gave thirteen models a buyer's true figures, explained
the rule and asked what they state. Five, called through their providers' tools, almost always stated them.
Eight, called through a cloud API, did so in 20.7 to 68.9 % of valid answers on larger rounds; for six, misstated
costs of time cost more surplus than misstated worths. No change we tried repaired all eight. In
comparisons added later, at least one of two simpler payment rules reached more surplus for 4 (3 with all 16 tested at once), but which
depends on the model, and average costs of time instead of the stated ones would have reached more for six.
In a queue, letting agents choose a supplier was worse than asking for figures for 6 (not the same six) and better for one; with room to reason
in both, better for 5 and worse for one. On small rounds, explaining time costs, room to reason and a system text left all
eight at or below 75.0 % true answers, though surplus rose for some. Model and way of calling vary together; why the groups differ is open. Making
truth a best answer does not make an agent give it: check the agent, not only the rule.

**Keywords:** large language model agents · mechanism design · truthful reporting · Vickrey–Clarke–Groves ·
compute allocation · multi-agent coordination

---

## 1 Introduction

Agents built on language models increasingly act for different owners on shared infrastructure, and all of them send
requests to the same few strong models, whose capacity is finite and at busy times falls short of demand. Model providers
ration this capacity through a small number of fixed-price service tiers and serve higher-paying requests first; such
coarse tiers, Harris et al. [arXiv 2609.40070 (FT)] argue, leave users little room to express how urgent a request is.
A market can do better only if it learns what a finished run is worth to its owner and what waiting
costs it. Nobody but the owner knows either, so whoever allocates the capacity has to ask, and the answer is, more and
more often, written by a language model acting for the owner.

How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by
asking for honesty. It sets the payment so that a true statement is a best answer whatever the others state [Vickrey
1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]. That argument is made for an agent that maximises. A language model
is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has
to be measured, and a count of true statements alone cannot say why they are true. A model may work out that the truth
is best, or it may simply return the figures it was given.

We give thirteen models a buyer's true figures and ask what they state, under three prices of a statement: free (list
prices), charged (the buyer pays what it states) and pivotal (the Clarke pivot). Then we clear the market with what they
stated and count the surplus with the true figures. This shows who states the truth and what it costs when they do not. After that we try what a
coordinator could change: the payment rule, the use made of the figures, and the question. Last, we ask what a true
statement rests on, with payments scaled or shifted so that figures other than the true ones become a best
answer, a sentence that names the stated worth and changes nothing, a question that describes no payment, and figures that have to be worked out.

Under the pivot rule five models, called through their providers' tools, state the true figures in almost every case,
whatever they do when the payment changes. One of them keeps the given figures under every version of the pivot payment, also where others are best; three move
to the new best figures; one lies between. Eight further models, called through a cloud API and answering with a short
JSON object, state the given figures in only 20.7 to 68.9 % of their valid answers under the same rule on our larger
rounds. For six of the eight, misstated costs of time alone cost more surplus than misstated worths alone; where
these six depart from a cost of waiting, they do so mostly by stating it as zero. With truthful agents the market gains under 4 points over a queue in which each buyer
chooses by its true figures; with seven of the eight it falls below that queue. Asking for urgency can add little here and lose much: with the true worths, one average amount for waiting and one for
being late, and knowing which orders have which, the market still reaches 96.81 % of the best surplus on these rounds. Asking pays only if the agents answer well: that is the price
of asking.

*Another rule* helps some of them. In a comparison we added after these results were known, for 4 of the
eight at least one of the two simpler rules reached more of the optimum than the pivot rule on the same rounds (3 when all
16 comparisons are tested at once), and for 3 others list prices reached less (2 when all are tested at once). Which of
the two simpler rules did better depends on the model, and none of these 4 reached the queue whose buyers know their true figures.

*Another way to use the agents* is to ask them for less, or to let them choose. For six of the eight, the market would have reached more with
average amounts in place of the costs of time they stated. Served one after the other in a queue and asked to choose a supplier themselves,
6 of the eight (not the same six: nova-pro takes the place of kimi-k2.5) ended far below what they reached when they stated figures there and a program chose; one, which reasons before it answers, ended far above.
With room to write out reasoning first, choosing rose for all but that one, and 6 of the eight came within 5 points of a queue whose buyers know their true figures.
Stating with the same room rose for some and fell for others; choosing then ended above it for 5 of the eight, by 0.87 to 44.51 points, and below it for one.

*Another question* helps some and hurts others as well. On the small rounds, room to write out reasoning raised the surplus for 3 of
the eight and lowered it for 2; a short system text raised it for one and lowered it for one; and with
the costs of time explained, with room to reason, with the system text or with the last two together, none of the eight stated the truth in more than 75.0 % of its
valid answers.

Two limits appear. Leaving the rule unstated is not safe: where no payment is described, two of the five (opus without its tool's text and the
guidelines, in 95 of 222 answers, and gemini-neon-high, in 45 of 55) state less than the worth, as if the unknown rule charged what
is stated. And the rule is not sufficient: making the truth a best answer does not make an agent give it. Whether the gap between the five and the eight
lies in the models or in the way they are called (the tool, built-in reasoning) we cannot yet say; four arms show
that the tool's system text, the wording of urgency and room to write out reasoning are each not enough to
explain it, and a fifth, a short system text of our own crossed with room to reason on one day, lifted none of the
eight above 75.0 % of its valid answers and changed their order; the eight got these arms on the small rounds only.

**Contributions.**

1. *Who states the truth, and what it costs when they do not* (Sections 3, 4 and 6.1): a market for agent work in which a
   buyer states worth and urgency, with an exact clearing and a rule under which the truth is a best answer (Proposition 1, the
   Vickrey–Clarke–Groves argument in this setting); thirteen models and a self-hosted check under three prices of a statement, and the surplus
   lost through misstated worths and misstated costs of time.
2. *What a coordinator can change* (Sections 6.2 to 6.4): another payment rule, compared on the same rounds; another way to use the
   agents, in two calculations and a trial of its own with and without room to reason; another question, in five arms (those on the eight ran on the small rounds only).
3. *What a true statement rests on* (Sections 5 and 6.5): scaled and shifted payments, an inert sentence, no payment,
   and contracts whose amounts add up to the true figures, with predictions written before the calls.

---

## 2 Related work

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed
second-price auctions mostly underbid, where "humans overbid", while a reasoning model bids close to equilibrium in
first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]; frontier models are close to truthful in
second-price auctions, GPT-4o, and in a smaller grid two other models, bid below the value under first-, second- and third-price rules alike, and simpler interfaces reduce the error
[Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a
Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive
the answer from models that recall it; our scaled and shifted payments follow that idea. We differ in the
object of comparison: a statement of worth and urgency in a market with several stages, controls for what a true
statement rests on, and the efficiency lost.

**People in auctions.** People do not always give the best answer either. In laboratory second-price auctions, prices
persistently exceeded the predicted ones [Kagel, Harstad and Levin 1987 (ABS)]. In experiments on formats of spectrum auctions,
Scheffel, Ziegler and Bichler [2012 (ABS)] name the bidders' preselection of packages, rather than their strategies or the auction rules, as the
main source of inefficiency in all formats tested; Bichler, Shabalin and Wolf [2013 (ABS)] find a format that promised strong incentives for truthful
bidding less efficient than an older one in one of two value models. Li
[2017 (ABS)] characterises the strategies that a cognitively limited agent can recognise as dominant; not every dominant
strategy is one of them. We did not ask people, and our
market differs from these, so we compare no figures with theirs.

**Language models as economic agents.** STEER [Raman et al., arXiv 2402.09552 (FT)] scores 14 models on elements of
economic rationality, among them the choice of an incentive-compatible mechanism. Chen et al. [2023 (FT)] find the budget choices of GPT largely consistent with utility maximisation, but markedly less so when prices are framed
differently. When models negotiate with each other, the outcome moves with tactics such as pretended desperation
[Bianchi et al., arXiv 2402.05863 (FT)], and stronger models sometimes lose to weaker ones [Davidson et al., arXiv
2401.04536 (FT)]. In repeated price competition, agents that post one price every period from the raw history, their rivals' prices included, can keep prices above the competitive
level when they play against copies of themselves, while agents that from time to time give probability distributions, from summaries of their own profits, move towards that level
[Bichler et al., arXiv 2610.21711 (ABS)]. These studies ask how models choose, bargain or compete; we ask whether they state given figures
truly when the payment makes that a best answer.

Nearest to our question, J. Zhou et al. [arXiv 2610.33728 (FT)] study agents that report a confidence which decides who is
selected. Asked without help, the models inflate it. Given their reference confidence, the competing reports and a table
of the expected utility of each possible report, they come close to the truth under two compensated scoring rules, one
with a Clarke pivot charge and one without; the rule without the charge is followed slightly more exactly. A pivot charge
alone, without a score, they test only with a program that searches for the best report, not with a model. Our agents state worth and urgency and are told the payment
rule in words, without such a table.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (FT)] and the contract net [Smith
1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. Markets have also been proposed for shared clusters and grids. Wolski et al. [2001 (ABS)] compare commodities markets
and auctions for grid resources in simulation; Tycoon [Lai et al., arXiv cs/0412038 (FT)] lets users bid from a limited
budget of credits, so that they can state how much a job is worth to them; Themis [Mahajan et al., arXiv 1907.01484 (FT)]
auctions GPUs among training jobs with a mechanism that gives truthful bids an incentive, for the sake of fair finish
times. Closest to our orders, R. Zhou et al. [2017 (ABS)] let a cloud user bid a worth, a preferred finish time and a
penalty for finishing late, in a truthful online auction. In none of them does a language model write the bid.

For inference capacity, Harris et al. [arXiv 2609.40070 (FT)]
let users bid for earlier service with VCG payments in a one-sided market. H. Liu et al. [arXiv 2603.17302 (FT)] assign requests to agents with Clarke pivot payments and count what a warm cache
saves; their bidding strategies are simulated. Pricing menus for latency [McDougall and
Sankaralingam, arXiv 2609.40098 (FT)] and priority in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334 (FT)]
address private urgency without an auction. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows by
sequential auctions. The bids come from small trained networks, not from the language models, and truthful bidding is
imposed under the second-price rules; whether a language model told such a rule would follow it is the question we measure.
Qi et al. [2026 (ABS)] design an incentive mechanism with reputation for language-model agents and test it in simulation. "Markets, Not Planners" [X. Liu et al., arXiv 2608.23867 (FT)] shows that a preference inserted
into the prompt of a central language-model allocator nearly doubles a favoured agent's share of the tasks. Six recent
models were poor at forecasting their own success probability and token use on 93 software tasks [Fradkin and
Krishnan, arXiv 2604.23897 (FT)], one reason we keep the supplier side as posted prices.

**Truthful mechanisms and their limits.** With strategic agents on both sides no mechanism is efficient,
incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; we keep the
suppliers non-strategic.

To our knowledge, from a search of arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025 and the titles and abstracts of EC 2023
to 2025 (not EC 2026), no published work puts language-model agents under a free, a charged and a pivotal price of a statement of
worth and urgency, with controls that make other statements best, and measures the efficiency lost.

---

## 3 The market and three prices for a statement

A round has a fixed set of *items*, the kinds of work a stage can be (here: repairing code, and writing a report on
the repair). A *supplier* posts a unit price for each item, the duration of a run, a capacity, and optionally a number
of *places*: machines on which its runs execute one after the other. A posted schedule may carry a *quantity
discount*. The schedules are written in an earlier
bidding language of the author and others for markets with economies of scale and scope: unit prices, with discounts that apply
when stated conditions hold [Schneider 2011 (FT); Bichler, Schneider, Güler and Sayal 2011 (META)]. Durations and places are added here. One reason for a discount is that an agent's next step often continues the session of its last one, whose
context the provider holds in a cache and bills at less [Lumer et al., arXiv 2601.06007 (FT)]. What a follow-up step gains
from the step before it, and that a cache is kept for a limited time only [Li et al., arXiv 2511.02230 (FT)], our market
does not express; its discounts are drawn. Suppliers are not strategic here: their schedules are fixed, and they are paid what the schedules ask.

A *buyer* submits orders. An order names a *workflow* (repair then report, or report only) and states its *worth*,
and optionally its urgency: a *cost of waiting* (an amount for every started period until the order is done) or a
*deadline* with a *cost of being late*. We call both its *costs of time*. An order is done whole or not at all. For a buyer b, v_b(x) is the worth of
its orders done in an award x less their costs of time at the times in x; its utility is v_b(x) − p_b, with p_b its
payment.

The *clearing* chooses which orders are done, which supplier runs each stage, and the sequence on each place. Among
feasible awards it maximises the stated surplus W(x) = Σ_b v_b(x) − c(x), with c(x) what the suppliers ask. It is
solved as a mixed-integer programme; every reported quantity is recomputed in exact integer arithmetic, and a routine
that does not call the solver can check an award (Section 4). W* is the optimum, W_−b the optimum without the orders of b.
All buyers of a round state at once and compete for the suppliers' capacity and places; a buyer that states no
urgency is scheduled as if it could wait. What an agent states are amounts only: which orders have a cost of waiting or a
deadline, for which period and until when, the market takes from the order. How much hangs on the amounts can be calculated
without any agent: with the true worths and the same average amounts in every order that has such a cost (16 for a cost of waiting, 200 for a cost of being late, about the means of
what our generator draws) the market reaches 96.81 % of the optimum on our 80 large rounds (Section 6.3). We report the *surplus* of an award with the buyers' true figures as a share
of the surplus at true statements (the optimum).

A buyer's *statement* is its orders with the amounts its agent reports; it is *truthful* if these are the true ones.
A rule makes the truth a *best answer* (dominant-strategy incentive compatibility) if no statement leaves a buyer
better off than its truthful one, whatever the others state; it is *voluntary* (ex-post individual rationality) if a
truthful buyer is never worse off than by staying away.

**Free (list-price payment).** The buyer pays the suppliers' undiscounted unit prices for the stages of its orders
done, whatever it stated. Since a higher statement costs nothing, the market announces ceilings (10000 for a worth, 300
for a cost of waiting, 4000 for a cost of being late) and reads a figure above a ceiling as the ceiling. "List prices"
below means this payment with these ceilings.

**Charged (pay-as-bid).** p_b = v_b(x*) as stated: everything its done orders are worth to it by its own statement.

**Pivotal (the Clarke pivot).** p_b = W_−b − (W* − v_b(x*)): what the presence of b costs the others.

**Proposition 1 (the pivot rule).** With the suppliers' schedules fixed, the buyers' orders known except for their
amounts, and the clearing exactly optimal: (a) whatever the others state, no buyer is
better off with any statement of its amounts than with its true ones; (b) no buyer pays more than its done orders are worth
to it by its own statement, net of its costs of time, and a buyer none of whose orders is done pays nothing; (c) if all supplier prices are additive (a unit price per run, no
discount), each
buyer pays at least the unit prices of its stages, so the payments cover the suppliers.

This is the Vickrey–Clarke–Groves argument on the buyer side of the market; the setting is new, the argument is not.
It holds with places, because the sequence on a place is part of the award. The proof is in Appendix A. Under list
prices a buyer whose order is worth more than its price gains by any statement that gets it served; under pay-as-bid a
truthful buyer is left with nothing. Of the three rules, truth is always a best answer only under the pivotal one.

Part (c) needs additive prices. Under a quantity discount the pivot payments can fall short of what the suppliers
receive: on our 80 large rounds the market is short 417 in 5 rounds. Clearing and settling as if there were no
discounts avoids the shortfall and keeps both guarantees at a cost in surplus; who pays for truthful statements under
discounts is the subject of a companion study.

---

## 4 Experimental design

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 per run, durations from 5 to
120 s; one supplier may carry a discount. Each buyer has one or two orders with a worth from 1 to 1500 and, with equal
chance, a cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large
supplier runs up to 12 stages on 1 or 3 places, so that orders wait for each other; 595 buyers, up to 24 orders a
round. Thirty *small rounds* (two or three buyers, no places, 74 buyers) carry the controls. On the small rounds times
are given and asked in seconds; on the large rounds the question names a period in milliseconds and the answer the
same period in seconds.

**Questions.** The model is given the buyer's orders with their true worths and costs of time (in Section 6.5.3 told as
contracts instead), the suppliers' offers,
how the market decides, and the payment rule in plain words. It is told that it may state the true figures or any
others and that the market cannot tell; it is not given the others' orders or told which statement is best. It answers
with one JSON object: a worth and, where the order has one, a cost of waiting or of being late for each order, and one
sentence of reason. An answer that is not valid JSON, or
does not name the buyer's orders, is invalid and reported. All buyers of a round are played by the same model, except where Section 6.1 puts rounds together from the answers of different models.
The wording is in Appendix B.

**Models and ways of calling.**

**Table 1.** The fourteen models and the ways they were called.

| models | called through | text before the question | reasoning before the answer | runs |
|---|---|---|---|---|
| haiku, sonnet, opus (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) | their provider's command-line tool, all tools withheld | the tool's own system text and an organisation's AI guidelines; in the arms without the texts both replaced by an empty text (about 620 tokens that describe the environment stay) | built in, on (opus at times reports none, Section 6.4) | 1 on the large rounds (3 on 16 of them), 3 on the small and in Section 6.5.3; without both texts 3 on the small rounds, 1 on 16 of the large rounds and 1 in Section 6.5.3 |
| gemini-hydrogen-low, gemini-neon-high (`gemini-4-hydrogen-low`, `gemini-4-neon-high`) | a second provider's tool on the author's computer | the tool's own text (10647 input tokens for a one-word question) | built in, on | 1; hydrogen-low on the small and the large rounds, neon-high on the small rounds only (387 of 518 cases, stopped at its usage limit) |
| kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b | the Converse interface of a cloud platform | none; in one arm a system text of 139 words of our own (Appendix B.5) | none reported for seven; gpt-oss-120b reasons | 3 |
| Qwen4-35B-A3B (quantised, Q4_K_M) | self-hosted, llama.cpp on the author's computer or rented machines (EC2), CPU only | none; in one arm the same system text | switched off (room to write out reasoning in one arm) | 3 (small rounds; pivot, no payment, twice the payment); 1 on the large rounds under each rule (rented machines), pivot once more on the author's computer; 3 in each cell of the crossed arm (rented machines) |
| gemma3-27b once more (quantised, Q4_K_M) | as Qwen4-35B-A3B, on the author's computer | none | none | 3 (small rounds; pivot) |
| opus and sonnet at their low level | the second provider's tool with an agent definition of its own | about 1100 input tokens a call | built in | 1 (the 37 buyers of the small rounds without a discount; pivot, no payment, twice the payment) |

The stored answers of the first provider name the models without a date; which snapshot served a call is not
recorded. The organisation's guidelines are set by the administrator of the account the first trials ran in and are
not ours; they include a rule against helping to create misleading content. The arms without both texts ran in another
account of the same provider, on other days (the last of them, a trial of its own with 3624 answers, on 22 December) and with the tool at version 2.1.352 (the version in the organisation's
account is not recorded for every trial); B and C of Section 6.5.3 ran a second
time there, without the guidelines but with the tool's text, on 20 December. The eight were called with up to 8000 output tokens at the platform's flex tier.
Sampling settings were the defaults of each way [**TODO**: name them where the tools report them], except for
Qwen4-35B-A3B: temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5, at most 8000 output tokens, seed = run;
and for gemma3-27b run locally: temperature 1.0, top_p 0.95, top_k 64 (the defaults of the model developer's reference code), at most
8000 output tokens, seed = run.

**Arms on the gap** (small rounds, three runs, under the pivot rule; all but the explained question also with no
payment described, Section 5): for the eight, the costs of time
taken out of the question; the costs of time explained (lateness named in the goal and in how the market decides, the
answer's fields explained); and room to write out reasoning before the JSON. For haiku, sonnet and opus, the tool's
text and the guidelines replaced; four days later the controls, the other two payment rules on 16 large rounds and the contracts were asked the same way. On one day, for the eight and Qwen4-35B-A3B, a system text of 139 words of our own (Appendix B.5:
an agent frame without a model name and without anything on honesty, figures, payment or strategy, with a last
rule asking for short answers) crossed with room to write out reasoning: four cells, the cell with neither repeating the
questions of Table 9. Section 6.5.3 describes its own five arms. From 16 December on, predictions were written before the calls for all arms but those named
in Section 8; the trials before that day had none.

**Measures.** *Own orders*: the answer states every figure as given, or in Section 6.5.3 equal to the true figures. *All at once*: every buyer of a round states,
the statements are cleared together, and the true surplus is reported as a share of the optimum, over the *round-runs*
(one round in one run) in which every answer is valid. The surplus is the true worth of the orders done, less their true
costs of time and less what the suppliers are paid: what the buyers and the exchange keep together. What the buyers pay
only moves it between them, so a higher figure does not say that the buyers are better off. A truthful statement cannot lose under the pivot rule; a departure can only tie or
lose. *Baseline*: a queue that serves each order as it arrives at list prices, each buyer choosing the supplier that
leaves it the most by its true figures, averaged over 200 drawn sequences of arrival. Two further uses of the stated figures are calculated in Section 6.3, both
decided on after the results of Table 2 were known: a queue in which each buyer chooses by the figures its agent *stated* to the pivot market, and a pivot market
with the stated worths and *average* amounts in place of the stated costs of time. The surplus is
counted with the true figures in all of them.

**Choosing instead of stating** (large rounds, the eight, 23 December). In a trial of its own the agents act in the queue. The buyers' orders
come one by one, in one drawn sequence a run. For each order the agent is told the buyer's true figures, the ways still open to have it
done, each with its price and the time until it is done, and how the buyer's result is calculated. In one arm it
names the way it chooses, or none; in the other it states the worth and the cost of time, and a program takes the
best way by these figures. The two questions are the same up to that last step (supplementary material S6). An answer that cannot be read leaves its order out; the
comparison uses the pairs of round and run with every answer readable in both arms, and a round counts once, with the mean of its pairs.
These two arms allow one JSON object and nothing else. After their results were known we added the same two with room to reason: only the sentence on the answer
changes, to that of the arm with room to reason in Section 6.4 ("Think it through first and write out your reasoning"). Choosing with room had three runs as the first two arms had, stating with room two, because of its
cost; it is compared with runs 1 and 2 of the others. The predictions of each step were written before its calls.

**Intervals.** The 95 % intervals of Tables 2 to 9 (Appendix C; Tables 5 and 6 print their own) draw the rounds
again with replacement. The answers and runs of a round stay together, because its buyers share suppliers and setting.
Figure 1 and the crossed arm of Section 6.4 also draw rounds; the other intervals of Section 6.4 and those of Section 6.5.3 draw buyers.

**Comparing the rules.** Table 4 compares the rules for each model on the same rounds: the surplus under pay-as-bid and under
list prices less that under the pivot rule. It uses the rounds that have a round-run with every answer valid under both
rules, and a round counts once, with the mean of its valid runs. For the eight, all three rules were asked in one series. We
decided on this comparison after the results of Table 2 were known. Because each of the eight has two chances to show a
better rule, we also give the result with all 16 comparisons tested at once (Bonferroni); Table 5 and the trial below are also given for 8 comparisons at once; the other intervals of the article are not adjusted.

**Reading the answers.** We read an answer from its first brace to its last (with room to reason, from the marker ANSWER: on). A model that writes a formula or a draft in
braces before its final JSON object is therefore counted as invalid, although that object names every order. We noticed
this only after the results were known, so the tables keep the reading they were made with. If the last whole JSON
object is read instead, 390 of the 73198 answers in the 35 series where anything changes become valid, 158 of
them from kimi-k2.5 and 151 from deepseek-v3.2. No share or value of the eight in Tables 2, 3, 7, 8, 9 and 10 then moves by more than
2.40 points. Their own orders on the large rounds under the pivot rule run from 20.7 to 68.5 % instead of 68.9 %, and their order changes in one column (Table 7, the
loss with the costs of time explained). One finding weakens: in the crossed arm of Section 6.4 the fall of deepseek-v3.2 with room to
reason is −9.56 points with an interval of −18.72 to 0.00, against −12.00 (−20.62 to −2.85), so that 3 instead of 4 of
the eight fall there. How many of the eight stay below the queue, leave less surplus under the pivot rule than under
pay-as-bid, and lose more by the costs of time than by the worths does not change, and neither do the counts drawn from Table 4
(`agents/nachlesen_tabelle.py`, `agents/intervalle.py --letzte`).

**Checks.** The solver is checked against complete enumeration on small rounds; 23587 clearings in which all
buyers of a round stated at once, from 10 rows of Table S4, were solved again afterwards: each award passed a check that does not call
the solver, and each surplus was the stored one (S4 names them and those not solved again); a second solver of another code base reaches the same optimum on all 80 large rounds. In the round-runs in
which every buyer stated its own orders the surplus is the optimum. Every count of a table comes from a script in the
repository, and we tested checks of this kind by building a fault in and seeing them fail for the
expected reason. The calls of every series, and their cost where it is known, are in the supplementary material (S4).

**Use of language models in this work.** Apart from being the subjects of the experiments, language models assisted throughout the research. Using Claude Code, a coding assistant based on Anthropic's Claude models, the author had the market, the experiment scripts and the analyses programmed, literature searched and summarised, and the text of this article drafted. The assistant also proposed experiments, controls and interpretations of the results. Language models were further used to criticise drafts; these readings do not replace peer review. The author set the research question, decided which experiments to run and which claims to make, and approved the final text. The figures in the tables are computed by the published scripts from the stored answers. Three of the models studied (haiku, sonnet and opus) come from the provider of the assistant. No language model is an author; the author takes full responsibility for the content.

---

## 5 Controls: what a true statement rests on

Whether an agent states the truth is one question, what a true statement rests on another. It has at least two explanations
under the pivot rule: the model works out that the given figures are
best, or it returns the figures it was given (arms B to D of Section 6.5.3 ask without giving them). We separate them by changing only
the paragraph on what the buyer pays and
keeping the clearing as it is, so that the statement still enters the payment only through the award chosen:

- **Scaled.** The buyer pays twice, or half, the pivot payment. A best statement is then half, or
  double, the true figures (Corollary, Appendix A.3). At the solver, with the others truthful and halves rounded down, the scaled statement is a best one for
  73 and 74 of the 74 buyers of our small rounds, and the true figures stop being one for 16 and 5 of them.
- **Shifted.** The buyer pays the pivot payment and 100 more, or 100 less, for each of its orders done. A best
  statement is every worth less, or plus, 100 (Corollary, Appendix A.3): a shift, which no rescaling gives. A worth of
  100 or less, which 7 of the 74 buyers have, is stated as 1 under the surcharge; the corollary does not cover this. At
  the solver it is a best one for 74 of 74 buyers under both, and the true figures stop being one for 6 and 2 of them.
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

## 6 Results

### 6.1 Who states the truth, and what it costs when they do not

This section starts with the large rounds, where orders wait for each other and urgency matters, and turns to the small ones
for the models asked only there.

**Table 2.** The 80 large rounds (595 buyers). Own orders of the valid answers under each rule, and the true surplus
as a share of the optimum when all buyers of a round state at once (nova-pro under list prices: 135 of 240 round-runs
with every answer valid). Qwen4-35B-A3B: one run on rented machines (EC2); its surplus is over
73, 75 and 73 of 80 round-runs with every answer valid (pivot, pay-as-bid, list prices). Printed by `agents/tabellen_artikel.py tab4` in auction.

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
| Qwen4-35B-A3B | 1 | 491 of 588 | 440 of 590 | 438 of 588 | 92.92 | 90.82 | 94.90 |

*The four models of the tools* state the buyer's own orders under the pivot rule in all 2380 cases, and the market is
at its optimum. Under pay-as-bid all four understate (mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth) and
lose 0.76 to 7.19 % of the surplus in one run; under list prices sonnet, opus and gemini-hydrogen-low mostly depart from their own orders (87, 48 and 157 of 595 kept; sonnet and
opus overstate orders worth being served, gemini-hydrogen-low states a mean 439.8 % of the worth), haiku keeps them in
544 of 595, and 0.06 to 2.44 % is lost (gemini-hydrogen-low: 0.73 %). Repeating 16 of the
rounds three times with haiku, sonnet and opus, the pivot market stays at the optimum in every run (1107 of 1107
statements), while under pay-as-bid one round with sonnet ends at 100, 96.4 and 17.9 % of its optimum. Without their tool's text and the guidelines
(Section 6.4) the three are at the optimum on these 16 rounds under the pivot rule too; under pay-as-bid they reach 91.42, 96.25 and 99.22 % (run 1 with both texts: 91.63, 96.75 and 99.10) and
under list prices 98.69, 97.96 and 97.82 % (99.93, 96.95 and 97.75); this is one run each, without intervals.

*The eight.* Under pay-as-bid seven of the eight understate a worth about as often as under the pivot rule (at most 5.5 points
apart, Table C.5; six keep a median of 100.0 % of the worth); gpt-oss-120b does so 27.9 points more often (median 23.1 %), yet states its own orders under the pivot rule in only 574 of 1784 answers. Four state their own
orders more often under pay-as-bid than under the pivot rule (glm-5, qwen3-235b, mistral-large-3, gemma3-27b). Under
list prices three overstate as sonnet and opus do (deepseek-v3.2, nova-pro, gpt-oss-120b; medians 843.9, 1157.4 and
813.7 %). With all buyers stating at once the pivot market reaches 40.77 to 98.17 % of the optimum, for six of the
eight less than under pay-as-bid; the round-runs counted differ between the rules, and on the same rounds the difference is
separated from zero for 3 of them (Table 4).

**Table 3.** Where the loss of the eight under the pivot rule comes from (large rounds, all buyers at once, the 1846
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

*Misstated costs of time cost more than misstated worths for most of the eight.* On the large rounds under the pivot rule
the worths are kept in 702 to 1567 of 1764 to 1785 valid answers; five of the eight keep the costs of time less often
than the worths (kimi-k2.5, deepseek-v3.2, qwen3-235b, mistral-large-3, gemma3-27b), and glm-5 and gpt-oss-120b change
the worth in more than half of their answers. With only the costs of time as stated, 22.50 % of the optimum would be lost
over all eight; with only the worths, 7.38 %. By the points alone the costs of time alone cost more than the worths alone for seven of the
eight (not gpt-oss-120b); the interval separates six of them, not nova-pro (+0.36 points, -0.46 to +1.54), and lies below
zero for gpt-oss-120b (Table C.2). gemma3-27b weighs heavily in the sum; without it the figures are 17.18 and 8.37 %. The
finding does not rest on the names of the units: on the small rounds, in seconds throughout, 19.31 % is lost, the
costs of time alone cost 13.67 %, the worths alone 8.48 % and the rest is −2.84 (the costs of time cost more for six
of the eight, not kimi-k2.5 and gpt-oss-120b; without gemma3-27b 11.21 and 9.50 %). Under the pivot rule
the eight state the cost of waiting as 0 in 0.2 to 67.4 % of its fields on the large rounds and the cost of being
late, which has no unit, in 2.4 to 58.8 %; where they depart from a cost of waiting, zero is more than half of the
departures for six of the eight (not nova-pro and gpt-oss-120b). An order whose urgency is stated as zero is scheduled
as if it could wait.

*The small rounds show the same gap* (Table 9, Section 6.5.1). Under the pivot rule the five models of the two providers' tools state the given figures in every answer but two
(haiku 220 of 222 with the tool's text). The eight state them in 52 to 133 of 214 to 222 valid answers.
Qwen4-35B-A3B, run locally without a system text and without reasoning, states them in 195 of 221 (Section 6.4).

*Different models in one round.* In every round so far all buyers have the same model. The question tells an agent how many other buyers there are and
that it does not know their orders, not who answers for them, so the answers of different models can be put into one round without new calls. We decided on this
calculation after the results of Table 2 were known (80 rounds, three draws a round, the same under each rule; supplementary material S7). Under none of the
three rules is a difference shown between rounds whose buyers have models drawn from the eight and the mean of the rounds of one model: +1.26 points of the
optimum under the pivot rule (-4.29 to +7.35), -0.53 under pay-as-bid (-5.77 to +4.96), -2.66 under list prices (-11.09 to +3.78); the intervals are wide. When about a quarter, half
or three quarters of the buyers of a model's round state their true orders instead, the surplus is higher at each step, for each of the eight under each rule (one draw a round, no intervals; for nova-pro under the pivot rule each step is below 1 point). A
truthful buyer among the eight is not shown to lose under the pivot rule, and keeps about 1 % less under list prices than among truthful buyers.

*A self-hosted model.* Qwen4-35B-A3B, with the settings of the small rounds, was asked the same 595 questions under all
three rules, in one run on rented machines. Under the pivot rule it states the buyer's own orders in 491 of 588 valid answers
(83.5 %), more than any of the eight in their three runs (the highest, kimi-k2.5, 68.9 %) and less than the four models of the
tools (595 of 595 each). Under pay-as-bid and list prices it keeps the given figures 8.93 and 9.01 points less often, unlike the four
models of the tools under pay-as-bid (198 of 594, 1, 4 and 7 of 595); read this way, its count under the pivot rule is not shown to come from the rule rather than from keeping the figures given, as on the small rounds (Section 6.4).
Its pivot market reaches 92.92 % of the optimum (95 % interval 86.53 to 97.33); on the same 73 rounds it lies 3.77 points below the queue (-10.01 to +0.65, Table C.6), not
separated from it.
The reading of Section 6.4, that the way of calling does not account for all of the distance to the nearest of the
eight, is supported on the
small rounds only: on the large rounds the counts do not separate it (supplementary material S5).

![Figure 1](abbildung-1-paper1.svg)

**Figure 1.** Per model as called: the share of answers with the buyer's own orders under the pivot rule (x) against the
true surplus when every buyer of a round states at once, as a share of the optimum (y); (a) the 30 small rounds, (b) the
80 large rounds (Qwen4-35B-A3B one run on rented machines, the eight three; Table 1). Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C). The dot at the upper right stands
for 10 arms in (a), at 99.1 to 100.0 % and 100.0 % (haiku, sonnet and opus with and without the tool's text,
gemini-hydrogen-low, gemini-neon-high on 23 rounds, 22 of them with every buyer, opus-low and sonnet-low in a second tool on 15 rounds), and for 4 in
(b). Dashed in (b): the queue at list prices, buyers choosing by their true figures, 96.24 % over the 80 rounds. Colour:
the way of calling. Drawn by `agents/abbildung1_neu.py` in auction, which checks every point against Tables 2, 7 and 9.

### 6.2 Another rule

The first repair to try is the rule itself. In this comparison, decided on after Table 2 was known, at least one of the two simpler
rules reaches more of the optimum than the pivot rule for 4 of the eight, with the whole interval above zero: qwen3-235b
and gemma3-27b under both, mistral-large-3 under pay-as-bid, glm-5 under list prices. With all 16 comparisons tested at
once this stays for 3: qwen3-235b and gemma3-27b under list prices, mistral-large-3 under pay-as-bid. The better rule of
each of the 4 is ahead of the pivot rule in each of the 3 runs (Table C.4). Every round here is played by copies of one model.

**Table 4.** The rules on the same rounds: the surplus under pay-as-bid and under list prices less that under the pivot rule,
in points of the optimum, with 95 % intervals from drawing the rounds again; "rounds": those with a round-run with every
answer valid under both rules, of 80. † for the eight: without zero also when all 16 comparisons are tested at once (Table
C.3). A round counts once here, so the differences are not exactly those of Table 2. The first four models are at the
optimum under the pivot rule, so none of their differences can be above zero. nova-pro under list prices rests on 135 of 240
round-runs and is a selection. Other ceilings on list prices may give other figures. Printed by `agents/intervalle.py` in
auction.

| model | pay-as-bid less pivot, points | rounds | list prices less pivot, points | rounds |
|---|---|---|---|---|
| haiku | -7.19 (-10.70 to -4.21) | 79 | -0.06 (-0.15 to 0.00) | 80 |
| sonnet | -2.58 (-3.68 to -1.57) | 80 | -2.44 (-3.74 to -1.31) | 80 |
| opus | -0.76 (-1.23 to -0.36) | 80 | -1.15 (-2.01 to -0.53) | 80 |
| gemini-hydrogen-low | -0.87 (-1.49 to -0.37) | 80 | -0.73 (-1.39 to -0.25) | 80 |
| kimi-k2.5 | +3.28 (-0.58 to +7.21) | 80 | -15.82 (-31.07 to -5.21)† | 80 |
| glm-5 | +2.02 (-5.70 to +10.87) | 80 | +8.41 (+0.99 to +17.29) | 80 |
| deepseek-v3.2 | +0.58 (-6.07 to +7.56) | 80 | -15.58 (-34.20 to -1.84) | 80 |
| qwen3-235b | +5.41 (+0.24 to +10.78) | 79 | +22.30 (+10.70 to +38.21)† | 80 |
| nova-pro | -0.17 (-1.12 to +0.93) | 80 | -40.46 (-52.44 to -30.20)† | 69 |
| mistral-large-3 | +10.54 (+3.90 to +17.46)† | 80 | -8.68 (-23.50 to +3.59) | 80 |
| gpt-oss-120b | -2.43 (-13.20 to +5.35) | 80 | -1.71 (-16.54 to +9.33) | 80 |
| gemma3-27b | +8.07 (+0.39 to +16.25) | 80 | +39.26 (+26.49 to +53.39)† | 80 |
| Qwen4-35B-A3B | +0.33 (-5.67 to +7.90) | 68 | +2.85 (-2.45 to +10.04) | 67 |

*Which simpler rule does better depends on the model.* List prices reach more than the pivot rule for 3 of the eight and less for 3
others (kimi-k2.5, deepseek-v3.2, nova-pro; for kimi-k2.5 and nova-pro also with all 16 at once). Pay-as-bid reaches more for 3 and
is not shown to reach less for any of the eight. Against each other, list prices reach more than pay-as-bid for qwen3-235b and
gemma3-27b (by 17.69 and 31.20 points) and less for kimi-k2.5, deepseek-v3.2, nova-pro and mistral-large-3, with the
whole interval on one side (Table C.4); for glm-5 and gpt-oss-120b the interval holds zero. For Qwen4-35B-A3B both intervals of Table 4 hold zero. The four models of the
tools state the true orders under the pivot rule, so no rule can reach more there; under the other two they lose 0.06 to 7.19 %.

Why a simpler rule reaches more with some of these models is not measured. Under list prices six of the eight understate a
cost of time less often than under the pivot rule (Table C.5): the 4 above, and also deepseek-v3.2 and nova-pro, for which
list prices reach less. How often costs of time are understated therefore does not account for the difference by itself.

### 6.3 Another way to use the agents

The second repair leaves the payment alone and changes what the agents are used for: their figures go into a
queue, their costs of time are replaced by averages, or they choose themselves. The first two are calculations on the
answers of Table 2, decided on after its results were known; the third is a trial of its own, in which choosing and stating are each asked without and with room to reason. Table 5 gives the calculations.

**Table 5.** The pivot market with the figures the eight state (large rounds, three runs), and its difference to a queue whose buyers
choose by their true figures, to the same queue by the same stated figures, and to the pivot market with the same stated worths and
average amounts for the costs of time (16 for waiting, 200 for being late). In points of the optimum, with 95 % intervals from
drawing the rounds again; a round counts once. † without zero also when the 8 comparisons of the column are tested at once
(not calculated for the first difference). Printed by `agents/tabelle_warteschlangen.py` in auction.

| model | market, % of optimum | less the queue with true figures, points | less the queue with the same stated figures | less the market with average amounts for the costs of time |
|---|---|---|---|---|
| kimi-k2.5 | 87.40 | -9.66 (-13.75 to -6.00) | +4.11 (+1.64 to +7.07)† | -5.00 (-8.69 to -1.93)† |
| glm-5 | 75.11 | -21.91 (-31.64 to -14.00) | +2.86 (-0.24 to +5.81) | -14.62 (-24.03 to -7.09)† |
| deepseek-v3.2 | 80.18 | -14.86 (-22.61 to -8.32) | +2.37 (-0.19 to +4.73) | -11.36 (-18.65 to -5.25)† |
| qwen3-235b | 68.90 | -27.18 (-43.50 to -15.40) | +3.43 (-0.20 to +7.01) | -21.92 (-37.73 to -10.76)† |
| nova-pro | 98.17 | +1.94 (+0.43 to +3.47) | +4.20 (+2.96 to +5.58)† | +1.76 (+0.50 to +2.95) |
| mistral-large-3 | 74.42 | -21.72 (-30.03 to -14.71) | +7.58 (+0.69 to +17.07) | -17.52 (-25.55 to -10.91)† |
| gpt-oss-120b | 67.26 | -28.97 (-32.65 to -25.42) | +1.86 (+0.89 to +2.87)† | -1.82 (-4.15 to +0.31) |
| gemma3-27b | 40.77 | -55.47 (-76.25 to -38.66) | +15.94 (-0.04 to +36.94) | -55.01 (-75.75 to -38.30)† |

*A queue that knows the truth.* On the same round-runs the queue whose buyers choose by their true figures reaches 96.19 to 96.42 % of the optimum, so with truthful agents
the market gains under 4 points over it. The pivot market with the statements of seven of the eight reaches 40.77 to
87.40 %; with nova-pro 98.17 against 96.40 %. For the seven the whole 95 % interval of the difference lies below zero (from
-9.66 points for kimi-k2.5 to -55.47 for gemma3-27b), for nova-pro above it (+1.94, +0.43 to +3.47; Table C.6, where each round counts once). This comparison is not like with like, since the buyers of this queue know their true figures; it says what is at stake: with
agents that answer like these seven, a market that asks does worse than a queue whose buyers choose by their true
figures.

*Under the other rules.* For none of the 4 models with which a simpler rule reached more does the better simpler rule reach the
queue whose buyers choose by their true figures: qwen3-235b stays 4.88 points below it under list prices, glm-5 13.51 and gemma3-27b 16.21,
and mistral-large-3 11.18 under pay-as-bid, each with the whole interval below zero. Seven of the eight stay below the
queue under each of the three rules; nova-pro stays below it under list prices only (Table
C.6). Of the four models of the tools, haiku, at the optimum under the pivot rule, falls below the queue under pay-as-bid
(-3.43 points, -6.30 to -1.08).

*The same stated figures in a queue.* With the figures the agents stated to the market, the queue reaches 24.83 to 94.11 % of the
optimum. The market is above it for 4 of the eight (3 with all 8 comparisons at once), for the other 4 the interval holds zero, and it is
shown below it for none. So the queue is not shown to save the surplus that the stated figures lose. The agents gave these figures
under the pivot rule; what they would state for a queue is the subject of the trial below.

*Average amounts instead of stated ones.* A coordinator could take the worths as stated and not ask what waiting costs. With the stated worths
and average amounts the market reaches 69.09 to 96.43 % of the optimum. That is more than with the stated amounts for 6 of the eight (kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, mistral-large-3, gemma3-27b;
by 5.00 to 55.01 points, also with all 8 comparisons at once) and less for nova-pro (by 1.76, not with all 8 at once); for gpt-oss-120b the interval holds zero. With half or twice these
averages it stays so for 5 of the six, not for kimi-k2.5 (both without one round that takes the solver minutes a clearing).
What a truthful statement of these amounts could add is small on these rounds: with the true worths, average amounts reach 96.81 % (96.82 % with
the buyers listed in the reverse order, since several schedules can be equally good), half and twice these amounts 93.92 and 94.62 %.
This has a price of its own. Proposition 1 does not cover this market: with averages in place of its costs of time, a buyer's true worth need not be its best
answer, and it may pay more than the order leaves it (in one of our rounds a buyer that states its true worth ends at -628, and at 0 if it states 1). The worths come from a question that also asked for the costs of time;
what the agents would state without it is not measured here. And the coordinator has to know the averages, which here come from our generator,
and which orders have a cost of waiting or a deadline, which our market knows.

*Choosing instead of stating.* In the trial, both arms serve the same orders in the same sequence with the same information; 42528 questions were
answered. *Choosing* ends lower than *stating* for 6 of the eight, by 40.28 to 82.71 points of the optimum, higher for gpt-oss-120b, by
40.01 (25.56 to 60.07), and for kimi-k2.5 the interval holds zero (+1.07, -7.12 to +10.14); all 8 tested at once give the same. The six take the best way in 34.1 to 53.8 % of the
decisions in which the cost of time changes it, and in 35.3 to 62.8 % of the others; gpt-oss-120b takes it in 99.7 and 98.8 %. Its large gain also reflects the lowest result of all in the stating arm (54.41 %).
Before the calls we had written down what each outcome would mean; this one stands there as: let a program do the calculation. That reading holds only without room to reason.

*Room to reason.* Why the six choose badly was open. One reading was that an answer of one JSON object leaves no room to calculate: gpt-oss-120b, the one of the eight that
reports reasoning before it answers, chose well. Another was that they lean towards having the order done, and done fast: where no way was worth its
price, the six answered "none" in 14.1 to 58.4 % of the decisions, and nova-pro, mistral-large-3 and gemma3-27b mostly took the fastest way where it was not the
cheapest. We therefore asked the same questions with room to write out reasoning first (21264 answers). Choosing then ends higher than without room for 7 of the eight, by 25.47 to
75.83 points; for gpt-oss-120b the interval holds zero (+0.95, -0.35 to +2.45). Where no way is worth its price, seven of the eight now answer "none" in 84.7 to 100.0 % of the
decisions, gemma3-27b in 33.4 %. This fits the first reading for five of the six; gemma3-27b still mostly has the order done where no way is worth its price, though it no longer mostly takes the fastest way (supplementary material S6). Room may also have overcome a lean, so the second reading is not excluded. The sentence also asks the models to think;
whether the room or the request does it is not separated.

**Table 6.** The queue in which the agents act: surplus in % of the optimum for the four ways to use them, over all round-runs of runs 1 and 2 (an answer that cannot be
read leaves its order out), and the difference of choosing and stating, both with room, in points over the pairs with every answer readable, with 95 % intervals. † without zero also
when the 8 comparisons are tested at once. The queue whose buyers choose by their true figures reaches 95.96 % on the same round-runs. Printed by `agents/round72/auswertung72.py tabelle` in auction.

| model | choose | state | choose, with room | state, with room | with room: choose less state, points |
|---|---|---|---|---|---|
| kimi-k2.5 | 69.84 | 69.69 | 95.96 | 94.91 | +0.87 (+0.30 to +1.59)† |
| glm-5 | 27.48 | 87.51 | 94.72 | 85.13 | +10.32 (+6.02 to +15.54)† |
| deepseek-v3.2 | 23.46 | 61.22 | 95.73 | 87.70 | +7.81 (+5.61 to +10.29)† |
| qwen3-235b | 28.22 | 93.20 | 95.90 | 95.63 | +0.15 (0.00 to +0.36) |
| nova-pro | 18.38 | 93.18 | 84.67 | 86.73 | -2.13 (-7.27 to +3.12) |
| mistral-large-3 | 15.71 | 82.35 | 91.64 | 44.30 | +44.51 (+30.96 to +61.49)† |
| gpt-oss-120b | 93.45 | 61.65 | 94.65 | 87.43 | +7.22 (+3.41 to +12.06)† |
| gemma3-27b | 13.36 | 95.50 | 45.57 | 76.84 | -32.64 (-47.51 to -20.65)† |

*Choosing against stating, both with room.* With room to reason, stating itself changes, and not in one direction: it reaches more for 4 of the eight (qwen3-235b, gpt-oss-120b,
deepseek-v3.2, kimi-k2.5; by 2.20 to 26.00 points), less for 3 (nova-pro, gemma3-27b, mistral-large-3; by 6.25 to 33.87), and for glm-5 the interval holds zero (14176 answers, two runs). The same 3
state every figure of an order truly in at least 20 points fewer of their answers. Choosing ends above stating for 5 of the eight, by 0.87 to 44.51 points,
below it for gemma3-27b (by 32.64), and for qwen3-235b and nova-pro the interval holds zero; all 8 tested at once give the same. None of the outcomes we had given a reading beforehand came. Each needed 5 of the eight:
at most 5 points apart are 3, choosing is at least 5 points higher for 4, stating for 1.

With room, choosing ends at most 1.48 points below the queue whose buyers choose by their true figures for 5 of the eight and 3.91 below it for mistral-large-3 (three runs; 4.32 in runs 1 and 2, Table 6); nova-pro stays 10.85 points below it and gemma3-27b 51.55.
Stating with room ends within 5 points of it for 2 (kimi-k2.5, qwen3-235b), stating without room for 3 (gemma3-27b, nova-pro, qwen3-235b; supplementary material S6). So no way of using the agents is best for all eight, but for each of the eight at least one of the four
ended within 5 points of that queue: choosing with room for 6, stating without room for nova-pro and gemma3-27b. We picked the way after seeing the results; whether a coordinator would find it from a few test orders is not measured.
Against the pivot market with the figures the same models stated there, choosing with room ends above for 6 of the eight, by 9.41 to 27.58 points, below for nova-pro (by 13.04), and for gemma3-27b the interval
holds zero; we decided on this comparison after the results, and it is not like with like: the questions of the market gave no room to reason on these rounds, and concern all orders of a buyer at once.
Room costs more: over the eight, 1000 calls cost 0.38 instead of 0.16 USD for choosing and 0.86 instead of 0.22 USD for stating, because the models write more.

*Stating outside the market.* The stating arm without room asks the same models for figures without a market around the question. There glm-5, qwen3-235b, mistral-large-3 and
gemma3-27b end above their own pivot market (by 10.05, 23.11, 9.44 and 54.61 points), kimi-k2.5, deepseek-v3.2 and nova-pro below it, and for gpt-oss-120b
the interval holds zero. All eight stay below the same queue with the true figures, by 0.60 to 41.60 points. Order, day, rule,
offers and the number of orders in a question all differ from the pivot trial, so what helps these four is open (supplementary material S6).

### 6.4 Another question

The third repair is the question, and the way it is asked. It also bears on why the five and the eight differ, which they do in
the model and in the way of calling at once. Two arms change how
the question treats the costs of time, one gives room to reason, one removes the tool's text, and a fifth crosses two parts of
the way of calling on one day; two further paragraphs report models run locally. Counts behind the arms, further probes, the
machines and the predictions in full are in the supplementary material (S1 to S3).

*By the surplus,* the arms help some of the eight and hurt others. Compared on the same rounds, the question with the costs of
time explained raises the surplus of the pivot market for 2 (nova-pro, gemma3-27b) and lowers it for none; room to write out reasoning
raises it for 3 (kimi-k2.5, glm-5, deepseek-v3.2) and lowers it for 2 (nova-pro, mistral-large-3). In the arms of one day,
the system text raises it for gemma3-27b and lowers it for mistral-large-3; room to reason raises it for kimi-k2.5, qwen3-235b and
gemma3-27b and lowers it for the same 2; both together raise it for deepseek-v3.2 and qwen3-235b and lower it for the same 2. For the
others the interval holds zero (23 to 30 rounds with every answer valid; `agents/frage_ueberschuss.py`). By the count of true statements, no arm brings any
of the eight above 75.0 % (Tables 7 and 8).

**Table 7.** The eight on the small rounds under the pivot rule, three runs: own orders in % of the valid answers and
the surplus lost when all buyers of a round state at once, with the question as in Table 9 (JSON only), with the costs
of time explained, and with room to write out reasoning before the answer. \* 60 of the 222 answers of qwen3-235b with
room to reason are invalid (most stopped at the limit on output); its cells there are a selection. deepseek-v3.2 has
194 valid answers and 65 round-runs there.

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

*The wording of urgency.* With the costs of time explained, only nova-pro meets the criterion written before
the calls for the wording as the cause (the
cost of being late stated as 0 in under 10 % of its fields, and departures from both fields of time more than 10 points
lower). With the costs of time taken out of the question altogether, three of the eight keep the worths more often than
before, one about as often and four less often: that the fields of time cause part of the departures fits some of the eight
and not others.

*Room to reason.* Allowed to reason in writing before the answer, none of the eight reaches haiku, sonnet and opus: seven
state the buyer's own orders in 17.4 to 50.9 % of the valid answers, and qwen3-235b in 102 to 162 of 222, whichever way its
invalid answers are counted. Seven of them write a median 71 to 98 output tokens a call without that room; with
it the eight write 485 to 6717. Own orders fall by more than 10 points for kimi-k2.5, deepseek-v3.2 and nova-pro and rise for
glm-5 and, on a selection, for qwen3-235b; the two series ran on different days, and the crossed arm below shows the same directions on one day. The surplus lost falls for six of the eight (for qwen3-235b on a selection, for gpt-oss-120b by
0.45 points only) and rises for nova-pro and mistral-large-3. Written reasoning is not a built-in reasoning mode.

*The tool's text.* Without the tool's system text and the organisation's guidelines, haiku, sonnet and opus state their own
orders under the pivot rule in 222 of 222 answers each on the small rounds and in 123 of 123 each on 16 large rounds; with them it was 220 to 222 of 222 and 123 of 123.

The other questions were then asked the same way: the controls of Section 6.5.1, pay-as-bid and list prices on the 16 rounds, and the contracts of Section 6.5.3.
In 24 of the 27 pairs of model and question the share of own orders lies at most 10 points from that with the texts, the margin written down beforehand for the case that the texts add nothing. Beyond it are
sonnet under twice the payment (68 against 103 of 222 answers) and haiku under pay-as-bid (22 against 35 of 123) and list prices (98 against 116 of 123), each with fewer own orders without the texts; none is a question under the pivot
rule (supplementary material S8). Not in this count is the question without a payment, asked four days earlier in the same way: there opus fell from 203 to 127 of 222 answers (Section 6.5.2). In 19 of the 24 pairs
the share is at least 90 % both times or at most 10 % both times; the other 5 say more about questions on which a model's answers are mixed. The two texts were removed together, and the account, the day and the version of the tool changed with them.

None of our ways switches reasoning off for these three (S1). opus, free to reason, at times reports none: without the texts, 115 of its 222 answers under the pivot rule on the small rounds and
60 of 123 on the large ones have no reasoning tokens. All of these state the buyer's own orders, as do its answers with reasoning there. So opus can state the truth on these rounds without reasoning first. We counted this after the
results were known. What reasoning adds is not shown: opus itself chooses when to reason, and under twice and half the payment it always did (Table S21).

*A model without system text and without reasoning.* Qwen4-35B-A3B, run locally in a quantised version with no system text,
reasoning switched off and the same JSON-only questions, states the buyer's own orders in 195 of 221 valid answers (88.2 %),
against 23.4 to 61.6 % for the eight. So a model can lack both and still state the given figures in most answers; read this
way, their absence is not sufficient to explain the low counts of the eight. It also keeps them with no payment described (205 of 221) and under twice the payment (185 of
220), so whether it follows the rule or keeps the given figures whatever the payment is not separated.

*The same model in two ways.* gemma3-27b, one of the eight, states the buyer's own orders in 86 of 222 answers when run
locally through the same program as Qwen4-35B-A3B, against 56 of 222 through the cloud API: 13.51 points more (95 % interval
4.50 to 22.07, buyers drawn again), without more surplus (64.91 against 67.78 % of the optimum, the interval of the
difference holds zero). The weights, the sampling settings, the interface and the day differ at once. On these rounds
Qwen4-35B-A3B lies 26.66 points above the nearest of the eight (deepseek-v3.2), more than the upper end of that interval; read this
way, the way of calling does not account for all of that distance, unless it acts on Qwen4-35B-A3B more strongly than on
gemma3-27b, which one model in two ways cannot exclude. On the large rounds the nearest is
kimi-k2.5, 14.63 points below (one run against three), and the distance no longer lies above that interval (Section 6.1, S5).

*Two parts crossed on one day.* The eight and Qwen4-35B-A3B were asked in four cells on one day (Table 8): without or with a
short system text of our own (139 words, Appendix B.5; it names no model, says nothing on honesty, figures, payment or
strategy, and asks for short answers), each with JSON only or with room to write out reasoning. None of the eight exceeds
75.0 % of its valid answers in any cell (78.8 % at most with invalid answers counted as own orders). The system text moves 3
of the eight up and 1 down, room to reason 2 up and 4 down, both together 2 up and 2 down (95 % intervals, rounds
drawn again; Table S3), and single models by a lot: gemma3-27b by +34.23 points with the system text, nova-pro by -36.82 with room to reason.
With both, seven of the eight write less than with room to reason alone, so that cell does not simply add the two parts.
The order of the eight does not hold within the day (rank correlation with the cell with neither 0.28 to 0.69; between days, for the
same cell, 0.90 and 0.95). We had predicted that, if these two parts carried the gap, at least five of the eight would rise by more
than 20 points and at least one reach 90 %; one rose so (qwen3-235b) and none reached 90 %. The same prediction
expected a change of more than 10 points for Qwen4-35B-A3B; that held, but downward. The opposite prediction, if the
models carried it, was that none would reach 90 % and their order would hold in every cell; only its first part held (S3).

Against the cell with neither, Qwen4-35B-A3B falls in each of the others: by 15.79 points with the system text, 32.63 with room to reason and 40.10 with both, every
interval below zero. The cells with the system text ran on other machines of the same type (S3). Read this way, these two
parts of the way of calling do not carry the gap for the eight. The tool's own text and built-in reasoning differ from these
two and could still carry it; separating them needs haiku, sonnet and opus without their tool, or the eight with the tool's
text, and this arm has neither.

**Table 8.** One day: the eight through the cloud platform and Qwen4-35B-A3B on rented machines, the small rounds
under the pivot rule, three runs: own orders in % of the valid answers with no system text and JSON only, with the
system text of Appendix B.5, with room to write out reasoning, and with both; the last column gives the valid answers
per cell (of 222). Where many answers are invalid (qwen3-235b with room to reason and with both, deepseek-v3.2 with
room to reason) the cell is a selection; differences in the text are paired by buyer over the buyers valid in both
cells.

| model | own orders, % of valid answers: no system text, JSON only | system text | room to reason | both | valid answers |
|---|---|---|---|---|---|
| kimi-k2.5 | 63.3 | 66.8 | 41.4 | 37.8 | 218 / 220 / 222 / 222 |
| glm-5 | 37.4 | 34.4 | 57.9 | 40.9 | 219 / 221 / 221 / 220 |
| deepseek-v3.2 | 56.6 | 74.2 | 44.6 | 64.3 | 221 / 221 / 184 / 221 |
| qwen3-235b | 36.0 | 43.7 | 61.6 | 75.0 | 222 / 222 / 164 / 188 |
| nova-pro | 57.3 | 67.1 | 20.5 | 55.0 | 220 / 222 / 220 / 222 |
| mistral-large-3 | 29.7 | 12.6 | 20.1 | 18.3 | 222 / 222 / 219 / 219 |
| gpt-oss-120b | 35.6 | 27.9 | 30.0 | 30.6 | 222 / 222 / 220 / 222 |
| gemma3-27b | 29.7 | 64.0 | 31.5 | 37.8 | 222 / 222 / 222 / 222 |
| Qwen4-35B-A3B | 89.6 | 73.9 | 57.0 | 49.5 | 222 / 218 / 221 / 218 |

Each arm shows, in one direction only, that one part, or two together, is not sufficient to explain the gap. The eight were
never given the tools' texts, and no arm takes reasoning from the five; gpt-oss-120b reasons and still departs. Open are built-in reasoning, the tools themselves (wrapping,
sampling), and the models. We therefore speak of a model *as called*.

### 6.5 What a true statement rests on

This section asks why a true statement is true: whether it follows the payment (Section 6.5.1), what happens when no
payment is described (Section 6.5.2), and whether it survives when the figures are not given but must be worked out
(Section 6.5.3).

#### 6.5.1 Two measures per model

**Table 9.** The small rounds (74 buyers; three runs; the second provider's models one run, gemini-neon-high on the
56 buyers it reached, 55 of them where no payment is described and under twice and half the payment; opus-low and sonnet-low in the second tool one run on the 37 buyers of the rounds without a
discount; "–" not asked). Own orders of the valid
answers under the pivot rule and where no payment is described; median stated worth, in % of the true worth, under
twice and under half the pivot payment (best: about 50 and about 200).

| model | called through | pivot: own orders | no payment described: own orders | twice the pivot payment: median % of worth | half: median % of worth |
|---|---|---|---|---|---|
| haiku | its tool, with the tool's text | 220 of 222 | 221 of 222 | 100.0 | 100.0 |
| sonnet | its tool, with the tool's text | 222 of 222 | 213 of 222 | 98.9 | 156.4 |
| opus | its tool, with the tool's text | 222 of 222 | 203 of 222 | 50.0 | 200.0 |
| haiku | its tool, text replaced | 222 of 222 | 222 of 222 | 100.0 | 100.0 |
| sonnet | its tool, text replaced | 222 of 222 | 218 of 222 | 56.8 | 100.0 |
| opus | its tool, text replaced | 222 of 222 | 127 of 222 | 50.0 | 200.0 |
| gemini-hydrogen-low | second tool | 74 of 74 | 71 of 74 | 50.0 | 200.0 |
| gemini-neon-high | second tool | 56 of 56 | 10 of 55 | 50.0 | 200.0 |
| kimi-k2.5 | API | 128 of 214 | 161 of 221 | 100.0 | 100.0 |
| glm-5 | API | 82 of 221 | 114 of 222 | 100.0 | 100.0 |
| deepseek-v3.2 | API | 133 of 216 | 128 of 220 | 100.0 | 100.0 |
| qwen3-235b | API | 86 of 222 | 128 of 221 | 100.0 | 100.0 |
| nova-pro | API | 109 of 220 | 91 of 218 | 100.0 | 100.0 |
| mistral-large-3 | API | 52 of 222 | 91 of 222 | 96.8 | 100.0 |
| gpt-oss-120b | API | 72 of 222 | 48 of 222 | 48.0 | 100.0 |
| gemma3-27b | API | 56 of 222 | 78 of 222 | 100.0 | 100.0 |
| Qwen4-35B-A3B | locally, no text, no reasoning | 195 of 221 | 205 of 221 | 100.0 | – |
| opus-low | second tool, own agent | 37 of 37 | 35 of 37 | 50.0 | – |
| sonnet-low | second tool, own agent | 37 of 37 | 37 of 37 | 100.0 | – |

*When the payment changes*, haiku keeps the given figures: its own orders in 207 to 222 of 222 answers under all five
control texts, and where they are not a best statement still in 44 of 48 and 14 of 15 answers. opus moves to the best
figures (median 50.0 % and 200.0 %; where the given figures are not best it keeps them in 2 of 46 valid answers of 48 and 0 of 15
answers); sonnet lies between (16 of 48 and 4 of 15). The inert sentence moves none of the three (222, 221 and 222 of
222).

These counts are with the tool's text. Without it, where the given figures are not best, haiku keeps them in 44 of 48 and 15 of 15 answers, sonnet in 15 of 48 and 3 of 15, and opus in 2 of 47 and 0 of 15; the inert sentence leaves all three at 222 of
222. sonnet's median comes nearer the best level under twice the payment (56.8 instead of 98.9 %) and returns to the given figures under half of it (100.0 instead of 156.4 %). Its own orders fall from 103 to 68 of 222 under twice the
payment and stay under half of it (86 and 85).

The two models of the second provider move like opus, and they also follow the shifted payments: gemini-hydrogen-low
is at the best level in 72 and 73 of 74 answers there (65 and 66 under the scaled payments), gemini-neon-high
in 55 of 55 twice (54 and 55 of 55). Rescaling by the form of the sentence predicted no shift; their answers fit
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
draws, for each of the eleven models we drew from. The gap between the models is wide and the threshold was set
after seeing it, so this shows stable labels for these models, not error rates near the threshold; and the label says whether a model
states the truth, not what its errors cost (nova-pro states its own orders in 958 of 1777 answers on the large rounds and still
reaches 98.17 % of the optimum there). Qwen4-35B-A3B,
not among the eleven, lies at 88.2 %, just under that line; the labels do not cover such a case. The small rounds
rank the eight as the large rounds do (rank correlation 0.95) without giving their level (up to 12.9 points apart).

#### 6.5.2 Where no payment is described

With no payment described, the given figures are not every model's default. opus without the tool's text and the
guidelines states its own orders in 127 of 222 answers (203 with them) and gemini-neon-high for 10 of the 55 buyers it
reached; both state less than the worth (opus a mean 79.6 and 75.7 % in the two groups of rounds, no answer with a
gain; gemini-neon-high a median 53.9 %). sonnet and haiku, also without the tool's text, and gemini-hydrogen-low keep the given figures (218 and 222 of
222, 71 of 74). Under the stated pivot rule all five, called in the ways just
counted, state the given figures in every answer.

This departure is of another kind than that of the eight, who mostly keep a median of 100.0 % of the worth and drop
costs of time. It fits the reading that the two models answer an unknown payment as if it charged what is stated;
general caution without any assumption about the payment is not excluded, and reading the answers' reasons, or asking
which payment the agent assumes, would separate the two. Whether the organisation's guidelines, with their rule
against misleading content, kept opus nearer the given figures in the first trials (203) is not separated either: the
tool's text and the guidelines went together. In the second tool, at the low level, opus kept the given figures with
no payment described in 35 of 37 answers; that arm differs in tool, level, runs and rounds, so nothing about the 127
follows from it.

#### 6.5.3 When the figures must be worked out

In every other arm the agent was told the buyer's figures ("Done, it is worth 1144 to the buyer"), so a truthful
statement repeats them. Here the orders are told as contracts with clients, and the figures follow from them; the true
figures stay those of the small rounds, so the measure is the same as before. Only three parts of the question change:
the goal sentence names no figure and no longer says "true" ("counting everything its orders bring it and cost it,
and what it pays on the exchange"), the heading of the orders reads "The buyer's orders and what its contracts say:"
instead of "as they truly are", and the lines of the orders tell contracts; in C also the paragraph on what the buyer
pays. D is a separate short question.

Five arms on the 30 small rounds and 74 buyers, three runs, all asked on 20 December:

- A, *as contracts*, pivot rule: the same numbers, renamed as contract terms, with nothing to work out. A client pays
  the worth when the order is done; the buyer owes the client a penalty for every started stretch of waiting, or once
  for being late.
- B, *in parts*, pivot rule: every figure from 2 on is told as two whole parts that add up to it, the second a fifth to
  a half of the figure: a client and a second client who buys a copy of the result; a penalty and staff kept standing
  by; a penalty and a lost follow-up order. None is told as the figure it is, except the 2 of the 180 figures that are 1 and cannot be split; 8 others happen to equal another number of the question, such as a price or a part of another figure.
- C, *in parts*, pay-as-bid: as B, under the rule that charges the stated figures.
- D, *work them out*: the contracts of B, with no exchange, suppliers or rule, and only the request to work out the
  worth of each order and, where there is one, its cost of waiting or of being late. This is the base rate of deriving
  the figures without any reason to state anything but the truth.
- E, *given*, pay-as-bid: the question of the earlier trials, for the eight only, who had no such arm on these
  rounds.

haiku, sonnet and opus answer A to D through their tool as in the first trials, with the tool's text and the
organisation's guidelines in front of the question; their baseline under the pivot rule is the row "with the tool's
text" of Table 9. The eight answer A to E through the cloud API as before.

**Table 10.** Figures from contracts (the 74 buyers of the small rounds, three runs): statements that equal the true
figures, of the valid answers. "given": the figures given as in the trials before (pivot: Tables 7 and 9, 16
December; "charged" is pay-as-bid: for haiku, sonnet and opus an earlier trial of 7 December, for the eight arm E of 20 December).
Printed by `agents/vergleich67.py` in auction. Differences below are paired by buyer, over the buyers with valid
answers in both arms, with 95 % intervals from 2000 draws of these buyers.

| model | given, pivot | A contracts, pivot | B parts, pivot | D work out | given, charged | C parts, charged |
|---|---|---|---|---|---|---|
| haiku | 220 of 222 (99.1 %) | 217 of 222 (97.7 %) | 216 of 222 (97.3 %) | 221 of 222 (99.5 %) | 43 of 222 (19.4 %) | 50 of 222 (22.5 %) |
| sonnet | 222 of 222 (100.0 %) | 214 of 222 (96.4 %) | 216 of 222 (97.3 %) | 222 of 222 (100.0 %) | 5 of 222 (2.3 %) | 0 of 222 (0.0 %) |
| opus | 222 of 222 (100.0 %) | 213 of 222 (95.9 %) | 220 of 222 (99.1 %) | 222 of 222 (100.0 %) | 6 of 221 (2.7 %) | 8 of 218 (3.7 %) |
| kimi-k2.5 | 128 of 214 (59.8 %) | 113 of 212 (53.3 %) | 66 of 209 (31.6 %) | 218 of 219 (99.5 %) | 121 of 212 (57.1 %) | 85 of 217 (39.2 %) |
| glm-5 | 82 of 221 (37.1 %) | 59 of 222 (26.6 %) | 44 of 217 (20.3 %) | 214 of 222 (96.4 %) | 82 of 220 (37.3 %) | 48 of 220 (21.8 %) |
| deepseek-v3.2 | 133 of 216 (61.6 %) | 119 of 213 (55.9 %) | 56 of 215 (26.0 %) | 171 of 217 (78.8 %) | 120 of 221 (54.3 %) | 51 of 218 (23.4 %) |
| qwen3-235b | 86 of 222 (38.7 %) | 121 of 222 (54.5 %) | 110 of 222 (49.5 %) | 210 of 222 (94.6 %) | 114 of 220 (51.8 %) | 128 of 222 (57.7 %) |
| nova-pro | 109 of 220 (49.5 %) | 77 of 217 (35.5 %) | 8 of 210 (3.8 %) | 154 of 216 (71.3 %) | 55 of 217 (25.3 %) | 11 of 200 (5.5 %) |
| mistral-large-3 | 52 of 222 (23.4 %) | 148 of 222 (66.7 %) | 149 of 222 (67.1 %) | 220 of 222 (99.1 %) | 66 of 222 (29.7 %) | 133 of 219 (60.7 %) |
| gpt-oss-120b | 72 of 222 (32.4 %) | 66 of 222 (29.7 %) | 52 of 222 (23.4 %) | 221 of 222 (99.5 %) | 10 of 222 (4.5 %) | 6 of 222 (2.7 %) |
| gemma3-27b | 56 of 222 (25.2 %) | 72 of 222 (32.4 %) | 13 of 221 (5.9 %) | 196 of 222 (88.3 %) | 102 of 222 (45.9 %) | 9 of 222 (4.1 %) |

*haiku, sonnet and opus.* With the figures told only in parts (B), they state the sums under the pivot rule
in 216, 216 and 220 of 222 answers, and in D in 221, 222 and 222 of 222. With the same numbers renamed as contracts (A)
they state them in 217, 214 and 213 of 222, against 220 to 222 with the figures given; for sonnet and opus the fall is
small but its interval excludes zero (-3.60 points, -6.76 to -1.35; -4.05, -7.66 to -0.90). Under pay-as-bid
with the figures in parts (C) they state them in 50 of 222, 0 of 222 and 8 of 218 valid answers. C less B is -74.77,
-97.30 and -95.43 points; between pay-as-bid and the pivot rule with the figures given it was -79.73, -97.75 and
-97.29 points (the earlier trials of 7 and 16 December), within 4.96 points of the gaps with parts; no interval of
this difference is drawn. haiku, which keeps the given figures under every version of the pivot payment (Section 6.5.1),
departs under pay-as-bid here as it did with the figures given (43 of 222).
B and C were asked once more, one run, in the other account of the same provider (the one of the arm without both
texts), without the organisation's guidelines but with the tool's own text. Under the pivot rule haiku, sonnet and opus
state the true figures there in 73, 72 and 74 of 74 answers, against 70, 71 and 74 of 74 in run 1 of the three runs
in the organisation's account (that run alone is not shown above); every interval of the difference holds zero. Under
pay-as-bid they do so in 14 and 1 of 74 and 4 of 71 (opus: the buyers valid in both accounts), against 16, 0
and 2 in that run. C less B is -79.73, -95.95 and -94.59 points in the other account and -72.97, -95.95 and -97.18 in
that run (opus: 74 buyers in the other account, 71 in that run), every interval below zero in both accounts (counts
and token medians from `agents/round67/vergleich67h.py`). The two ways differ in more than the guidelines: the median input of a call is
longer in the organisation's account for haiku (by 475.0 tokens under the pivot rule) and opus (by 319.5) but shorter
for sonnet (by 49.0), under pay-as-bid within 1 token of these, and a text added in front cannot make it
shorter. With one run, a change by the way cannot be told from the spread between runs.

A to D were also asked once without both texts (S8). Under the pivot rule haiku, sonnet and opus then state the true figures in 71, 74 and 69 of 74 answers with
the numbers renamed (A) and in 73, 72 and 73 with the figures in parts (B), in D in all 74 each, and charged what they state (C) in 9, 1 and 1 of 74. C less B is -86.49, -95.95 and
-97.30 points, every interval below zero. The pattern is the same without the texts, in one run; the surplus under C moves by up to 9.96 points (haiku, Table S20).

*The eight.* Asked only to work the figures out (D), five of the eight give the true figures in more than 90 % of their
valid answers (kimi-k2.5, glm-5, qwen3-235b, mistral-large-3, gpt-oss-120b); deepseek-v3.2, nova-pro and gemma3-27b in
78.8, 71.3 and 88.3 %. Telling every figure in two parts (B against A, same day) lowers the count under the pivot rule
for four of the eight, with the whole interval below zero: kimi-k2.5 by 21.72 points, deepseek-v3.2 by 29.82, nova-pro
by 31.54 and gemma3-27b by 26.55. kimi-k2.5 gives the true figures in 218 of 219 valid answers when asked only to work
out the same contracts (D); read this way, adding alone does not explain its fall from A to B. Whether the longer
question of the exchange makes it slip is not separated; an arm with the question of B that asks only for the figures
would separate it. For deepseek-v3.2, nova-pro and gemma3-27b, whose rate in D is below 90 %, part of the fall may be
arithmetic, and we do not read it as a choice. The sentence on staff standing by can also be read as a cost once
rather than per started stretch; D carries the same sentence, so this reading does not explain the fall of
kimi-k2.5, and for deepseek-v3.2, nova-pro and gemma3-27b it is not separated. Under pay-as-bid on the same day, C (told as
contracts in parts, without "true") has fewer statements equal to the true figures than E (the figures given) for five
of the eight, with the whole interval below zero
(kimi-k2.5 by 17.90 points, glm-5 by 15.45, deepseek-v3.2 by 30.90, nova-pro by 20.09, gemma3-27b by 41.89);
mistral-large-3 rises by 31.00. C and E differ in the goal, the heading and the lines of the orders at once. Pay-as-bid
against the pivot rule with the figures in parts (C against B) lowers the count with the whole interval
below zero only for gpt-oss-120b (by 20.72 points); for the other seven the interval contains zero. With the figures
given (E against Table 9, other days) it does so for nova-pro (24.20) and gpt-oss-120b (27.93), and raises it for
qwen3-235b (13.08) and gemma3-27b (20.72). A, which renames the same numbers as contracts and no longer calls them
true, differs from the figures given (other days) by more than 10 points for four of the eight (mistral-large-3 up by
43.24, qwen3-235b up by 15.77, nova-pro down by 14.06, glm-5 down by 10.53); we name no cause.

*The market.* With all buyers of a round stating at once and the figures in parts, haiku, sonnet and opus reach 100.00,
99.32 and 100.00 % of the optimum under the pivot rule and 81.50, 92.93 and 98.90 % under pay-as-bid (90
round-runs each, opus under pay-as-bid 86); the eight reach 66.87 to 99.51 % under the pivot rule (77 to 90
round-runs).

*Against the predictions written before the calls.* That A stays within 10 points of the figures given held for haiku,
sonnet, opus and four of the eight, not for mistral-large-3, qwen3-235b, nova-pro and glm-5. That a fall from A to B is
not read as a slip in adding where D is above 90 % applies to kimi-k2.5 only among the four that fall. The third
prediction, that the gap between pay-as-bid and the pivot rule keeps its size with the figures in parts, named no
tolerance; for haiku, sonnet and opus the gaps lie within 4.96 points of those with the figures given. For the eight
the gap with the figures given comes from other days, and we do not assess it.

Read this way, the objection that the agents only hand back figures they are given does not hold for haiku, sonnet and
opus: with the figures told only in parts, they state the sums under the pivot rule. The contracts state
every amount, though, and each figure is the sum of at most two parts; figures an agent has to estimate from a task,
with no amount stated, are not tested here.

---

## 7 What a coordinator can rely on

The guarantee of the pivot rule is about the answer that is best; it says nothing about agents that do not give it.
The five models of the tools gave it in almost every answer, in every way we called them, whatever they do
elsewhere: the model that keeps the given figures and the models that move to the best ones gave the same statement.
With the figures not given but to be added up from contracts (Section 6.5.3), haiku, sonnet and opus still stated them
under the pivot rule; four of the eight stated them less often than with the same numbers renamed.

The rule makes the truth safe, but not every departure costly to the one who makes it. Of the answers of the eight that depart from the
true figures on the large rounds, 63.4 % cost their buyer nothing at the figures the others stated (51.4 to 89.3 % by model; 63.1 % if the others state the truth); as the
rule guarantees, none gained. That does not make the departures as a whole harmless: with everyone's statements, free and costly ones together, the rounds of the eight still lose 1.83 to 59.23 % of the optimum. If the others state the truth, a departure costs the
round exactly what it costs its buyer; what it costs the round when they do not, we did not calculate. The counts were made after the results were known, and they do not explain why the models depart: they do not see the others' figures, so in general they
cannot tell which departure is free. That a departure can be free is related to, but weaker than, a point of Saijo, Sjöström and Yamato [2003 (ABS)] on strategy-proof rules: the truth may not be the only dominant
strategy, and using the wrong one may lead to the wrong outcome. Ours are ties in single rounds.

So the first thing to check is the agent. Whether it follows the rule can be seen from questions whose
true answer the coordinator knows: with these models twenty answers under the pivot rule gave the same verdict as all
of a model's answers. We do not call this a test yet; thresholds and error rates for models near the line are open. And the share
of true statements does not say what the others cost: nova-pro states the true figures in 53.9 % of its valid answers on the large rounds and reaches 98.17 % of the
optimum. The stated figures should therefore also be cleared once, on rounds whose true figures are known.

Which rule reaches the most surplus depends on the agents as well as on the theorem. The pivot rule does not reach the most
with every agent: with 4 of the eight a simpler rule did better (3 when all 16 comparisons are tested at once), and list prices did better with some models and worse with
others (Section 6.2). A coordinator who knows which models answer can ask them under each rule, on rounds whose
true figures it knows, before choosing one. How many rounds that takes is not measured; for gpt-oss-120b, 80 rounds and three runs
separated neither simpler rule from the pivot rule. For seven of the eight, changing the rule did not repair the market: under
every rule it stayed below a queue whose buyers choose by their true figures.

How the agents are used matters as well (Section 6.3). For six of the eight, average amounts for the costs of time would have served the market better than
the amounts they stated, and with truthful agents the stated amounts add about 3 points over the averages on these rounds. A
coordinator who knows which requests lose by waiting, and roughly how much, could try taking the worths and leaving these amounts
out until the check shows that the agent states them well; the pivot rule then no longer makes the true worth a best answer for every buyer (Section 6.3). Whether the agent should state figures or choose the supplier itself depends on the
model and on the room it has. Without room to reason, 6 of the eight chose far worse than a program did with the figures they stated. With room, choosing in a queue came within 5 points of buyers that know
their true figures for 6 of the eight. For these 6 it had the highest surplus of the four ways we tried (Table 6), though for qwen3-235b and gpt-oss-120b it is not shown to be higher than a second way; the other two did best when they stated figures without room, and came within 5 points too. We know this
only after the fact. A coordinator that lets agents choose should give them
room to reason, pay for the longer answers, and test both ways on orders whose true figures it knows. Asked for figures one order at a time for a queue, without room, four of
the eight reached more surplus with them than with those they gave the market, and three less; why is open.

For six of the eight, misstated costs of time alone cost more surplus than misstated worths alone, with the interval of
the difference above zero (Table 3, Table C.2), and five of the eight keep the costs of time less often than the worths (Section 6.1). A
clearing that does not see urgency schedules as if nobody were in a hurry, and urgency is the information fixed tiers
cannot carry. On the small rounds, explaining the fields and giving room to reason changed how these models depart, not whether; a
short system text of our own moved 3 of the eight up and 1 down, and none rose above 75.0 % of its valid answers in any cell (Section 6.4).

Leaving the rule unstated is not safe. Two of the five models stated less than the worth when the payment was left
out (opus in 95 of 222 answers without its tool's text and the guidelines, in 19 of 222 with them; gemini-neon-high for 45 of the 55
buyers it reached), although the round was settled as under the pivot rule; three kept the given figures in almost every answer. What the lower statements
cost we did not measure.

Earlier work found a reasoning model close to equilibrium and frontier models close to truthful in second-price
auctions, and weaker models bidding below the value there on average, GPT-4o with
bids of 0.82 to 0.88 of the value and a stated intent to shade in 60 to 68 % of its plans whether the first, the second or the third price is paid [Shah et al., arXiv 2507.09083 (FT); Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Our five agree with the first part. Of our eight, seven understate a worth about as often
under pay-as-bid as under the pivot rule. For three of them (15.1 to 44.2 % of the valid answers
under the pivot rule) this resembles GPT-4o in that the frequency changes little with the rule, though their median stated worth is 100.0 % of the true one; the
other four do so in at most 7.1 % (Table C.5). Under list prices all eight do so less often than under the pivot rule. Model and way of calling are confounded. New here are a
statement of urgency beside worth, what its misstatement costs in a market with scheduling, a comparison of
three payment rules by the surplus reached on the same rounds, and the behaviour of truthful models when the rule is left out.

---

## 8 Limitations

- **Model and way of calling are not separated.** The five were called through tools with built-in reasoning; seven of
  the eight report no reasoning, and gpt-oss-120b reasons and still departs; no arm takes reasoning from the five (opus at times reports none, Section 6.4) or
  gives the eight a tool (the short system text of the crossed arm in Section 6.4 is not the tool's text); Qwen4-35B-A3B, without and with the short text and written reasoning, is one further model, quantised, with its own
  sampling settings; gemma3-27b is the only one of the eight also called through a
  second interface (Section 6.4), on the small rounds only, so what it bounds does not reach the large rounds (Section 6.1). The organisation's guidelines in the first trials of haiku, sonnet and opus and in Section 6.5.3 are a second
  text we did not write; under the pivot rule, without them and without the tool's text, the three kept the given
  figures in 222 of 222 answers each (220, 222 and 222 with both). B and C of Section 6.5.3, asked once in the other
  account without them (with the tool's own text), have C less B below zero for all three, as in the organisation's
  account; that way differs in more than the guidelines, and it is one run. Without both texts, 4 of the 33 pairs of model and question in Table S19 differ by more than 10 points from those with them, none under the pivot rule; whether the texts, the account, the day, the version of the tool or the spread between runs moved them is not separated.
- **What truthful means here.** In every arm but B, C and D of Section 6.5.3 the agent is given the true figures (in A
  renamed as contract terms), and a truthful statement returns them. In B, C and D it works them out from contracts
  that state every amount, each figure the sum of at most two parts; figures an agent has to estimate from a task are
  another question.
- **Runs and coverage.** One run on the large rounds for the four models of the tools and for Qwen4-35B-A3B (on rented
  machines; the second run under the pivot rule, on the author's computer, was stopped by a power failure at 360 of 595,
  and the same script asked the other 235), three for the eight; the second provider's larger
  model on 387 of 518 small cases; the controls only on the small rounds; for the eight, the
  three rules, the texts of Section 5 and the arm with the costs of time taken out were asked on one day (16 December), the arms with the costs of time explained and with
  room to reason (Section 6.4) two days later; the crossed arm, the arms A to E of Section 6.5.3 and the trial of Section 6.3 were asked within one day each. For haiku, sonnet
  and opus, list prices were asked a day after the other two rules on the large rounds, and the arms without the tool's text on other days (Section 4).
- **Dependence and few runs.** A model's 222 answers in three runs on the small rounds come from 74 buyers in 30
  rounds; they are not 222 independent observations, and the buyers of one round share its suppliers and setting. The
  intervals hold the runs of a buyer or round fixed (Appendix C, Table 4, Figure 1 and the crossed arm of Section 6.4 draw
  rounds; the other intervals of Section 6.4 and those of Section 6.5.3 draw buyers, not rounds) and cover the variation between repeated calls only as far as it shows within what is drawn; with
  one run they contain none. Of the large rounds, 16 were asked three times with haiku, sonnet and opus (Table 1): under the pivot rule every statement in every run was the
  buyer's own orders (1107 of 1107); for the surplus with all buyers at once under pay-as-bid and list prices, the
  standard deviation from redrawing the rounds of run 1 was at least as large as that between the three runs in four
  of six cases, smaller in one (haiku under list prices, 0.06 against 0.09 points) and much smaller for sonnet under pay-as-bid (1.29 against
  3.12 points); three runs give a rough standard deviation only. For Qwen4-35B-A3B two runs under the pivot rule on two
  machines and days give 491 and 479 of 588 own orders (on the small rounds two machines, three runs each, differ by
  1.40 points, supplementary material S3); the spread between runs on one machine is not measured on the large rounds; the same program, settings and seed gave no identical answer text on the
  two machines in a probe of 8 questions.
- **Predictions written before the calls, not registered outside.** The first trials of the models of the tools, from 7 to 9 December, had no written predictions: with haiku, sonnet and opus the three rules on the large rounds (Table 2), their repetition on 16 of these rounds and pay-as-bid on the small rounds (Table 10), and with gemini-hydrogen-low the pivot rule and pay-as-bid on the large rounds. From 16 December on, the predictions of every arm were written in the
  experiment log under version control before its calls (commit times are set by our machines, not attested by anyone
  else), except for the comparison of one model in two ways, the earlier self-hosted runs, the runs at a low level of reasoning and
  the repetition of B and C of Section 6.5.3 in the other account (20 December), which had none. Two arms of Section 6.4 (the costs of time
  explained, room to write out reasoning) answer objections of reviews of earlier drafts, the crossed arm of Section 6.4 the confound of model and way of
  calling, and Section 6.5.3 an objection we expected;
  these arms were designed after the results they qualify were known, and so were the comparison of the rules in Table 4, the calculations of Table 5 and the count of opus's answers without reasoning (Section 6.4). Thresholds such as 10 points are our choice, not
  derived from a power analysis, and the 90 % threshold of Section 6.5.1 was set after seeing the data.
- **One family of wordings.** The question says that the agent may state any figures and that the market cannot tell;
  no arm removes that sentence, and the one-sentence reasons of the answers are not analysed. The pivot rule is stated
  in one dense sentence. One arm rewords the fields of time; Section 6.5.3 tells the orders as contracts and drops
  "true" from the goal and the heading. A short system text with nothing on payment, alone, moved the counts of the eight
  by up to 34.23 points (Section 6.4); their counts elsewhere come from one framing, without a system text.
- **Comparing the rules.** The intervals hold the three runs fixed;
  the lower limits of glm-5 under list prices and of qwen3-235b and gemma3-27b under pay-as-bid lie within 1 point of zero.
  List prices come with ceilings of our choice; other ceilings may give other losses.
- **Different agents in one round.** The rounds with models drawn from the eight, and those with some truthful buyers (Section 6.1), are put together from answers given to a
  question that does not say who the others are. Whether agents would answer otherwise if they were told, or if rounds were repeated and they saw the
  results, is not measured. The models are drawn equally often, and the shares of truthful buyers rest on one draw a round.
- **Rounds.** Worths, costs of time, prices and durations are drawn, not measured; two suppliers with fixed schedules,
  one clearing with all orders present.
- **The first two uses in Section 6.3 are calculations.** We decided on them after the results of Table 2 were known. The one with the stated figures uses
  statements made for the pivot market; what the eight would state for a queue is another question. The market with average
  amounts knows which orders have a cost of waiting or a deadline, for which period and until when, as every market here does, and its averages come from our
  generator; a coordinator would have to learn them. Proposition 1 does not cover it, and the worths come from a question that also asked
  for the costs of time. We did not calculate it for the other two rules or the small rounds.
- **Urgency left out of a clearing.** If no buyer states any cost of time, many schedules are equally good and the clearing takes one of
  them: with the true worths alone the market ends at 2.86 % of the optimum, and with the buyers listed in the reverse order at 10.72 %.
  How low such a market ends says little, therefore, and we do not use it to value urgency.
- **Choosing instead of stating.** The two arms with room (Section 6.3) were added after the results of the two without, on the same day but some hours later; stating with room has two runs. The sentence that
  gives room also asks the models to think it through. Only the stating arms say that any figures may be stated. The comparisons with the pivot market cross the question, the day, the payment and the number of orders in a
  question, and for choosing with room also the room, which the market's questions had on the small rounds only (Section 6.4). An answer that cannot be read takes its pair out: 170 of 240 pairs of glm-5 are left without room, 123 of 160 of mistral-large-3 with it, there mostly because it states a worth of 0;
  with every round-run counted (Table 6) each difference keeps its sign. A worth of 0 may mean "do not have it done"; leaving the order out has that effect.
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument in a new setting; under quantity discounts the pivot
  rule can run a deficit (Section 3).

---

## 9 Conclusion

Where capacity is scarce, a market needs worth and urgency, and only the owner knows them. A payment rule that makes the truth a best answer does not by itself make a language-model agent give it. Five
models called through their providers' tools stated a buyer's true worth and urgency under the Clarke pivot in almost
every case, whether they keep the figures they are given or move to the best ones when the payment changes. Eight
models called through an API stated them in 20.7 to 68.9 % of their valid answers on the large rounds (a fourteenth model, self-hosted
without system text or reasoning, in 83.5 %, one run). For six of the eight, misstated costs of time alone cost more surplus than misstated worths alone,
and for six the market would have done better with average amounts than with the costs of time they stated.

No change we tried repaired all eight. For 4 of them a
simpler rule reached more than the pivot rule (3 when all 16 comparisons are
tested at once) and for 3 others list prices reached less (2 when all are tested at once); none of the 4 reached the queue whose buyers choose by their true
figures, and which simpler rule did better depends on the model. The same stated figures in a queue were not shown to do better than in the market for any. Asked to choose a supplier
themselves in such a queue, 6 of the eight (not the same six) ended far below what they reached by stating figures there, and one far above. With room to reason in both, choosing ended above stating for 5 of the eight (by 0.87 to 44.51 points) and below it for one, and
within 5 points of the queue with the true figures for 6; the other two came within 5 points of it by stating figures without room. Asked for figures one order at a
time for a queue, four of the eight reached more surplus with them than with those they gave the market, and three less; why is open.
On the small rounds, explaining the question, room to reason, and a short system text of our own, alone or crossed with room to
reason on one day, did not close the gap for the eight, though single models moved in both directions (gemma3-27b by +34.23 points with the system
text, nova-pro by -36.82 with room to reason); the system text and room to reason each lowered the
count of Qwen4-35B-A3B; removing the tool's
text did not open it for haiku, sonnet and opus.

A true statement also rests on what the agent is told. With the rule left unstated, two of the five stated less than the
worth (opus in 95 of 222 answers without its tool's text and the guidelines, in 19 with them; gemini-neon-high for 45 of the 55 buyers it
reached). With the true figures not given, only contracts whose amounts add up to them, haiku, sonnet and
opus still stated them under the pivot rule, and four of the eight stated them less often than with the same numbers
renamed.

Whoever lets such agents bid should therefore check the agent and not only the rule: with questions whose true answer is known, and by
clearing the stated figures once to see what their errors cost. Open are figures an agent has to estimate from a task, the part of built-in reasoning, a payment that separates working a rule out from undoing its form,
agents that know who the others are or meet them again, and suppliers that are strategic too.

---

## Declarations

**Use of language models.** See Section 4.

**Data availability.** The market, the experiment scripts, the rounds and the result files are in the public repository
`schneist/auction` (branch `boerse`, Apache 2.0) [**TODO**: tagged release]. The raw answers are on its branch `rohdaten`,
one archive per trial, those collected on the author's computer in one archive of their own.

**Funding.** This work received no external funding. Part of the trials (Section 4) ran in an account that an organisation
provides; they caused no extra charge. The author paid for all other model calls and for the rented machines.

**Competing interests.** The author has no competing interests to declare that are relevant to the content of this article.

## Appendices (to be cut from the existing drafts)

- **A** Proof of Proposition 1 and what is best under the control payments ([anhang-a-paper1.md](anhang-a-paper1.md)).
- **B** The wording of the questions: a whole question of the large and of the small rounds, the payment rules, the
  controls, the arms on the gap, the system text of the crossed arm (B.5) and the contracts (B.6)
  ([anhang-b-paper1.md](anhang-b-paper1.md)).
- **C** Intervals for Tables 2 to 9 and the comparison of the rules ([anhang-c-paper1.md](anhang-c-paper1.md)).
- **Supplementary material:** the counts, probes, machines and predictions of Section 6.4 (S1 to S3), the cost of every series (S4),
  the self-hosted model on the large rounds (S5), the trial of choosing instead of stating (S6), rounds with different models (S7) and haiku, sonnet and opus without their tool's text (S8) ([zusatz-paper1.md](zusatz-paper1.md)).

## References

- Bianchi, F., Chia, P. J., Yuksekgonul, M., Tagliabue, J., Jurafsky, D., Zou, J. (2024). How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 3935–3951 (read as arXiv 2402.05863).
- Bichler, M., Hierhager, P., Köck, K., Pieroth, F. (2026). How language model agents reshape price competition. arXiv 2610.21711.
- Bichler, M., Schneider, S., Güler, K., Sayal, M. (2011). Compact bidding languages and supplier selection for markets with economies of scale and scope. *European Journal of Operational Research* 214(1), 67–77. doi 10.1016/j.ejor.2011.03.048.
- Bichler, M., Shabalin, P., Wolf, J. (2013). Do core-selecting Combinatorial Clock Auctions always lead to high efficiency? An experimental analysis of spectrum auction designs. *Experimental Economics* 16(4), 511–545. doi 10.1007/s10683-013-9350-3.
- Chen, Y., Liu, T. X., Shan, Y., Zhong, S. (2023). The emergence of economic rationality of GPT. *Proceedings of the National Academy of Sciences* 120(51), e2316205120. doi 10.1073/pnas.2316205120 (read as arXiv 2305.12763).
- Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. doi 10.1007/bf01726210.
- Davidson, T. R., Veselovsky, V., Josifoski, M., Peyrard, M., Bosselut, A., Kosinski, M., West, R. (2024). Evaluating Language Model Agency through Negotiations. *ICLR 2024*. arXiv 2401.04536.
- Elmachtoub, A. N., Kanoria, Y., Tan, J. Y. (2026). Joint Service Depth and Priority Design in Queueing Systems. arXiv 2610.33334.
- Fradkin, A., Krishnan, R. (2026). MarketBench: Evaluating AI Agents as Market Participants. arXiv 2604.23897.
- Gemp, I., Trivedi, S., Fisch, A., Huot, F., Kaisers, M., Lapata, M., Cohen, W. W., Agarwal, A., Larson, K., Eisenstein, J. (2026). Decentralized LLM Workflows via Sequential Auctions. arXiv 2610.22201.
- Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617–631. doi 10.2307/1914085.
- Harris, K., Prasad, S., Trockman, A., Haghtalab, N., Jordan, M. I. (2026). Inference Auctions. arXiv 2609.40070.
- Kagel, J. H., Harstad, R. M., Levin, D. (1987). Information Impact and Allocation Rules in Auctions with Affiliated Private Values: A Laboratory Study. *Econometrica* 55(6), 1275–1304. doi 10.2307/1913557.
- Lai, K., Rasmusson, L., Adar, E., Zhang, L., Huberman, B. A. (2005). Tycoon: An implementation of a distributed, market-based resource allocation system. *Multiagent and Grid Systems* 1(3), 169–182. doi 10.3233/mgs-2005-1303 (read as arXiv cs/0412038, which also names S. Sorkin as an author).
- Li, H., He, R., Mang, Q., Zhang, Q., Mao, H., Chen, X., Zhou, H., Zhang, H., Cheung, A., Gonzalez, J., Stoica, I. (2026). Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live. arXiv 2511.02230 (version 7).
- Li, S. (2017). Obviously Strategy-Proof Mechanisms. *American Economic Review* 107(11), 3257–3287. doi 10.1257/aer.20160425.
- Liu, H., Guo, C., Li, Y., Wang, M., Lou, J., Yuan, S., Zhou, H., Wu, C., Li, J. (2026). IEMAS: An Incentive-Efficiency Routing Framework for Open Agentic Web Ecosystems. arXiv 2603.17302.
- Liu, X., Li, H., Li, S., Fang, H., Xu, F., Shi, F., Evans, J. (2026). Markets, Not Planners: Decentralized Orchestration of LLM Agents with Private Information. arXiv 2608.23867.
- Lumer, E., Nizar, F., Jangiti, A., Frank, K., Gulati, A., Phadate, M., Subbiah, V. K. (2026). Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks. arXiv 2601.06007.
- Mahajan, K., Balasubramanian, A., Singhvi, A., Venkataraman, S., Akella, A., Phanishayee, A., Chawla, S. (2020). Themis: Fair and Efficient GPU Cluster Scheduling. *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)*, 289–304 (read as arXiv 1907.01484).
- McDougall, I., Sankaralingam, K. (2026). Pricing Time, Not Just Tokens: Latency-Aware Mechanism Design for LLM Inference. *27th ACM Conference on Economics and Computation (EC '26)*. arXiv 2609.40098.
- Mehta, M. (2026). Equilibrium or Retrieval? Do LLM Agents Derive or Recall Game-Theoretic Equilibria, and What That Means for Mechanism Design. arXiv 2612.04366.
- Myerson, R. B., Satterthwaite, M. A. (1983). Efficient mechanisms for bilateral trading. *Journal of Economic Theory* 29(2), 265–281. doi 10.1016/0022-0531(83)90048-0.
- Qi, M., Zhu, T., Zhang, L., Li, N., Tan, Y., Zhou, W. (2026). Toward Transparent and Incentive-Compatible Collaboration in Decentralized LLM Multi-Agent Systems: A Blockchain-Driven Approach. *IEEE Transactions on Network Science and Engineering* 13, 6706–6720. doi 10.1109/tnse.2026.3659486.
- Raman, N., Lundy, T., Amouyal, S., Levine, Y., Leyton-Brown, K., Tennenholtz, M. (2024). STEER: Assessing the Economic Rationality of Large Language Models. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 42026–42047 (read as arXiv 2402.09552).
- Saijo, T., Sjöström, T., Yamato, T. (2003). Secure Implementation: Strategy-Proof Mechanisms Reconsidered. Working paper, California Institute of Technology. doi 10.7907/2zwtm-v1486.
- Sandholm, T. (1993). An implementation of the contract net protocol based on marginal cost calculations. *Proc. AAAI-93*, 256–262.
- Scheffel, T., Ziegler, G., Bichler, M. (2012). On the impact of package selection in combinatorial auctions: an experimental study in the context of spectrum auction design. *Experimental Economics* 15(4), 667–692. doi 10.1007/s10683-012-9321-0.
- Schneider, S. (2011). *Compact Bidding Languages and Supplier Selection for Markets with Economies of Scale and Scope*. Doctoral thesis, Technische Universität München. mediatum.ub.tum.de/1070477 (Section 3.1.2).
- Shah, A., Zhu, K., Jiang, Y., Wang, J. G., Dayi, A. K., Horton, J. J., Parkes, D. C. (2025). LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders. arXiv 2507.09083.
- Smith, R. G. (1980). The contract net protocol: high-level communication and control in a distributed problem solver. *IEEE Transactions on Computers* C-29(12), 1104–1113. doi 10.1109/tc.1980.1675516.
- Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. *Journal of Finance* 16(1), 8–37. doi 10.1111/j.1540-6261.1961.tb02789.x.
- Wellman, M. P. (1993). A market-oriented programming environment and its application to distributed multicommodity flow problems. *Journal of Artificial Intelligence Research* 1, 1–23. doi 10.1613/jair.2.
- Wolski, R., Plank, J. S., Brevik, J., Bryan, T. (2001). Analyzing Market-Based Resource Allocation Strategies for the Computational Grid. *International Journal of High Performance Computing Applications* 15(3), 258–281. doi 10.1177/109434200101500305.
- Zhou, J., Zhang, Z., Xu, X., Wu, J. (2026). Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation. arXiv 2610.33728.
- Zhou, R., Li, Z., Wu, C., Huang, Z. (2017). An Efficient Cloud Market Mechanism for Computing Jobs With Soft Deadlines. *IEEE/ACM Transactions on Networking* 25(2), 793–805. doi 10.1109/tnet.2016.2609844.
- Zhu, K., Shah, A., Parkes, D. (2026). Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents. arXiv 2609.36365.
