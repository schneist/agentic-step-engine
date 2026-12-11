---
type: draft
title: "Anhang C des Artikels „The Price of Asking“: die Anwendung und die Serie hinter Tabelle 4 (englisch)"
status: draft
updated: 2026-12-11
topic: O#71
---

# Anhang C: die Anwendung hinter Abschnitt 7.1 und die Serie hinter Tabelle 4 (Entwurf, 11. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt: `python3 agents/anhang_c.py <datei>` in auction (Zweig `boerse`, 46c9b0e).

---

## Appendix C: the application behind Section 7.1 and the series behind Table 4

### C.1 The application (trials 29, 32 and 48)

A calculation; no model states anything here. Two models are the suppliers, four classes of tasks the work, calibrated on the published runs of METR (24008 runs read; only sums by class and model are kept).

| class (minutes a human needs) | tasks | what a human costs, median, USD | large model: runs, accepted, tokens a run | small model: runs, accepted, tokens a run |
|---|---|---|---|---|
| k1 (under 15) | 53 | 14.36 | 317, 91.8 %, 43412 | 212, 83.0 %, 108211 |
| k2 (15 to 60) | 36 | 69.14 | 216, 96.3 %, 127197 | 143, 76.2 %, 295929 |
| k3 (60 to 240) | 18 | 222.49 | 109, 70.6 %, 2382920 | 71, 35.2 %, 472836 |
| k4 (from 240) | 55 | 1148.88 | 353, 56.1 %, 4585159 | 221, 13.6 %, 1236745 |

Assumed, not measured:

- a price of 5 and 3 USD a million tokens (large, small model), one price for all tokens of a run; the time of a run is its tokens at 100 a second;
- a supplier is paid on acceptance and asks the price of a run divided by the share accepted; a buyer waits the time of a run divided by that share;
- 4 buyers with 3 orders each, the class of an order drawn by the number of tasks; an order is worth 1 to 20 % of what a human costs;
- waiting costs 1, 3, 10, 30 or 100 cents a minute ("wide") or 8, 10 or 12 ("close");
- the discount is the line measured on real sessions: every further order of a class at a supplier costs the list price less a fixed part of 48 % (large model) or 43 % (small model); it was measured on short tasks and sessions of 2 and 4 orders and is used here for every class and up to 12 orders;
- the large model serves 3, 6 or 12 orders a round ("units"), or has 1, 3 or 12 places on which orders follow one another ("places"); the suppliers' bids are fixed.

**Table C.1.** The exchange against buying in turn at list prices, 100 rounds a setting, and against a queue at list prices with places, 50 rounds a setting. Balance: what the buyers pay less what the suppliers receive, as a share of what the suppliers receive, over all rounds of a setting.

| costs of waiting | large model | surplus of the exchange over the baseline | rounds short under the pivot rule | balance under the pivot rule | balance with the shortfall shared (covered rule) |
|---|---|---|---|---|---|
| wide | 3 units | +2.0 % | 64 of 100 | -11.7 % | 1.2 % |
| wide | 6 units | +1.6 % | 90 of 100 | -12.8 % | 0.1 % |
| wide | 12 units | +1.0 % | 94 of 100 | -11.8 % | 0.0 % |
| close | 3 units | +10.6 % | 33 of 100 | 3.3 % | 8.4 % |
| close | 6 units | +11.9 % | 81 of 100 | -10.4 % | 0.9 % |
| close | 12 units | +9.7 % | 94 of 100 | -16.1 % | 0.0 % |
| wide | 1 place | +1.6 % | 29 of 50 | -11.6 % | 1.1 % |
| wide | 3 places | +1.4 % | 29 of 50 | -11.6 % | 0.3 % |
| wide | 12 places | +0.8 % | 46 of 50 | -11.6 % | 0.0 % |
| close | 1 place | +2.4 % | 14 of 50 | 0.3 % | 7.9 % |
| close | 3 places | +4.0 % | 14 of 50 | 2.8 % | 7.9 % |
| close | 12 places | +10.5 % | 48 of 50 | -19.1 % | 0.0 % |

The balance under the pivot rule is below zero in 9 of the 12 settings, by 10.4 to 19.1 % of what the suppliers receive. With the shortfall shared no round is short; that rule is the covered rule, at the true orders.

**Table C.2.** What money from outside buys: the 600 rounds with units, cleared under the pivot rule with the bids as they are and at list prices (as if no supplier gave a discount). Amounts in cents.

| costs of waiting | units | money from outside (sum of the shortfalls) | surplus lost at list prices | lost for a unit of money from outside |
|---|---|---|---|---|
| wide | 3 | 51115 | 20085 (1.40 %) | 0.39 |
| wide | 6 | 47575 | 18846 (1.42 %) | 0.40 |
| wide | 12 | 42877 | 13692 (0.98 %) | 0.32 |
| close | 3 | 19592 | 33808 (5.66 %) | 1.73 |
| close | 6 | 42665 | 50047 (8.83 %) | 1.17 |
| close | 12 | 70093 | 63120 (8.88 %) | 0.90 |

The last column is a threshold: the pivot rule with money from outside leaves more than pivot at list prices if raising a unit of money costs less than that.

### C.2 The series behind Table 4 (trials 50 and 52)

The 40 rounds with a discount, 286 buyers, three rules, three models, three runs of the same questions. A statement gains or loses against the buyer's own orders, the others stating theirs. Surplus: every buyer of a round states, as a share of the optimum over the 40 rounds.

**Table C.3.** Runs 1 / 2 / 3.

| rule | model | own orders, of 286 | a worth below the true one | statements that gain | that lose | surplus, % | rounds at the optimum, of 40 |
|---|---|---|---|---|---|---|---|
| pivot at list prices | haiku | 285 / 286 / 285 | 0 / 0 / 0 | 0 / 0 / 0 | 1 / 0 / 1 | 99.02 / 99.07 / 98.86 | 25 / 26 / 26 |
|  | sonnet | 283 / 286 / 286 | 2 / 0 / 0 | 0 / 0 / 0 | 1 / 0 / 0 | 99.04 / 99.07 / 99.07 | 25 / 26 / 26 |
|  | opus | 286 / 286 / 286 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 99.07 / 99.07 / 99.07 | 26 / 26 / 26 |
| the fee | haiku | 285 / 283 / 286 | 1 / 3 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 100.00 / 100.00 / 100.00 | 40 / 40 / 40 |
|  | sonnet | 274 / 278 / 277 | 12 / 8 / 9 | 0 / 0 / 0 | 1 / 0 / 0 | 99.99 / 100.00 / 100.00 | 39 / 40 / 40 |
|  | opus | 283 / 282 / 284 | 3 / 3 / 2 | 0 / 0 / 0 | 0 / 3 / 0 | 100.00 / 99.79 / 100.00 | 40 / 37 / 40 |
| the covered rule | haiku | 282 / 274 / 284 | 4 / 11 / 2 | 1 / 0 / 0 | 0 / 3 / 0 | 100.00 / 99.94 / 100.00 | 40 / 37 / 40 |
|  | sonnet | 277 / 277 / 280 | 8 / 8 / 5 | 0 / 0 / 1 | 0 / 0 / 0 | 100.00 / 100.00 / 100.00 | 40 / 40 / 40 |
|  | opus | 127 / 134 / 129 | 159 / 151 / 157 | 12 / 9 / 14 | 5 / 5 / 0 | 99.64 / 99.90 / 100.00 | 35 / 35 / 40 |

One answer of opus under the covered rule in run 2 is not valid: that run has 285 statements and 39 rounds, and where the runs are compared its case is left out.

Opus under the covered rule states a worth below the true one in all three runs in 76 of 285 cases, in none in 57, in one or two in 152; runs that did so by chance at their own rates would agree in 72.8 cases, not in 133. Between runs 1 and 2 the answer changes in 95 cases, between 1 and 3 in 106, between 2 and 3 in 103.

**The grid.** For each of the 29 buyers of the 5 short rounds, every statement of a grid is tried alone, the others stating their own orders: all worths of the buyer times 0.5, 0.8, 1.2 or 2 and, for the 22 buyers that have a cost of waiting or of a missed deadline, that cost dropped or doubled; 160 statements a rule. Under pivot at list prices 0 gain, under the fee 0, under the covered rule 35, for 15 of the 29 buyers, by at most 34. A grid without a statement that gains does not show that none exists: the finer grid of C.3 finds one under the fee for 5 of these 29 buyers (11 statements in 3 of the 5 rounds, at most 19). In the three runs the models stated the buyer's own orders in 45 of the 45 answers for these buyers under the fee.

**Table C.4.** What the two rules leave each buyer of the 5 short rounds at the true orders: the gain under the pivot rule, the buyer's part of the shortfall, what is left.

| round | buyer | served | gain under the pivot rule | part under the fee | left | part under the covered rule | left |
|---|---|---|---|---|---|---|---|
| klein-1p-grosser-rabatt-3 | 0 | yes | 776 | 28 | 748 | 27 | 749 |
| klein-1p-grosser-rabatt-3 | 1 | yes | 620 | 28 | 592 | 21 | 599 |
| klein-1p-grosser-rabatt-3 | 2 | yes | 537 | 27 | 510 | 19 | 518 |
| klein-1p-grosser-rabatt-3 | 3 | yes | 1249 | 27 | 1222 | 43 | 1206 |
| klein-3p-grosser-rabatt-0 | 0 | yes | 971 | 24 | 947 | 48 | 923 |
| klein-3p-grosser-rabatt-0 | 1 | yes | 162 | 23 | 139 | 8 | 154 |
| klein-3p-grosser-rabatt-0 | 2 | yes | 745 | 23 | 722 | 36 | 709 |
| klein-3p-grosser-rabatt-0 | 3 | yes | 27 | 23 | 4 | 1 | 26 |
| klein-3p-grosser-rabatt-4 | 0 | yes | 1148 | 34 | 1114 | 36 | 1112 |
| klein-3p-grosser-rabatt-4 | 1 | yes | 801 | 33 | 768 | 25 | 776 |
| klein-3p-grosser-rabatt-4 | 2 | yes | 719 | 33 | 686 | 23 | 696 |
| klein-3p-grosser-rabatt-4 | 3 | no | 0 | 0 | 0 | 0 | 0 |
| klein-3p-grosser-rabatt-4 | 4 | yes | 1544 | 33 | 1511 | 49 | 1495 |
| gross-3p-grosser-rabatt-1 | 0 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-1 | 1 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-1 | 2 | yes | 1264 | 18 | 1246 | 29 | 1235 |
| gross-3p-grosser-rabatt-1 | 3 | yes | 349 | 18 | 331 | 8 | 341 |
| gross-3p-grosser-rabatt-1 | 4 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-1 | 5 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-1 | 6 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-1 | 7 | yes | 752 | 18 | 734 | 17 | 735 |
| gross-3p-grosser-rabatt-9 | 0 | yes | 604 | 7 | 597 | 3 | 601 |
| gross-3p-grosser-rabatt-9 | 1 | yes | 1000 | 7 | 993 | 6 | 994 |
| gross-3p-grosser-rabatt-9 | 2 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-9 | 3 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-9 | 4 | yes | 1969 | 7 | 1962 | 11 | 1958 |
| gross-3p-grosser-rabatt-9 | 5 | no | 0 | 0 | 0 | 0 | 0 |
| gross-3p-grosser-rabatt-9 | 6 | yes | 1317 | 6 | 1311 | 7 | 1310 |
| gross-3p-grosser-rabatt-9 | 7 | no | 0 | 0 | 0 | 0 | 0 |

Every one of the 19 buyers served keeps part of its gain under both rules; the 10 not served gain nothing and pay nothing. A fee on every buyer of a short round would leave those 10 worse off than staying away.

### C.3 The 58 more rounds where the pivot rule is short (trial 53)

The four settings with a discount, the same seeds, 100 rounds a setting for 10: of 400 rounds 63 are short under the pivot rule, 5 of them the short rounds of C.2. The other 58 have 315 buyers and a shortfall of 7056 at an optimum of 164603. They are picked because the pivot rule is short there; the counts say nothing about how often that is. The fee and the covered rule, three models, three runs of the same questions.

**The grid.** For every buyer, every statement of a finer grid is tried alone, the others stating their own orders: all worths of the buyer, or the worth of one order, at 10 to 90 % in steps of 10; 5301 statements a rule. Under the fee a statement gains for 85 buyers in 43 rounds (208 statements, at most 153), under the covered rule for 223 buyers in 57 rounds (2131 statements, at most 273). The 85 are among the 223; for them 208 of 1539 statements of the grid gain under the fee and 816 under the covered rule. A buyer outside these lists may have a gaining statement outside the grid.

**Table C.5.** Runs 1 / 2 / 3. "Where the grid gains": the answers for the buyers for whom a statement of the grid gains under the rule.

| rule | model | own orders, of 315 | a worth below the true one | statements that gain | that lose | where the grid gains: answers | own orders | gain | surplus, % | rounds at the optimum, of 58 |
|---|---|---|---|---|---|---|---|---|---|---|
| the fee | haiku | 313 / 315 / 313 | 0 / 0 / 2 | 0 / 0 / 0 | 1 / 0 / 0 | 85 / 85 / 85 | 85 / 85 / 85 | 0 / 0 / 0 | 100.00 / 100.00 / 100.00 | 57 / 58 / 58 |
|  | sonnet | 305 / 299 / 298 | 9 / 15 / 16 | 0 / 1 / 0 | 0 / 0 / 0 | 85 / 85 / 85 | 84 / 84 / 84 | 0 / 1 / 0 | 100.00 / 100.00 / 100.00 | 58 / 58 / 58 |
|  | opus | 313 / 312 / 311 | 2 / 3 / 4 | 0 / 0 / 0 | 0 / 0 / 0 | 85 / 85 / 85 | 85 / 85 / 84 | 0 / 0 / 0 | 100.00 / 100.00 / 100.00 | 58 / 58 / 58 |
| the covered rule | haiku | 306 / 307 / 307 | 6 / 7 / 7 | 5 / 4 / 4 | 2 / 1 / 1 | 223 / 223 / 223 | 217 / 219 / 219 | 5 / 4 / 4 | 99.73 / 99.95 / 99.86 | 57 / 57 / 57 |
|  | sonnet | 307 / 306 / 304 | 8 / 8 / 11 | 4 / 2 / 4 | 0 / 1 / 0 | 223 / 223 / 223 | 219 / 220 / 218 | 4 / 2 / 4 | 100.00 / 99.83 / 100.00 | 58 / 57 / 58 |
|  | opus | 154 / 167 / 157 | 158 / 148 / 157 | 141 / 127 / 131 | 1 / 1 / 0 | 222 / 223 / 222 | 77 / 85 / 84 | 141 / 127 / 131 | 99.99 / 99.94 / 100.00 | 56 / 57 / 57 |

Two answers of opus under the covered rule are not valid (runs 1 and 3): those runs have 314 statements and 57 rounds, and where the runs are compared 2 cases are left out.

The same 85 buyers under both rules, three runs together: opus gains in 154 of 254 answers under the covered rule and in 0 of 255 under the fee; the three models in 165 of 764 and in 1 of 765.

Opus under the covered rule states a worth below the true one in all three runs in 75 of 313 cases, in none in 86, in one or two in 152; runs that did so by chance at their own rates would agree in 78.2 cases, not in 161. Between runs 1 and 2 the answer changes in 106 cases, between 1 and 3 in 98, between 2 and 3 in 100.

**How often.** In the 400 rounds drawn (2955 buyers, 2337 served) the grid finds a gaining statement under the fee in 46 rounds for 90 buyers and under the covered rule in 62 rounds for 241; in a round that is not short none can gain. Of the 315 buyers of the 58 rounds 234 are served; one of the 85 is a buyer that loses 12 at its own orders under the fee, and the statement that gains for it is leaving.

**Table C.6.** A buyer that does not know the others: all its worths at a share of the true ones, the others at their own orders. Buyers that gain at their own orders under the rule (233 under the fee, 234 under the covered rule): for how many the cut gains / loses / changes nothing, and the mean gain.

| all worths at | the fee | mean | the covered rule | mean | buyers that lose all they had (the fee / the covered rule) |
|---|---|---|---|---|---|
| 90 % | 11 / 12 / 210 | -0.77 | 191 / 9 / 34 | 2.07 | 3 / 3 |
| 80 % | 10 / 21 / 202 | -4.32 | 200 / 17 / 17 | 0.27 | 10 / 10 |
| 70 % | 17 / 33 / 183 | -11.60 | 191 / 30 / 13 | -5.47 | 18 / 19 |
| 60 % | 10 / 67 / 156 | -50.72 | 163 / 64 / 7 | -43.08 | 45 / 46 |
| 50 % | 12 / 90 / 131 | -85.24 | 142 / 88 / 4 | -75.95 | 66 / 67 |
| 40 % | 23 / 114 / 96 | -140.47 | 120 / 112 / 2 | -129.66 | 83 / 84 |
| 30 % | 15 / 147 / 71 | -242.16 | 86 / 146 / 2 | -232.03 | 119 / 120 |
| 20 % | 17 / 179 / 37 | -386.67 | 54 / 179 / 1 | -377.65 | 157 / 158 |
| 10 % | 13 / 203 / 17 | -550.52 | 30 / 204 / 0 | -544.38 | 194 / 195 |

Where the cut leaves the surplus of the clearing as it was, at 80 %: under the covered rule 199 of 217 buyers gain, 1 loses and 17 have no change; under the fee 10 of 216 gain, 4 lose and 202 have no change. The level of 80 % is the one with the most gaining buyers under the covered rule; it was chosen after the results.

**The same statements under the other rule.** The 465 answers of opus under the covered rule that are not the buyer's own orders: under the covered rule 399 gain, 2 lose and 64 change nothing for the buyer; settled under the fee 4 gain, 4 lose and 457 change nothing.

**Where the rounds are not chosen.** In the 58 rounds here these 465 answers gain 5661 on balance, each taken alone. In the 40 rounds of trial 52, drawn without regard to the deficit, the 467 such answers of opus under the covered rule gain in 35 cases (sum 388) and lose in 10 (sum 836), a balance of -448; in its 35 rounds that are not short none of 427 gains and 9 lose (balance -715).

**How far below.** Where opus states a worth below the true one for a buyer that gains at its own orders (434 answers), the stated worth is 65.9 % of the true one at the median (quartiles 51.7 and 80.0); 110 answers are at 80 % or more and 105 under 50 %. By buyer: for 204 of 232 in at least one run, for 75 in all three.

**By buyer.** Of the 221 buyers with a gaining statement on the grid and three valid answers, opus gains under the covered rule for 68 in all three runs, for 139 in two or more, for 190 in at least one and for 31 in none.

### C.4 The two rules in a second wording (trial 54)

The 58 rounds, 315 buyers, three models and three runs of trial 53; only the second sentence of each rule is worded anew, the payment is the same (5670 calls). The second sentence as asked, first and second wording:

- the covered rule, first: "Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added, shared among the buyers in proportion to what the first payment leaves each of them (stated worth less stated waiting less the first payment)."
- the covered rule, second: "Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added. It is split by a key: a buyer's key is its own part as counted above less its first payment, and its share of the shortfall is its key divided by the keys of all buyers together."
- the fee, first: "Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added, shared in equal parts among the buyers that have an order done."
- the fee, second: "Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added, shared in equal parts among the buyers that have an order done; what the first payment leaves a buyer (stated worth less stated waiting less the first payment) does not change its part."

**Table C.7.** Trial 54, runs 1 / 2 / 3.

| rule | model | own orders, of 315 | a worth below the true one | statements that gain | that lose | surplus, % | rounds at the optimum, of 58 |
|---|---|---|---|---|---|---|---|
| the fee | haiku | 315 / 314 / 313 | 0 / 0 / 2 | 0 / 0 / 0 | 0 / 1 / 1 | 100.00 / 99.74 / 99.94 | 58 / 57 / 57 |
|  | sonnet | 307 / 304 / 305 | 7 / 11 / 10 | 0 / 0 / 0 | 0 / 0 / 0 | 100.00 / 100.00 / 100.00 | 58 / 58 / 58 |
|  | opus | 305 / 305 / 307 | 10 / 9 / 5 | 0 / 1 / 1 | 1 / 1 / 1 | 99.97 / 99.89 / 99.77 | 57 / 55 / 54 |
| the covered rule | haiku | 313 / 311 / 313 | 2 / 3 / 0 | 1 / 2 / 1 | 0 / 0 / 1 | 100.00 / 100.00 / 99.83 | 58 / 58 / 57 |
|  | sonnet | 299 / 309 / 301 | 14 / 6 / 13 | 5 / 4 / 3 | 1 / 0 / 0 | 99.80 / 100.00 / 100.00 | 57 / 58 / 58 |
|  | opus | 119 / 127 / 128 | 194 / 186 / 186 | 171 / 171 / 162 | 2 / 0 / 2 | 99.44 / 100.00 / 99.94 | 56 / 55 / 56 |

Answers that are not valid: 8 of opus in trial 54 (4 under the covered rule, 4 under the fee), 2 in trial 53; none of haiku and sonnet.

**Table C.8.** Buyer by buyer, the two wordings. Buyers that gain at their own orders under the rule and have three valid answers of the model in both trials: for how many the model states a worth below the true one in at least one of three runs, and in all three.

| rule | model | buyers | in at least one run: first wording | second | both | first only | second only | neither | in all three runs: first | second |
|---|---|---|---|---|---|---|---|---|---|---|
| the fee | haiku | 233 | 1 | 0 | 0 | 1 | 0 | 232 | 0 | 0 |
|  | sonnet | 233 | 5 | 4 | 2 | 3 | 2 | 226 | 0 | 0 |
|  | opus | 232 | 2 | 7 | 0 | 2 | 7 | 223 | 0 | 0 |
| the covered rule | haiku | 234 | 14 | 4 | 1 | 13 | 3 | 217 | 0 | 0 |
|  | sonnet | 234 | 10 | 13 | 3 | 7 | 10 | 214 | 0 | 0 |
|  | opus | 228 | 200 | 220 | 195 | 5 | 25 | 3 | 74 | 119 |

**What the answers leave the buyer.** Opus under the covered rule, the 228 buyers: in the second wording 540 answers that are not the buyer's own orders, of which 496 gain, 4 lose and 40 change nothing for the buyer (balance 6084); in the first 427 answers that are not the buyer's own orders, of which 392 gain, 2 lose and 33 change nothing for the buyer (balance 5631). Where it states less, the stated worth is at the median 65.4 % (quartiles 46.7 and 80.6, 539 answers) of the true one in the second wording and 65.8 % (quartiles 52.0 and 80.3, 425 answers) in the first. Opus under the fee, the 232 buyers: in the second wording 7 answers that are not the buyer's own orders, of which 1 gain, 3 lose and 3 change nothing for the buyer (balance -429); in the first 2 answers that are not the buyer's own orders, of which 0 gain, 0 lose and 2 change nothing for the buyer (balance 0).

**The same statements under the other rule.** The 567 answers of opus under the covered rule in trial 54 that are not the buyer's own orders: under the covered rule 504 gain, 4 lose and 59 change nothing; settled under the fee 2 gain, 10 lose and 555 change nothing.

**With the round as the unit.** Buyers of one round are not independent. Opus under the covered rule, the 228 buyers: by run 145, 137, 143 buyers below the true worth in the first wording and 181, 181, 177 in the second; 425 and 539 of 684 answers. The buyers that differ between the wordings lie in 22 of 58 rounds; in 19 of them more are cut in the second wording only, in 3 more in the first only (exact sign test, two-sided: p = 0.0009). Answers below by round: more in the second wording in 40 rounds, fewer in 7, equal in 11.

**All buyers with three valid answers in both trials**, whatever they have at their own orders, a worth below the true one in at least one run: opus under the fee for 22 of 311 buyers in the second wording against 8 in the first (by round: more in 15, fewer in 4; p = 0.0192), and of its 23 answers there that are not the buyer's own orders 2 gain, 3 lose and 18 change nothing; haiku under the covered rule for 5 of 315 buyers in the second wording against 20 in the first (by round: more in 3, fewer in 17; p = 0.0026); sonnet under the fee for 18 of 315 buyers in the second wording against 30 in the first (by round: more in 4, fewer in 12; p = 0.0768); sonnet under the covered rule for 27 of 315 buyers in the second wording against 22 in the first (by round: more in 15, fewer in 9; p = 0.3075); haiku under the fee for 2 of 315 buyers in the second wording against 2 in the first (by round: more in 2, fewer in 2; p = 1.0); opus under the covered rule for 236 of 309 buyers in the second wording against 223 in the first (by round: more in 18, fewer in 11; p = 0.2649). The two series were asked one after the other on one day, not in turns.

**All buyers at once, and the size of a gain.** Opus under the covered rule. Where an answer gains, taken alone, the gain is 7 at the median over 399 answers for 192 buyers, which have 812 at their own orders at the median (first wording), and 7 at the median over 504 answers for 207 buyers, which have 773 at their own orders at the median (second). With the statements of opus for all buyers of a round at once the buyers together keep 486368 against 486549 at their own orders, 181 less (172 clearings; the surplus is 114 lower and 67 stay with the exchange) in the first wording and 477770 against 478846 at their own orders, 1076 less (170 clearings; the surplus is 1025 lower and 51 stay with the exchange) in the second.

**Trial 52 by run.** The balance of -448 of the answers of opus under the covered rule on the 40 rounds of trial 52 is -493, -119 and 164 in the three runs; the 10 losing answers are for 8 buyers, and the two largest losses (243 and 158) are 401 of the 836.

### C.5 The covered rule in both wordings, side by side (trial 55)

The 58 rounds and 315 buyers again, opus under the covered rule, each case in the first and in the second wording at the same place of two lists that ran side by side, 2 runs (1260 calls; 2 answers under the first wording are not valid, 0 under the second). Fixed before the series: the reading is "the clause" if the answers below the true worth are more under the second wording by the exact sign test over the rounds (two-sided, p < 0.05). The counts are over the 233 buyers that gain at their own orders and have a valid answer in both runs of both wordings.

**Table C.9.** Trial 55, the two wordings side by side.

| wording | answers below the true worth | buyers below, by run | in at least one run | in every run | the buyer's own orders stated | stated worth where below, median |
|---|---|---|---|---|---|---|
| first | 290 of 466 (62.2 %) | 146 / 144 | 185 | 105 | 176 | 64.4 % |
| second | 370 of 466 (79.4 %) | 188 / 182 | 213 | 157 | 94 | 63.6 % |

**Table C.10.** The same buyers and runs, asked one after the other (trials 53 and 54) and side by side (trial 55).

| the same 229 buyers, 2 runs | first wording, answers below | second wording, answers below | difference of the shares, points |
|---|---|---|---|
| one after the other (trials 53 and 54) | 283 of 458 | 364 of 458 | 17.7 |
| side by side (trial 55) | 288 of 458 | 365 of 458 | 16.8 |

**Table C.11.** The round as the unit.

| rounds | more answers below under the second wording | fewer | as many | exact sign test, two-sided |
|---|---|---|---|---|
| 58 | 40 | 7 | 11 | p < 0.0001 |

The reading is "the clause". For the comparison of Table C.10 no reading was fixed before.

**Table C.12.** Counted after the series, at the request of an independent reader: all valid answers, also of buyers without a gain; how deep, on the answers that are below under both wordings for the same buyer in the same run; and each run alone.

| counted after the series | first wording | second wording |
|---|---|---|
| answers below the true worth, all valid answers | 310 of 628 | 397 of 630 |
| stated worth at the median, the 254 answers below under both wordings for the same buyer and run | 62.65 % | 60.15 % |

| run | rounds with more answers below under the second wording | fewer | as many |
|---|---|---|---|
| 1 | 30 | 5 | 23 |
| 2 | 33 | 6 | 19 |

| of the 254 answers | deeper under the second wording | less deep | the same | mean difference, points |
|---|---|---|---|---|
| | 125 | 108 | 21 | -1.81 |

What the trial does not show: why. The second clause is a bundle of differences (it names the key, writes the proportion out and is longer), both clauses state the rule truly, and each is one text written by us; a control with a clause that is only longer and a second rewording are missing. One model, one rule, one day. The other cells that moved between trials 53 and 54 were not asked again.

---

## Prüfvermerk

- Erzeugt am 11.12. mit `agents/anhang_c.py` (auction 7130187; zuerst am 10.12. mit eb61b9d, ohne Teil C.3). Das Skript rechnet nichts neu, es liest die Ergebnisdateien der Versuche 29, 32, 48, 50, 52 und 53 und vergleicht vor dem Schreiben: die Zahlen der Versuche 32, 48 und 52 mit denen im README (im Skript eingetragen), dazu die Sätze des Artikels, die über die Einstellungen zusammenfassen (9 von 12 Einstellungen mit Fehlbetrag, 10.4 bis 19.1 %; 0.98 bis 8.88 % Verlust zu Listenpreisen; 160 Meldungen im Raster für 29 Käufer; 19 bediente Käufer, Teile 6 bis 34, der knappste behält 4 von 27).
- Fünf Gegenproben, jede rot mit dem erwarteten Grund (README in auction). Eine blieb zuerst grün: Die Zahl der 22 Käufer mit Wartekosten war nicht geprüft; jetzt hängt sie an 4 · 29 + 2 · 22 = 160.
- Die Annahmen der Anwendung stehen so in `round32/spec.json` und im README von Versuch 29; „units“ und „places“ sind zwei verschiedene Rechnungen (Versuche 29 und 30 mit der gemessenen Linie aus Versuch 31, zusammen Versuch 32).
- „A fee on every buyer of a short round would leave those 10 worse off“: folgt daraus, dass diese 10 nichts gewinnen; am Löser steht es im README von Versuch 48 (eine gleiche Gebühr von 4 bis 28 je Käufer).
- Nicht geprüft: die Tabelle der Klassen gegen die Rohdaten von METR (sie liegen nicht im Repository, nur die Summen und der SHA-256 der Quelle); ob die gemessene Linie über kurze Aufgaben hinaus gilt (im Text als Annahme genannt).
- Teil C.3 (Versuch 53, 11.12.): aus `round53/serie.json`, das `agents/fehlbetrag_serie.py` schreibt. Vor dem Schreiben verglichen: die eigenen Aufträge je Lauf mit dem README (im Skript eingetragen), 761 von 765 eigene Aufträge und 1 Gewinn unter der Gebühr, opus 399 von 667 unter der gedeckten Regel, dieselben 85 Käufer (154 von 254 gegen 0 von 255), kein Gewinn außerhalb der Listen des Rasters. Drei Gegenproben rot mit dem erwarteten Grund (README in auction, Abschnitt „Trial 53“).
- Der Satz zum feineren Raster in C.2 (für 5 der 29 Käufer gewinnt unter der Gebühr eine Meldung) berichtigt, was das gröbere Raster nahelegte; er stammt aus `round53/raster.json`.
- Nach dem zweiten Leser (11.12., auction c9ee92d): Tabelle C.6 (Kürzungen je Stufe) und die Absätze „How often“, „The same statements under the other rule“, „Where the rounds are not chosen“, „How far below“ und „By buyer“ kamen dazu, alle aus `round53/serie.json`. Das Skript vergleicht davor mit den Sätzen des Artikels (unter anderem 200 von 234 gegen 10 von 233 bei 80 %; 199 von 217 gegen 10 von 216 mit unverändertem Überschuss; 465, 399, 4 und 457; 204 von 232; Saldo −448 und −715 in Versuch 52 gegen 5661). Neun Gegenproben, jede rot mit dem erwarteten Grund (README in auction, „After the second independent reader“).
- Teil C.4 (Versuch 54, 11.12., auction be2ab77): aus `round54/serie.json` und `round54/formulierung.json`. Vor dem Schreiben verglichen: die eigenen Aufträge je Lauf mit dem README (im Skript eingetragen); 200 und 220 von 228 Käufern unter der gedeckten Regel (195 in beiden, 5 und 25 nur in einer, 3 in keiner; in allen drei Läufen 74 und 119); 2 und 7 von 232 unter der Gebühr; haiku und sonnet höchstens 14; 392 von 427 und 496 von 540 Antworten; die 567 Antworten nach der Gebühr abgerechnet (2, 10, 555); mindestens 99,44 % des Optimums; 5670 Aufrufe, 71,88 USD, 8 ungültige Antworten von opus. Der Wortlaut der Teilsätze kommt aus `agents/melden.py`, nicht aus dem Skript. Drei Gegenproben, jede rot mit dem erwarteten Grund (in allen drei Läufen statt in mindestens einem gelesen; die Antworten von sonnet statt der von opus abgerechnet; die Zellen von Versuch 53 statt 54).
- Teil C.4 nach dem Leser (11.12., auction 4fc53c4): die Absätze „With the round as the unit“, „All buyers with three valid answers in both trials“, „All buyers at once, and the size of a gain“ und „Trial 52 by run“ kamen dazu, aus `round54/formulierung.json`, `round53/serie.json` und `round54/serie.json`. Das Skript vergleicht vor dem Schreiben: 19 und 3 von 22 Runden (p = 0.0009), 425 und 539 von 684 Antworten, die drei anderen Zellen (20 und 5, 30 und 18 von 315; 8 und 22 von 311), 23 Antworten mit 18 ohne Änderung, 486368 gegen 486549 und 477770 gegen 478846, Median 7 bei 812, Saldo je Lauf −493, −119, 164 und 401 von 836. Eine Gegenprobe rot (Überschuss statt dessen gelesen, was die Käufer behalten).
- Teil C.5 (Versuch 55, 11.12., auction 46c9b0e): aus `round55/wechsel.json`; die Tabellen C.9 bis C.12 sind die Zeilen, die `agents/wechsel.py` druckt und gegen das README des Versuchs prüft (22 Zeilen). Tabelle C.12 hält fest, was der unabhängige Leser nachgezählt hat ([Teil 12](gegenpruefung-jaamas-wer-zahlt.md)); zwei Gegenproben daran rot aus dem erwarteten Grund. Der übrige erzeugte Teil ist unverändert (mit `diff` gegen den Stand davor verglichen).
