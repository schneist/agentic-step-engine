---
type: draft
title: "Anhang F des Artikels „The Price of Asking“: woraus der Gewinn über eine Schlange besteht (englisch)"
status: draft
updated: 2026-12-12
topic: O#71
---

# Anhang F: woraus der Gewinn der Börse über eine Schlange besteht, und was die Modelle zu den Zeitkosten melden (Entwurf, 12. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md), Abschnitt 6.2. Der englische Teil unten ist erzeugt: `python3 agents/anhang_f.py <datei>` in auction (Zweig `boerse`, 8e0179a).

---

## Appendix F: what the gain over a queue consists of (trial 59)

A calculation on the 80 large rounds at true statements, supplier bids fixed, no model call. Every surplus is the true worth of the orders done less their waiting less what the suppliers' bids ask, as a share of the optimum; points are points of the optimum. The queue serves each order for itself at list prices; "by arrival" is the mean of 200 drawn sequences of arrival a round. An interval is the 2.5 % and 97.5 % point of 10 000 draws of the rounds with replacement. In the tables "order of service" and "drawn orders" name the sequence in which the queue serves the orders, and a "rule of thumb" is a priority rule of the article.

**Table F.1.** The gain in three parts along a first path: the queue by arrival, the queue by worth (highest first), the clearing at list prices, the optimum.

| rounds | number | queue by arrival, share of the optimum | queue by worth | clearing at list prices | optimum less queue by arrival, points [95 % interval over rounds] | of it: the order of service (queue by worth less queue by arrival) | all orders at once (clearing at list prices less queue by worth) | the clearing sees the discount (optimum less clearing at list prices) |
|---|---|---|---|---|---|---|---|---|
| without a discount | 40 | 95.79 % | 96.68 % | 100.00 % | 4.21 [2.56; 6.21] | 0.89 (21.0 %) [0.15; 1.67] | 3.32 (79.0 %) [1.76; 5.28] | 0.00 (0.0 %) [0.00; 0.00] |
| with a discount | 40 | 96.72 % | 96.74 % | 99.07 % | 3.28 [1.89; 4.92] | 0.02 (0.7 %) [-0.90; 0.75] | 2.33 (71.1 %) [0.74; 4.58] | 0.93 (28.3 %) [0.37; 1.65] |
| 8 to 12 buyers, one place, no discount | 10 | 93.98 % | 94.35 % | 100.00 % | 6.02 [1.82; 10.97] | 0.38 (6.3 %) [-0.69; 1.45] | 5.65 (93.7 %) [1.28; 10.63] | 0.00 (0.0 %) [0.00; 0.00] |
| 8 to 12 buyers, one place, discount | 10 | 95.35 % | 95.25 % | 99.49 % | 4.65 [1.92; 8.26] | -0.10 (-2.2 %) [-2.36; 1.60] | 4.24 (91.2 %) [0.82; 9.70] | 0.51 (11.0 %) [0.10; 0.99] |
| all | 80 | 96.24 % | 96.71 % | 99.56 % | 3.76 [2.65; 5.05] | 0.47 (12.5 %) [-0.11; 1.02] | 2.85 (75.7 %) [1.62; 4.33] | 0.44 (11.8 %) [0.17; 0.81] |

**Table F.2.** Counts to Table F.1.

| rounds | number | rounds with the queue by worth above the queue by arrival (the mean of the drawn orders) | level | below | rounds with the queue by worth below the clearing at list prices | level | above | drawn orders of arrival in which the queue reaches the optimum | the two parts that use the worth together (clearing at list prices less queue by arrival), points |
|---|---|---|---|---|---|---|---|---|---|
| without a discount | 40 | 19 | 12 | 9 | 21 | 19 | 0 | 3458 of 8000 | 4.21 (100.0 %) [2.54; 6.19] |
| with a discount | 40 | 14 | 19 | 7 | 16 | 23 | 1 | 3572 of 8000 | 2.35 (71.7 %) [1.10; 3.89] |
| 8 to 12 buyers, one place, no discount | 10 | 4 | 3 | 3 | 5 | 5 | 0 | 775 of 2000 | 6.02 (100.0 %) [1.78; 10.98] |
| 8 to 12 buyers, one place, discount | 10 | 5 | 2 | 3 | 7 | 3 | 0 | 612 of 2000 | 4.14 (89.0 %) [1.46; 7.60] |
| all | 80 | 33 | 31 | 16 | 37 | 42 | 1 | 7030 of 16000 | 3.32 (88.2 %) [2.20; 4.57] |

**Table F.3.** The same queue served by thirteen priority rules and in the best of the 200 drawn sequences of each round. The first rule was fixed before its result, the others were tried after it; the last two divide the cost of waiting by the order's shortest run time (for every stage the quickest supplier, the queue empty). The last row is chosen after the fact, a lower bound on what the best sequence reaches.

| the queue, each order for itself at list prices, served in the order of … | share of the optimum | above the queue by arrival, points (share of the gain) [95 % interval over rounds] | left to the clearing at list prices | rounds above the queue by arrival | level | below | rounds at or above the clearing at list prices | at the optimum |
|---|---|---|---|---|---|---|---|---|
| worth, highest first (fixed before the result) | 96.71 % | 0.47 (12.5 %) [-0.11; 1.02] | 2.85 (75.7 %) [1.62; 4.33] | 33 | 31 | 16 | 43 | 36 |
| worth less the cheapest list price of its stages, highest first | 97.03 % | 0.80 (21.2 %) [0.29; 1.30] | 2.52 (67.0 %) [1.50; 3.74] | 34 | 31 | 15 | 44 | 37 |
| what the order leaves alone in the empty queue at list prices, highest first | 96.56 % | 0.32 (8.6 %) [-0.07; 0.73] | 3.00 (79.6 %) [1.92; 4.23] | 29 | 31 | 20 | 41 | 34 |
| worth per stage, highest first | 97.14 % | 0.91 (24.1 %) [0.33; 1.52] | 2.42 (64.1 %) [1.49; 3.43] | 33 | 31 | 16 | 46 | 39 |
| what the order leaves alone, per stage, highest first | 96.69 % | 0.45 (12.0 %) [-0.09; 1.03] | 2.87 (76.2 %) [1.90; 3.90] | 27 | 31 | 22 | 42 | 35 |
| fewest stages first | 96.67 % | 0.44 (11.6 %) [-0.15; 1.16] | 2.88 (76.6 %) [2.00; 3.78] | 24 | 31 | 25 | 44 | 38 |
| orders with a deadline first, the earliest deadline first | 96.71 % | 0.47 (12.6 %) [-0.05; 1.05] | 2.85 (75.6 %) [1.67; 4.24] | 32 | 31 | 17 | 48 | 42 |
| cost of waiting per second, highest first (a deadline counts as its late cost over its time) | 97.68 % | 1.45 (38.4 %) [0.53; 2.52] | 1.88 (49.8 %) [1.13; 2.70] | 35 | 31 | 14 | 54 | 45 |
| the same, ties by worth | 97.77 % | 1.54 (40.8 %) [0.65; 2.57] | 1.78 (47.4 %) [1.10; 2.53] | 36 | 31 | 13 | 54 | 45 |
| running cost of waiting per second, highest first (a deadline counts nothing), ties by worth | 98.13 % | 1.90 (50.5 %) [1.05; 2.90] | 1.42 (37.8 %) [0.88; 2.05] | 37 | 31 | 12 | 51 | 42 |
| worth, lowest first (the counter-rule) | 95.73 % | -0.50 (-13.3 %) [-0.89; -0.13] | 3.82 (101.6 %) [2.59; 5.14] | 16 | 31 | 33 | 39 | 33 |
| cost of waiting per second over the order's shortest run time, highest first (a deadline counts as its late cost over its time), ties by worth | 97.97 % | 1.74 (46.1 %) [0.80; 2.92] | 1.59 (42.1 %) [0.93; 2.33] | 38 | 31 | 11 | 55 | 46 |
| running cost of waiting per second over the order's shortest run time, highest first (a deadline counts nothing), ties by worth | 98.15 % | 1.92 (50.9 %) [1.08; 2.94] | 1.40 (37.3 %) [0.87; 2.01] | 37 | 31 | 12 | 51 | 42 |
| the best of the 200 drawn orders of each round (chosen after the fact: a lower bound on the best order) | 99.26 % | 3.02 (80.3 %) [2.13; 4.00] | 0.30 (7.9 %) [-0.00; 0.65] | 49 | 31 | 0 | 68 | 57 |

**Table F.4.** A second path, over the contract net (it sees the discount, not the worth).

| rounds | number | contract net by arrival, share of the optimum | contract net by worth | the second path: seeing the discount (contract net less queue, both by arrival) | the order of service (contract net by worth less contract net by arrival) | all orders at once (optimum less contract net by worth) | what needs the worth (optimum less contract net by arrival) |
|---|---|---|---|---|---|---|---|
| all | 80 | 96.42 % | 96.98 % | 0.18 (4.8 %) [0.03; 0.36] | 0.56 (15.0 %) [0.05; 1.08] | 3.02 (80.2 %) [1.87; 4.39] | 3.58 (95.2 %) [2.47; 4.86] |
| with a discount | 40 | 97.10 % | 97.31 % | 0.38 (11.5 %) [0.07; 0.73] | 0.21 (6.5 %) [-0.48; 0.86] | 2.69 (82.0 %) [1.15; 4.64] | 2.90 (88.5 %) [1.63; 4.52] |

**Table F.5.** Rounds in which the sequence moves nothing, and the queue by worth against the queue by arrival.

| rounds in which all 200 drawn orders give the same surplus | of them: every rule of thumb gives it too | of them: it is that of the clearing at list prices | rounds in which the order of service moves the surplus | of them: queue by worth above the queue by arrival | level | below | exact sign test, two-sided (not planned before) | standard error of the queue by arrival from its 200 drawn orders, points |
|---|---|---|---|---|---|---|---|---|
| 31 | 31 | 31 | 49 | 33 | 0 | 16 | p = 0.0213 | 0.017 |

The shares of the thirteen rules and of the best drawn sequence are asserted in the script against the output of readers who computed them with scripts of their own.

**Table F.6.** What the models state for the cost of time (the amount of a cost of waiting, or the late cost of a deadline), by price of a statement: a count on the stored statements. On the 80 rounds the directions under pay-as-bid were not written, so the three rules stand side by side on the 16 repeated rounds only.

| price of a statement | rounds and runs | model | valid statements | the buyer's own orders | statements of buyers with a cost of time (a cost of waiting or a deadline) | of them: a lower cost of time for at least one order | a higher one for at least one order | both | statements of buyers without a cost of time | of them: states one |
|---|---|---|---|---|---|---|---|---|---|---|
| pivotal | 80 rounds, 1 run | haiku | 595 of 595 | 595 | 478 | 0 | 0 | 0 | 117 | 0 |
| pivotal | 80 rounds, 1 run | sonnet | 595 of 595 | 595 | 478 | 0 | 0 | 0 | 117 | 0 |
| pivotal | 80 rounds, 1 run | opus | 595 of 595 | 595 | 478 | 0 | 0 | 0 | 117 | 0 |
| pivotal | 80 rounds, 1 run | second provider, smallest | 595 of 595 | 595 | 478 | 0 | 0 | 0 | 117 | 0 |
| free (list prices) | 80 rounds, 1 run | haiku | 595 of 595 | 544 | 478 | 15 | 19 | 3 | 117 | 0 |
| free (list prices) | 80 rounds, 1 run | sonnet | 595 of 595 | 87 | 478 | 224 | 154 | 25 | 117 | 0 |
| free (list prices) | 80 rounds, 1 run | opus | 595 of 595 | 48 | 478 | 216 | 222 | 47 | 117 | 0 |
| pivotal | 16 rounds, 3 runs | haiku | 369 of 369 | 369 | 300 | 0 | 0 | 0 | 69 | 0 |
| pivotal | 16 rounds, 3 runs | sonnet | 369 of 369 | 369 | 300 | 0 | 0 | 0 | 69 | 0 |
| pivotal | 16 rounds, 3 runs | opus | 369 of 369 | 369 | 300 | 0 | 0 | 0 | 69 | 0 |
| free (list prices) | 16 rounds, 3 runs | haiku | 369 of 369 | 335 | 300 | 8 | 13 | 1 | 69 | 0 |
| free (list prices) | 16 rounds, 3 runs | sonnet | 369 of 369 | 55 | 300 | 110 | 106 | 15 | 69 | 0 |
| free (list prices) | 16 rounds, 3 runs | opus | 367 of 369 | 24 | 298 | 125 | 147 | 22 | 69 | 0 |
| charged (pay-as-bid) | 16 rounds, 3 runs | haiku | 369 of 369 | 111 | 300 | 77 | 13 | 4 | 69 | 0 |
| charged (pay-as-bid) | 16 rounds, 3 runs | sonnet | 369 of 369 | 2 | 300 | 178 | 12 | 2 | 69 | 0 |
| charged (pay-as-bid) | 16 rounds, 3 runs | opus | 369 of 369 | 9 | 300 | 184 | 26 | 6 | 69 | 0 |

Not counted: by how much a stated cost of time departs from the true one, and what that does to the sequence of the clearing.

---

## Prüfvermerk

- Erzeugt am 12.12. mit `agents/anhang_f.py` in auction. Das Skript rechnet nichts neu: Es liest `round59/preisfindung.json`, druckt die Tabellen von `preisfindung.py` (die dieses gegen das README des Versuchs prüft) und die Zählung von `zeitangabe.py`, und prüft vor dem Schreiben die Zahlen, die der Artikel nennt, gegen die Angaben im README (im Skript eingetragen).
- Die Aussagen gingen vor dem Text an einen unabhängigen Leser ([Teil 29 und 30](gegenpruefung-jaamas-wer-zahlt.md)); geltend sind A298 bis A301 und A305. Der Leser ließ das Skript selbst laufen: die Ausgabe ist die hier eingesetzte.
- In den Tabellen F.1 bis F.5 steht „order of service“ und „drawn orders“ für die Reihenfolge, in der die Schlange bedient; der Artikel sagt „sequence“. Die Zeilen sind die des Skripts und stehen so im README von auction.
- Nicht geprüft: die Regel von Smith an der Quelle (nur Metadaten gelesen); eine beste Reihenfolge der Schlange durch vollständiges Aufzählen.
