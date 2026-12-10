---
type: draft
title: "Anhang C des Artikels „The Price of Asking“: die Anwendung und die Serie hinter Tabelle 4 (englisch)"
status: draft
updated: 2026-12-10
topic: O#71
---

# Anhang C: die Anwendung hinter Abschnitt 7.1 und die Serie hinter Tabelle 4 (Entwurf, 10. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt: `python3 agents/anhang_c.py <datei>` in auction (Zweig `boerse`, eb61b9d).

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

**The grid.** For each of the 29 buyers of the 5 short rounds, every statement of a grid is tried alone, the others stating their own orders: all worths of the buyer times 0.5, 0.8, 1.2 or 2 and, for the 22 buyers that have a cost of waiting or of a missed deadline, that cost dropped or doubled; 160 statements a rule. Under pivot at list prices 0 gain, under the fee 0, under the covered rule 35, for 15 of the 29 buyers, by at most 34. A grid without a statement that gains does not show that none exists.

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

---

## Prüfvermerk

- Erzeugt am 10.12. mit `agents/anhang_c.py` (auction eb61b9d). Das Skript rechnet nichts neu, es liest die Ergebnisdateien der Versuche 29, 32, 48, 50 und 52 und vergleicht vor dem Schreiben: die Zahlen der Versuche 32, 48 und 52 mit denen im README (im Skript eingetragen), dazu die Sätze des Artikels, die über die Einstellungen zusammenfassen (9 von 12 Einstellungen mit Fehlbetrag, 10.4 bis 19.1 %; 0.98 bis 8.88 % Verlust zu Listenpreisen; 160 Meldungen im Raster für 29 Käufer; 19 bediente Käufer, Teile 6 bis 34, der knappste behält 4 von 27).
- Fünf Gegenproben, jede rot mit dem erwarteten Grund (README in auction). Eine blieb zuerst grün: Die Zahl der 22 Käufer mit Wartekosten war nicht geprüft; jetzt hängt sie an 4 · 29 + 2 · 22 = 160.
- Die Annahmen der Anwendung stehen so in `round32/spec.json` und im README von Versuch 29; „units“ und „places“ sind zwei verschiedene Rechnungen (Versuche 29 und 30 mit der gemessenen Linie aus Versuch 31, zusammen Versuch 32).
- „A fee on every buyer of a short round would leave those 10 worse off“: folgt daraus, dass diese 10 nichts gewinnen; am Löser steht es im README von Versuch 48 (eine gleiche Gebühr von 4 bis 28 je Käufer).
- Nicht geprüft: die Tabelle der Klassen gegen die Rohdaten von METR (sie liegen nicht im Repository, nur die Summen und der SHA-256 der Quelle); ob die gemessene Linie über kurze Aufgaben hinaus gilt (im Text als Annahme genannt).
