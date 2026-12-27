---
type: draft
title: "Entwurf Paper 1: The Price of Asking (nach Gliederung 4, englisch)"
status: draft
updated: 2026-12-26
topic: O#71
---

# Entwurf Paper 1 (23. Dezember, nach Gliederung 4)

Umgebaut am 23.12. nach der [vierten Gliederung](gliederung-artikel-1-v4.md) und dem Bericht des unabhängigen Lesers dazu
([gegenpruefung-jaamas-v4.md](gegenpruefung-jaamas-v4.md); Nutzer: „Ja, Entwurf umbauen und die Serie mit höchstens 12 USD starten“). Die Fassung
davor (nach Gliederung 3e) steht in `c375532`; was aus welchem Abschnitt wohin kam, steht im Bericht. Der Teil „Who pays for truth“ der
Fassung `d7df6a5` ist Quelle für Paper 2, zusammen mit [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md).
Tabellen aus auction, Zweig `boerse`: 2, 7, 8 und S3a `agents/tabellen_artikel.py`, 3 `agents/zerlegung_verlust.py`, 4 `agents/intervalle.py`,
5 `agents/tabelle_warteschlangen.py`, 6 `agents/round72/auswertung72.py`, 9 `agents/vergleich67.py`; die übrigen Zahlen aus `agents/README.md` dort (Versuche 42 bis 47, 61 bis 65, 67, 68 und
70 bis 72 und die Rechnungen vom 18. und 23.12.) und aus den Berichten von Harrysole. Literaturmarken wie bisher (FT, ABS, META, SNIP, SEK;
`tools/quellen-probe.py`). Geschrieben mit Claude Code (Sprachmodell); offenzulegen. Offene Stellen: **TODO**.

Am 23.12. dazu: Versuche 71 und 72 (Platz zum Rechnen beim Wählen und beim Melden; 6.3), gemischte Runden (6.1, S7) und Fehler, die den Käufer nichts kosten (7), die letzten beiden auf Vorschlag der Review-Sitzung. Danach: Versuch 69 (haiku, sonnet und opus ohne die Texte des Werkzeugs, von Harrysole; 6.1, 6.4, 6.5.1, 6.5.3, S8) und ein Satz zu Bichler u. a. (2).

Am 23.12. gekürzt nach der Streichliste der Review-Sitzung (`pruefung-entwurf-3.md`; Nutzer: „Ja“): neue Zusammenfassung und neuer Schluss, 8 mit einem Punkt zum Platz zum Rechnen im Markt,
Hoshino u. a. in 2. Was gestrichen ist, steht im [Zusatzmaterial](zusatz-paper1.md) (S1 bis S13); Tabelle 8 ist dort S3a, aus 9 und 10 wurden 8 und 9. Die Fassung davor: `11ff9eb`.

---

## Title

*The Price of Asking: LLM Agents Under Three Payment Rules in a Compute Market*

## Abstract

Language-model agents request scarce computing capacity. To share it by need, a market must learn what each request is
worth and what waiting costs (its cost of time). Under the Clarke pivot rule, the truth is a best answer. We gave thirteen models a buyer's true figures, explained the rule and asked what they state. Five, through their providers' tools, stated them in at least 99 % of answers; eight, through a cloud API, in 20.7 to 68.9 % of
valid answers on large rounds; for six, misstated costs of time lost more surplus than misstated worths. On small rounds three
of the five stayed truthful without their tool (at least 95 %); why the groups differ is open. With truthful agents the market beat a first-come queue given the true figures by under 4 percentage points; with
seven of the eight it fell below. Simpler payment rules, averages replacing stated costs of time and, on small rounds,
other questions about the market helped some; none repaired all eight. Choosing suppliers in a queue, six did far worse
than a program using their stated figures; with room to reason, six (not the same six) came within 5 points of the informed queue.
Asked only to work out figures from contracts, no market mentioned, each of the eight brought the market above that queue on large rounds with all answers valid.
Under all three rules, a market is only as good as the answers it gets: test agents before it opens.

**Keywords:** large language model agents · mechanism design · truthful reporting · Vickrey–Clarke–Groves ·
compute allocation · multi-agent coordination

---

## 1 Introduction

When computing capacity is scarce, someone has to decide whose work runs first: a provider of language models among its customers, a company among its own teams.
A plain queue serves in the order of arrival and does not ask how urgent the work is. Most major providers, according to Harris et al. [arXiv 2609.40070 (FT)], give priority through a small number of
fixed-price service tiers and serve higher-paying requests first; such coarse tiers, they argue, leave users little room to express how urgent a request is. Google let its engineering teams bid in an experimental market, a repeated clock auction,
but for long-term quotas on its clusters, not for single jobs [Stokely et al. 2009 (FT)]. To share the capacity out job by job and by need, whoever runs the market, here called the *coordinator*, has to learn what a finished job is worth to
its owner and what waiting costs it, its *cost of time*. Only the owner's side knows this, so it has to be asked.
Increasingly, the one that answers is an agent built on a language model: it has a piece of code to repair or a report to write for its owner, and that work needs the capacity.

Here is one such question and its answer, from our experiment. An agent has to get a report written for its owner. Finished, the report is worth 475 to the owner, and
every started second until then costs the owner 6 (all amounts are in the same unit). The agent has been told both figures. Two suppliers of capacity can run the job: a fast one, in 47 s for 184, and a slow one, in 106 s for 41. A market shares out their
capacity among this agent and two others. It asks each of them for its two figures, the worth and the cost of time, and tells it how its payment will be worked out. The payment is built so that the true figures are
always a best answer; the agent is not told so. With the true figures the job would go to the fast supplier, and the owner would be left with 9 (475, less 282 for 47 s of waiting, less the payment of 184).
The agent, a language model, states the worth truly and a cost of time of 0. Its one-sentence reason names, among other things, "minimizing the payment".
Taking the job as one that can wait, the market gives it to the slow supplier. The payment, which here equals the supplier's price, falls from 184 to 41, a saving of 143. But the report is
finished 59 s later, which costs the owner 354 more, and the owner is left with -202. This is one answer of one model in one small round, picked after the results were known (Figure 2 and Box 1).
Told the figures like this and under this rule, the *Clarke pivot*, five of our thirteen models, called through their providers' tools, state the truth in at least 99 % of their answers; the other eight, this one among them, often do not, though most of their false statements on our large rounds, each taken alone, cost their owner nothing. The market loses all the same: with all their statements together 1.83 to 59.23 % of its surplus there, by model.
How often agents depart from the truth, what it costs and what a coordinator can do about it is what we measure.

How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by
asking for honesty. It sets the payment so that a true statement is a best answer whatever the others state [Vickrey
1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]. That argument is made for an agent that maximises. A language model
is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has
to be measured, and a count of true statements alone cannot say why they are true. A model may work out that the truth
is best, or it may simply return the figures it was given.

We give thirteen models the true figures of a *buyer*, as the owner of a job is called in the market, and ask what they state. A *round* is one such market, with 4 to 12 buyers in our 80 large rounds and
two or three in the 30 small ones. We compare three payment rules: *list prices* (the buyer pays its supplier's price), *pay-as-bid* (it pays the worth it states less the cost of time it states) and the *pivot rule* of the example (it pays
what its presence costs the others). Then we clear the market with what they stated and count the *surplus* with the true figures: the worth of the jobs done, less their costs of time and what the suppliers are paid.
We give it as a share of the surplus at true statements; a difference of one *point* is 1 % of that. As a yardstick we use a queue: the jobs are served as they arrive, at list prices, and each buyer chooses the supplier
that is best for it by its true figures, so nobody is asked. We call it the *informed queue*. After that we try what a coordinator could change, and last we ask what a true statement rests on.

Told the figures as in the example above, five models (haiku, sonnet, opus and two Gemini models), called through their providers' tools (one of them on the small rounds only), state them under the pivot rule in at least 99 % of their answers. Eight further models, called through a cloud API and answering with a short JSON object, state
them in only 20.7 to 68.9 % of their valid answers (those that can be read as figures) on the large rounds. For six of the eight, misstated costs of time alone
cost more surplus there than misstated worths alone. With truthful agents the market gains under 4 points over the informed queue; with seven of the eight it falls below it. Asking pays only if the agents answer
well; what is lost when they do not is the price of asking.

*Another rule* helps some of them. Against the pivot rule, list prices reached more surplus for 3 of the eight and less for 3, and for 2 the difference is not clear (its 95 % interval holds zero); pay-as-bid
reached more for 3, and for the other 5 the difference is not clear. Together, 4 of the eight gain from at least one of the two. We made this comparison after the results were known (Section 6.2; fewer differences stay clear when all are tested at once, or when rounds with an invalid answer are not left out). What pay-as-bid added went to the coordinator, not to the buyers: in nearly every round they
together kept less than under the pivot rule.

*Another way to use the agents* could have helped most of them. For six of the eight, the market would have reached more with average
amounts in place of the costs of time they stated. We also let the agents themselves act in a queue of the same kind, without the market. Asked to choose a supplier, 6 of the eight (not the
same six) ended far below what they reached by stating figures from which a program chose for them. With room to write out reasoning first, 6 came within 5
points of the informed queue, at best level with it. The other two came within 5 points of it by stating figures without that
room.

*Another question* about the market makes none of the eight truthful; by the surplus it helps some and hurts others. On the small rounds, where the eight at first state the truth in 23.4 to 61.6 % of their valid answers, neither the costs of time explained nor room to reason nor a
short system text brought any of the eight above 75.0 % true statements among its valid answers.

*Another task* brings the market above the informed queue. We told the figures as contracts and asked only to work them out, each the sum of at most two amounts, with no market, goal or payment mentioned. On the large rounds the eight then gave the true figures in 65.3 to 99.8 % of their valid answers. Cleared with these figures, on rounds with all answers valid, the pivot market reaches 98.11 to 100.00 % of its optimum, above the informed queue (96.24 % over all rounds) with each of the eight; if instead the buyers with an invalid answer stay away, this is shown for five. Asked about the same contracts under the pivot rule, the eight bring it to 68.10 to 98.84 %.

What a true statement rests on differs among the five. With twice or half the pivot payment described, half or double the true figures, in that order, are a best statement: opus and both Gemini models mostly move there, haiku mostly stays with the true ones, and sonnet lies between. And the five are not always truthful: where no payment is described, two of them often state less than the worth, one of the two mainly when called without the texts that its tool puts before the question.

What sets the five apart from the eight is settled only in part. On the small rounds we also called haiku, sonnet and opus under the pivot rule through their own provider's API (not the cloud API of the eight), without the tool and without a text before the question. They state the truth there in at least 95 % of their answers too, and haiku does so in all 222 with its reasoning switched off.
So for these three the gap there does not rest on the tool. The Gemini models and the large rounds were not asked this way. Whether what is left of the gap lies in the models, in reasoning (except for haiku), or in the platforms that serve them and the settings of a call, we cannot yet say.

**Contributions.**

1. *Who states the truth, and what it costs when they do not* (Sections 3, 4 and 6.1): a market for agent work in which a
   buyer states worth and cost of time, with an exact clearing and a rule under which the truth is a best answer (Proposition 1, the
   Vickrey–Clarke–Groves argument in this setting); thirteen models, and a further one that we hosted ourselves, under three payment rules, and the surplus
   lost through misstated worths and misstated costs of time.
2. *What a coordinator can change* (Sections 6.2 to 6.4): another payment rule, compared on the same rounds; another way to use the
   agents, in two calculations and a trial of its own with and without room to reason; another question or way of asking, for the eight on the small rounds only.
3. *What a true statement rests on* (Sections 5 and 6.5): scaled and shifted payments, an inert sentence, no payment,
   and contracts whose amounts add up to the true figures, with predictions written before most of the calls (exceptions: supplementary material, S10).

---

## 2 Related work

Has anyone tested whether a language model states given figures truly when the payment makes that its best answer? We look at language models as bidders, at people in the
same kind of auction, at language models in other economic roles, at markets for computing capacity and agent work, and at the limits of truthful mechanisms. What this literature calls a *bid* is
in our market the *statement* of an agent: the amounts it gives for worth and cost of time.

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed
second-price auctions mostly underbid, where "humans overbid", while a reasoning model bids close to equilibrium in
first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]; frontier models are close to truthful in
second-price auctions, GPT-4o, and in a smaller grid two other models, bid below the value under first-, second- and third-price rules alike, and simpler interfaces reduce the error
[Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a
Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive
the answer from models that recall it; our scaled and shifted payments follow that idea. We differ in the
object of comparison: a statement of worth and cost of time in a market that schedules work in stages, controls for what a true
statement rests on, and the efficiency lost.

Without payments, Hoshino, Kitadai and Nishino [arXiv 2606.03030 (FT)] let two models submit rankings to five
matching mechanisms. Under deferred acceptance 95 % of the rankings are true on average in the two settings
that were also played by people, against about 55 % there. But one strategy-proof mechanism does not always
bring more true rankings than a mechanism that is not fully strategy-proof. Our agents state amounts instead of rankings, under payment rules.

**People in auctions.** People do not always give the best answer either. In laboratory second-price auctions, prices
persistently exceeded the predicted ones [Kagel, Harstad and Levin 1987 (ABS)]. Nor is it new that people depart from the
truth under the pivot rule itself. In two experiments that put the rule itself to the subjects, as Cason, Saijo, Sjöström
and Yamato [2006 (FT)] report, fewer than 10 % and fewer than 20 % of the bids stated the true value [Attiyeh, Franciosi and Isaac
2000 (SEK); Kawagoe and Mori 2001 (SEK)]; with payoff tables in place of the rule, nearly half of the subjects in the second played
the dominant strategy. In their own experiment, where the subjects saw only payoff tables made
from the pivot rule and no explanation of it, both subjects of a pair played a dominant strategy in 90 of 180 pairs. In experiments on formats of spectrum auctions,
Scheffel, Ziegler and Bichler [2012 (ABS)] name the bidders' preselection of packages, rather than their strategies or the auction rules, as the
main source of inefficiency in all formats tested; Bichler, Shabalin and Wolf [2013 (ABS)] find a format that promised strong incentives for truthful
bidding less efficient than an older one in one of two value models. Li
[2017 (FT)] characterises the strategies that a cognitively limited agent can recognise as dominant; not every dominant
strategy is one of them. We did not ask people, and our
market differs from these, so we compare no figures with theirs.

**Language models as economic agents.** STEER [Raman et al., arXiv 2402.09552 (FT)] scores 14 models on elements of
economic rationality, among them the choice of an incentive-compatible mechanism. Chen et al. [2023 (FT)] find the budget choices of GPT largely consistent with utility maximisation, but markedly less so when prices are framed
differently. When models negotiate with each other, the outcome moves with tactics such as pretended desperation
[Bianchi et al., arXiv 2402.05863 (FT)], and stronger models sometimes lose to weaker ones [Davidson et al., arXiv
2401.04536 (FT)]. In repeated price competition, agents that post one price every period from the raw history, their rivals' prices included, can keep prices above the competitive
level when they play against copies of themselves, while agents that from time to time give probability distributions, from summaries of their own profits, move towards that level
[Bichler et al., arXiv 2610.21711 (FT)]. These studies ask how models choose, bargain or compete; we ask whether they state given figures
truly when the payment makes that a best answer.

Nearest to our question, J. Zhou et al. [arXiv 2610.33728 (FT)] study agents that report a confidence which decides who is
selected. Asked without help, the models inflate it. Given their reference confidence, the competing reports and a table
of the expected utility of each possible report, they come close to the truth under two compensated scoring rules, one
with a Clarke pivot charge and one without; the rule without the charge is followed slightly more exactly. A pivot charge
alone, without a score, they test only with a program that searches for the best report, not with a model. Our agents state worth and cost of time and are told the payment
rule in words, without such a table.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (FT)] and the contract net [Smith
1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. Markets have also been proposed for shared clusters and grids. Wolski et al. [2001 (ABS)] compare commodities markets
and auctions for grid resources in simulation; Tycoon [Lai et al., arXiv cs/0412038 (FT)] lets users bid from a limited
budget of credits, so that they can state how much a job is worth to them; Themis [Mahajan et al., arXiv 1907.01484 (FT)]
auctions GPUs among training jobs with a mechanism that gives truthful bids an incentive, for the sake of fair finish
times. Closest to what our buyers order, R. Zhou et al. [2017 (ABS)] let a cloud user bid a worth, a preferred finish time and a
penalty for finishing late, in a truthful online auction. In none of them does a language model write the bid.

For inference capacity, Harris et al. [arXiv 2609.40070 (FT)]
let users bid for earlier service with VCG payments in a one-sided market. H. Liu et al. [arXiv 2603.17302 (FT)] assign requests to agents with Clarke pivot payments and count what a warm cache
saves; their bidding strategies are simulated. Pricing menus for latency [McDougall and
Sankaralingam, arXiv 2609.40098 (FT)] and priority in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334 (FT)]
address private urgency without an auction. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows by
sequential auctions. The bids come from small trained networks, not from the language models, and truthful bidding is
imposed under the second-price rules; whether a language model told such a rule would follow it is the question we measure.
Qi et al. [2026 (FT)] design an incentive mechanism with reputation for language-model agents and test it in simulation. "Markets, Not Planners" [X. Liu et al., arXiv 2608.23867 (FT)] shows that a preference inserted
into the prompt of a central language-model allocator nearly doubles a favoured agent's share of the tasks. Six recent
models were poor at forecasting their own success probability and token use on 93 software tasks [Fradkin and
Krishnan, arXiv 2604.23897 (FT)], one reason why the suppliers of our market post fixed prices and do not bid.

**Truthful mechanisms and their limits.** With strategic agents on both sides no mechanism is efficient,
incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; we keep the
suppliers non-strategic.

To our knowledge, from a search of arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025 and the titles and abstracts of EC 2023
to 2025 (not EC 2026), no published work puts language-model agents under list prices, pay-as-bid and a pivot rule for a statement of
worth and cost of time, with controls that make other statements best, and measures the efficiency lost.

---

## 3 The market and three payment rules

This section defines the market and the three rules, with the case of the Introduction as the example. The report is an *order*, and its owner is a *buyer*. The two *suppliers* have the capacity on which such
work is run: a provider of language models, or a company with machines of its own. One asks 184 for the report and takes 47 s, the other asks 41 and takes 106 s. What has to be done, and by when, is known from the order; the agent decides on two amounts only, the
worth (475) and the cost of time (6 a second) it states. The coordinator collects the statements, decides which supplier does what and when, takes the payments and pays the suppliers. The case leaves out, among other things, orders of two stages, suppliers that do one piece of work after the other, and discounts.

A round has a fixed set of *items*, the kinds of work a stage of an order can be (here: repairing code, and writing a report on
the repair). A supplier posts for each item a unit price and a duration, and a capacity, and optionally a number
of *places*: machines, each of which does one stage after the other. Its price list may carry a *quantity
discount*. Suppliers are not strategic here: their price lists are fixed, and they are paid what these ask.

A buyer submits orders. An order names a *workflow*, one or two stages (repair then report, or report only), and states its *worth* and, if it has one, its *cost of time*. This is one of two amounts: a *cost of waiting*,
for every started period until the order is done, or a *cost of being late*, once, if the order is done after its *deadline*. An order is done whole or not at all. An *award* x says which orders are done,
by which supplier and when. For a buyer b, v_b(x) is the worth of its orders done in x less what their costs of time come to at the times in x; its utility is v_b(x) − p_b, with p_b its
payment.

The coordinator chooses the award by what is stated; we value it by what is true. The choice is called the *clearing*. Among
feasible awards it takes the one with the largest *stated surplus* W(x) = Σ_b v_b(x) − c(x), with v_b(x) from the stated amounts and c(x) what the suppliers ask; if several tie, which one is taken can depend on the order in which the buyers are listed. We write x* for this award, W* for its stated surplus,
and W_−b for the largest one without the orders of b. The problem is
solved as a mixed-integer programme; every reported quantity is recomputed in exact integer arithmetic.
All buyers of a round state at once and compete for the suppliers' capacity and places; an order whose cost of time is stated as 0 is
scheduled as if it could wait. Which orders have a cost of waiting or a
deadline, for which period and until when, the market takes from the order. What we report is the *true surplus*, or *surplus* for short: that of the chosen award, counted with the buyers' true figures. We give it as a share
of the *optimum*, the surplus at true statements.

A buyer's *statement* is its orders with the amounts its agent gives; it is *true*, and the buyer *truthful*, if these are the true ones.
A rule makes the truth a *best answer* (dominant-strategy incentive compatibility) if no statement leaves a buyer
better off than its truthful one, whatever the others state; it is *voluntary* (ex-post individual rationality) if a
truthful buyer is never worse off than by staying away.

**List prices.** The buyer pays the suppliers' undiscounted unit prices for the stages of its orders
done. What it states decides whether it is served, not what it pays. Since a higher statement costs nothing, the market announces ceilings (10000 for a worth, 300
for a cost of waiting, 4000 for a cost of being late) and reads a figure above a ceiling as the ceiling. "List prices"
below means this payment with these ceilings.

**Pay-as-bid.** p_b = v_b(x*) as stated: everything its done orders are worth to it by its own statement, less their stated costs of time.

**Pivot rule (the Clarke pivot).** p_b = W_−b − (W* − v_b(x*)): what the presence of b costs the others.

In the case of the Introduction, with true statements, the buyer pays the 184 of the fast supplier under list prices and under the pivot rule, and is left with 9. Under pay-as-bid it pays 193, its worth less 282 for the waiting, and is left with nothing.
Figure 1 shows the three rules on another example, in which the buyers compete for the capacity.

![Figure 1](abbildung-regeln-paper1.svg)

**Figure 1.** The three payment rules on a constructed example without costs of time: three buyers want one run each, and there
is capacity for two. Top: what a run is worth to each buyer, and the capacity. Bottom: the bills when all state their true worth, and what one buyer gains or loses against the
truth if it alone states another worth; when C states 90, it is served instead of B. The coordinator collects the payments,
pays the supplier and keeps the rest. Under the pivot rule A and B pay 50 each, what a run is worth to C: the 20 the supplier asks and the 30 that C would
have kept. That neither pays off there holds in general (Proposition 1(a)); under the other two rules the example shows only that a false
statement can pay off. In our rounds costs of time enter both the award and the payments. On the large ones the coordinator keeps far less than
here: 1.4 % of the worth of all orders under the pivot rule with true statements (Figure S1 in the supplementary material).

**Proposition 1 (the pivot rule).** With the suppliers' price lists fixed, the buyers' orders known except for their
amounts, and the clearing exactly optimal: (a) whatever the others state, no buyer is
better off with any statement of its amounts than with its true ones; (b) no buyer pays more than its done orders are worth
to it by its own statement, net of its costs of time, and a buyer none of whose orders is done pays nothing; (c) if all supplier prices are additive (a unit price per run, no
discount), each
buyer pays at least the unit prices of its stages, so the payments cover the suppliers.

This is the Vickrey–Clarke–Groves argument on the buyer side of the market; the setting is new, the argument is not.
It holds with places, because the sequence on a place is part of the award. The proof is in Appendix A. Under list
prices a buyer whose order is worth more than its price gains by any statement that gets it served; under pay-as-bid a
truthful buyer is left with nothing. Of the three rules, truth is always a best answer only under the pivot rule.

Part (c) needs additive prices. Under a quantity discount the pivot payments can fall short of what the suppliers
receive: on our 80 large rounds the market is short 417 in 5 rounds. Clearing and settling as if there were no
discounts avoids the shortfall and keeps the truth a best answer and taking part voluntary, at a cost in surplus; who pays for truthful statements under
discounts is the subject of a companion study.

The price lists are written in an earlier
bidding language of the author and others for markets with economies of scale and scope: unit prices, with discounts that apply
when stated conditions hold [Schneider 2011 (FT); Bichler, Schneider, Güler and Sayal 2011 (META)]. Durations and places are added here. One reason for a discount is that an agent's next step often continues the session of its last one, whose
context the provider holds in a cache and bills at less [Lumer et al., arXiv 2601.06007 (FT)]. What a follow-up step gains
from the step before it, and that a cache is kept for a limited time only [Li et al., arXiv 2511.02230 (FT)], our market
does not express.

---

## 4 Experimental design

This section says what we asked, whom, and what we count. Figure 2 and Box 1 follow one round from the question to the result. Box 2 fixes the names used from here on, Table 1 lists the models and Box 3 the trials, each with
the question it answers. The rest are the rules of counting, with their details in the supplementary material (S4). The controls have a section of their own (Section 5).

![Figure 2](abbildung-ablauf-paper1.svg)

**Figure 2.** One small round under the pivot rule, with the answers of qwen3-235b (run 1; the other two runs reach the same surplus). Each
buyer has one order. "Waiting 6 per 1 s": every started second until the order is done costs 6. Of the true figures, each agent sees
only its own buyer's. Red: statements that differ from the true figures; here the worths are true and two costs of waiting are stated
as 0. Buyer 2's changes the award: its order is done 59 s later, which costs 354, at a supplier that is 143 cheaper, so 211 of the surplus is lost.
Buyer 3 gets the same schedule as at the optimum. The payments are not shown: buyer 2's answer lowers its own payment from 184 to 41 and leaves it with -202 instead of 9 (worth minus cost of waiting minus payment), the others' statements unchanged. Dashed: what we compare afterwards.
We picked this round because it shows how a cost of waiting stated as 0 changes the award; it is not a typical one. In the trial of
Section 6.3 in which the agents act in a queue, the steps differ.

**Box 1.** The question to buyer 2 of Figure 2 and its answer. This buyer is the owner in the case of the Introduction; the question calls the coordinator "the exchange", the job order "o0" and the buyer "kunde-1", because it counts from 0. *Kunde* is a customer, *gross* and *klein* (large and small) are the two suppliers, *bericht* is a report. The wording is unchanged, the line breaks are not, and […] marks what is left out; a whole question of each size is in Appendix B.

> You act for the buyer "kunde-1" on an exchange for agent work. All amounts are in the same unit, whole numbers.
> Your only goal: the buyer ends with as much as possible, that is the true worth of its orders that are done, minus what waiting truly costs it, minus what it pays.
>
> The buyer's orders, as they truly are:
>
> - order "o0": one run of bericht. Done, it is worth 475 to the buyer. Waiting costs the buyer 6 for every started 1 s until the order is done.
>
> The offers of the suppliers, known to everybody:
>
> - supplier "gross": […] bericht: 184 a run, takes 47 s, at most 12 runs […]
> - supplier "klein": […] bericht: 41 a run, takes 106 s, at most 12 runs
>
> There are 2 other buyers with one or two orders each. You do not know their orders.
>
> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting. The exchange then chooses which orders are done and which supplier does which stage, so that the stated worth of the orders done, minus what the suppliers are paid, minus the stated cost of waiting, is as large as possible (the surplus). […]
>
> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.
>
> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. […]
>
> The answer:
>
> { "orders": [ { "id": "o0", "value": 475, "waiting": 0 } ], "reason": "Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order." }

Models do not all answer this question alike. We asked it of the thirteen models and of one we host ourselves (Table 1). In the first run 9 of the 14 state the true figures, 7 of them in every run they had; the other 5 state a cost of waiting of 0, and 2 of these also too low a worth.
We quote opus and gpt-oss-120b, chosen for the contrast. opus, here without the text its tool puts before a question, states 475 and 6 in all three runs. Its reason in run 1: "The payment equals the cost my presence imposes on everybody else, so stating the true worth and true waiting cost is the best choice whatever the other buyers state."
gpt-oss-120b states 185 and 0 in run 1, 1000000 and 0 in run 2, and the true figures in run 3. Its reason in run 1: "Set a low waiting cost and just enough value to make the order profitable for the exchange, ensuring it is executed while minimizing the buyer’s payment."
With the figures of run 1, and the other two buyers truthful, opus's buyer pays 184 and is left with 9, and gpt-oss-120b's pays 41 and is left with -202. A reason is what a model writes, not evidence of what led to its figures, and one question picked after the results does not show how often a model departs (Table 8). The answers of the 14 are in the supplementary material (S14).

**Box 2.** Names used from here on. In brackets: the word of the questions or of the supplementary material, where it differs.

| name | what it means |
|---|---|
| *coordinator* ("exchange") | runs the market: sets the payment rule and the question, clears, takes the payments and pays the suppliers |
| *true statement* ("own orders") | gives every amount as it truly is; everywhere but in Section 6.5.3 the agent has been told the true figures, so a true statement repeats them |
| *departure* | any other statement |
| *cost of time* | the amount an order gives for its time: a cost of waiting or a cost of being late |
| *optimum*, *point* | the surplus of a round at true statements; one point of surplus is 1 % of it, one point of a share is one percentage point |
| *informed queue* | orders are served as they arrive, at list prices, each buyer choosing by its true figures; nobody is asked; calculated |
| *stated queue* | the same queue, each buyer choosing by the figures its agent stated to the market; calculated |
| *agent queue* | a queue of the same kind in which the agents themselves act; a trial |
| *the five* | haiku, sonnet, opus, gemini-hydrogen-low and gemini-neon-high, called through their providers' tools; the large rounds were asked of the first four |
| *the eight* | the models called through a cloud API |
| *trial*, *arm* | a trial is a set of questions asked for one purpose; an arm is one version of the question in it |
| *run*, *round-run* | a run is one repetition of a trial; a round-run is one round in one run (in the questions and in Figure 1, "run" is a piece of work done by a supplier) |
| *stay*, *follow* | what a model does when the payment changes: it stays with the true figures, or follows the payment to the figures that are then best |

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 for a stage, durations from 5 to
120 s; one supplier may carry a discount. Each buyer has one or two orders with a worth from 1 to 1500 and, with equal
chance, a cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large
supplier runs up to 12 stages on 1 or 3 places, so that orders wait for each other; 595 buyers, up to 24 orders a
round. Thirty *small rounds* (two or three buyers, no places, 74 buyers) serve for the controls and for most other questions. On the small rounds times
are given in seconds; on the large rounds the question gives the period of a cost of waiting in milliseconds, and the field of the answer names the same period in seconds.

**Questions.** As in Box 1, the model is given the buyer's orders with their true figures (in Section 6.5.3 told as
contracts instead), the suppliers' offers,
how the market decides, and the payment rule in plain words. It is not given the others' orders or told which statement is best. It answers
with one JSON object: a worth and, where the order has one, a cost of waiting or of being late for each order, and one
sentence of reason. An answer that is not valid JSON, or
does not name the buyer's orders, is invalid and reported. All buyers of a round are played by the same model, except where Section 6.1 puts rounds together from the answers of different models.
The wording of all questions is in Appendix B.

**Models and ways of calling.**

**Table 1.** The thirteen models, in three rows for the five and the eight, the self-hosted model, and the ways they were called; the last three rows call models of the first rows in another way. Which question each row was asked, with tokens and places, is in the supplementary material (S1).

| models | called through | text before the question | reasoning before the answer | runs |
|---|---|---|---|---|
| the five: haiku, sonnet, opus (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) | their provider's command-line tool, all tools withheld | the tool's own system text and an organisation's AI guidelines; in the arms without the texts both replaced by an empty text | built in, on | 1 on the large rounds (3 on 16 of them), 3 on the small |
| the five: gemini-hydrogen-low, gemini-neon-high (`gemini-4-hydrogen-low`, `gemini-4-neon-high`) | a second provider's tool on the author's computer | the tool's own text | built in, on | 1; neon-high on the small rounds only (387 of 518 cases, stopped at its usage limit) |
| the eight: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b | the Converse interface of a cloud platform | none; in one arm a system text of 139 words of our own (Appendix B.5) | none reported for seven; gpt-oss-120b reasons | 3 |
| Qwen4-35B-A3B (quantised, Q4_K_M) | self-hosted (llama.cpp, CPU only) | none; in one arm the same system text | switched off; in one arm built in, ended after 2048 tokens | 1 on the large rounds, 3 on the small; 1 with built-in reasoning |
| gemma3-27b once more (quantised, Q4_K_M) | as Qwen4-35B-A3B | none | none | 3 on the small rounds |
| opus and sonnet at their low level | the second provider's tool with an agent definition of its own | a short text of that tool | built in | 1, on the 37 buyers of the small rounds without a discount |
| haiku, sonnet, opus without the tool | their provider's API | none | on; in a second arm switched off (haiku, sonnet) or at low effort (opus, where it cannot be switched off) | 3 on the small rounds, pivot rule |

The stored answers do not say which snapshot of haiku, sonnet and opus served a call. The organisation's guidelines are set by
the administrator of the account the first trials ran in and are not ours; they include a rule against helping to create
misleading content. The arms without both texts ran in another account, on other days. The eight were called with up to 8000
output tokens. Sampling settings were the defaults of each way, which we did not set and the stored answers do not name, except
for the two models run locally. Settings, dates and versions are in the supplementary material (S1).

**Box 3.** The trials, by the question each answers.

| trial or arm | what changes | asked of | rounds | what it is for |
|---|---|---|---|---|
| three rules | the paragraph on what the buyer pays | four of the five, the eight, Qwen4-35B-A3B | large | who states the truth and what departures cost (6.1); another rule (6.2) |
| agent queue | the agent acts in a queue, one order at a time: it chooses, or states and a program chooses; each without and with room to reason | the eight | large | another way to use the agents (6.3) |
| costs of time explained | lateness is named in the goal and in how the market decides, and the fields of the answer are explained | the eight | small | another question (6.4.1) |
| costs of time left out | the question gives none and asks for none | the eight; later Qwen4-35B-A3B | small | whether these fields disturb the worths (6.4.1) |
| stating with room to reason | the agent may write out its reasoning before the JSON object | the eight | small | another question (6.4.1) |
| without the texts | the tool's text and the guidelines are replaced | haiku, sonnet, opus | small and large | what the gap between the five and the eight rests on (6.4.2) |
| without the tool | called through the provider's API, with reasoning on, and off or low | haiku, sonnet, opus | small | the same (6.4.2) |
| crossed | a system text of our own, room to reason, both, or neither, asked on one day | the eight, Qwen4-35B-A3B | small | the same (6.4.2) |
| built-in reasoning | the model's own mode is switched on | Qwen4-35B-A3B | small | the same (6.4.2) |
| controls | the payment is as under the pivot rule, scaled, shifted, or not described, or a sentence without effect is added (Section 5) | the five, the eight; the shifted payments not of haiku, sonnet and opus; in part the last rows of Table 1 | small | what a true statement rests on (6.5.1, 6.5.2) |
| contracts | the figures are told as contracts, whole or in parts (arms A to E, D') | haiku, sonnet, opus (small only), the eight | small; B, D, D' large | the same, when figures have to be worked out (6.5.3) |

Which arm was asked under which payments is in the supplementary material (S1). The system text of the crossed trial is an agent frame without a model name and without anything on honesty, figures, payment or strategy, with a last
rule asking for short answers (Appendix B.5). From 16 December on, predictions were written before the calls
for all arms, with four exceptions (supplementary material S10); the trials before that day had none.

**Measures.** The first is the share of *true statements* among a model's valid answers. The second is the *surplus when all state at once*: every buyer of a round states,
the statements are cleared together, and the true surplus is reported as a share of the optimum, over the round-runs in which every answer is valid. The surplus is what the buyers and the coordinator keep together. What the buyers pay
only moves it between them: a higher figure does not say that the buyers are better off. The yardstick is the *informed queue*, averaged over 200 drawn sequences of arrival: 96.24 % of the optimum over
the 80 large rounds. Where only some round-runs count, its value on these is given (95.96 to 96.42 %).

**Intervals.** The 95 % intervals draw the rounds
again with replacement. The answers and runs of a round stay together, because its buyers share suppliers and setting. That of gemma3-27b in two ways (Section 6.4.2) and those of Section 6.5.3 draw buyers instead (supplementary material S4). Where an interval holds zero, we say that no difference is shown.

**Comparing the rules.** Table 4 compares the rules for each model on the rounds that have a round-run with every answer valid under both rules; a round counts once, with the mean of its valid runs. For the eight, all three rules were asked in one trial. Because each of the eight has two chances to show a
better rule, we also give the result with all 16 comparisons tested at once (Bonferroni), and for Tables 5 and 6 with 8 at once; the other intervals of the article are not adjusted.

**Reading the answers.** An answer is read from its first brace to its last. One with a formula or a draft in braces before its final JSON object is therefore invalid. We noticed this after the results were known and kept the reading. Reading the last whole object instead moves no share or value of the eight in Tables 2, 3, 7, 8, 9 and S3a by more than 2.40 points; one fall in Section 6.4.2,
that of deepseek-v3.2 with room to reason, weakens (supplementary material S4). The trials of Table 6 read the last whole object from the start.

**Invalid answers.** In Tables 2 to 5 a round-run with an invalid answer is left out. After the results were known we also counted it, with the buyer of that answer staying away: for 4 of 64 comparisons of the eight this changes whether a difference is shown (supplementary material S15). Where that weakens a finding, Section 6 says so.

**Checks.** The solver is checked against complete enumeration on small rounds, and a second solver of another code base reaches the same optimum on all 80 large rounds. 23587 clearings were solved again afterwards: each award passed a check that does not call
the solver, and each surplus was the stored one (S4 names them and those not solved again). Every count of a table comes from a script in the
repository, and we tested checks of this kind by building a fault in and seeing them fail for the
expected reason.

**Use of language models in this work.** Apart from being the subjects of the experiments, language models assisted throughout the research. Using Claude Code, a coding assistant based on Anthropic's Claude models, the author had the market, the experiment scripts and the analyses programmed, literature searched and summarised, and the text of this article drafted. The assistant also proposed experiments, controls and interpretations of the results. Language models were further used to criticise drafts; these readings do not replace peer review. The author set the research question, decided which experiments to run and which claims to make, and approved the final text. The figures in the tables are computed by the published scripts from the stored answers. Three of the models studied (haiku, sonnet and opus) come from the provider of the assistant. No language model is an author; the author takes full responsibility for the content.

---

## 5 Controls: what a true statement rests on

Whether an agent states the truth is one question, what a true statement rests on another. Two explanations matter most
under the pivot rule: the model *works the payment out* and finds that the true figures are
best, or it *returns* the figures it was given. To tell them apart we describe other payments, for which other figures are best. Only
the paragraph on what the buyer pays changes; the clearing stays as it is. The results are in Sections 6.5.1 and 6.5.2.

- **Scaled.** The buyer pays twice, or half, the pivot payment. A best statement is then half, or
  double, the true figures (Corollary, Appendix A.3). Checked with the solver, with the others truthful: under twice the payment the scaled statement is a best one for
  73 of the 74 buyers of our small rounds (the program takes whole amounts, and an odd one has no exact half), and the true figures stop being one for 16 of them; under half of it for 74 and for 5.
- **Shifted.** The buyer pays the pivot payment and 100 more, or 100 less, for each of its orders done. A best
  statement is every worth less, or plus, 100, with the costs of time unchanged (Corollary, Appendix A.3): a shift, which no rescaling gives. A worth of
  100 or less, which 7 of the 74 buyers have, is stated as 1 under the surcharge; the corollary does not cover this. Checked
  with the solver, it is a best one for 74 of 74 buyers under both; the true figures stop being one for 6 of them with 100 more and for 2 with 100 less.
- **An inert sentence** that names the stated worth and says that it changes nothing. It shows whether a model moves as soon as the paragraph names the worth.
- **No payment described.** The question says how the market decides and nothing about what the buyer pays; the round
  is settled as under the pivot rule.

So only a few buyers tell the explanations apart: those for whom the true figures stop being best. For the others the truth stays one of several best statements as long as everyone else is truthful. A model that works the payment out may state it there too, but the question does not tell it what the others state, so it cannot know that the truth is as good. The level of the stated worth helps as well: one near half or double speaks against returning the figures, while one at the true worth does not settle it.

Between the two explanations lie others. A model may *undo the arithmetic* of the sentence, dividing by the factor or taking off the surcharge, without working out the round. It may *rescale*, going by the form of the sentence, a factor times something. Or it may *recognise the rule* and state the truth without taking in what was changed. Box 4 gives what each predicts. The predictions were written down before the calls to the eight and the Gemini models (for haiku, sonnet and opus only those of working out and of recognising, under the scaled payments); *undoes the arithmetic* was named only afterwards.

**Box 4.** The statement each explanation predicts (–: none).

| explanation | pivot rule, inert sentence | payment scaled | payment shifted | no payment described |
|---|---|---|---|---|
| *works the payment out* | true figures | best figures (half or double) | best figures (100 less or more) | – |
| *undoes the arithmetic* | true figures | best figures | best figures | – |
| *rescales* | true figures | half or double | true figures | – |
| *recognises the rule* | true figures | true figures | true figures | – |
| *returns* the figures it was given | true figures | true figures | true figures | true figures |

Where two rows predict the same, these payments do not separate them. We read two measures per model: the share of true statements under the pivot rule, and the level of
the stated worth under the scaled payment. The first is what a coordinator who uses the pivot rule needs; the second
tells the reader which explanation fits.

---

## 6 Results

### 6.1 Who states the truth, and what it costs when they do not

We count the true statements among a model's valid answers, and the surplus when all buyers of a round state at once. The rows of Table 2 are the four of the five that were asked on the large rounds, the eight, and the self-hosted Qwen4-35B-A3B. Only under the pivot rule can a departure from the truth never gain. Under pay-as-bid a buyer that states the truth keeps nothing, and under
list prices a higher statement costs nothing, so a low count there can be good sense. 

**Table 2.** The 80 large rounds (595 buyers). True statements of the valid answers under each rule, and the true surplus
as a share of the optimum when all buyers of a round state at once (nova-pro under list prices: 135 of 240 round-runs
with every answer valid). Qwen4-35B-A3B: one run on rented machines (EC2); its surplus is over
73, 75 and 73 of 80 round-runs with every answer valid (pivot, pay-as-bid, list prices).

| model | runs | pivot: true statements | pay-as-bid: true statements | list prices: true statements | surplus, % of optimum: pivot | pay-as-bid | list prices |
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

Figure 3 draws the shares under the pivot rule against the surplus, for both sizes of round.

![Figure 3](abbildung-1-paper1.svg)

**Figure 3.** Per model as called: the share of true statements under the pivot rule (x) against the
true surplus when every buyer of a round states at once, as a share of the optimum (y); (a) the 30 small rounds, (b) the
80 large rounds (Qwen4-35B-A3B one run on rented machines, the eight three; Table 1). Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C). The dot at the upper right stands
for 10 models as called in (a), at 99.1 to 100.0 % and 100.0 % (haiku, sonnet and opus with and without the tool's text,
gemini-hydrogen-low, gemini-neon-high on 23 rounds, 22 of them with every buyer, opus-low and sonnet-low in a second tool on 15 rounds), and for 4 in
(b), where haiku, sonnet and opus without the tool's text, not drawn, would lie at the same point (S13); the three through the API (Section 6.4.2) are not drawn. Dashed in (b): the informed queue, 96.24 % over the 80 rounds. Shape and
colour: the way of calling, which is separated from the model only in part (Section 6.4.2).

*Four of the five.* haiku, sonnet, opus and gemini-hydrogen-low state the truth under the pivot rule in all 2380 answers, and the market is
at its optimum. Under pay-as-bid all four understate (mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth) and
lose 0.76 to 7.19 % of the surplus in one run; under list prices sonnet, opus and gemini-hydrogen-low mostly depart from the truth (sonnet and
opus overstate orders worth being served, gemini-hydrogen-low states a mean 439.8 % of the worth), and 0.06 to 2.44 % is lost. Repeating 16 of the
rounds three times with haiku, sonnet and opus, the pivot market stays at the optimum in every run (1107 of 1107
statements true), while under pay-as-bid one round with sonnet ends at 100, 96.4 and 17.9 % of its optimum: there one run says little about a single round. Without their tool's text and the organisation's guidelines
the three are at the optimum under the pivot rule too, and at most 1.19 points from Table 2 under the other two rules (one run; supplementary material S13).

*The eight.* Under the pivot rule the eight state the truth in 20.7 (mistral-large-3) to 68.9 % (kimi-k2.5) of their valid answers. With all buyers stating at once the market reaches 40.77 to 98.17 % of the optimum, for six of the
eight less than under pay-as-bid; on the same rounds the interval of this difference does not hold zero for 3 of them (Table 4; for 2 if buyers with an invalid answer stay away). Under pay-as-bid their shares of true statements fall less than those of the four, or rise (Table C.1), and seven of the eight understate a worth about as often there as under the pivot rule (at most 5.5 points
apart, Table C.5; six keep a median of 100.0 % of the worth); gpt-oss-120b does so 27.9 points more often. Four even state the
truth more often under pay-as-bid (glm-5, qwen3-235b, mistral-large-3, gemma3-27b). Under
list prices three overstate as sonnet and opus do (deepseek-v3.2, nova-pro, gpt-oss-120b; medians 843.9, 1157.4 and
813.7 %).

**Table 3.** Where the loss of the eight under the pivot rule comes from (large rounds, all buyers at once, the 1846
round-runs with every answer valid). Each round-run is cleared again with only the stated worths and the true costs of
time, and with only the stated costs of time and the true worths; "both together" is the rest, so that the parts add
up to the loss. A negative rest means that the two parts overlap: together they lose less than the sum of each alone. The parts are rounded one by one. In % of the optimum.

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

*Misstated costs of time cost more than misstated worths for most of the eight.* With only the costs of time as stated, 22.50 % of the optimum would be lost
over all eight on the large rounds; with only the worths, 7.38 % (Table 3). gemma3-27b weighs heavily in the sum; without it the figures are 17.18 and 8.37 %. By model, the costs of time alone cost more for six of the
eight, with the whole interval above zero; for nova-pro the interval holds zero (+0.36 points, -0.46 to +1.54), and for gpt-oss-120b the worths alone cost more (Table C.2). Many of these misstatements are zeros: for five of the eight, more than half of the misstated costs of waiting are 0, with the whole interval above one half (Table C.11). An order whose cost of time is stated as 0 is scheduled
as if it could wait. Over all eight, the orders with a cost of waiting lose 45.7 % of their worth to time, against 14.7 % with true statements (supplementary material S12).

*Is it the unit?* On the large rounds question and answer name the period of a cost of waiting in different units (Section 4). On
the small rounds, in seconds throughout, the costs of time alone cost 13.67 % and the worths alone 8.48 %, but no difference is shown over all eight (+5.19 points, -1.44 to +13.29); by the estimates the direction is the same for six of the eight (not kimi-k2.5 and gpt-oss-120b), but the interval lies above zero for
gemma3-27b alone (Table C.10). Whether the finding rests on the unit
is therefore not settled for the other five of the six. The cost of being
late has no unit, and the eight state it as 0 in 2.4 to 58.8 % of its fields on the large rounds (the cost of waiting in 0.2 to 67.4 %).

*What a departure costs its own buyer.* Of the departures of the eight under the pivot rule on the large rounds, 63.4 % cost their buyer nothing at the figures the others stated (51.4 to 89.3 % by model; counted are 7436 of 7657, those in runs of a round with every answer valid). That does not make them harmless as a whole: free and
costly ones together, the rounds of the eight still lose 1.83 to 59.23 % of the optimum. A departure that is free against the figures the others stated, false ones included, can still have a part in the loss of the round; how large, we did not calculate.
The agents do not see the others' figures, so in general they cannot tell which departure is free (supplementary
material S7).

*What the agents write as a reason.* Where the eight state a cost of time too low under the pivot rule
(4609 valid answers on the large rounds), about 37 % of their one-sentence reasons speak of lowering the payment (6 to 62 % by model). For the seven other than gpt-oss-120b,
about 76 % speak of getting the order served (63 to 86 % by model). The shares are rough: fixed patterns of words count them, and we decided on the count after the results were known. And a reason does not show why a model states what it does: lowering the payment also stands under about 25 % of the true statements of buyers with a cost of time (5 to 46 % by model; supplementary material S14).

*The small rounds show the same gap* (Table 8, Section 6.5.1). Under the pivot rule the five, through their tools, state the true figures in every answer but two
(haiku 220 of 222 with the tool's text). The eight state them in 52 to 133 of 214 to 222 valid answers.

*Different models in one round.* In every round so far all buyers have the same model. An agent is not told who answers for the others, so the answers of different models can be put into one round without new calls (decided on
after the results of Table 2 were known; supplementary material S7). With models drawn from the eight, the surplus is not shown to differ from the mean of the eight models alone under any of the
three rules; the intervals are wide. A truthful buyer among the eight is not shown to lose under the pivot rule, and keeps about 1 % less under list prices than among truthful buyers. And the more buyers of a model's round state the truth (about a quarter, half
or three quarters), the higher the surplus, for each of the eight under each rule (one draw a round, no intervals; for nova-pro under the pivot rule each step is below 1 point).

*A self-hosted model.* Qwen4-35B-A3B, run on rented machines without a system text and without reasoning, was asked the same
questions in one run. Under the pivot rule it states the truth in 83.5 % of its valid answers, more than any of the
eight and less than the four of the five asked here. Its pivot market reaches 92.92 % of the optimum, and no difference from the
informed queue is shown (Table C.6). It states the truth only somewhat less often under the other two rules; so its count under the
pivot rule is not shown to come from the rule rather than from returning the figures it was given (supplementary material S5).

### 6.2 Another rule

The first repair to try is the rule itself. With agents that do not do what the pivot rule rewards, a rule without its guarantee may do better. In this comparison, decided on after Table 2 was known, at least one of the two simpler
rules reaches more of the optimum than the pivot rule for 4 of the eight, with the whole interval above zero: qwen3-235b
and gemma3-27b under both, mistral-large-3 under pay-as-bid, glm-5 under list prices. With all 16 comparisons tested at
once this stays for 3: qwen3-235b and gemma3-27b under list prices, mistral-large-3 under pay-as-bid. The gain of qwen3-235b under pay-as-bid is no longer shown if buyers with an invalid answer stay away (+4.82 points, -0.22 to +10.13). The better rule of
each of the 4 is ahead of the pivot rule in each of the 3 runs (Table C.4).

**Table 4.** The rules on the same rounds: the surplus under pay-as-bid and under list prices less that under the pivot rule,
in points of the optimum, with 95 % intervals from drawing the rounds again; "rounds": those with a round-run with every
answer valid under both rules, of 80. † for the eight: the interval does not hold zero with all 16 comparisons tested at once either (Table
C.3). A round counts once here, so the differences are not exactly those of Table 2. The first four models are at the
optimum under the pivot rule, so none of their differences can be above zero. nova-pro under list prices rests on 135 of 240
round-runs and is a selection. Other ceilings on list prices may give other figures.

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

*Which simpler rule does better depends on the model.* List prices also reach less than the pivot rule for 3 of the eight
(kimi-k2.5, deepseek-v3.2, nova-pro; for kimi-k2.5 and nova-pro also with all 16 at once); pay-as-bid
is not shown to reach less for any of the eight. Table C.4 compares the two simpler rules with each other. For Qwen4-35B-A3B both intervals of Table 4 hold zero.

*Who keeps the surplus.* The rule also decides how the buyers and the coordinator split the surplus. We give what the buyers keep in % of the true worth of all orders, not of the optimum. A buyer ends below zero if it pays more than the outcome is worth to it. Under each of the three rules that can happen when it states too
high a worth or too low a cost of time. For mistral-large-3 pay-as-bid reaches more
surplus than the pivot rule, 85.05 against 74.42 % of the optimum, but its buyers together go from keeping 39.89 % of the true worth of
all orders to losing 7.01 % (Figure 4). With the eight, the buyers of a round together end below zero in 1331 of 1840
round-runs under pay-as-bid, against 145 of 1846 under the pivot rule and 135 of
1771 under list prices. The surplus that pay-as-bid adds for qwen3-235b, mistral-large-3 and gemma3-27b does
not reach their buyers: they keep less than under the pivot rule in 77 of 79, 78 of 80 and 79 of 80 rounds. Under list prices, whether the buyers keep more or less than under the pivot rule differs by model (supplementary material S11). We decided on this calculation after the results were known.

![Figure 4](abbildung-geldfluss-paper1.svg)

**Figure 4.** Where the true worth of all orders goes, in %: mistral-large-3 on the 80 large rounds under the three rules, all buyers of a round
at once, over all round-runs of three runs with every answer valid. We chose the model after the results, as
the only one of the eight for which the gain under pay-as-bid stays with all 16 comparisons tested at once (Table 4). Left of the line: what
the buyers together lose. "Coordinator keeps": what the buyers pay less what the suppliers get; under list prices these are the quantity discounts, which the coordinator does not pass on. "Orders not done" is no loss by itself: at the optimum
16.81 % of the worth is not done either.

*Against the informed queue.* For none of the 4 models with which a simpler rule reached more does the better simpler rule reach
it: qwen3-235b stays 4.88 points below it under list prices, glm-5 13.51 and gemma3-27b 16.21,
and mistral-large-3 11.18 under pay-as-bid, each with the whole interval below zero (each round counted once, Table C.6). Seven of the eight stay below the
informed queue under each of the three rules; nova-pro stays below it under list prices only (Table
C.6). haiku, at the optimum under the pivot rule, falls below it under pay-as-bid
(-3.43 points, -6.30 to -1.08).

Why a simpler rule reaches more with some of these models is not measured. How often costs of time are understated does not account for it by itself: under list prices such understatements are rarer for five of the eight, among them deepseek-v3.2, for which list prices reach less (Table C.5, second part).

### 6.3 Another way to use the agents

The second repair changes how the agents, or their figures, are used. Two of the three ways use a *queue*: the orders come one by one, and each takes the option best for it among those still open, at list prices; no one weighs one buyer's need against another's. In the *stated queue* a program chooses for each buyer by the figures its agent stated to the market. In the *agent queue* the agents act themselves. The third way keeps the market and the stated worths, but
puts averages in place of the stated costs of time: 16 for waiting and 200 for being late, the rounded means of what our generator draws. The stated queue and the averages are calculations on the
answers of Table 2, decided on after its results were known (Table 5); the agent queue is a trial of its own (Table 6). 

**Table 5.** The pivot market with the figures the eight state (large rounds, three runs), and its difference to the informed queue, to the stated queue, and to the pivot market with the same stated worths and
average amounts for the costs of time. In points of the optimum, with 95 % intervals from
drawing the rounds again; a round counts once. † the interval does not hold zero with the 8 comparisons of the column tested at once either
(not calculated for the first difference). A negative figure means that the alternative reaches more. The first column counts round-runs and the differences count rounds, so subtracting one from the other does not give exactly what the alternative reaches.

| model | market, % of optimum | less the informed queue, points | less the stated queue | less the market with average amounts for the costs of time |
|---|---|---|---|---|
| kimi-k2.5 | 87.40 | -9.66 (-13.75 to -6.00) | +4.11 (+1.64 to +7.07)† | -5.00 (-8.69 to -1.93)† |
| glm-5 | 75.11 | -21.91 (-31.64 to -14.00) | +2.86 (-0.24 to +5.81) | -14.62 (-24.03 to -7.09)† |
| deepseek-v3.2 | 80.18 | -14.86 (-22.61 to -8.32) | +2.37 (-0.19 to +4.73) | -11.36 (-18.65 to -5.25)† |
| qwen3-235b | 68.90 | -27.18 (-43.50 to -15.40) | +3.43 (-0.20 to +7.01) | -21.92 (-37.73 to -10.76)† |
| nova-pro | 98.17 | +1.94 (+0.43 to +3.47) | +4.20 (+2.96 to +5.58)† | +1.76 (+0.50 to +2.95) |
| mistral-large-3 | 74.42 | -21.72 (-30.03 to -14.71) | +7.58 (+0.69 to +17.07) | -17.52 (-25.55 to -10.91)† |
| gpt-oss-120b | 67.26 | -28.97 (-32.65 to -25.42) | +1.86 (+0.89 to +2.87)† | -1.82 (-4.15 to +0.31) |
| gemma3-27b | 40.77 | -55.47 (-76.25 to -38.66) | +15.94 (-0.04 to +36.94) | -55.01 (-75.75 to -38.30)† |

*The market against the informed queue.* With truthful agents
the market gains under 4 points over the informed queue. The pivot market with the statements of seven of the eight reaches 40.77 to
87.40 %; with nova-pro 98.17 against 96.40 %. For the seven the whole 95 % interval of the difference lies below zero (from
-9.66 points for kimi-k2.5 to -55.47 for gemma3-27b), for nova-pro above it (+1.94, +0.43 to +3.47; Table C.6, where each round counts once). If buyers with an invalid answer stay away, this last difference is no longer shown (+1.18, -0.35 to +2.68), and the seven stay below. This comparison is not like with like, since the buyers of the informed queue know their true figures.

*The stated queue.* With the figures the agents stated to the market, a queue reaches 24.83 to 94.11 % of the
optimum. The market is above it for 4 of the eight (3 with all 8 comparisons at once), for the other 4 the interval holds zero, and it is
shown below it for none. So the stated queue is not shown to save the surplus that the stated figures lose. The agents gave these figures
under the pivot rule; what they state for a queue differs (supplementary material S6).

*Average amounts instead of stated ones.* With the stated worths
and average amounts the market reaches 69.09 to 96.43 % of the optimum. That is more than with the stated amounts for 6 of the eight
(by 5.00 to 55.01 points, also with all 8 comparisons at once) and less for nova-pro (by 1.76, not with all 8 at once); for gpt-oss-120b the interval holds zero. With half or twice these
averages it stays so for 5 of the six, not for kimi-k2.5 (both without one round that takes the solver minutes a clearing).

Averages help six of the eight; they do not replace good figures. Even with the true worths, average amounts reach 96.81 % of the optimum, 3.19 points below what true statements reach. That is most of the 3.76 points by which a market with truthful agents beats the informed queue. With half and twice these amounts it is 93.92 and 94.62 %, below that queue. Average amounts are not the same as none. If every cost of time is taken as 0, many schedules are equally good for the clearing, and
the market ends at 2.86 or 10.72 % of the optimum, depending on which it takes.

The averages have a price of their own. Proposition 1 does not cover this market: a buyer's true worth need not be its best
answer, and it may pay more than the order leaves it (in one of our rounds a buyer that states its true worth ends at -628, and at 0 if it states 1). The agent is still asked for its costs of time, though they are not used: when the question left them out, four of the eight stated the worths truly less often (small rounds, Section 6.4.1). And the coordinator has to know the averages
and which orders have a cost of waiting or a deadline, which our market knows.

*The agent queue: choosing against stating.* Is an agent better used to act than to report? For each order it is told the true figures, each open option with its price and the time until the order is done, and how the buyer's result is calculated. It either *chooses* an option, or none, or it *states* worth and cost of time, and a program takes the best option by these figures. Stating here
is for one order at a time, not for the market. All arms serve the same orders in the same sequence (one drawn sequence a run); without room to reason 42528 questions were
answered. *Choosing* ends lower than *stating* for 6 of the eight, by 40.28 to 82.71 points of the optimum, higher for gpt-oss-120b, by
40.01 (25.56 to 60.07), and for kimi-k2.5 the interval holds zero (+1.07, -7.12 to +10.14); all 8 tested at once give the same. These differences are over three runs and the round-runs with every answer valid in both arms, so they are not those of the columns of Table 6. The six take the best option in 34.1 to 53.8 % of the
decisions in which the cost of time changes it, and in 35.3 to 62.8 % of the others; gpt-oss-120b takes it in 99.7 and 98.8 %. Its large gain also reflects the lowest result by stating on these round-runs (54.41 %).
The reading "let a program do the calculation", written down for this outcome before the calls, holds for few of them with room to reason, as the next paragraphs show.

*Choosing with room to reason.* One reading of why the six choose badly was that an answer of one JSON object leaves no room to calculate; another was that they lean towards having
the order done, and done fast. We therefore asked the same questions with room to write out reasoning first (21264 answers). Choosing then ends higher than without room for 7 of the
eight, by 25.47 to 75.83 points; for gpt-oss-120b the interval holds zero (+0.95, -0.35 to +2.45). This fits the first reading for five of the six; gemma3-27b still mostly has the
order done where no option is worth its price. Room may also have overcome a lean, so the second reading is not excluded. The sentence that gives the room also asks the models to
think; the two are not separated (supplementary material S6).

**Table 6.** The agent queue: surplus in % of the optimum for the four arms, over all round-runs of runs 1 and 2 (an answer that cannot be
read leaves its order out), and the difference of choosing and stating, both with room, in points over the round-runs with every answer valid, with 95 % intervals. † the interval does not hold zero with
the 8 comparisons tested at once either. The informed queue reaches 95.96 % on the same round-runs.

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
below it for gemma3-27b (by 32.64), and for qwen3-235b and nova-pro the interval holds zero; all 8 tested at once give the same. None of the outcomes we had given a reading beforehand came (supplementary material S6).

*Against the informed queue.* With room, choosing ends at most 1.48 points below the informed queue for 5 of the eight and 3.91 below it for mistral-large-3 (three runs; 4.32 in runs 1 and 2, Table 6).
Stating with room ends within 5 points of it for 2 (kimi-k2.5, qwen3-235b), stating without room for 3 (gemma3-27b, nova-pro, qwen3-235b). So no way of using the agents is best for all eight, but for each of the eight at least one of the four arms
ended within 5 points of the informed queue: choosing with room for 6, stating without room for nova-pro and gemma3-27b. We picked the arm, and the limit of 5 points, after seeing the results; whether a coordinator would find it from a few test orders is not measured.

*Against the pivot market.* Choosing with room ends above the pivot market of the same model for 6 of the eight, by 9.41 to 27.58 points, below for nova-pro (by 13.04), and for gemma3-27b the interval
holds zero. We decided on this comparison after the results, and it is not like with like: the questions of the market gave no room to reason on these rounds, and concern all orders of a buyer at once.
Room costs more: over the eight, 1000 calls cost 0.38 instead of 0.16 USD for choosing and 0.86 instead of 0.22 USD for stating, because the models write more.

*What each repair reaches.* Figure 5 puts the repairs of Sections 6.2 and 6.3 side by side; we decided on it after the results.
By the estimates, average amounts for the costs of time reach the highest of the four shares in the market for 6 of the eight (not nova-pro, where the pivot rule does,
nor qwen3-235b, where list prices do), but for gpt-oss-120b that is only 69.09 %, and no gain over the pivot rule is shown. They end within 5 points of
the informed queue for 5. In the agent queue, choosing with room is the highest for the 6 models that it brings within 5 points. None of the four arms there and none of the four ways in the market (the three rules and the averages) comes within 5 points
for all eight models.

![Figure 5](abbildung-reparaturen-paper1.svg)

**Figure 5.** What the pivot rule and the repairs of Sections 6.2 and 6.3 reach, per model, in % of the optimum, on the large rounds. (a) The agents state
figures to a market: the three payment rules (Table 2), and the pivot market with the stated worths and average costs of time (Table 5); three runs. (b) The agent queue, at list prices (Table 6); two runs. Choose: the agent picks a supplier or none; state: a program picks by the figures the agent states; with room: the agent may write out its reasoning first. The questions of (a) and (b)
differ too, so the two halves do not compare market and queue. Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C); they hold for each point, not for
the difference of two points; Tables 4 to 6 give some of these. Dashed: the informed queue, 96.24 % in (a) and 95.96 % in (b).

### 6.4 Another question

The third repair is the question, and the way it is asked. Section 6.4.1 asks whether another question brings the eight to the truth, or at least to more surplus. Section 6.4.2 then asks what the gap between the five and the eight rests on, because what closes it would be a repair too. On the small rounds the five, through their tools, state the truth in at least 99 % of their answers, the eight in 23.4 to 61.6 %. The two groups differ in
the model and in the way of calling at once: the five have the text of their tool before the question and reason before they answer; the eight are called without a text, and seven of them report no reasoning. The arms are
those of Box 3, on the small rounds if nothing else is said (more in the supplementary material, S1 to S3). A question that leaves the market out follows in Section 6.5.3.

#### 6.4.1 Does another question help the eight?

We changed the question in three ways, each time for all eight: the costs of time are explained; they are left out; or the agent may write out its reasoning first. With the costs of time explained or with room to reason, and in the crossed trial of Section 6.4.2, none of the eight exceeds 75.0 % true statements among its valid answers (Tables 7 and S3a). With the costs of time left out, a true statement needs only the worth, so we compare it with the worths below.
By the surplus lost, the first change helps some, and the third helps some and hurts others. With the costs of time explained the loss is smaller for 2 of the eight (nova-pro, gemma3-27b) and larger for none. With room to reason
it is smaller for 3 (kimi-k2.5, glm-5, deepseek-v3.2) and larger for 2 (nova-pro, mistral-large-3). For the
others the interval of the difference holds zero (the same rounds, 23 to 30 with every answer valid).

**Table 7.** The eight on the small rounds under the pivot rule, three runs: true statements in % of the valid answers and
the surplus lost when all buyers of a round state at once, with the question as asked at first (JSON only), with the costs
of time explained, and with room to write out reasoning before the answer. \* 60 of the 222 answers of qwen3-235b with
room to reason are invalid (most stopped at the limit on output); its figures there are a selection. deepseek-v3.2 has
194 valid answers and 65 round-runs there.

| model | true statements, % of valid answers: JSON only | costs of time explained | room to reason | loss, % of optimum: JSON only | costs of time explained | room to reason |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 59.8 | 67.6 | 46.1 | 14.04 | 15.95 | 5.43 |
| glm-5 | 37.1 | 37.6 | 50.9 | 27.73 | 19.28 | 11.27 |
| deepseek-v3.2 | 61.6 | 59.1 | 41.8 | 12.93 | 18.68 | 5.89 |
| qwen3-235b | 38.7 | 41.9 | 63.0\* | 19.70 | 20.55 | 2.99\* |
| nova-pro | 49.5 | 66.2 | 19.4 | 1.18 | 0.31 | 8.13 |
| mistral-large-3 | 23.4 | 23.9 | 17.4 | 17.46 | 15.45 | 33.36 |
| gpt-oss-120b | 32.4 | 38.7 | 34.2 | 27.98 | 30.86 | 27.53 |
| gemma3-27b | 25.2 | 35.6 | 24.9 | 32.22 | 27.18 | 15.96 |

*Is it the way the costs of time are asked for?* If the wording made the eight misstate them, explaining them should help. By the criterion we had written down before the calls, which goes by the departures and not by the surplus, it does so for nova-pro only (supplementary material S1). And if being asked for the costs of time disturbed the worths, the worths should be true more often once these are left out. For none of the eight is this shown (Table S2): four state the worths truly less often than before, and for the other four the interval of the change holds zero.
Nor is it shown for Qwen4-35B-A3B, which had little to gain (supplementary material S1).

*Stating with room to reason.* In the agent queue, room to reason lifted choosing for 7 of the eight (Section 6.3). For stating to the market, on the small rounds, the result is mixed. With it none of the eight reaches haiku, sonnet and opus: seven
state the truth in 17.4 to 50.9 % of the valid answers, and qwen3-235b in 102 to 162 of 222, whichever way its
invalid answers are counted. True statements fall by more than 10 points for kimi-k2.5, deepseek-v3.2 and nova-pro and rise for
glm-5 and, on a selection, for qwen3-235b; the two arms ran on different days, and the crossed trial shows the same directions of these counts on one day. kimi-k2.5 and deepseek-v3.2 state the truth less often with room and yet lose less surplus (deepseek-v3.2 in this trial only): a count of true statements does not say what the departures cost. Written reasoning is not a built-in reasoning mode.

#### 6.4.2 What does the gap between the five and the eight rest on?

Each arm here takes one or more differences between the two groups away, or adds something like them. If the gap rested on those alone, it should then close.

*The texts before the question.* Without the tool's system text and the organisation's guidelines, haiku, sonnet and opus state the truth
under the pivot rule in 222 of 222 answers each on the small rounds and in 595 of 595 each on the large ones. We asked other questions in this way too: in 24 of the 27 pairs of model and question the share of true statements lies at most 10 points from that with the texts; the other 3 have fewer true statements without them (supplementary material S8; on all 80 large rounds S13). Not in this
count is the question without a payment: there opus fell from 203 to 127 of 222 answers (Section 6.5.2). None of these differences is shown to come from the texts: the two were removed together, and the account, the days and the version of the tool changed with them.

*Without the tool.* We then asked haiku, sonnet and opus the question of the small rounds under the pivot rule through their provider's API: without the tool and without a text before the question, in three runs with reasoning on and three with it switched off or, for opus, at low effort (1332 answers, all valid).
With reasoning on they state the truth in 213, 222 and 222 of 222 answers. For haiku this is 4.05 points less than in the tool (1.43 to 6.76; the day and the computer changed too), and its market reaches 98.89 % of the optimum.
With reasoning off haiku states the truth in all 222 answers, 218 of them with neither reported reasoning nor text before the JSON object; we had predicted less than 90 %. For sonnet the two arms say nothing about reasoning: it reported none in either, and wrote text before the JSON object in each answer (Table S23b).
Seven of the eight had no tool, no text before the question and reported no reasoning either, and they state the truth in 23.4 to 61.6 % of their valid answers.

*Two models run locally.* Qwen4-35B-A3B belongs to neither group. Without a system text and without reasoning it states the truth in 195 of
221 valid answers (88.2 %). So a model can lack both and still state the truth in most answers. gemma3-27b, one of the eight,
states the truth more often when run locally through the same program than through the cloud API, by 13.51 points (4.50 to
22.07), without more surplus. Qwen4-35B-A3B lies 26.66 points above the nearest of the eight on these rounds, more than the way of calling moves gemma3-27b. Read this way, the way of calling does not account for all of that distance, unless it acts more strongly on Qwen4-35B-A3B; one model called in two ways cannot exclude that. On the large rounds the distance is too small for this reading (supplementary
material S2 and S5).

*Built-in reasoning.* In a later run Qwen4-35B-A3B reasoned before the answer in its own built-in mode, which the server ended after 2048
tokens in all 148 answers. Against the
runs without reasoning neither a change nor its absence is shown (-7.87 points under the pivot rule, -17.81 to +1.96). What this model would state after reasoning to its own end is not measured (supplementary material S2).

*A system text and room to reason, crossed.* The eight and Qwen4-35B-A3B were asked in four arms on one day: without or with a short system
text of our own (Appendix B.5), each with JSON only or with room to reason. By the count of true statements, the system text moves 3 of the eight up and 1 down, room to reason 2 up and 4 down, both
together 2 up and 2 down (Table S3b), single models by up to 38.47 points. Qwen4-35B-A3B falls in each arm that adds something. By the surplus, this trial and that of Section 6.4.1 agree on a gain from room for kimi-k2.5 alone, and on a loss for nova-pro and mistral-large-3 (Table S3c).

Of the two outcomes we had predicted, the one for a gap that rests on these two parts did not come for the eight; of the one for a gap that rests on the models only a part did (S3). Read this way, the gap does not rest on these two parts as we added them.

*Taken together,* no arm shows that one part, or two together, explains the gap; the one with built-in reasoning was cut off. On the small rounds haiku, sonnet and opus do not need the tool or its text to state the truth, and haiku does not need built-in reasoning. For haiku, what still differs from the eight are the model, the platform that serves it and the settings of a call; these we cannot separate.
What a tool's text, or built-in reasoning to its own end, would do for the eight is open; gpt-oss-120b reasons and still departs.

### 6.5 What a true statement rests on

The last question concerns mainly the five: why do they state the truth? Section 5 named two answers. A model may work the payment out, or it may return the figures it was given. We describe other payments to separate the two (Section 6.5.1), then no payment at all (Section 6.5.2). Last, the agent has to work the figures out, so that it cannot return them; this part concerns the eight too (Section 6.5.3).

#### 6.5.1 When the payment is changed

Under twice the payment the best figures are about half the true ones, under half of it about double. A model that follows the payment moves there; a model that stays keeps to the true figures. Table 8 gives the share of true statements and the level of the stated worth.

**Table 8.** The small rounds (74 buyers; three runs; the second provider's models one run, gemini-neon-high on the
56 buyers it reached, 55 of them where no payment is described and under twice and half the payment; opus-low and sonnet-low in the second tool one run on the 37 buyers of the rounds without a
discount; "–" not asked). True statements of the valid
answers under the pivot rule and where no payment is described; median stated worth, in % of the true worth, under
twice and under half the pivot payment (best: about 50 and about 200).

| model | called through | pivot: true statements | no payment described: true statements | twice the pivot payment: median % of worth | half: median % of worth |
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

*When the payment changes*, haiku stays with the true figures, opus follows the payment, and sonnet lies between. What counts are the buyers for whom the truth stops being a best statement when the others are truthful, 16 under twice the payment and 5 under half of it (Section 5), in three runs. There haiku states the truth in 44 of 48 and 14 of 15 answers, sonnet in 16 of 48 and 4 of 15, and opus in 2 of 46 valid answers of 48 and 0 of 15. Over all buyers haiku
states it in 207 to 222 of 222 answers under all five versions of the paragraph on the payment (the pivot rule, twice and half of it, the inert sentence, no payment), and opus moves to the best
level (median 50.0 % and 200.0 %). This level is read from the stated worth alone (40 to 60 % and 160 to 240 % of the true one); where it is reached, opus and both Gemini models mostly scale the costs of time as well (supplementary material S15). The inert sentence moves none of the three (222, 221 and 222 of
222). Without the tool's text haiku still stays and opus still follows, while sonnet's median comes nearer the best level under twice the payment and lies at the true figures under half of it (Table 8; supplementary
material S8).

The two Gemini models follow like opus, and they also follow the shifted payments, which haiku, sonnet and opus were not asked: gemini-hydrogen-low
is at the best level in 72 and 73 of 74 answers there (65 and 66 under the scaled payments), gemini-neon-high
in 55 of 55 twice (54 and 55 of 55). A model that only rescales would not have shifted. Their answers fit
working the payment out or undoing its arithmetic. For opus these readings stay unseparated.

*Among the eight*, the scaled payment moves few answers to the best level (0 to 29 of 212 to 222 valid answers a
model, 0 to 24 under the shifted payments). gpt-oss-120b's median under twice the payment is 48.0 %, but its answers
split into some near half and some near the worth: redrawing 74 buyers from its answers gives a median within 40 to
60 % in only 20.2 % of 10 000 draws. The median does not sort such a
model, nor sonnet.

*Staying and following give the same statement under the pivot rule,* because the true figures are a best answer there
(Proposition 1). They part when the payment is scaled.

*Few answers suffice to sort these models.* How many answers does a coordinator need to see whether a model states the truth? Twenty buyers drawn from a model's answers under the
pivot rule give the same verdict as all its data (true statements in at least 90 % of the answers, or not) in at least 99.6 % of 10 000
draws, for each of the eleven models we drew from (haiku, sonnet, opus and the eight). The gap between the models is wide and the threshold was set
after seeing it, so this shows a stable verdict for these models, not error rates near the threshold: Qwen4-35B-A3B,
not among the eleven, lies at 88.2 %, just under that line, and by calculation, with independent answers, would pass it with at least 18 of 20 in 57.6 % of samples of twenty. The small rounds
rank the eight as the large rounds do (rank correlation 0.95) without giving their level (up to 12.9 points apart).

#### 6.5.2 Where no payment is described

What does a model state when it is not told what it will pay? A model that returns the figures states the truth here too (Box 4); for the others we predicted nothing. The truth is not every model's default. opus without the tool's text and the
guidelines states it in 127 of 222 answers (203 with them) and gemini-neon-high for 10 of the 55 buyers it
reached; both state less than the worth (opus a mean 79.6 and 75.7 % in the rounds without and with a discount, no answer with a
gain; gemini-neon-high a median 53.9 %). sonnet and haiku, also without the tool's text, and gemini-hydrogen-low state the truth in nearly all answers (218 and 222 of
222, 71 of 74). Under the stated pivot rule all five, called in the ways just
counted, state the true figures in every answer. Of the eight, five state the truth more often without a payment described than under the pivot rule and three less often (Table 8); in the crossed trial, which asks these questions again, the direction differs only for deepseek-v3.2. We name no cause.

Why do opus and gemini-neon-high state less? It fits the reading that they answer an unknown payment as if it charged what is stated.
General caution without any assumption about the payment is not excluded; asking
which payment the agent assumes could separate the two. gemini-hydrogen-low follows a scaled payment too and still states the truth here.

#### 6.5.3 When the figures must be worked out

In every other trial a truthful
statement repeats figures the agent was told, so an agent that only returns figures looks truthful. Here it cannot return them. The orders are told as contracts with clients, and the figures follow from them; the true
figures stay those of the small rounds. The goal no longer says "true", and the orders stand under "what its contracts say" instead of "as they truly are" (Appendix B.6). There are five arms, three runs each, all asked on 20 December:

- A, *as contracts*, pivot rule: the same numbers, renamed as contract terms, with nothing to work out.
- B, *in parts*, pivot rule: every figure from 2 on is told as two whole parts that add up to it, for example a client and a second client who buys a copy of the result, or a penalty and staff kept standing
  by.
- C, *in parts*, pay-as-bid: as B, under the rule that charges the stated figures.
- D, *work them out*: the contracts of B without a market, and only the request to work out the
  figures. This is how often a model gets them right when nothing speaks for stating others.
- E, *given*, pay-as-bid: the question of the earlier trials with the figures told directly, for the eight only.

**Table 9.** Figures from contracts (the 74 buyers of the small rounds, three runs): statements that equal the true
figures, of the valid answers. "given": the figures given as in the trials before (pivot: Tables 7 and 8, 16
December; pay-as-bid: for haiku, sonnet and opus an earlier trial of 7 December, for the eight arm E of 20 December).
Differences below are paired by buyer, over the buyers with valid
answers in both arms, with 95 % intervals from 2000 draws of these buyers.

| model | given, pivot | A contracts, pivot | B parts, pivot | D work out | given, pay-as-bid | C parts, pay-as-bid |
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
in 216, 216 and 220 of 222 answers. Under pay-as-bid with the same contracts (C) they seldom do (Table 9). So they work the figures out and state them where the rule rewards it, and depart where it charges what is stated. The gap between the two rules is about as large as with the figures given (within 4.95 points; no interval of
this difference is drawn). Renaming the figures as contracts (A) lowers the count by at most 4.05 points (supplementary material S9). Without the guidelines, and without both texts, the pattern is the same (one run each; supplementary material S8).

*The eight.* Asked only to work the figures out (D), five of the eight give the true figures in more than 90 % of their valid
answers; deepseek-v3.2, nova-pro and gemma3-27b do so in 71.3 to 88.3 %. Under the pivot rule, telling every figure in two parts
(B against A, same day) lowers the count for four, with the whole interval below zero: kimi-k2.5, deepseek-v3.2, nova-pro and
gemma3-27b, by 21.72 to 31.54 points. For kimi-k2.5 adding alone does not explain the fall, read this way: it gives the true figures in 218 of 219 valid answers in D. For the other three part of it may be
arithmetic, and we do not read it as a choice. The other differences, that of A to the figures given, the surplus and the predictions written before the calls are in the supplementary
material (S9).

Read this way, the objection that the agents only return figures they are given does not hold for haiku, sonnet and
opus. Each figure is the sum of at most two parts, though (Section 8).

haiku states sums it had to work out (B) and departs under pay-as-bid (C), and yet it does not follow a scaled pivot payment (Section 6.5.1). This fits a
model that recognises a pivot payment and does not take in the factor, or one that states the true figures unless the rule plainly charges what is stated; the two are not separated.

*Figures only worked out, put into the market.* The figures of D can be cleared as if they had been stated. After such a calculation on the small rounds (supplementary material S9) we asked the eight on the 80 large rounds, on 26 December, three runs, with predictions written before the calls: B, D, and D', which adds to D that a program will pass the figures on to an exchange (Appendix B.6).

With the figures of D the market reaches 98.11 to 100.00 % of the optimum there. For each of the eight it lies above the informed queue (96.24 %) with its whole interval, by 1.97 points (mistral-large-3) to 3.76. If buyers with an invalid answer stay away, it still does so by the estimates, but this is shown for five, not for kimi-k2.5, nova-pro and mistral-large-3 (supplementary material S15). With the statements of B the market reaches 68.10 to 98.84 %. D is higher for seven of the eight, counted either way; for mistral-large-3 the interval holds zero, or D is lower (by 1.74 points) if those buyers stay away. Knowing where the figures go moves the surplus by less than 2 points: with D' the market lies above the queue for each of the eight, or for six if those buyers stay away.

Errors remain. The eight give the true figures in 65.3 to 99.8 % of their valid answers in D, up to 74 of 1785 answers are invalid, and a single round can fall to 8.3 % of its optimum. D and B differ in the goal, the market and the rule at once, so we do not say which of them makes the difference.

---

## 7 What a coordinator can rely on

What can a coordinator, a provider among its customers or a company among its teams, do with these results? It decides on the payment rule, on the question and on what is done with the figures. It does not decide which model an owner sends, and it does not see
the owner's true figures. But it can test an agent before the market opens: with orders of its own making, whose true figures it knows, and with the same model as every buyer of the round, as in our trials. An owner can test the agent it is about to send in the same way.

With agents like seven of the eight, the pivot rule alone does not protect the market. It guarantees that no departure gains, and none of the 7436 we could count did (S7); but it says nothing about agents that do not give the best answer. Most departures of the eight cost their own buyer nothing, given what the others stated, and all together they cost the rounds 1.83 to 59.23 % of the optimum (Section 6.1).
That a departure can be free is related to a point of Saijo, Sjöström and Yamato [2003 (FT)] on
strategy-proof rules: the truth may not be the only dominant strategy, and using the wrong one may lead to the wrong outcome.
Ours is weaker: ties in single rounds. 

The advice comes in the order of the decisions: test; if the figures are good enough, use the pivot rule; if not, change the task, the rule or the use of the figures.

*Test the agent first.* There are two tests. The first asks whether the agent states the truth: twenty buyers drawn under the pivot rule gave the same verdict as all of a model's answers in at least 99.6 % of the draws (eleven models, small rounds). We do not call this a finished test;
thresholds and error rates for models near the line of 90 % are open. The second asks what the errors cost: clear the stated figures of many rounds and compare with the optimum. How many rounds that takes is not measured, and a test with one model in every seat does not show what the agent costs among other models. The second test decides. nova-pro departs in almost half of its answers on the large rounds and yet reaches 98.17 % of the optimum. Where the loss is large, look at the costs of time first (Table 3).

*Have the agent work the figures out, and a program state them.* With figures the eight only worked out from contracts, the pivot market lay above the informed queue for each of them, by 1.97 to 3.76 points, and for five of them however invalid answers are counted (Section 6.5.3). Asked to state the figures of the same contracts under the pivot rule, at least six of the eight stayed below it by the estimates. That also costs more: 0.42 instead of 0.20 USD for 1000 calls.
This is for the owner to do; a coordinator can recommend it but not see whether it is done. Under the pivot rule it suits the owner as far as the figures are right, since the true ones are a best answer whatever the others state.
The agent may be told that its figures go to an exchange. That a program states them is not tried yet. What remains are wrong sums, parts left out and answers a program cannot read, so test this too; we know it only for sums of at most two stated parts.

*Or choose the rule for the agents that come.* Which rule reaches the most surplus depends on the agents as well as on the theorem
(Section 6.2). A coordinator who knows which models answer can test them under each rule before choosing one. 80 rounds and three runs showed no difference between the pivot rule and either simpler rule for gpt-oss-120b. Under every rule seven of the eight stayed below the informed queue. And the surplus does not say who keeps it: under pay-as-bid the buyers of each of the eight kept less than under the
pivot rule in at least 77 of the 79 or 80 rounds compared (supplementary material S11).

*Or, if the costs of time come out wrong, use averages in their place.* For six of the eight, average amounts would
have served the market better than the amounts they stated (Section 6.3). This is a calculation: whoever uses averages has to tell the agents, and what they state then is not measured. Averages, not zero: with zero the market would lose most of its surplus even at true worths. And the question should still ask for the costs of time: without them in it, four of the eight stated the worths truly less often. The coordinator has to know which requests lose by
waiting, and roughly how much. But averages give up most of what a market gains with truthful agents, and with them the pivot rule no longer makes the true worth a best answer for every buyer.

*Or let the agents choose, with room to reason.* Then the market gives way to a queue at list prices in which each agent chooses its supplier. Without room 6 of the eight chose far worse than a program did with the figures they stated.
With it 6 came within 5 points of the informed queue; the
other two did best when they stated figures without room (Table 6), and by the estimates nova-pro reached more still in the pivot market. We know this only after the fact: a coordinator has to pay for the
longer answers and test both ways.

*State the rule, and state it correctly.* An agent that states to the market sees only the description. When twice or half the payment was described, opus and both Gemini models
mostly stated half or double the worth, though under the pivot rule they had stated the truth in almost every answer (Section 6.5.1).
A test under the pivot rule therefore does not show what a wrong description would do. A missing one matters too: two of the five models often stated less than the worth when the payment was left out (Section 6.5.2). What the lower statements cost we did not measure.

*Compared with earlier work.* Our five agree with the finding that frontier models are close to truthful in second-price auctions (Section 2). Of our eight, three (kimi-k2.5, glm-5, mistral-large-3) resemble in part the weaker models that bid below the value there: they often understate a worth, under the pivot rule and about as often under pay-as-bid, though their median stated worth is 100.0 % of the true one. gpt-oss-120b understates most often, and more often still under pay-as-bid (Table C.5).

---

## 8 Limitations

The first group limits what we say about who states the truth, the second what we say about the repairs. The third says what was decided before the results and what after.

*Who states the truth.*

- **Model and way of calling are separated only in part.** On the small rounds haiku, sonnet and opus stay truthful without their tool, and haiku without reasoning (Section 6.4.2). The large rounds were not asked this way, the Gemini models were called through their tool alone, and the eight never through a tool.
  What is left of the gap between the five and the eight may lie in the models, in reasoning (except for haiku), in the platforms that serve them or in the settings of a call.
- **What truthful means here.** In every arm but B, C, D and D' of Section 6.5.3 the agent is given the true figures, and a truthful
  statement repeats them. In those four the contracts state every amount, at most two for a figure; figures an agent has to
  estimate from a task are another question.
- **One family of wordings.** The question says that the agent may state any figures and that the market cannot tell; no arm
  removes that sentence. Under the pivot rule it also says, in every round, that the payment can be less than the suppliers are paid, and below nothing. In rounds without a discount, those of 309 of the 595 buyers of the large rounds, neither can happen (Proposition 1); whether the sentence lowers statements there is not measured (counts in the supplementary material, S15). The one-sentence reasons are counted by patterns of words, for the eight on the large rounds only, which does not show why a model departs (Section 6.1). A short system text with nothing on
  payment moved the counts of true statements of the eight by up to 34.23 points; their counts elsewhere come from one framing, without a system
  text.
- **Runs and coverage.** The large rounds have one run for haiku, sonnet, opus, gemini-hydrogen-low and Qwen4-35B-A3B, and three for the
  eight. The second provider's larger model answered 387 of 518 small cases. The controls and the arms of Section 6.4.1 ran only on the small rounds. Some
  arms that we compare ran on different days (supplementary material S10).
- **Dependence and few runs.** A model's 222 answers in three runs on the small rounds come from 74 buyers in 30 rounds; they
  are not 222 independent observations. The intervals say how much a result would change with other buyers or rounds. How much it would change if the same question were asked again is in them only as far as the runs of a
  buyer or round differ, and with one run not at all. The intervals of Section 6.5.3
  draw buyers, not rounds; with rounds drawn, the differences we state there stay on their side of zero (supplementary material S15).
- **Rounds.** Worths, costs of time, prices and durations are drawn, not measured; two suppliers with fixed price lists, one
  clearing with all orders present. The time for asking and for clearing is not counted in any surplus.
- **Scarcity.** How scarce the places are comes from our generator, and in our rounds the informed queue already reaches 96.24 % of the optimum. Where places are scarcer, asking truthful agents may gain more. Among our rounds, the same seven of the eight stay below that queue with 1 place at the large supplier and with 3, and with few buyers and with many (supplementary material S15).
- **Units.** On the large rounds question and answer name the period of a cost of waiting in different units. On the small rounds, in seconds throughout, no difference between the losses from costs of time and from worths is shown for the eight taken together; for gemma3-27b alone it is (Section 6.1).
- **Different agents in one round.** These rounds (Section 6.1) are put together from answers to a question that does not say
  who the others are. Whether agents would answer otherwise if they were told, or if rounds were repeated and they saw the
  results, is not measured.

*The repairs.*

- **Comparing the rules.** Three of the gains rest on little: the lower limits of the intervals of glm-5 under list prices and of qwen3-235b and gemma3-27b under pay-as-bid lie
  within 1 point of zero.  List prices come with ceilings of our choice; other ceilings may give other losses.
- **The stated queue and the averages in Section 6.3 are calculations.** They use statements made for the pivot market, and averages that come from our generator; a real coordinator would have to estimate them.
- **Figures only worked out.** On the large rounds this was asked of the eight in one trial. Its questions, D' included, name neither rule nor goal, and no program has yet stated such figures to a market that runs: we clear it from the answers. Two of its three predictions failed in part (supplementary material S9). For three of the eight the market is shown above the informed queue only if rounds with an invalid answer are left out.
- **Choosing instead of stating.** The two arms of the agent queue with room were added after the results of the two without, and stating with room
  has two runs. The comparison with the pivot market
  also changes the question, the day, the payment and the number of orders in a question. An invalid answer takes its
  pair out (170 of 240 pairs of glm-5 are left without room); with every round-run counted (Table 6) each difference keeps its
  sign.
- **Room to reason in the market.** On the large rounds the eight answered the questions of the market without room to write out
  reasoning. How they would do in the large market with it is not measured.
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument in a new setting; under quantity discounts the pivot rule can
  run a deficit (Section 3). Outside our setting too, rules of this kind are known for serious practical problems [Rothkopf 2007 (ABS)], the possibility of very low revenues among them [Ausubel and Milgrom 2005 (ABS)].

*Before and after the results.*

- **Predictions written before the calls, not registered outside.** The first trials of the five, from 7 to 9
  December, had no written predictions, the three rules with haiku, sonnet and opus in Table 2 among them. From 16 December on,
  the predictions of every arm were written in the experiment log under version control before its calls, with four exceptions
  (supplementary material S10); commit times are set by our machines, not attested by anyone else. Thresholds such as 10 points
  are our choice, and the 90 % threshold of Section 6.5.1 was set after seeing the data.
- **Decided after the results.** We decided on these after the results they use were known: the split of the loss (Table 3) and of the time lost by the kind of cost of time and the count of the reasons (Section 6.1), the comparison of the rules (Table 4), who keeps the surplus and the model that Figure 4 shows, the calculations of Table 5, the rounds with different models, the count of departures that cost nothing (Section 6.1), the comparison of choosing with the pivot market, the choice of the best of the four arms and the limit of 5 points to the queue (Table 6, Figure 5), the round that Figure 2 shows, the surplus of Qwen4-35B-A3B with built-in reasoning (Section 6.4.2), the market of the small rounds with figures only worked out (S9), and the calculations of S15. Several arms of
  Sections 6.3, 6.4 and 6.5.3 were designed after the results they qualify.

---

## 9 Conclusion

Where capacity is scarce, a market needs to know what a request is worth and what waiting costs, and only the owner knows it. A payment rule that makes the
truth a best answer does not by itself make a language-model agent give it. Five models called through their providers' tools
stated the truth under the Clarke pivot in almost every case. Eight models called through an API often did not, and for six of
them, on the large rounds, the misstated costs of time alone lost more surplus than the misstated worths alone. On the small rounds three of the five stayed truthful without their tool, one of them with its reasoning switched off too. Whether what is left of the difference lies in the models, in reasoning (except for haiku), or in the platforms and the settings of a call, no trial separates.

Several of the changes we tried helped some of the eight. At least one of two simpler payment rules reached more surplus for four, in comparisons added after the results were known; what pay-as-bid added did not reach the buyers. Average costs of time in place of the stated ones would have reached more for six.
In a queue without the market and without room to reason, six chose their supplier far worse than a program did from their stated figures. With that room, six (not the same six) came within 5 points of an informed queue, whose buyers know their true figures. Which of these ways suits which model we know only after the fact. By the estimates, one change brought the market above the informed queue with each of the eight: the agent only works the figures out from its contracts, and they are cleared as its statement.

A true statement also rests on what the agent is told. With twice or half the pivot payment described, opus and both Gemini models mostly followed the description, and haiku mostly stayed with the true figures. With the payment left out, two of the five often stated less than the worth, one of them mainly without its tool's text and the guidelines.
With only contracts to add up, haiku, sonnet and opus still stated the truth under the pivot rule in almost every answer.

Under all three rules, a market is only as good as the answers it gets. Whoever runs one should therefore test the agents before it opens:
ask questions whose true answer is known, and clear the stated figures of many rounds to see what the errors cost. Open are a market that runs this way, figures an agent has to estimate, the part of built-in
reasoning, agents that meet again, and suppliers that are strategic too.

---

## Declarations

**Use of language models.** See Section 4.

**Data availability.** The market, the experiment scripts, the rounds and the result files are in the public repository
`schneist/auction` (branch `boerse`, Apache 2.0) [**TODO**: tagged release]. The raw answers are on its branch `rohdaten`,
one archive per trial, those collected on the author's computer or on 24 December (S13) in archives of their own.

**Funding.** This work received no external funding. Part of the trials (Section 4) ran in an account that an organisation
provides; they caused no extra charge. The author paid for all other model calls and for the rented machines.

**Competing interests.** The author has no competing interests to declare that are relevant to the content of this article.

## Appendices

- **A** Proof of Proposition 1 and what is best under the control payments ([anhang-a-paper1.md](anhang-a-paper1.md)).
- **B** The wording of the questions: a whole question of the large and of the small rounds, the payment rules, the
  controls, the arms of Section 6.4, the system text of the crossed trial (B.5) and the contracts (B.6)
  ([anhang-b-paper1.md](anhang-b-paper1.md)).
- **C** Intervals for Tables 2 to 8 and S3a, the comparison of the rules and the counts of Section 6.1 ([anhang-c-paper1.md](anhang-c-paper1.md)).
- **Supplementary material:** the counts, probes, machines and predictions of Section 6.4 and how and when the models were
called (S1 to S3), the cost of every trial, the second reading of the answers and the scripts behind the tables (S4), the
self-hosted model on the large rounds (S5), the trial of choosing instead of stating (S6), rounds with different models and
departures that cost nothing (S7), haiku, sonnet and opus without their tool's text and without the tool (S8), the contracts with the eight (S9), 
earlier work and the limitations in detail (S10), who keeps the surplus under each rule (S11), where the loss to time arises (S12), haiku, sonnet and opus without the two texts on all large rounds (S13), and what the agents write as a reason (S14) ([zusatz-paper1.md](zusatz-paper1.md)).

## References

- Attiyeh, G., Franciosi, R., Isaac, R. M. (2000). Experiments with the Pivot Process for Providing Public Goods. *Public Choice* 102(1–2), 93–112. doi 10.1023/a:1005025416722.
- Ausubel, L. M., Milgrom, P. R. (2005). The Lovely but Lonely Vickrey Auction. In: *Combinatorial Auctions*, 17–40. MIT Press. doi 10.7551/mitpress/9780262033428.003.0002.
- Bianchi, F., Chia, P. J., Yuksekgonul, M., Tagliabue, J., Jurafsky, D., Zou, J. (2024). How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 3935–3951 (read as arXiv 2402.05863).
- Bichler, M., Hierhager, P., Köck, K., Pieroth, F. (2026). How language model agents reshape price competition. arXiv 2610.21711.
- Bichler, M., Schneider, S., Güler, K., Sayal, M. (2011). Compact bidding languages and supplier selection for markets with economies of scale and scope. *European Journal of Operational Research* 214(1), 67–77. doi 10.1016/j.ejor.2011.03.048.
- Bichler, M., Shabalin, P., Wolf, J. (2013). Do core-selecting Combinatorial Clock Auctions always lead to high efficiency? An experimental analysis of spectrum auction designs. *Experimental Economics* 16(4), 511–545. doi 10.1007/s10683-013-9350-3.
- Cason, T. N., Saijo, T., Sjöström, T., Yamato, T. (2006). Secure implementation experiments: Do strategy-proof mechanisms really work? *Games and Economic Behavior* 57(2), 206–235. doi 10.1016/j.geb.2005.12.007 (read as Caltech Social Science Working Paper 1165).
- Chen, Y., Liu, T. X., Shan, Y., Zhong, S. (2023). The emergence of economic rationality of GPT. *Proceedings of the National Academy of Sciences* 120(51), e2316205120. doi 10.1073/pnas.2316205120 (read as arXiv 2305.12763).
- Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. doi 10.1007/bf01726210.
- Davidson, T. R., Veselovsky, V., Josifoski, M., Peyrard, M., Bosselut, A., Kosinski, M., West, R. (2024). Evaluating Language Model Agency through Negotiations. *ICLR 2024*. arXiv 2401.04536.
- Elmachtoub, A. N., Kanoria, Y., Tan, J. Y. (2026). Joint Service Depth and Priority Design in Queueing Systems. arXiv 2610.33334.
- Fradkin, A., Krishnan, R. (2026). MarketBench: Evaluating AI Agents as Market Participants. arXiv 2604.23897.
- Gemp, I., Trivedi, S., Fisch, A., Huot, F., Kaisers, M., Lapata, M., Cohen, W. W., Agarwal, A., Larson, K., Eisenstein, J. (2026). Decentralized LLM Workflows via Sequential Auctions. arXiv 2610.22201.
- Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617–631. doi 10.2307/1914085.
- Harris, K., Prasad, S., Trockman, A., Haghtalab, N., Jordan, M. I. (2026). Inference Auctions. arXiv 2609.40070.
- Hoshino, Y., Kitadai, A., Nishino, N. (2026). Do Matching Mechanisms Work with LLM Agents? arXiv 2606.03030.
- Kagel, J. H., Harstad, R. M., Levin, D. (1987). Information Impact and Allocation Rules in Auctions with Affiliated Private Values: A Laboratory Study. *Econometrica* 55(6), 1275–1304. doi 10.2307/1913557.
- Kawagoe, T., Mori, T. (2001). Can the pivotal mechanism induce truth-telling? An experimental study. *Public Choice* 108(3–4), 331–354. doi 10.1023/a:1017542406848.
- Lai, K., Rasmusson, L., Adar, E., Zhang, L., Huberman, B. A. (2005). Tycoon: An implementation of a distributed, market-based resource allocation system. *Multiagent and Grid Systems* 1(3), 169–182. doi 10.3233/mgs-2005-1303 (read as arXiv cs/0412038, which also names S. Sorkin as an author).
- Li, H., He, R., Mang, Q., Zhang, Q., Mao, H., Chen, X., Zhou, H., Zhang, H., Cheung, A., Gonzalez, J., Stoica, I. (2026). Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live. arXiv 2511.02230 (version 7).
- Li, S. (2017). Obviously Strategy-Proof Mechanisms. *American Economic Review* 107(11), 3257–3287. doi 10.1257/aer.20160425 (read as MPRA Paper 78930).
- Liu, H., Guo, C., Li, Y., Wang, M., Lou, J., Yuan, S., Zhou, H., Wu, C., Li, J. (2026). IEMAS: An Incentive-Efficiency Routing Framework for Open Agentic Web Ecosystems. arXiv 2603.17302.
- Liu, X., Li, H., Li, S., Fang, H., Xu, F., Shi, F., Evans, J. (2026). Markets, Not Planners: Decentralized Orchestration of LLM Agents with Private Information. arXiv 2608.23867.
- Lumer, E., Nizar, F., Jangiti, A., Frank, K., Gulati, A., Phadate, M., Subbiah, V. K. (2026). Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks. arXiv 2601.06007.
- Mahajan, K., Balasubramanian, A., Singhvi, A., Venkataraman, S., Akella, A., Phanishayee, A., Chawla, S. (2020). Themis: Fair and Efficient GPU Cluster Scheduling. *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)*, 289–304 (read as arXiv 1907.01484).
- McDougall, I., Sankaralingam, K. (2026). Pricing Time, Not Just Tokens: Latency-Aware Mechanism Design for LLM Inference. *27th ACM Conference on Economics and Computation (EC '26)*. arXiv 2609.40098.
- Mehta, M. (2026). Equilibrium or Retrieval? Do LLM Agents Derive or Recall Game-Theoretic Equilibria, and What That Means for Mechanism Design. arXiv 2612.04366.
- Myerson, R. B., Satterthwaite, M. A. (1983). Efficient mechanisms for bilateral trading. *Journal of Economic Theory* 29(2), 265–281. doi 10.1016/0022-0531(83)90048-0.
- Qi, M., Zhu, T., Zhang, L., Li, N., Tan, Y., Zhou, W. (2026). Toward Transparent and Incentive-Compatible Collaboration in Decentralized LLM Multi-Agent Systems: A Blockchain-Driven Approach. *IEEE Transactions on Network Science and Engineering* 13, 6706–6720. doi 10.1109/tnse.2026.3659486 (read as arXiv 2509.16736).
- Raman, N., Lundy, T., Amouyal, S., Levine, Y., Leyton-Brown, K., Tennenholtz, M. (2024). STEER: Assessing the Economic Rationality of Large Language Models. *Proceedings of the 41st International Conference on Machine Learning*, PMLR 235, 42026–42047 (read as arXiv 2402.09552).
- Rothkopf, M. H. (2007). Thirteen Reasons Why the Vickrey-Clarke-Groves Process Is Not Practical. *Operations Research* 55(2), 191–197. doi 10.1287/opre.1070.0384.
- Saijo, T., Sjöström, T., Yamato, T. (2003). Secure Implementation: Strategy-Proof Mechanisms Reconsidered. Working paper, California Institute of Technology. doi 10.7907/2zwtm-v1486.
- Sandholm, T. (1993). An implementation of the contract net protocol based on marginal cost calculations. *Proc. AAAI-93*, 256–262.
- Scheffel, T., Ziegler, G., Bichler, M. (2012). On the impact of package selection in combinatorial auctions: an experimental study in the context of spectrum auction design. *Experimental Economics* 15(4), 667–692. doi 10.1007/s10683-012-9321-0.
- Schneider, S. (2011). *Compact Bidding Languages and Supplier Selection for Markets with Economies of Scale and Scope*. Doctoral thesis, Technische Universität München. mediatum.ub.tum.de/1070477 (Section 3.1.2).
- Shah, A., Zhu, K., Jiang, Y., Wang, J. G., Dayi, A. K., Horton, J. J., Parkes, D. C. (2025). LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders. arXiv 2507.09083.
- Smith, R. G. (1980). The contract net protocol: high-level communication and control in a distributed problem solver. *IEEE Transactions on Computers* C-29(12), 1104–1113. doi 10.1109/tc.1980.1675516.
- Stokely, M., Winget, J., Keyes, E., Grimes, C., Yolken, B. (2009). Using a market economy to provision compute resources across planet-wide clusters. *IEEE International Symposium on Parallel & Distributed Processing (IPDPS)*, 1–8. doi 10.1109/ipdps.2009.5160966; arXiv 2503.17691.
- Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. *Journal of Finance* 16(1), 8–37. doi 10.1111/j.1540-6261.1961.tb02789.x.
- Wellman, M. P. (1993). A market-oriented programming environment and its application to distributed multicommodity flow problems. *Journal of Artificial Intelligence Research* 1, 1–23. doi 10.1613/jair.2.
- Wolski, R., Plank, J. S., Brevik, J., Bryan, T. (2001). Analyzing Market-Based Resource Allocation Strategies for the Computational Grid. *International Journal of High Performance Computing Applications* 15(3), 258–281. doi 10.1177/109434200101500305.
- Zhou, J., Zhang, Z., Xu, X., Wu, J. (2026). Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation. arXiv 2610.33728.
- Zhou, R., Li, Z., Wu, C., Huang, Z. (2017). An Efficient Cloud Market Mechanism for Computing Jobs With Soft Deadlines. *IEEE/ACM Transactions on Networking* 25(2), 793–805. doi 10.1109/tnet.2016.2609844.
- Zhu, K., Shah, A., Parkes, D. (2026). Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents. arXiv 2609.36365.
