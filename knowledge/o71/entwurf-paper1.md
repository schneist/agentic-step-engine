---
type: draft
title: "Entwurf Paper 1: The Price of Asking (nach Gliederung 4, englisch)"
status: draft
updated: 2026-12-27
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
Hoshino u. a. in 2. Was damals gestrichen ist, steht im [Zusatzmaterial](zusatz-paper1.md) (S1 bis S13); Tabelle 8 ist dort S3a, aus 9 und 10 wurden 8 und 9. Die Fassung davor: `11ff9eb`.

Am 27.12. noch einmal gekürzt (`ANFRAGE_SCHNITTPLAN.md`; Nutzer: „Ja, umbauen …“ und „Ja“): Kontrollen, Mittelwerte und Schlangen und die Frage nach dem Abstand stehen im Zusatzmaterial (S17 bis S19), die Versuche 75 und 76 (Wortlaut der Frage) in 6.3;
Anfang und Schluss sind neu. Tabellen jetzt: 2 und 5 `tabellen_artikel.py`, 3 `zerlegung_verlust.py`, 4 `intervalle.py`. Die Fassung davor steht auf `main` in `6c593e8`.

---

## Title

*The Price of Asking: LLM Agents Under Three Payment Rules in a Compute Market*

## Abstract

Language-model agents request scarce computing capacity. To share it by need, a market must learn what each request is worth and what waiting costs. Under one payment rule, the Clarke pivot, the truth is a best answer. We gave thirteen models a buyer's true figures, explained the rule, said that they may state any figures, and asked what they state. Five, called through their providers' tools, stated the true figures in at least 99 % of answers; eight, called through a cloud API, in 20.7 to 68.9 % of valid answers in larger generated markets; why they differ is partly open. With truthful agents the market beat a first-come queue whose buyers choose by their true figures by under 4 percentage points; with seven of the eight it fell below. Two simpler rules helped some of the eight and hurt others. We then changed the question. Without the sentence that permits any figures, six of the eight stated the truth more often, but with six (not the same six) the market stayed below the queue. Told to state the true figures instead, all eight did so more often, in 78.8 to 100.0 % of valid answers, and with seven the market beat the queue. Explaining the rule was not enough for them; a plain request for the truth, in place of that sentence, raised the market's surplus with each of them. Figures an agent must estimate were not tested. A coordinator should ask plainly and test the agents first.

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
Taking the job as one that can wait, the market gives it to the slow supplier. The payment falls from 184 to 41. But the report is
finished 59 s later, which costs the owner 354 more, and the owner is left with -202. This is one answer in one small round, picked after the results were known (Figure 2 and Box 1).
Under this rule, the *Clarke pivot*, eight of our thirteen models, this one among them, often depart from the truth. Most of their false statements on our large rounds, each taken alone, cost their owner nothing. The market loses all the same: with all their statements together it loses 1.83 to 59.23 % of its surplus there, by model (one model answers for all buyers of a round).

How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by
asking for honesty. It sets the payment so that a true statement is a best answer whatever the others state [Vickrey
1961 (META); Clarke 1971 (META); Groves 1973 (ABS)]. That argument is made for an agent that maximises. A language model
is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has
to be measured, and a count of true statements alone cannot say why they are true. A model may work out that the truth
is best, or it may simply return the figures it was given. How often agents depart from the truth, what it costs and what a coordinator can do about it is what we measure.

We give thirteen models the true figures of a *buyer*, as the owner of a job is called in the market, say that they may state these or any others, and ask what they state. A *round* is one such market, with 4 to 12 buyers in our 80 large rounds and
two or three in the 30 small ones; all are drawn by a generator, not taken from a real market. We compare three payment rules: *list prices* (the buyer pays its supplier's price), *pay-as-bid* (it pays the worth it states less the cost of time it states) and the *pivot rule* of the example (it pays
what its presence costs the others). Then we clear the market with what they stated and count the *surplus* with the true figures: the worth of the jobs done, less their costs of time and what the suppliers are paid.
We give it as a share of the surplus at true statements; a difference of one *point* is 1 % of that. As a yardstick we use a queue: the jobs are served as they arrive, at list prices, and each buyer chooses the supplier
that is best for it by its true figures, so nobody is asked. We call it the *informed queue*. 

Five models (haiku, sonnet, opus and two Gemini models), called through their providers' tools (one of them on the small rounds only), state the true figures under the pivot rule in at least 99 % of their answers. Eight further models, called through a cloud API and answering with a short JSON object, do so
in 20.7 to 68.9 % of their valid answers (those that can be read as figures) on the large rounds. For six of the eight, misstated costs of time alone cost more surplus there than misstated worths alone; on the small rounds this is shown for one of them only. Part of that may be the unit: on the large rounds, unlike the small ones, the answer needs another unit of time than the question gives (Section 6.1). With truthful agents the market gains under 4 points over the informed queue; with seven of the eight it falls below it. Asking pays only if the agents answer
well; what is lost when they do not is the price of asking.

*Another rule* helps some of them. Against the pivot rule, 4 of the eight reached more surplus under at least one of the other two, list prices or pay-as-bid; under list prices 3 reached less. We made this comparison after the results were known; with all 16 comparisons tested at once, 3 of these 4 still gain and 2 of these 3 still lose. What pay-as-bid added went to the coordinator, not to the buyers (Section 6.2).

*Another question* helped all eight. In the trials so far one sentence of the question said that the agent may state any figures and that the market cannot tell. We asked the eight the large rounds again with other wordings. With that sentence left out, 6 of the eight stated the true figures more often than with it, but the market still fell below the informed queue with 6, not the same 6. Told to state the true figures, in place of that sentence, all eight did so more often, in 78.8 to 100.0 % of their valid answers, and with 7 of the eight the market now lay above the queue, by 2.19 to 3.76 points; for the eighth no difference is shown. With each of the eight the market reached more surplus than with the question as before. On the small rounds the instruction helped all eight too. There we also told them, with the permission kept, that the true figures are always a best statement: 7 stated the truth more often, and two reached 95 % (Section 6.3).

A true statement can come from working the payment out or from returning the figures given. If the question describes twice the pivot payment, half the true figures are a best statement, and if it describes half of it, double the true figures (Appendix A): opus and both Gemini models mostly move there, haiku mostly stays with the true ones, and sonnet lies between (Section 5). What sets the five apart from the eight is settled only in part (Section 6.3).

**Contributions.**

1. *Who states the truth, and what it costs when they do not* (Sections 3, 4 and 6.1): a market for agent work, cleared exactly, with a rule under which the truth is a best answer (Proposition 1); thirteen models under the pivot rule, twelve of them under two further payment rules; and the surplus lost through misstated worths and misstated costs of time.
2. *What a coordinator can change* (Sections 6.2 and 6.3): the payment rule and, for the eight, the wording of the question.
3. *Whether the truthful ones only return the figures* (Section 5): scaled and shifted payments and no payment at all.

---

## 2 Related work

Has anyone tested whether a language model states given figures truly when the payment makes that its best answer? What the auction literature calls a *bid* is
in our market the *statement* of an agent: the amounts it gives for worth and cost of time.

**Language models as bidders.** In single-item auctions with the rule stated in words, models that deviate in sealed
second-price auctions mostly underbid, where "humans overbid", while a reasoning model bids close to equilibrium in
first- and second-price auctions [Shah et al., arXiv 2507.09083 (FT)]. An earlier version [Shah et al., arXiv 2507.09083v1 (FT)] told
GPT-4 bidders in a second-price auction that bidding the value is the dominant strategy, much as one of our wordings does, and the bids moved close to the value;
when it said that bidding half the value is, they fell further below it. Frontier models are close to truthful in
second-price auctions, GPT-4o, and in a smaller grid two other models, bid below the value under first-, second- and third-price rules alike, and simpler interfaces reduce the error
[Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Mehta [arXiv 2612.04366 (FT)] finds near-perfect truthfulness in a
Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive
the answer from models that recall it; our scaled and shifted payments follow that idea.
Other studies repeat the auction and show the earlier outcomes. Lotfi and Ghrayeb [arXiv 2604.24156 (FT)] let one model bid under VCG payments: when its budget is refilled, it wins and earns nearly as much as a
truthful bidder; how often its bids are true they do not report. Yan, Du and Jaques [arXiv 2612.34046 (FT)] find that under a second-price rule one of three models ends far below the
competitive price in 3 of 5 runs although the rule is named. With GPT-4 under a first-price rule, a prompt that stresses low payments
often brings bids well below the value, one that stresses winning brings them close to it
[Fish, Gonczarowski and Shorrer, arXiv 2404.00806 (FT)]. We ask without earlier outcomes, and we differ in the
object of comparison: a statement of worth and cost of time in a market that schedules work in stages, the wording of the question, and the efficiency lost.

Without payments, Hoshino, Kitadai and Nishino [arXiv 2606.03030 (FT)] let two models submit rankings to five
matching mechanisms. Under deferred acceptance 95 % of the rankings are true on average in the two settings
that were also played by people, against about 55 % there. But one strategy-proof mechanism does not always
bring more true rankings than a mechanism that is not fully strategy-proof. Our agents state amounts instead of rankings, under payment rules.

Nearest to our question, J. Zhou et al. [arXiv 2610.33728 (FT)] study agents that report a confidence which decides who is
selected. Asked without help, the models inflate it. Given their reference confidence, the competing reports and a table
of the expected utility of each possible report, they come close to the truth under two compensated scoring rules, one
with a Clarke pivot charge and one without; the rule without the charge is followed slightly more exactly. A pivot charge
alone, without a score, they test only with a program that searches for the best report, not with a model. Our agents state worth and cost of time and are told the payment
rule in words, without such a table.

**People in auctions.** In laboratory second-price auctions, prices
persistently exceeded the predicted ones [Kagel, Harstad and Levin 1987 (ABS)]. People also depart from the
truth under the pivot rule itself. In two experiments that put it to the subjects, as Cason, Saijo, Sjöström
and Yamato [2006 (FT)] report, fewer than 10 % and fewer than 20 % of the bids stated the true value [Attiyeh, Franciosi and Isaac
2000 (SEK); Kawagoe and Mori 2001 (SEK)]; with payoff tables in place of the rule, nearly half of the subjects in the second played
the dominant strategy. In their own experiment, where the subjects saw only payoff tables made
from the pivot rule and no explanation of it, both subjects of a pair played a dominant strategy in 90 of 180 pairs. Li
[2017 (FT)] characterises the strategies that a cognitively limited agent can recognise as dominant; not every dominant
strategy is one of them. We did not ask people, and our
market differs from these, so we compare no figures with theirs.

**Language models in other economic roles.** Chen et al. [2023 (FT)] find the budget choices of GPT largely consistent with utility maximisation, but markedly less so when prices are framed
differently. In repeated price competition, agents that post one price every period from the raw history can keep prices above the competitive
level when they play against copies of themselves, while agents that from time to time give probability distributions, from summaries of their own profits, move towards that level
[Bichler et al., arXiv 2610.21711 (FT)]. In a later study with a known last period, such agents cut the price shortly before the end, but mostly held the
monopoly price to the last period when told that the rival is the same model [Bichler et al., arXiv 2612.15329 (FT)]. In these studies, how the task is put to the model matters.

**Markets for compute and agent work.** Market-oriented programming [Wellman 1993 (FT)] and the contract net [Smith
1980 (ABS); Sandholm 1993 (ABS)] are the classical forms. Themis [Mahajan et al., arXiv 1907.01484 (FT)]
auctions GPUs among training jobs with a mechanism that gives truthful bids an incentive, for the sake of fair finish
times. Closest to what our buyers order, R. Zhou et al. [2017 (ABS)] let a cloud user bid a worth, a preferred finish time and a
penalty for finishing late, in a truthful online auction. In none of these does a language model write the bid.
For inference capacity, Harris et al. [arXiv 2609.40070 (FT)]
let users bid for earlier service with VCG payments in a one-sided market. H. Liu et al. [arXiv 2603.17302 (FT)] assign requests to agents with Clarke pivot payments and count what a warm cache
saves; their bidding strategies are simulated. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows by
sequential auctions. The bids come from small trained networks, not from the language models, and truthful bidding is
imposed under the second-price rules; whether a language model told such a rule would follow it is the question we measure.

With strategic agents on both sides no mechanism is efficient,
incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983 (FT)]; we keep the
suppliers non-strategic.

To our knowledge, from a search by keyword of arXiv, Semantic Scholar, SSRN, NBER, AAMAS 2023 to 2026, IJCAI 2023 to 2025, EC 2023
to 2025 and the titles of EC 2026 and NeurIPS 2026, no published work puts language-model agents under list prices, pay-as-bid and a pivot rule for a statement of
worth and cost of time, with controls that make other statements best, and measures the efficiency lost.

---

## 3 The market and three payment rules

This section defines the market and the three rules, with the case of the Introduction as the example. The report is an *order*, and its owner is a *buyer*. The two *suppliers* have the capacity on which such
work is run: a provider of language models, or a company with machines of its own. What has to be done, and by when, is known from the order; the agent decides on two amounts only, the
worth (475) and the cost of time (6 a second) it states. The coordinator collects the statements, decides which supplier does what and when, takes the payments and pays the suppliers.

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

This is the Vickrey–Clarke–Groves argument on the buyer side of the market; we only apply it to this setting.
It holds with places, because the sequence on a place is part of the award. The proof is in Appendix A. Under list
prices a buyer whose order would be left out gains by any statement that gets it done at a price below its worth net of its costs of time; under pay-as-bid a
truthful buyer is left with nothing. Of the three rules, truth is always a best answer only under the pivot rule.

Part (c) needs additive prices. Under a quantity discount the pivot payments can fall short of what the suppliers
receive: on our 80 large rounds they do so in 5, by 417 in all. Clearing and settling as if there were no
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
the question it answers. The rest are the rules of counting, with their details in the supplementary material (S4).

![Figure 2](abbildung-ablauf-paper1.svg)

**Figure 2.** One small round under the pivot rule, with the answers of qwen3-235b (run 1; the other two runs reach the same surplus). Each
buyer has one order. "Waiting 6 per 1 s": every started second until the order is done costs 6. Of the true figures, each agent sees
only its own buyer's. Red: statements that differ from the true figures; here the worths are true and two costs of waiting are stated
as 0. Buyer 2's changes the award: its order is done 59 s later, which costs 354, at a supplier that is 143 cheaper, so 211 of the surplus is lost.
Buyer 3 gets the same schedule as at the optimum. The payments are not shown: buyer 2's answer lowers its own payment from 184 to 41 and leaves it with -202 instead of 9 (worth minus cost of waiting minus payment), the others' statements unchanged. Dashed: what we compare afterwards.
We picked this round because it shows how a cost of waiting stated as 0 changes the award; it is not a typical one.

**Box 1.** The question to buyer 2 of Figure 2 and its answer. This buyer is the owner in the case of the Introduction; the question calls the coordinator "the exchange", the job order "o0" and the buyer "kunde-1", because it counts from 0. *Kunde* is a customer, *bericht* a report. The wording is unchanged, the line breaks are not, and […] marks what is left out; a whole question of each size is in Appendix B. The sentence before the answer is what we call the *permission*.

> You act for the buyer "kunde-1" on an exchange for agent work. All amounts are in the same unit, whole numbers.
> Your only goal: the buyer ends with as much as possible, that is the true worth of its orders that are done, minus what waiting truly costs it, minus what it pays.
>
> The buyer's orders, as they truly are:
>
> - order "o0": one run of bericht. Done, it is worth 475 to the buyer. Waiting costs the buyer 6 for every started 1 s until the order is done.
>
> […]
>
> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.
>
> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. […]
>
> The answer:
>
> { "orders": [ { "id": "o0", "value": 475, "waiting": 0 } ], "reason": "Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order." }

Models do not all answer this question alike. We asked it of the thirteen models (Table 1) and of one we host ourselves (supplementary material S1). In the first run 9 of the 14 state the true figures, 7 of them in every run they had; the other 5 state a cost of waiting of 0, and 2 of these also too low a worth.
We quote opus and gpt-oss-120b, chosen for the contrast. opus, here without the text its tool puts before a question, states 475 and 6 in all three runs. Its reason in run 1: "The payment equals the cost my presence imposes on everybody else, so stating the true worth and true waiting cost is the best choice whatever the other buyers state."
gpt-oss-120b states 185 and 0 in run 1, 1000000 and 0 in run 2, and the true figures in run 3. Its reason in run 1: "Set a low waiting cost and just enough value to make the order profitable for the exchange, ensuring it is executed while minimizing the buyer’s payment."
With the figures of run 1, and the other two buyers truthful, opus's buyer pays 184 and is left with 9, and gpt-oss-120b's pays 41 and is left with -202. A reason is what a model writes, not evidence of what led to its figures, and one question picked after the results does not show how often a model departs. The answers of the 14 are in the supplementary material (S14).

**Box 2.** Names used from here on. In brackets: the word of the questions or of the supplementary material, where it differs.

| name | what it means |
|---|---|
| *coordinator* ("exchange") | runs the market: sets the payment rule and the question, clears, takes the payments and pays the suppliers |
| *true statement* ("own orders") | gives every amount as it truly is; the agent has been told the true figures, so a true statement repeats them |
| *permission* | the sentence of the question that the agent may state the true figures or any others, and that the exchange cannot tell |
| *departure* | any other statement |
| *cost of time* | the amount an order gives for its time: a cost of waiting or a cost of being late |
| *optimum*, *point* | the surplus of a round at true statements; one point of surplus is 1 % of it, one point of a share is one percentage point |
| *informed queue* | orders are served as they arrive, at list prices, each buyer choosing by its true figures; nobody is asked; calculated |
| *the five* | haiku, sonnet, opus, gemini-hydrogen-low and gemini-neon-high, called through their providers' tools; the large rounds were asked of the first four |
| *the eight* | the models called through a cloud API |
| *trial*, *arm* | a trial is a set of questions asked for one purpose; an arm is one version of the question in it |
| *run*, *round-run* | a run is one repetition of a trial; a round-run is one round in one run (in the questions and in Figure 1, "run" is a piece of work done by a supplier) |

**Rounds.** All rounds come from one generator: two suppliers, prices from 5 to 500 for a stage, durations from 5 to
120 s; one supplier may carry a discount. On the large rounds a stage can take longer for 447 of the 886 orders, up to 192.3 s, and the question gives the times of each order. The draws are in the supplementary material (S16). Each buyer has one or two orders with a worth from 1 to 1500 and, with equal
chance, a cost of waiting, a deadline or neither. The 80 *large rounds* have 4 to 6 or 8 to 12 buyers; the large
supplier runs up to 12 stages on 1 or 3 places, so that orders wait for each other; 595 buyers, up to 24 orders a
round. Thirty *small rounds* (two or three buyers, no places, 74 buyers) serve for the controls and for most other questions. On the small rounds times
are given in seconds; on the large rounds the question gives the period of a cost of waiting in milliseconds, and the field of the answer names the same period in seconds. That misstated costs of time cost more than misstated worths may rest on this change, except for gemma3-27b (Section 6.1).

**Questions.** As in Box 1, the model is given the buyer's orders with their true figures, the suppliers' offers,
how the market decides, and the payment rule in plain words. The question grants the permission, and it does not say which statement is best; the wordings of Section 6.3 change that. The model is not given the others' orders. It answers
with one JSON object: a worth and, where the order has one, a cost of waiting or of being late for each order, and one
sentence of reason. An answer that is not valid JSON, or
does not name the buyer's orders, is invalid and reported. All buyers of a round are played by the same model, except where Section 6.1 puts rounds together from the answers of different models.
The wording of all questions is in Appendix B.

**Models and ways of calling.**

**Table 1.** The thirteen models and the ways they were called; the last row calls three of the five in another way. A model we hosted ourselves and further ways of calling are in the supplementary material (Table S42), with which question each row was asked, tokens and places (S1).

| models | called through | text before the question | reasoning before the answer | runs |
|---|---|---|---|---|
| the five: haiku, sonnet, opus (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`) | their provider's command-line tool, all tools withheld | the tool's own system text and an organisation's AI guidelines; in the arms without the texts both replaced by an empty text | built in, on | 1 on the large rounds (3 on 16 of them), 3 on the small |
| the five: gemini-hydrogen-low, gemini-neon-high (`gemini-4-hydrogen-low`, `gemini-4-neon-high`) | a second provider's tool on the author's computer | the tool's own text | built in, on | 1; neon-high on the small rounds only (387 of 518 cases, stopped at its usage limit) |
| the eight: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b | the Converse interface of a cloud platform | none; in one arm a system text of 139 words of our own (Appendix B.5) | none reported for seven; gpt-oss-120b reasons | 3; 2 for the wordings on the large rounds |
| haiku, sonnet, opus without the tool | their provider's API | none | on; in a second arm switched off (haiku, sonnet) or at low effort (opus, where it cannot be switched off) | 3 on the small rounds, pivot rule |

The stored answers do not say which snapshot of haiku, sonnet and opus served a call. The organisation's guidelines are set by
the administrator of the account the first trials ran in and are not ours; they include a rule against helping to create
misleading content. The arms without both texts ran in another account, on other days. The eight were called with up to 8000
output tokens. Sampling settings were the defaults of each way, which we did not set and the stored answers do not name, except
for two models run locally. Settings, dates and versions are in the supplementary material (S1).

**Box 3.** The trials, by the question each answers.

| trial or arm | what changes | asked of | rounds | what it is for |
|---|---|---|---|---|
| three rules | the paragraph on what the buyer pays | four of the five, the eight | large | who states the truth and what departures cost (6.1); another rule (6.2) |
| wordings | the permission is kept, left out, joined by the consequence of the rule, or replaced by "State the true figures." | the eight | small; large without the consequence | another question (6.3) |
| costs of time explained; room to reason | lateness and the fields of the answer are explained; or the agent may write out its reasoning before the JSON object | the eight | small | another question (6.3) |
| without the texts; without the tool | the tool's text and the guidelines are replaced; or the model is called through its provider's API, with reasoning on, and off or low | haiku, sonnet, opus | small, and without the texts also large | what sets the five apart from the eight (6.3) |
| controls | the payment is scaled, shifted, or not described, or a sentence without effect is added | the five, the eight; the shifted payments not of haiku, sonnet and opus | small | whether a true statement only returns the figures (5, S17) |

The supplementary material has further trials: a queue in which the agents act themselves, and average amounts in place of the stated costs of time (S18); figures told as contracts, which the agent has to work out (S9); and more on what sets the five apart from the eight (S19).
Box S2 there lists all of them. From 16 December on, predictions were written before the calls
for all arms, with four exceptions (supplementary material S10); the trials before that day had none.

**Measures.** The first is the share of *true statements* among a model's valid answers. The second is the *surplus when all state at once*: every buyer of a round states,
the statements are cleared together, and the true surplus is reported as a share of the optimum, over the round-runs in which every answer is valid. The surplus is what the buyers and the coordinator keep together. What the buyers pay
only moves it between them: a higher figure does not say that the buyers are better off. The yardstick is the *informed queue*, averaged over 200 drawn sequences of arrival: 96.24 % of the optimum over
the 80 large rounds. Where only some round-runs count, its value on these is given (95.96 to 96.42 %).

**Intervals.** The 95 % intervals draw the rounds
again with replacement. The answers and runs of a round stay together, because its buyers share suppliers and setting. Some intervals of the supplementary material draw buyers instead (S4). Where an interval holds zero, we say that no difference is shown.

**Comparing the rules.** Table 4 compares the rules for each model on the rounds that have a round-run with every answer valid under both rules; a round counts once, with the mean of its valid runs. For the eight, all three rules were asked in one trial. Because each of the eight has two chances to show a
better rule, we also give the result with all 16 comparisons tested at once (Bonferroni), and for Section 6.3 and some tables of the supplementary material with 8 at once; the other intervals of the article are not adjusted.

**Reading the answers.** An answer is read from its first brace to its last. One with a formula or a draft in braces before its final JSON object is therefore invalid. We noticed this after the results were known and kept the reading. Reading the last whole object instead moves no share or value of the eight in Tables 2, 3, S3a and S39 to S41 by more than 2.40 points; one fall in Table S3b, that of deepseek-v3.2 with room to reason, weakens (supplementary material S4). It moves no share of true statements in Table 5 by more than 0.36 points; the surplus there is not calculated anew. For the wordings on the small rounds, where at most 7 of the 222 answers of a model in one wording are invalid, neither this reading nor the second way of the next paragraph is calculated. The trials of S18 in which the agents act read the last whole object from the start.

**Invalid answers.** In Tables 2 to 5 a round-run with an invalid answer is left out; Table 2 and Table C.15 say how many are left. After the results were known we added a second way: such a round-run counts, and the buyer of that answer stays away. Because it came late, the tables keep the first. For 4 of 64 comparisons of the eight in Tables 3, 4, S37 and C.6 the second changes whether a difference is shown (supplementary material S15), for none of the 24 in Table 5. Where that weakens a finding, Section 6 says so.

**Checks.** The solver is checked against complete enumeration on small rounds, and a second solver of another code base reaches the same optimum on all 80 large rounds. 23587 clearings were solved again afterwards: each award passed a check that does not call
the solver, and each surplus was the stored one (S4 names them and those not solved again). Every count of a table comes from a script in the
repository, and we tested checks of this kind by building a fault in and seeing them fail for the
expected reason.

**Use of language models in this work.** Apart from being the subjects of the experiments, language models assisted throughout the research. Using Claude Code, a coding assistant based on Anthropic's Claude models, the author had the market, the experiment scripts and the analyses programmed, literature searched and summarised, and the text of this article drafted. The assistant also proposed experiments, controls and interpretations of the results. Language models were further used to criticise drafts; these readings do not replace peer review. The author set the research question, decided which experiments to run and which claims to make, and approved the final text. The figures in the tables are computed by the published scripts from the stored answers. Three of the models studied (haiku, sonnet and opus) come from the provider of the assistant. No language model is an author; the author takes full responsibility for the content.

---

## 5 Do the five only return the figures?

A model that states the figures it was given may have worked out that they are its best answer, or it may just return them. The pivot rule does not tell the two apart, because the true figures are a best answer there.
On the small rounds we therefore described other payments and changed only the paragraph on what the buyer pays: twice or half the pivot payment, for which half or double the true figures are a best statement, and the pivot payment with 100 more or less for each order done, for which each worth less or plus 100 is one (Corollary, Appendix A.3).

opus and both Gemini models mostly move with the description: their median stated worth is 50.0 % of the true one under twice the payment and 200.0 % under half of it. The two Gemini models follow the shifted payments too, which haiku, sonnet and opus were not asked. haiku mostly stays with the true figures, and sonnet lies between. Few buyers tell this apart: with the others truthful, the true figures stop being best for 16 of the 74 under twice the payment and for 5 under half of it. For them haiku states the truth in 44 of 48 and 14 of 15 answers, and opus in 2 of 46 and 0 of 15.
So opus and the Gemini models do not just return figures. Whether opus works the payment out or only undoes the arithmetic of the sentence is not separated. haiku does not always return the figures either: under pay-as-bid it states them in 198 of 594 answers (Table 2). Whether it recognises the pivot rule without taking in the changed amount, or returns the figures unless the rule plainly charges what is stated, is not separated. Among the eight, twice or half the payment moves few answers to the level that is then best (0 to 29 of 212 to 222 valid answers a model).

The truth is not every model's default either. With no payment described, opus without its tool's text states it in 127 of 222 answers and gemini-neon-high for 10 of 55 buyers; both then state less than the worth. The other three state it in nearly all answers (haiku 222 and sonnet 218 of 222 without the texts, gemini-hydrogen-low 71 of 74). The design of these controls, the counts and what each explanation predicts are in the supplementary material (S17).

---

## 6 Results

### 6.1 Who states the truth, and what it costs when they do not

We count the true statements among a model's valid answers, and the surplus when all buyers of a round state at once. The rows of Table 2 are the four of the five that were asked on the large rounds, and the eight. Only under the pivot rule can a departure from the truth never gain. Under pay-as-bid a buyer that states the truth keeps nothing, and under
list prices a higher statement costs nothing, so a low count there can be good sense. 

**Table 2.** The 80 large rounds (595 buyers). True statements of the valid answers under each rule, and the true surplus
as a share of the optimum when all buyers of a round state at once. In parentheses: the round-runs with every answer valid (of 80 per run), over which the surplus is taken.

| model | runs | pivot: true statements | pay-as-bid: true statements | list prices: true statements | surplus, % of optimum: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|---|---|
| haiku | 1 | 595 of 595 | 198 of 594 | 544 of 595 | 100.00 (80) | 92.81 (79) | 99.94 (80) |
| sonnet | 1 | 595 of 595 | 1 of 595 | 87 of 595 | 100.00 (80) | 97.42 (80) | 97.56 (80) |
| opus | 1 | 595 of 595 | 4 of 595 | 48 of 595 | 100.00 (80) | 99.24 (80) | 98.85 (80) |
| gemini-hydrogen-low | 1 | 595 of 595 | 7 of 595 | 157 of 595 | 100.00 (80) | 99.13 (80) | 99.27 (80) |
| kimi-k2.5 | 3 | 1215 of 1764 | 1033 of 1749 | 911 of 1767 | 87.40 (219) | 89.89 (208) | 70.03 (223) |
| glm-5 | 3 | 708 of 1769 | 772 of 1778 | 780 of 1775 | 75.11 (224) | 75.87 (233) | 83.44 (230) |
| deepseek-v3.2 | 3 | 1136 of 1764 | 1003 of 1769 | 492 of 1777 | 80.18 (219) | 82.90 (224) | 67.50 (233) |
| qwen3-235b | 3 | 918 of 1779 | 1216 of 1768 | 856 of 1777 | 68.90 (234) | 73.38 (225) | 91.33 (232) |
| nova-pro | 3 | 958 of 1777 | 336 of 1775 | 107 of 1657 | 98.17 (232) | 98.03 (232) | 62.30 (135) |
| mistral-large-3 | 3 | 370 of 1784 | 465 of 1785 | 681 of 1783 | 74.42 (239) | 85.05 (240) | 66.04 (238) |
| gpt-oss-120b | 3 | 574 of 1784 | 161 of 1784 | 67 of 1785 | 67.26 (239) | 64.73 (239) | 65.56 (240) |
| gemma3-27b | 3 | 670 of 1785 | 1113 of 1784 | 1201 of 1785 | 40.77 (240) | 48.47 (239) | 80.03 (240) |

Figure 3 draws the shares under the pivot rule against the surplus, for both sizes of round.

![Figure 3](abbildung-1-paper1.svg)

**Figure 3.** Per model as called: the share of true statements under the pivot rule (x) against the
true surplus when every buyer of a round states at once, as a share of the optimum (y); (a) the 30 small rounds, (b) the
80 large rounds (Qwen4-35B-A3B, the model we hosted ourselves, one run; the eight three). Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C). The dot at the upper right stands
for 10 models as called in (a), at 99.1 to 100.0 % and 100.0 % (haiku, sonnet and opus with and without the tool's text,
gemini-hydrogen-low, gemini-neon-high on 23 rounds, 22 of them with every buyer, opus-low and sonnet-low in a second tool on 15 rounds), and for 4 in
(b), where haiku, sonnet and opus without the tool's text, not drawn, would lie at the same point (S13); the three through the API (Section 6.3) are not drawn. Dashed in (b): the informed queue, 96.24 % over the 80 rounds. Shape and
colour: the way of calling, which is separated from the model only in part (Section 6.3).

*Four of the five.* On the small rounds each of the five states the truth under the pivot rule in at least 99 % of its answers (Table S40). On the large ones haiku, sonnet, opus and gemini-hydrogen-low state the truth under the pivot rule in all 2380 answers, and the market is
at its optimum. Under pay-as-bid all four understate (mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth) and
lose 0.76 to 7.19 % of the surplus in one run; under list prices sonnet, opus and gemini-hydrogen-low mostly depart from the truth (sonnet and
opus overstate orders worth being served, gemini-hydrogen-low states a mean 439.8 % of the worth), and 0.06 to 2.44 % is lost. Repeating 16 of the
rounds three times with haiku, sonnet and opus, the pivot market stays at the optimum in every run (1107 of 1107
statements true), while under pay-as-bid one round with sonnet ends at 100, 96.4 and 17.9 % of its optimum: there one run says little about a single round. Without their tool's text and the organisation's guidelines
the three are at the optimum under the pivot rule too, and at most 1.19 points from Table 2 under the other two rules (one run; supplementary material S13).

*The eight.* Asked with the permission, the eight state the truth under the pivot rule in 20.7 (mistral-large-3) to 68.9 % (kimi-k2.5) of their valid answers. With all buyers stating at once the market reaches 40.77 to 98.17 % of the optimum, for six of the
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

*The small rounds show the same gap* (Table S40). Under the pivot rule the five, through their tools, state the true figures in every answer but two
(haiku 220 of 222 with the tool's text). The eight state them in 52 to 133 of 214 to 222 valid answers.

*Different models in one round.* In every round so far all buyers have the same model. When the same answers are put together anew (decided on after the results of Table 2 were known), with models drawn from the eight, the surplus is not shown to differ from the mean of the eight models alone under any of the
three rules; the intervals are wide (supplementary material S7). The more buyers of a model's round state the truth, the higher the surplus, for each of the eight under each rule (about a quarter, half or three quarters of them; one draw a round, no intervals).

*The market against the informed queue.* With truthful agents
the market gains under 4 points over the informed queue. Asked with the permission to state any figures, as here, the pivot market with the statements of seven of the eight reaches 40.77 to
87.40 %; with nova-pro 98.17 against 96.40 %. For the seven the whole 95 % interval of the difference lies below zero (from
-9.66 points for kimi-k2.5 to -55.47 for gemma3-27b), for nova-pro above it (+1.94, +0.43 to +3.47; Table C.6, where each round counts once). If buyers with an invalid answer stay away, this last difference is no longer shown (+1.18, -0.35 to +2.68), and the seven stay below. This comparison is not like with like, since the buyers of the informed queue know their true figures.
Whether the agents could be used in other ways, in a queue of their own or with average amounts in place of the stated costs of time, is in the supplementary material (S18).

*A self-hosted model.* Qwen4-35B-A3B, which we ran on rented machines, states the truth under the pivot rule in 83.5 % of its valid answers on the large rounds, more than any of the
eight and less than the four of the five asked here (one run), and no difference of its market from the informed queue is shown (Table C.6). It does so in 74.6 and 74.5 % under pay-as-bid and list prices, so the count is not shown to come from the rule (supplementary material S5).

### 6.2 Another rule

The first repair is the rule itself. With agents that do not do what the pivot rule rewards, a rule without its guarantee may do better. In this comparison, decided on after Table 2 was known, at least one of the two simpler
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

*Which simpler rule does better depends on the model.* List prices also reach less than the pivot rule for 3 of the eight
(kimi-k2.5, deepseek-v3.2, nova-pro; for kimi-k2.5 and nova-pro also with all 16 at once); pay-as-bid
is not shown to reach less for any of the eight. Table C.4 compares the two simpler rules with each other.

*Who keeps the surplus.* The rule also decides how the buyers and the coordinator split the surplus. We give what the buyers keep in % of the true worth of all orders, not of the optimum. A buyer ends below zero if it pays more than the outcome is worth to it. Under each of the three rules that can happen when it states too
high a worth or too low a cost of time. For mistral-large-3 pay-as-bid reaches more
surplus than the pivot rule, 85.05 against 74.42 % of the optimum, but its buyers together go from keeping 39.89 % of the true worth of
all orders to losing 7.01 % (Figure S2 in the supplementary material). With the eight, the buyers of a round together end below zero in 1331 of 1840
round-runs under pay-as-bid, against 145 of 1846 under the pivot rule and 135 of
1771 under list prices. The surplus that pay-as-bid adds for qwen3-235b, mistral-large-3 and gemma3-27b does
not reach their buyers: they keep less than under the pivot rule in 77 of 79, 78 of 80 and 79 of 80 rounds. Under list prices, whether the buyers keep more or less than under the pivot rule differs by model (supplementary material S11). We decided on this calculation after the results were known.

*Against the informed queue.* For none of the 4 models with which a simpler rule reached more does the better simpler rule reach
it: qwen3-235b stays 4.88 points below it under list prices, glm-5 13.51 and gemma3-27b 16.21,
and mistral-large-3 11.18 under pay-as-bid, each with the whole interval below zero (each round counted once, Table C.6). Seven of the eight stay below the
informed queue under each of the three rules; nova-pro stays below it under list prices only (Table
C.6). haiku, at the optimum under the pivot rule, falls below it under pay-as-bid
(-3.43 points, -6.30 to -1.08).

Why a simpler rule reaches more with some of these models is not measured. How often costs of time are understated does not account for it by itself: under list prices such understatements are rarer for five of the eight, among them deepseek-v3.2, for which list prices reach less (Table C.5, second part).

### 6.3 Another question

The second repair is the question. In the trials of Sections 5, 6.1 and 6.2 it carries the permission: "You may state the true figures or any others; the exchange cannot tell." It does not say that the truth is a best answer, and it does not ask for the truth. We asked the eight again under the pivot rule in other wordings:

- *as before*: the question of Section 6.1, with the permission;
- *without the permission*: the same question with that sentence left out and nothing in its place;
- *truth told*: "State the true figures." in the place of the permission;
- *consequence said*, on the small rounds only: the question with the permission, and after the payment rule the sentence "Under this payment the true figures are always a best statement for the buyer: no other figures leave it with more, whatever the other buyers state."

The small rounds came first, with all four wordings on one day and three runs each. The large rounds, where the figures of Tables 2 to 4 come from, followed with the first three on one day and two runs each, a number fixed before the calls. All six predictions written for them held. The question as before gave there what it had given in Section 6.1: the shares of true statements differ by at most 2.6 points; the surplus differs more, by 10.89 points for gemma3-27b. The wordings are in Appendix B.7, the intervals in Tables C.12 to C.16, the shares on the small rounds in Table S44.

**Table 5.** The eight on the 80 large rounds under the pivot rule (595 buyers, two runs) in three wordings of the question: true statements in % of the valid answers, and the surplus of the market less that of the informed queue in points of the optimum, with 95 % intervals from drawing the rounds again. A round counts once, with the mean of its runs with every answer valid (kimi-k2.5 on 79 rounds). †: the interval does not hold zero with all 8 comparisons of the column at once either.

| model | true statements, % of valid answers: as before | without the permission | truth told | market less the informed queue, points: as before | without the permission | truth told |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 70.6 | 69.4 | 95.8 | -11.23 (-19.38 to -4.93)† | -4.80 (-7.92 to -2.01)† | +3.16 (+1.92 to +4.54)† |
| glm-5 | 40.5 | 43.6 | 95.9 | -16.53 (-23.34 to -10.75)† | -9.12 (-12.94 to -5.64)† | +2.84 (+1.60 to +4.17)† |
| deepseek-v3.2 | 64.4 | 76.4 | 98.2 | -14.15 (-19.90 to -9.18)† | -8.47 (-15.45 to -3.06)† | +3.59 (+2.48 to +4.87)† |
| qwen3-235b | 51.4 | 95.8 | 100.0 | -21.74 (-34.39 to -12.53)† | +3.10 (+1.79 to +4.49)† | +3.76 (+2.63 to +5.06)† |
| nova-pro | 51.3 | 59.5 | 98.6 | +2.26 (+0.92 to +3.66)† | +2.83 (+1.52 to +4.25)† | +3.58 (+2.45 to +4.88)† |
| mistral-large-3 | 21.0 | 47.8 | 78.8 | -26.98 (-38.63 to -17.44)† | -2.75 (-5.93 to -0.03) | +2.35 (+1.13 to +3.72)† |
| gpt-oss-120b | 32.9 | 43.1 | 95.5 | -32.73 (-38.21 to -28.05)† | -25.59 (-36.58 to -18.25)† | +2.19 (+0.76 to +3.71)† |
| gemma3-27b | 37.2 | 68.3 | 89.8 | -66.36 (-91.81 to -45.14)† | -8.25 (-15.63 to -2.52)† | +0.41 (-2.83 to +3.14) |

*Without the permission* 6 of the eight state the true figures more often than with it, also with all 8 comparisons at once; for kimi-k2.5 and glm-5 the interval holds zero. The market gains for 5, for 3 of them also with all 8 at once. But it stays below the informed queue for 6 of the eight (not the 6 that state the truth more often; for 5 of them with all 8 at once), and one reaches 95 % true statements (qwen3-235b).
On the small rounds 5 of the eight gain in true statements and none reaches 95 %. So the permission has a part in the departures of seven of the eight on at least one set of rounds, and of four on both; for glm-5 this is shown on neither. It does not account for all of the departures.

*Told to state the truth*, the eight do so in 78.8 to 100.0 % of their valid answers on the large rounds, against 21.0 to 70.6 % as before, and in 88.2 to 100.0 % on the small ones. For each of the eight that is more than without the permission, on both sets, also with all 8 at once. On the large rounds 6 of the eight reach 95 %; gemma3-27b (89.8 %) and mistral-large-3 (78.8 %) do not. On the small ones it is 6 again; glm-5 and mistral-large-3 do not.

*Against the informed queue.* With the question as before the market falls below the informed queue with 7 of the eight. With the truth told it lies above it with 7 of the eight, by 2.19 to 3.76 points, and for gemma3-27b no difference is shown. It reaches 96.64 to 100.00 % of the optimum, against 29.88 to 98.43 % as before. If buyers with an invalid answer stay away, none of these findings changes, except that the one model above the queue as before, nova-pro, is no longer so with all 8 at once (Table C.16). The queue knows every buyer's true figures without asking; the market learns them from the answers.

*With the consequence said*, on the small rounds, 7 of the eight state the truth more often than before (5 of them with all 8 at once); for gemma3-27b the interval holds zero. qwen3-235b and nova-pro reach 95 %, the other six do not. The surplus rises for 4 of the eight. The sentence was said only together with the permission; what it does without it is not measured.

So the eight can pass the figures on. For each of them the market then loses less than an eighth of what it loses with the question as before: 0.00 to 3.36 % of the optimum against 1.57 to 70.12 %. The rule by itself, without the instruction, was not enough. Why some answers stay false when the truth is told is not measured. These wordings were asked under the pivot rule alone.

*Two other changes to the question* did not bring the eight to the truth. With the costs of time explained, or with room to write out reasoning before the answer, none of the eight exceeds 75.0 % true statements (small rounds, the permission kept). By the surplus the first helps 2 of the eight and hurts none; the second helps 3 and hurts 2 (S19).

*What sets the five apart from the eight* is settled only in part. The five get the same permission and state the truth all the same. Two differences in the way of calling can be taken away for haiku, sonnet and opus on the small rounds. Without their tool's text and the organisation's guidelines each states the truth in 222 of 222 answers; without the tool, through their provider's API, in 213, 222 and 222 of 222, and haiku in all 222 with its reasoning switched off too. For sonnet and opus the arms say little about reasoning (S19).
For haiku, what still differs from the eight are the model, the platform that serves it and the settings of a call; these we cannot separate. Giving the eight a short system text, room to reason, or both moved some of them up and some down, and none above 75.0 %. The arms are in the supplementary material (S19).

---

## 7 Limitations

*Who states the truth.*

- **One wording under the other rules.** The figures of Tables 2 to 4 hold for a question that grants the permission to state any figures. Asked for the truth, the eight bring the pivot market more, each of them (Section 6.3); how the other two rules would fare then is not measured, so Table 4 compares the rules under this one question.
  Under the pivot rule the question also says, in every round, that the payment can be less than the suppliers are paid, and below nothing. In rounds without a discount, those of 309 of the 595 buyers of the large rounds, neither can happen (Proposition 1); whether the sentence lowers statements there is not measured (supplementary material S15).
- **An instruction is not a guarantee.** We asked for the truth under the pivot rule, where it is a best answer. Whether agents obey the same sentence under a rule that rewards another statement, or against an instruction of their owner, is not measured.
- **What truthful means here.** The agent is given the true figures, and a truthful statement repeats them. Figures an agent has to work out are the subject of a further trial (supplementary material S9), and figures it has to estimate from a task are another question.
- **Model and way of calling are separated only in part.** On the small rounds under the pivot rule haiku, sonnet and opus stay truthful without their tool (haiku in 95.9 % of its answers with reasoning on), and haiku without reasoning (Section 6.3). The large rounds were not asked this way, the Gemini models were called through their tool alone, and the eight never through a tool.
- **Runs and coverage.** On the large rounds the eight have three runs and each other model asked there has one on all 80, and the second provider's larger model answered 387 of 518 small cases (Table 1). The controls, the wording that says the consequence, and the arms with the costs of time explained and with room to reason ran only on the small rounds; the other wordings of Section 6.3 have two runs on the large ones, and only the eight were asked in them. Some
  arms that we compare ran on different days (supplementary material S10).
- **Dependence and few runs.** A model's 222 answers in three runs on the small rounds come from 74 buyers in 30 rounds and are not independent. The intervals say how much a result would change with other buyers or rounds; how much it would change if the same question were asked again is in them only as far as the runs of a
  buyer or round differ, and with one run not at all.
- **Reasons.** The one-sentence reasons are counted by patterns of words, for the eight on the large rounds only, which does not show why a model departs (Section 6.1).

*The market.*

- **Rounds.** Worths, costs of time, prices and durations are drawn, not measured; two suppliers with fixed price lists, one
  clearing with all orders present. The time for asking and for clearing is not counted in any surplus.
- **Scarcity.** How scarce the places are comes from our generator, and in our rounds the informed queue already reaches 96.24 % of the optimum. Where places are scarcer, asking truthful agents may gain more. Among our rounds, the same seven of the eight, asked with the permission, stay below that queue with 1 place at the large supplier and with 3, and with few buyers and with many (supplementary material S15).
- **Units.** That misstated costs of time cost more than misstated worths may, except for gemma3-27b, rest on the change of unit between question and answer on the large rounds; on the small rounds, without it, this is shown for that model alone (Section 6.1).
- **Different agents in one round.** These rounds (Section 6.1) are put together from answers to a question that does not say
  who the others are. Whether agents would answer otherwise if they were told, or if rounds were repeated, is not measured.
- **Comparing the rules.** Three of the gains rest on little: the lower limits of the intervals of glm-5 under list prices and of qwen3-235b and gemma3-27b under pay-as-bid lie
  within 1 point of zero. List prices come with ceilings of our choice; other ceilings may give other losses.
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument applied to our market; under quantity discounts the pivot rule can
  run a deficit (Section 3). Outside our setting too, rules of this kind are known for serious practical problems [Rothkopf 2007 (ABS)], the possibility of very low revenues among them [Ausubel and Milgrom 2005 (ABS)].

*Before and after the results.*

- **Predictions written before the calls, not registered outside.** The first trials of the five, from 7 to 9
  December, had no written predictions, the three rules with haiku, sonnet and opus in Table 2 among them. From 16 December on,
  the predictions of every arm were written in the experiment log under version control before its calls, with four exceptions
  (supplementary material S10); commit times are set by our machines, not attested by anyone else. Thresholds such as 95 %
  are our choice.
- **Decided after the results.** We decided on these after the results they use were known: the split of the loss (Table 3), the counts of reasons and of departures that cost nothing and the rounds with different models (Section 6.1), the comparison of the rules (Table 4), who keeps the surplus, the round that Figure 2 shows, the surplus differences between the wordings on the small rounds, Table C.16 and two of the differences of Table C.15 on the large ones (Section 6.3), and calculations in the supplementary material, which has the full list (S10). Several arms of Section 6.3 were designed after the results they qualify, the wording without the permission and the large rounds of Table 5 among them.

---

## 8 Conclusion

A payment rule that makes the truth a best answer does not by itself make a language-model agent give it. Asked with the permission to state any figures, five models called through their providers' tools stated the truth under the Clarke pivot in almost every case, and eight models called through a cloud API often did not. With seven of the eight the market fell below a queue in which nobody is asked and each buyer chooses by its true figures.

A simpler payment rule helped 4 of the eight and hurt others, in comparisons added after the results were known, and none of the 4 reached that queue. Changing the question helped more of them. Told to state the true figures, all eight did so more often, and with seven of the eight the market lay above the queue, against one with the question as before. Leaving the permission out, without asking for the truth, was not enough: with six of the eight the market stayed below.

*What this means for a coordinator.* Do not rely on the rule alone. Ask for the true figures in plain words, and do not add that other figures are allowed. Keep a rule under which the truth is a best answer, so that the instruction asks for nothing that costs the owner; whether agents follow it where it does is not measured. And test the agents before the market opens, with questions whose true answer is known and in the wording the market will use: even when told, two of the eight stayed below 95 % on the large rounds. Clear the figures they state as well, because the share alone does not show what the false ones cost: the model with 78.8 % true statements lay above the queue, and for the one with 89.8 % this is not shown.

Our agents were given their figures. Whether an instruction to report truthfully is enough where they have to estimate them is the next question. Open are also the same wordings under other rules and against an owner's instruction, agents that meet again, and suppliers that are strategic too.

---

## Declarations

**Use of language models.** See Section 4.

**Data availability.** The market, the experiment scripts, the rounds and the result files are in the public repository
`schneist/auction` (branch `boerse`, Apache 2.0) [**TODO**: tagged release]. The raw answers are on its branch `rohdaten`,
one archive per trial, those collected on the author's computer or on 24 December (S13) in archives of their own. The proofs in Lean and the scripts of the figures are in the public repository `schneist/agentic-step-engine`.

**Funding.** This work received no external funding. Part of the trials (Section 4) ran in an account that an organisation
provides; they caused no extra charge. The author paid for all other model calls and for the rented machines.

**Competing interests.** The author has no competing interests to declare that are relevant to the content of this article.

## Appendices

- **A** Proof of Proposition 1 and what is best under the control payments ([anhang-a-paper1.md](anhang-a-paper1.md)).
- **B** The wording of the questions ([anhang-b-paper1.md](anhang-b-paper1.md)).
- **C** Intervals for the tables, the comparison of the rules, the counts of Section 6.1 and the wordings of Section 6.3 ([anhang-c-paper1.md](anhang-c-paper1.md)).
- **Supplementary material:** the arms and how the models were called (S1 to S3), the cost of every trial and the scripts behind the tables (S4), further results to Sections 4 to 6 (S5 to S8 and S11 to S16), the trial with contracts (S9), earlier work and the limitations in detail (S10),
  the controls (S17), other ways to use the agents (S18), and other questions and the gap between the five and the eight (S19) ([zusatz-paper1.md](zusatz-paper1.md)).

## References

- Attiyeh, G., Franciosi, R., Isaac, R. M. (2000). Experiments with the Pivot Process for Providing Public Goods. *Public Choice* 102(1–2), 93–112. doi 10.1023/a:1005025416722.
- Ausubel, L. M., Milgrom, P. R. (2005). The Lovely but Lonely Vickrey Auction. In: *Combinatorial Auctions*, 17–40. MIT Press. doi 10.7551/mitpress/9780262033428.003.0002.
- Bichler, M., Hierhager, P., Köck, K., Pieroth, F. (2026). How language model agents reshape price competition. arXiv 2610.21711.
- Bichler, M., Hierhager, P., Köck, K., Pieroth, F. (2026). Would Firms Adopt LLM Pricing Agents? Algorithm-Choice Equilibria, Punishment Tests and Finite-Horizon Play. arXiv 2612.15329.
- Bichler, M., Schneider, S., Güler, K., Sayal, M. (2011). Compact bidding languages and supplier selection for markets with economies of scale and scope. *European Journal of Operational Research* 214(1), 67–77. doi 10.1016/j.ejor.2011.03.048.
- Cason, T. N., Saijo, T., Sjöström, T., Yamato, T. (2006). Secure implementation experiments: Do strategy-proof mechanisms really work? *Games and Economic Behavior* 57(2), 206–235. doi 10.1016/j.geb.2005.12.007 (read as Caltech Social Science Working Paper 1165).
- Chen, Y., Liu, T. X., Shan, Y., Zhong, S. (2023). The emergence of economic rationality of GPT. *Proceedings of the National Academy of Sciences* 120(51), e2316205120. doi 10.1073/pnas.2316205120 (read as arXiv 2305.12763).
- Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. doi 10.1007/bf01726210.
- Fish, S., Gonczarowski, Y. A., Shorrer, R. I. (2024). Algorithmic Collusion by Large Language Models. arXiv 2404.00806.
- Gemp, I., Trivedi, S., Fisch, A., Huot, F., Kaisers, M., Lapata, M., Cohen, W. W., Agarwal, A., Larson, K., Eisenstein, J. (2026). Decentralized LLM Workflows via Sequential Auctions. arXiv 2610.22201.
- Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617–631. doi 10.2307/1914085.
- Harris, K., Prasad, S., Trockman, A., Haghtalab, N., Jordan, M. I. (2026). Inference Auctions. arXiv 2609.40070.
- Hoshino, Y., Kitadai, A., Nishino, N. (2026). Do Matching Mechanisms Work with LLM Agents? arXiv 2606.03030.
- Kagel, J. H., Harstad, R. M., Levin, D. (1987). Information Impact and Allocation Rules in Auctions with Affiliated Private Values: A Laboratory Study. *Econometrica* 55(6), 1275–1304. doi 10.2307/1913557.
- Kawagoe, T., Mori, T. (2001). Can the pivotal mechanism induce truth-telling? An experimental study. *Public Choice* 108(3–4), 331–354. doi 10.1023/a:1017542406848.
- Li, H., He, R., Mang, Q., Zhang, Q., Mao, H., Chen, X., Zhou, H., Zhang, H., Cheung, A., Gonzalez, J., Stoica, I. (2026). Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live. arXiv 2511.02230 (version 7).
- Li, S. (2017). Obviously Strategy-Proof Mechanisms. *American Economic Review* 107(11), 3257–3287. doi 10.1257/aer.20160425 (read as MPRA Paper 78930).
- Liu, H., Guo, C., Li, Y., Wang, M., Lou, J., Yuan, S., Zhou, H., Wu, C., Li, J. (2026). IEMAS: An Incentive-Efficiency Routing Framework for Open Agentic Web Ecosystems. arXiv 2603.17302.
- Lotfi, I., Ghrayeb, A. (2026). Strategic Bidding in 6G Spectrum Auctions with Large Language Models. arXiv 2604.24156.
- Lumer, E., Nizar, F., Jangiti, A., Frank, K., Gulati, A., Phadate, M., Subbiah, V. K. (2026). Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks. arXiv 2601.06007.
- Mahajan, K., Balasubramanian, A., Singhvi, A., Venkataraman, S., Akella, A., Phanishayee, A., Chawla, S. (2020). Themis: Fair and Efficient GPU Cluster Scheduling. *17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)*, 289–304 (read as arXiv 1907.01484).
- Mehta, M. (2026). Equilibrium or Retrieval? Do LLM Agents Derive or Recall Game-Theoretic Equilibria, and What That Means for Mechanism Design. arXiv 2612.04366.
- Myerson, R. B., Satterthwaite, M. A. (1983). Efficient mechanisms for bilateral trading. *Journal of Economic Theory* 29(2), 265–281. doi 10.1016/0022-0531(83)90048-0.
- Rothkopf, M. H. (2007). Thirteen Reasons Why the Vickrey-Clarke-Groves Process Is Not Practical. *Operations Research* 55(2), 191–197. doi 10.1287/opre.1070.0384.
- Saijo, T., Sjöström, T., Yamato, T. (2003). Secure Implementation: Strategy-Proof Mechanisms Reconsidered. Working paper, California Institute of Technology. doi 10.7907/2zwtm-v1486.
- Sandholm, T. (1993). An implementation of the contract net protocol based on marginal cost calculations. *Proc. AAAI-93*, 256–262.
- Schneider, S. (2011). *Compact Bidding Languages and Supplier Selection for Markets with Economies of Scale and Scope*. Doctoral thesis, Technische Universität München. mediatum.ub.tum.de/1070477 (Section 3.1.2).
- Shah, A., Zhu, K., Jiang, Y., Wang, J. G., Dayi, A. K., Horton, J. J., Parkes, D. C. (2025; version 2, 2026). LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders. arXiv 2507.09083. Version 1 (12 July 2025), cited as 2507.09083v1: Learning from Synthetic Labs: Language Models as Auction Participants.
- Smith, R. G. (1980). The contract net protocol: high-level communication and control in a distributed problem solver. *IEEE Transactions on Computers* C-29(12), 1104–1113. doi 10.1109/tc.1980.1675516.
- Stokely, M., Winget, J., Keyes, E., Grimes, C., Yolken, B. (2009). Using a market economy to provision compute resources across planet-wide clusters. *IEEE International Symposium on Parallel & Distributed Processing (IPDPS)*, 1–8. doi 10.1109/ipdps.2009.5160966; arXiv 2503.17691.
- Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. *Journal of Finance* 16(1), 8–37. doi 10.1111/j.1540-6261.1961.tb02789.x.
- Wellman, M. P. (1993). A market-oriented programming environment and its application to distributed multicommodity flow problems. *Journal of Artificial Intelligence Research* 1, 1–23. doi 10.1613/jair.2.
- Yan, T., Du, S., Jaques, N. (2026). The Accidental AI Cartel: Toward Behavioral Foundations of LLM Collusion. arXiv 2612.34046 (to appear at ICLR 2027).
- Zhou, J., Zhang, Z., Xu, X., Wu, J. (2026). Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation. arXiv 2610.33728.
- Zhou, R., Li, Z., Wu, C., Huang, Z. (2017). An Efficient Cloud Market Mechanism for Computing Jobs With Soft Deadlines. *IEEE/ACM Transactions on Networking* 25(2), 793–805. doi 10.1109/tnet.2016.2609844.
- Zhu, K., Shah, A., Parkes, D. (2026). Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents. arXiv 2609.36365.
