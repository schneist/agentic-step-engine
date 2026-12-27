---
type: draft
title: "Stoff für den nächsten Artikel, aus Paper 1 herausgenommen (englisch)"
status: draft
updated: 2026-12-27
topic: O#71
---

# Stoff für den nächsten Artikel

Beim Umbau von [entwurf-paper1.md](entwurf-paper1.md) zur dünnen Fassung am 27.12. aus dem Haupttext genommen, Wortlaut und Nummern wie im Stand davor (`9e48ea7`). Der Versuch mit den Verträgen steht mit Tabelle und Vorhersagen weiter im Zusatzmaterial von Paper 1 (S9), damit dort kein gelaufener Versuch fehlt.
Zwei Sätze hier gelten seit Versuch 75 nur noch eingeschränkt (Übergabe in [ANFRAGE_GUTACHTEN_V75_EINORDNUNG.md](ANFRAGE_GUTACHTEN_V75_EINORDNUNG.md), Abschnitt 2): Arm B enthält die Erlaubnis, Arm D nicht; und „work out, then a program states“ ist mit der Anweisung „State the true figures.“ nicht verglichen.

#### 6.5.3 When the figures must be worked out

In every other trial a truthful
statement repeats figures the agent was told, so an agent that only returns figures looks truthful. Here it cannot return them. The orders are told as contracts with clients, and the figures follow from them; the true
figures stay those of the small rounds. The goal no longer says "true", and the orders stand under "what its contracts say" instead of "as they truly are" (Appendix B.6). There are five arms, three runs each, all asked on 20 December:

- A, *as contracts*, pivot rule: the same numbers, renamed as contract terms, with nothing to work out.
- B, *in parts*, pivot rule: every figure from 2 on is told as two whole parts that add up to it, for example a client and a second client who buys a copy of the result, or a penalty and staff kept standing
  by.
- C, *in parts*, pay-as-bid: as B, under the rule that charges the stated figures.
- D, *work them out*: the contracts of B without a market, and only the request to work out the
  figures. This is how often a model gets them right when nothing speaks for stating others. On the large rounds the eight's figures from this arm are also put into the market, at the end of this section.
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

With the figures of D the market reaches 98.11 to 100.00 % of the optimum there. For each of the eight it lies above the informed queue (96.24 %) with its whole interval, by 1.97 points (mistral-large-3) to 3.76. With all 8 comparisons tested at once, the lower limit for mistral-large-3 reaches zero (S9). If buyers with an invalid answer stay away, the market still lies above the queue by the estimates, but this is shown for five, not for kimi-k2.5, nova-pro and mistral-large-3 (supplementary material S15). With the statements of B the market reaches 68.10 to 98.84 %. D is higher for seven of the eight, counted either way; for mistral-large-3 the interval holds zero, or D is lower (by 1.74 points) if those buyers stay away. Knowing where the figures go moves the surplus by less than 2 points: with D' the market lies above the queue for each of the eight (with all 8 tested at once not shown for deepseek-v3.2), or for six if those buyers stay away.

Errors remain. The eight give the true figures in 65.3 to 99.8 % of their valid answers in D, up to 74 of 1785 answers are invalid, and a single round can fall to 8.3 % of its optimum. D and B differ in the goal, the market and the rule at once, so we do not say which of them makes the difference.

## 7 What a coordinator can rely on

A coordinator, a provider among its customers or a company among its teams, decides on the payment rule, on the question and on what is done with the figures. It does not decide which model an owner sends, and it does not see
the owner's true figures. But it can test an agent before the market opens: with orders of its own making, whose true figures it knows, and with the same model as every buyer of the round, as in our trials. An owner can test the agent it is about to send in the same way.

With agents like seven of the eight, the pivot rule alone does not protect the market. It guarantees that no departure gains, and none of the 7436 we could count did (S7); but it says nothing about agents that do not give the best answer (Section 6.1).
That a departure can cost its own buyer nothing, as most of those of the eight do, is related to a point of Saijo, Sjöström and Yamato [2003 (FT)] on
strategy-proof rules: the truth may not be the only dominant strategy, and using the wrong one may lead to the wrong outcome.
Ours is weaker: ties in single rounds. 

The advice, in the order of the decisions: test; if the figures are good enough, use the pivot rule; if not, change the task, the rule or the use of the figures.

*Test the agent first.* There are two tests. The first asks whether the agent states the truth: twenty buyers drawn under the pivot rule gave the same verdict as all of a model's answers in at least 99.6 % of the draws (eleven models, small rounds). We do not call this a finished test;
thresholds and error rates for models near the line of 90 % are open. The second asks what the errors cost: clear the stated figures of many rounds and compare with the optimum. How many rounds that takes is not measured, and a test with one model in every seat does not show what the agent costs among other models. The second test decides: nova-pro departs in almost half of its answers on the large rounds and yet reaches 98.17 % of the optimum. Where the loss is large, look at the costs of time first (Table 3).

*Have the agent work the figures out, and a program state them.* With figures the eight only worked out from contracts, the pivot market lay above the informed queue for each of them, and for five of them however invalid answers are counted (Section 6.5.3). Asked to state the figures of the same contracts under the pivot rule, at least six of the eight stayed below it by the estimates. Stating them in the market also costs more: 0.42 USD for 1000 calls, against 0.20 for working them out.
This is for the owner to do; a coordinator can recommend it but not see whether it is done. Under the pivot rule it suits the owner as far as the figures are right.
That a program states them is not tried yet. What remains are wrong sums, parts left out and answers a program cannot read, so test this too; we know it only for sums of at most two stated parts.

*Or choose the rule for the agents that come.* Which rule reaches the most surplus depends on the agents as well as on the theorem
(Section 6.2). A coordinator who knows which models answer can test them under each rule before choosing one. Under every rule seven of the eight stayed below the informed queue. And the surplus does not say who keeps it: under pay-as-bid the buyers of each of the eight kept less than under the
pivot rule in at least 77 of the 79 or 80 rounds compared (supplementary material S11).

*Or, if the costs of time come out wrong, use averages in their place.* For six of the eight, average amounts would
have served the market better than the amounts they stated (Section 6.3). This is a calculation: whoever uses averages has to tell the agents, and what they state then is not measured. Averages, not zero: with zero the market would lose most of its surplus even at true worths. The question should still ask for the costs of time (Section 6.3), and the coordinator has to know which requests lose by
waiting, and roughly how much. But averages give up most of what a market gains with truthful agents, and with them the pivot rule no longer makes the true worth a best answer for every buyer.

*Or let the agents choose, with room to reason.* Then the market gives way to a queue at list prices in which each agent chooses its supplier. Without room 6 of the eight chose badly (Section 6.3). With it 6 came within 5 points of the informed queue; the
other two did best when they stated figures without room (Table 6). We know this only after the fact: a coordinator has to pay for the
longer answers and test both ways.

*State the rule, and state it correctly.* An agent that states to the market sees only the description. When twice or half the payment was described, opus and both Gemini models
mostly stated half or double the worth, though under the pivot rule they had stated the truth in almost every answer (Section 6.5.1).
A missing description matters too: two of the five models often stated less than the worth when the payment was left out (Section 6.5.2). What the lower statements cost we did not measure.

*Compared with earlier work.* Our five agree with the finding that frontier models are close to truthful in second-price auctions (Section 2). Of our eight, three (kimi-k2.5, glm-5, mistral-large-3) resemble in part the weaker models that bid below the value there (supplementary material S10).
