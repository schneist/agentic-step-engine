---
type: draft
title: "Anhang C zu Paper 1 „The Price of Asking“: Intervalle zu Tabelle 2 bis 5 und Regelvergleich (englisch)"
status: draft
updated: 2026-12-27
topic: O#71
---

# Anhang C zu Paper 1: Intervalle

Zu [entwurf-paper1.md](entwurf-paper1.md). Der englische Teil ist erzeugt, nie von Hand ändern: `python3 knowledge/o71/anhang-c-paper1.py <auction-Klon> <datei>` (auction, Zweig `boerse`, `e125c50`), eingesetzt mit `tools/anhang-einsetzen.py`.

---

## Appendix C: intervals for Tables 2 to 4, S3a, S39 and S40, the comparison of the rules and the wordings of the question

The rounds are drawn again with replacement (40 000 draws, the same for every model and column of a table); the answers and
runs of a round stay together, because its buyers share suppliers and setting. Each cell gives the number of the table in the
text and the 2.5 % and 97.5 % points. The answers are held fixed, so what a further run of the same round would change is not in
the intervals; where every answer of a cell is the same, the interval has no width, which does not say that a further answer
could not differ. Tables C.1 and C.2 belong to Tables 2 and 3 of the text, Table C.3 to Table 4, Tables C.4 and C.5 to
Sections 6.1 and 6.2, Table C.6 to Sections 6.1 and 6.2 and to S18, Tables C.7 to C.9 to Tables S39, S3a and S40, Tables C.10 and C.11 to Section 6.1, and Tables C.12 to C.16 to Section 6.3. Only Table C.3 is adjusted for several comparisons; Tables C.12 to C.15 mark what an adjustment changes.

**Table C.1.** Table 2 with intervals: the large rounds.

| model | pivot: true statements, % | pay-as-bid: true statements, % | list prices: true statements, % | surplus, % of optimum: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|---|
| haiku | 100.0 (100.0 to 100.0) | 33.3 (29.4 to 37.2) | 91.4 (89.1 to 93.7) | 100.00 (100.00 to 100.00) | 92.81 (89.30 to 95.79) | 99.94 (99.85 to 100.00) |
| sonnet | 100.0 (100.0 to 100.0) | 0.2 (0.0 to 0.5) | 14.6 (11.7 to 17.7) | 100.00 (100.00 to 100.00) | 97.42 (96.32 to 98.43) | 97.56 (96.26 to 98.69) |
| opus | 100.0 (100.0 to 100.0) | 0.7 (0.2 to 1.4) | 8.1 (5.8 to 10.6) | 100.00 (100.00 to 100.00) | 99.24 (98.77 to 99.64) | 98.85 (97.99 to 99.47) |
| gemini-hydrogen-low | 100.0 (100.0 to 100.0) | 1.2 (0.5 to 2.1) | 26.4 (22.4 to 30.5) | 100.00 (100.00 to 100.00) | 99.13 (98.51 to 99.63) | 99.27 (98.61 to 99.75) |
| kimi-k2.5 | 68.9 (66.9 to 70.9) | 59.1 (56.4 to 61.8) | 51.6 (49.0 to 54.1) | 87.40 (83.97 to 90.35) | 89.89 (86.60 to 92.71) | 70.03 (53.27 to 81.50) |
| glm-5 | 40.0 (37.5 to 42.6) | 43.4 (40.7 to 46.2) | 43.9 (41.3 to 46.6) | 75.11 (65.79 to 82.55) | 75.87 (65.62 to 83.87) | 83.44 (79.60 to 86.63) |
| deepseek-v3.2 | 64.4 (62.0 to 66.8) | 56.7 (54.3 to 59.2) | 27.7 (25.4 to 30.0) | 80.18 (71.87 to 87.18) | 82.90 (78.07 to 87.01) | 67.50 (53.54 to 77.84) |
| qwen3-235b | 51.6 (48.4 to 54.7) | 68.8 (65.9 to 71.6) | 48.2 (44.8 to 51.5) | 68.90 (52.27 to 80.86) | 73.38 (57.68 to 84.56) | 91.33 (88.81 to 93.51) |
| nova-pro | 53.9 (51.0 to 56.8) | 18.9 (17.0 to 20.8) | 6.5 (5.1 to 7.9) | 98.17 (96.99 to 99.02) | 98.03 (96.97 to 98.80) | 62.30 (51.17 to 71.84) |
| mistral-large-3 | 20.7 (18.5 to 23.0) | 26.1 (23.7 to 28.5) | 38.2 (35.7 to 40.8) | 74.42 (66.21 to 81.27) | 85.05 (79.84 to 89.46) | 66.04 (48.74 to 79.18) |
| gpt-oss-120b | 32.2 (29.8 to 34.5) | 9.0 (7.8 to 10.3) | 3.8 (2.9 to 4.8) | 67.26 (63.51 to 70.91) | 64.73 (52.93 to 72.66) | 65.56 (50.53 to 76.73) |
| gemma3-27b | 37.5 (34.0 to 41.0) | 62.4 (59.2 to 65.5) | 67.3 (64.5 to 70.0) | 40.77 (19.93 to 57.65) | 48.47 (31.40 to 63.33) | 80.03 (69.98 to 87.41) |
| Qwen4-35B-A3B | 83.5 (80.5 to 86.5) | 74.6 (70.5 to 78.5) | 74.5 (70.7 to 78.1) | 92.92 (86.53 to 97.33) | 90.82 (82.58 to 96.12) | 94.90 (92.86 to 96.54) |

**Table C.2.** Table 3 with intervals: the loss of the eight under the pivot rule and its parts; the last two columns are the difference of the two parts and where its interval lies.

| model | loss, % of optimum | of it: worths | costs of time | costs of time less worths, points | interval |
|---|---|---|---|---|---|
| kimi-k2.5 | 12.60 (9.65 to 16.03) | 5.14 (3.78 to 6.65) | 9.54 (6.56 to 13.05) | +4.40 (+1.19 to +7.97) | above zero |
| glm-5 | 24.89 (17.45 to 34.21) | 7.73 (6.14 to 9.44) | 16.70 (11.12 to 23.43) | +8.97 (+2.99 to +16.05) | above zero |
| deepseek-v3.2 | 19.82 (12.82 to 28.13) | 4.41 (3.22 to 5.74) | 18.53 (10.85 to 27.41) | +14.11 (+6.70 to +22.71) | above zero |
| qwen3-235b | 31.10 (19.14 to 47.73) | 5.86 (3.99 to 7.98) | 24.45 (13.19 to 40.32) | +18.59 (+7.19 to +34.42) | above zero |
| nova-pro | 1.83 (0.98 to 3.01) | 0.74 (0.40 to 1.14) | 1.10 (0.39 to 2.22) | +0.36 (-0.46 to +1.54) | zero inside |
| mistral-large-3 | 25.58 (18.73 to 33.79) | 4.70 (3.40 to 6.20) | 26.15 (17.48 to 36.95) | +21.45 (+12.58 to +32.42) | above zero |
| gpt-oss-120b | 32.74 (29.09 to 36.49) | 29.06 (26.30 to 31.79) | 22.85 (18.23 to 28.06) | -6.21 (-11.04 to -0.96) | below zero |
| gemma3-27b | 59.23 (42.35 to 80.07) | 0.83 (0.47 to 1.22) | 58.00 (40.37 to 80.62) | +57.18 (+39.50 to +79.81) | above zero |
| all | 26.32 (21.06 to 32.94) | 7.38 (6.80 to 8.00) | 22.50 (16.55 to 29.79) | +15.11 (+9.14 to +22.39) | above zero |

**Table C.3.** The 16 differences of the eight in Table 4, with intervals that hold all at once in 95 % (Bonferroni: each at the level 1 - 0.05/16). The first four models of Table 4 are not among them, because the sign of their differences is fixed (Table 4), nor is Qwen4-35B-A3B, the check outside the eight.

| model | pay-as-bid less pivot, 16 at once | list prices less pivot, 16 at once |
|---|---|---|
| kimi-k2.5 | -2.48 to +9.26: zero inside | -41.78 to -2.14: below zero |
| glm-5 | -9.29 to +16.40: zero inside | -2.21 to +22.46: zero inside |
| deepseek-v3.2 | -9.18 to +11.33: zero inside | -46.59 to +3.17: zero inside |
| qwen3-235b | -2.45 to +13.66: zero inside | +7.00 to +48.29: above zero |
| nova-pro | -1.62 to +1.67: zero inside | -59.32 to -25.82: below zero |
| mistral-large-3 | +0.65 to +21.41: above zero | -32.48 to +8.37: zero inside |
| gpt-oss-120b | -20.77 to +8.02: zero inside | -26.09 to +12.95: zero inside |
| gemma3-27b | -3.49 to +21.00: zero inside | +20.85 to +62.18: above zero |

**Table C.4.** To Section 6.2: the differences of Table 4 in each run alone, and list prices less pay-as-bid over all runs with its interval.

| model | pay-as-bid less pivot: run 1 | run 2 | run 3 | list prices less pivot: run 1 | run 2 | run 3 | list prices less pay-as-bid, all runs |
|---|---|---|---|---|---|---|---|
| kimi-k2.5 | +3.94 | +3.69 | +1.26 | -13.95 | -14.38 | -22.98 | -19.09 (-34.62 to -8.24) |
| glm-5 | -0.27 | +11.87 | -6.63 | +5.43 | +9.61 | +3.72 | +6.39 (-1.33 to +16.10) |
| deepseek-v3.2 | +2.73 | -8.04 | +3.87 | -18.71 | -6.35 | -13.65 | -16.17 (-32.75 to -5.25) |
| qwen3-235b | +3.94 | +3.78 | +9.77 | +21.19 | +26.45 | +22.71 | +17.69 (+6.92 to +32.31) |
| nova-pro | +0.25 | -0.41 | -0.22 | -41.16 | -36.30 | -33.33 | -40.46 (-52.97 to -29.84) |
| mistral-large-3 | +7.49 | +12.51 | +11.97 | -6.13 | -5.39 | -14.86 | -19.23 (-33.19 to -8.39) |
| gpt-oss-120b | -7.92 | -1.41 | +1.93 | -0.79 | -6.12 | +1.54 | +0.72 (-12.58 to +11.66) |
| gemma3-27b | +10.20 | +4.60 | +9.62 | +32.99 | +44.93 | +39.87 | +31.20 (+19.67 to +43.82) |

**Table C.5.** To Sections 6.1 and 6.2: valid answers that understate a cost of time or a worth of at least one order.

| model | a cost of time understated, % of valid answers: pivot | pay-as-bid | list prices | a worth understated: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 17.7 | 22.4 | 22.1 | 15.1 | 20.3 | 5.0 |
| glm-5 | 32.4 | 29.0 | 16.7 | 37.4 | 31.9 | 11.6 |
| deepseek-v3.2 | 24.3 | 26.3 | 16.0 | 6.9 | 8.1 | 1.6 |
| qwen3-235b | 39.4 | 23.1 | 10.1 | 5.8 | 1.6 | 0.4 |
| nova-pro | 9.3 | 5.6 | 8.0 | 7.1 | 4.1 | 0.2 |
| mistral-large-3 | 56.3 | 50.3 | 24.5 | 44.2 | 46.4 | 2.5 |
| gpt-oss-120b | 31.2 | 60.0 | 47.8 | 50.4 | 78.3 | 35.1 |
| gemma3-27b | 48.6 | 30.1 | 13.1 | 3.1 | 0.1 | 0.2 |

**Table C.5, second part.** Differences in points behind two counts of the text, for the eight. First and second: list prices less the pivot rule, of the shares above (Section 6.2). Third: the share of answers that keep every cost of time less the share that keep every worth, under the pivot rule (Section 6.1).

| model | a cost of time understated | a worth understated | costs of time kept less worths kept |
|---|---|---|---|
| kimi-k2.5 | +4.38 (+2.32 to +6.51) | -10.10 (-12.00 to -8.15) | -2.21 (-4.76 to +0.29) |
| glm-5 | -15.72 (-18.25 to -13.22) | -25.76 (-28.38 to -23.14) | +15.60 (+12.64 to +18.65) |
| deepseek-v3.2 | -8.34 (-10.90 to -5.75) | -5.34 (-6.63 to -4.05) | -7.77 (-9.90 to -5.61) |
| qwen3-235b | -29.27 (-33.20 to -25.35) | -5.40 (-6.91 to -4.02) | -27.54 (-31.59 to -23.39) |
| nova-pro | -1.26 (-3.51 to +1.01) | -6.91 (-8.29 to -5.60) | +23.07 (+20.64 to +25.63) |
| mistral-large-3 | -31.82 (-35.07 to -28.48) | -41.76 (-44.11 to -39.40) | -12.78 (-16.70 to -8.80) |
| gpt-oss-120b | +16.62 (+13.14 to +20.10) | -15.27 (-18.49 to -12.09) | +4.54 (+1.92 to +7.15) |
| gemma3-27b | -35.57 (-39.04 to -32.12) | -2.97 (-3.95 to -2.00) | -33.28 (-36.94 to -29.62) |

**Table C.6.** To Sections 6.1 and 6.2 and to S18: the surplus under each rule less that of the informed queue, on the same rounds, each round counted once.

| model | pivot less queue, points | rounds | pay-as-bid less queue | rounds | list prices less queue | rounds |
|---|---|---|---|---|---|---|
| haiku | +3.76 (+2.63 to +5.06) | 80 | -3.43 (-6.30 to -1.08) | 79 | +3.70 (+2.61 to +4.95) | 80 |
| sonnet | +3.76 (+2.63 to +5.06) | 80 | +1.19 (+0.01 to +2.34) | 80 | +1.33 (+0.06 to +2.49) | 80 |
| opus | +3.76 (+2.63 to +5.06) | 80 | +3.01 (+1.87 to +4.26) | 80 | +2.62 (+1.37 to +3.89) | 80 |
| gemini-hydrogen-low | +3.76 (+2.63 to +5.06) | 80 | +2.89 (+1.79 to +4.09) | 80 | +3.03 (+2.12 to +4.04) | 80 |
| kimi-k2.5 | -9.66 (-13.75 to -6.00) | 80 | -6.39 (-9.88 to -3.16) | 80 | -25.48 (-41.08 to -14.67) | 80 |
| glm-5 | -21.91 (-31.64 to -14.00) | 80 | -19.90 (-29.73 to -12.27) | 80 | -13.51 (-18.35 to -9.59) | 80 |
| deepseek-v3.2 | -14.86 (-22.61 to -8.32) | 80 | -14.28 (-20.07 to -9.37) | 80 | -30.45 (-48.57 to -18.15) | 80 |
| qwen3-235b | -27.18 (-43.50 to -15.40) | 80 | -22.80 (-37.74 to -11.99) | 79 | -4.88 (-7.49 to -2.60) | 80 |
| nova-pro | +1.94 (+0.43 to +3.47) | 80 | +1.77 (+0.17 to +3.29) | 80 | -38.51 (-51.04 to -27.75) | 69 |
| mistral-large-3 | -21.72 (-30.03 to -14.71) | 80 | -11.18 (-16.29 to -6.86) | 80 | -30.41 (-47.43 to -17.45) | 80 |
| gpt-oss-120b | -28.97 (-32.65 to -25.42) | 80 | -31.39 (-43.12 to -23.76) | 80 | -30.67 (-45.59 to -19.66) | 80 |
| gemma3-27b | -55.47 (-76.25 to -38.66) | 80 | -47.40 (-64.35 to -32.75) | 80 | -16.21 (-26.12 to -8.97) | 80 |
| Qwen4-35B-A3B | -3.77 (-10.01 to +0.65) | 73 | -5.38 (-13.75 to +0.27) | 75 | -1.07 (-3.29 to +0.94) | 73 |

**Table C.7.** Table S39 with intervals: the eight on the small rounds under the pivot rule. The cells of qwen3-235b with room to reason are a selection: 60 of its 222 answers there are invalid.

| model | true statements, %: JSON only | costs of time explained | room to reason | loss, % of optimum: JSON only | costs of time explained | room to reason |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 59.8 (51.1 to 68.3) | 67.6 (61.3 to 73.8) | 46.1 (38.5 to 53.8) | 14.04 (7.36 to 23.09) | 15.95 (9.09 to 23.59) | 5.43 (1.77 to 10.17) |
| glm-5 | 37.1 (30.1 to 44.3) | 37.6 (31.4 to 43.7) | 50.9 (45.8 to 56.0) | 27.73 (16.69 to 41.55) | 19.28 (11.38 to 28.87) | 11.27 (6.66 to 17.32) |
| deepseek-v3.2 | 61.6 (54.0 to 69.0) | 59.1 (52.9 to 65.0) | 41.8 (36.1 to 47.1) | 12.93 (5.95 to 22.03) | 18.68 (10.24 to 28.69) | 5.89 (3.10 to 8.83) |
| qwen3-235b | 38.7 (30.2 to 47.0) | 41.9 (33.3 to 50.2) | 63.0 (55.2 to 70.4) | 19.70 (6.75 to 38.27) | 20.55 (7.37 to 40.50) | 2.99 (0.51 to 7.12) |
| nova-pro | 49.5 (42.1 to 56.9) | 66.2 (57.8 to 74.3) | 19.4 (14.4 to 24.5) | 1.18 (0.19 to 2.63) | 0.31 (0.00 to 0.84) | 8.13 (3.48 to 14.41) |
| mistral-large-3 | 23.4 (18.0 to 29.5) | 23.9 (18.1 to 29.8) | 17.4 (12.2 to 22.8) | 17.46 (10.33 to 26.05) | 15.45 (6.71 to 26.81) | 33.36 (20.27 to 50.47) |
| gpt-oss-120b | 32.4 (26.0 to 39.4) | 38.7 (32.4 to 45.1) | 34.2 (27.0 to 42.2) | 27.98 (18.95 to 38.43) | 30.86 (24.85 to 37.59) | 27.53 (19.03 to 37.31) |
| gemma3-27b | 25.2 (17.4 to 33.3) | 35.6 (26.0 to 46.0) | 24.9 (19.2 to 30.5) | 32.22 (13.08 to 58.20) | 27.18 (8.45 to 53.03) | 15.96 (10.42 to 22.36) |

**Table C.8.** Table S3a with intervals: true statements in the four arms of the crossed trial, of the valid answers (invalid answers: see Table S3a).

| model | true statements, %: neither | system text | room to reason | both |
|---|---|---|---|---|
| kimi-k2.5 | 63.3 (57.1 to 69.6) | 66.8 (59.4 to 73.8) | 41.4 (33.8 to 49.1) | 37.8 (32.4 to 43.5) |
| glm-5 | 37.4 (30.4 to 44.3) | 34.4 (27.4 to 41.7) | 57.9 (52.1 to 63.6) | 40.9 (34.8 to 47.0) |
| deepseek-v3.2 | 56.6 (50.4 to 62.7) | 74.2 (68.3 to 80.2) | 44.6 (37.3 to 52.2) | 64.3 (57.5 to 70.7) |
| qwen3-235b | 36.0 (28.1 to 43.9) | 43.7 (34.2 to 53.2) | 61.6 (52.1 to 70.9) | 75.0 (66.8 to 82.9) |
| nova-pro | 57.3 (49.5 to 64.8) | 67.1 (57.7 to 75.9) | 20.5 (15.0 to 26.1) | 55.0 (47.9 to 62.0) |
| mistral-large-3 | 29.7 (23.6 to 36.6) | 12.6 (8.2 to 17.6) | 20.1 (15.6 to 24.9) | 18.3 (12.8 to 23.9) |
| gpt-oss-120b | 35.6 (28.6 to 42.8) | 27.9 (22.2 to 33.8) | 30.0 (24.3 to 35.4) | 30.6 (26.2 to 35.3) |
| gemma3-27b | 29.7 (22.2 to 37.5) | 64.0 (53.9 to 74.0) | 31.5 (25.3 to 38.3) | 37.8 (31.6 to 44.4) |
| Qwen4-35B-A3B | 89.6 (84.9 to 94.0) | 73.9 (66.5 to 80.4) | 57.0 (49.8 to 64.1) | 49.5 (43.2 to 55.9) |

**Table C.9.** Table S40 with intervals: the small rounds.

| model | called through | pivot: true statements, % | no payment described: true statements, % | twice the pivot payment: median % of worth | half: median % of worth |
|---|---|---|---|---|---|
| haiku | tool's text | 99.1 (97.7 to 100.0) | 99.5 (98.6 to 100.0) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| sonnet | tool's text | 100.0 (100.0 to 100.0) | 95.9 (91.7 to 99.1) | 98.9 (58.6 to 100.0) | 156.4 (100.0 to 200.0) |
| opus | tool's text | 100.0 (100.0 to 100.0) | 91.4 (86.5 to 95.8) | 50.0 (50.0 to 50.0) | 200.0 (200.0 to 200.0) |
| haiku | text replaced | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| sonnet | text replaced | 100.0 (100.0 to 100.0) | 98.2 (96.4 to 99.6) | 56.8 (50.0 to 74.2) | 100.0 (100.0 to 127.3) |
| opus | text replaced | 100.0 (100.0 to 100.0) | 57.2 (48.9 to 65.2) | 50.0 (50.0 to 50.0) | 200.0 (200.0 to 200.0) |
| gemini-hydrogen-low | second tool | 100.0 (100.0 to 100.0) | 95.9 (91.2 to 100.0) | 50.0 (50.0 to 50.0) | 200.0 (200.0 to 200.0) |
| gemini-neon-high | second tool | 100.0 (100.0 to 100.0) | 18.2 (9.1 to 27.8) | 50.0 (50.0 to 50.0) | 200.0 (200.0 to 200.0) |
| kimi-k2.5 | API | 59.8 (51.1 to 68.3) | 72.9 (68.2 to 77.5) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| glm-5 | API | 37.1 (30.1 to 44.3) | 51.4 (44.0 to 58.4) | 100.0 (92.1 to 100.0) | 100.0 (94.7 to 100.0) |
| deepseek-v3.2 | API | 61.6 (54.0 to 69.0) | 58.2 (52.0 to 64.3) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| qwen3-235b | API | 38.7 (30.2 to 47.0) | 57.9 (48.1 to 67.0) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| nova-pro | API | 49.5 (42.1 to 56.9) | 41.7 (33.8 to 49.3) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| mistral-large-3 | API | 23.4 (18.0 to 29.5) | 41.0 (33.3 to 49.0) | 96.8 (87.6 to 100.0) | 100.0 (94.8 to 100.0) |
| gpt-oss-120b | API | 32.4 (26.0 to 39.4) | 21.6 (17.1 to 26.4) | 48.0 (10.6 to 100.0) | 100.0 (100.0 to 100.0) |
| gemma3-27b | API | 25.2 (17.4 to 33.3) | 35.1 (25.2 to 45.6) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) |
| Qwen4-35B-A3B | locally | 88.2 (83.1 to 92.8) | 92.8 (88.9 to 96.2) | 100.0 (100.0 to 100.0) | – |
| opus-low | second tool, own agent | 100.0 (100.0 to 100.0) | 94.6 (87.1 to 100.0) | 50.0 (50.0 to 50.0) | – |
| sonnet-low | second tool, own agent | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) | 100.0 (100.0 to 100.0) | – |

**Table C.10.** To Section 6.1: the loss by the costs of time alone and by the worths alone on the 30 small rounds under the pivot rule, and their difference; the last entry says where the interval lies.

| model | small rounds: costs of time alone, % of the optimum | worths alone | difference, points, 95 % interval |
|---|---|---|---|
| kimi-k2.5 | 5.68 | 8.48 | -2.81 (-9.34 to +4.79): zero inside |
| glm-5 | 16.48 | 13.43 | +3.05 (-9.58 to +17.16): zero inside |
| deepseek-v3.2 | 10.53 | 5.05 | +5.48 (-2.63 to +15.41): zero inside |
| qwen3-235b | 15.82 | 6.51 | +9.31 (-2.31 to +26.65): zero inside |
| nova-pro | 0.85 | 0.45 | +0.39 (-0.79 to +1.76): zero inside |
| mistral-large-3 | 13.41 | 7.15 | +6.26 (-1.24 to +16.11): zero inside |
| gpt-oss-120b | 14.91 | 24.90 | -9.98 (-21.93 to +2.41): zero inside |
| gemma3-27b | 30.46 | 1.50 | +28.96 (+9.75 to +55.04): above zero |
| all eight | 13.67 | 8.48 | +5.19 (-1.44 to +13.29): zero inside |
| without gemma3-27b | 11.21 | 9.50 | +1.70 (-3.57 to +8.10): zero inside |

**Table C.11.** To Section 6.1: the stated costs of waiting that depart from the true one on the large rounds under the pivot rule, and those of them stated as 0.

| model | departing costs of waiting, large rounds | of them stated as 0 | share, 95 % interval |
|---|---|---|---|
| kimi-k2.5 | 194 | 112 | 57.7 % (50.2 to 65.8) |
| glm-5 | 390 | 225 | 57.7 % (52.2 to 63.1) |
| deepseek-v3.2 | 260 | 189 | 72.7 % (65.4 to 79.7) |
| qwen3-235b | 294 | 290 | 98.6 % (96.8 to 100.0) |
| nova-pro | 185 | 2 | 1.1 % (0.0 to 2.9) |
| mistral-large-3 | 568 | 299 | 52.6 % (47.2 to 58.1) |
| gpt-oss-120b | 665 | 205 | 30.8 % (27.4 to 34.3) |
| gemma3-27b | 788 | 643 | 81.6 % (77.5 to 85.4) |

**Table C.12.** To Section 6.3: true statements of the eight on the small rounds in the four wordings of the question, differences in points. ‡: the interval does not hold zero, but it does with the 8 comparisons of the column tested at once.

| model | consequence said less as before | without the permission less as before | truth told less as before | truth told less consequence said | truth told less without the permission |
|---|---|---|---|---|---|
| kimi-k2.5 | +23.67 (+16.33 to +30.86) | +7.98 (+0.53 to +15.67) ‡ | +33.94 (+26.98 to +40.73) | +10.28 (+6.73 to +14.13) | +25.96 (+19.23 to +32.58) |
| glm-5 | +11.07 (+1.21 to +20.61) ‡ | +3.80 (-4.40 to +11.94) | +59.28 (+52.61 to +65.68) | +48.21 (+39.55 to +56.89) | +55.48 (+47.11 to +63.15) |
| deepseek-v3.2 | +14.08 (+5.14 to +23.14) | +26.93 (+19.75 to +34.21) | +40.51 (+34.69 to +46.63) | +26.43 (+21.07 to +32.06) | +13.58 (+8.69 to +18.35) |
| qwen3-235b | +58.84 (+50.01 to +67.82) | +47.13 (+38.24 to +56.34) | +61.99 (+53.33 to +70.56) | +3.15 (+0.46 to +6.31) ‡ | +14.86 (+9.70 to +20.37) |
| nova-pro | +42.92 (+35.56 to +51.00) | +0.60 (-8.15 to +9.23) | +46.54 (+38.77 to +54.82) | +3.62 (+0.89 to +7.24) ‡ | +45.95 (+37.75 to +53.95) |
| mistral-large-3 | +10.86 (+2.88 to +19.07) ‡ | +24.65 (+17.38 to +32.26) | +60.63 (+53.68 to +67.49) | +49.77 (+43.11 to +56.44) | +35.98 (+29.33 to +42.77) |
| gpt-oss-120b | +49.55 (+43.84 to +55.25) | +4.05 (-3.60 to +12.28) | +59.91 (+53.42 to +66.21) | +10.36 (+6.02 to +15.00) | +55.86 (+47.55 to +63.56) |
| gemma3-27b | +4.05 (-2.25 to +10.67) | +25.68 (+16.24 to +35.21) | +68.02 (+58.22 to +77.29) | +63.96 (+54.76 to +73.00) | +42.34 (+32.42 to +52.38) |

**Table C.13.** To Section 6.3: the surplus in the same trial, in % of the optimum, differences in points, over the rounds with a run in which every answer is valid in both wordings, each round counted once. ‡ as in Table C.12 (not calculated for truth told less as before).

| model | consequence said less as before | without the permission less as before | truth told less as before | truth told less without the permission |
|---|---|---|---|---|
| kimi-k2.5 | +6.26 (+1.09 to +12.88) ‡ | +0.59 (-9.96 to +8.90) | +10.65 (+5.01 to +17.98) | +10.06 (+1.77 to +21.42) |
| glm-5 | +0.54 (-11.60 to +13.63) | -0.22 (-12.25 to +11.66) | +18.88 (+8.99 to +31.11) | +19.11 (+10.85 to +28.88) |
| deepseek-v3.2 | +1.56 (-8.00 to +10.01) | +12.84 (+5.03 to +21.68) | +15.52 (+8.39 to +24.20) | +2.69 (+0.35 to +5.54) ‡ |
| qwen3-235b | +15.85 (+3.94 to +35.08) | +13.48 (+1.77 to +31.33) ‡ | +17.18 (+5.05 to +36.37) | +3.70 (+0.13 to +9.86) ‡ |
| nova-pro | +4.04 (+0.23 to +11.03) ‡ | +3.51 (-0.09 to +10.40) | +4.04 (+0.23 to +11.03) | +0.53 (+0.04 to +1.22) ‡ |
| mistral-large-3 | +7.95 (-0.62 to +17.95) | +19.09 (+9.27 to +31.43) | +21.41 (+10.97 to +34.27) | +2.33 (+0.82 to +4.29) |
| gpt-oss-120b | +24.68 (+17.45 to +32.67) | +12.04 (+2.73 to +21.41) ‡ | +25.94 (+18.28 to +34.39) | +13.90 (+9.21 to +18.92) |
| gemma3-27b | -6.33 (-18.08 to +2.11) | +20.35 (+7.75 to +37.63) | +30.64 (+12.38 to +55.90) | +10.29 (+3.34 to +19.34) |

**Table C.14.** To Section 6.3: true statements of the eight on the 80 large rounds in three wordings of the question (one day, two runs), differences in points. ‡ as in Table C.12; it marks no cell here.

| model | without the permission less as before | truth told less as before | truth told less without the permission |
|---|---|---|---|
| kimi-k2.5 | -1.14 (-5.07 to +2.81) | +25.28 (+22.32 to +28.26) | +26.43 (+23.33 to +29.50) |
| glm-5 | +3.14 (-0.36 to +6.58) | +55.38 (+52.23 to +58.50) | +52.25 (+49.20 to +55.33) |
| deepseek-v3.2 | +12.00 (+8.46 to +15.47) | +33.85 (+30.82 to +36.75) | +21.85 (+19.16 to +24.49) |
| qwen3-235b | +44.39 (+40.85 to +47.90) | +48.61 (+45.41 to +51.84) | +4.22 (+3.08 to +5.41) |
| nova-pro | +8.20 (+4.16 to +12.31) | +47.26 (+44.01 to +50.54) | +39.06 (+35.85 to +42.26) |
| mistral-large-3 | +26.75 (+22.80 to +30.59) | +57.80 (+54.42 to +61.25) | +31.05 (+27.19 to +34.91) |
| gpt-oss-120b | +10.17 (+6.69 to +13.65) | +62.60 (+59.76 to +65.46) | +52.43 (+49.39 to +55.48) |
| gemma3-27b | +31.09 (+27.47 to +34.82) | +52.61 (+48.32 to +56.88) | +21.51 (+18.17 to +24.83) |

**Table C.15.** To Section 6.3: the surplus of the pivot market in the same trial, over the round-runs with every answer valid (in brackets, of 160), and its differences in points, each round counted once (kimi-k2.5 on 78 rounds, the others on 80). ‡ as in Table C.12.

| model | surplus, % of optimum: as before | without the permission | truth told | without the permission less as before, points | truth told less as before | truth told less without the permission |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 85.34 (137) | 91.99 (147) | 99.29 (148) | +6.18 (+0.37 to +13.45) ‡ | +14.60 (+8.19 to +22.95) | +8.09 (+5.40 to +11.16) |
| glm-5 | 79.04 (148) | 87.21 (155) | 99.11 (158) | +7.41 (+1.51 to +13.93) ‡ | +19.38 (+13.40 to +26.35) | +11.97 (+8.99 to +15.29) |
| deepseek-v3.2 | 82.06 (147) | 87.26 (155) | 99.82 (153) | +5.68 (-0.62 to +11.91) | +17.74 (+12.85 to +23.38) | +12.06 (+6.82 to +18.98) |
| qwen3-235b | 73.85 (157) | 99.32 (156) | 100.00 (157) | +24.85 (+15.69 to +37.42) | +25.51 (+16.34 to +38.09) | +0.66 (+0.10 to +1.41) |
| nova-pro | 98.43 (153) | 99.09 (158) | 99.82 (160) | +0.58 (-0.07 to +1.28) | +1.33 (+0.71 to +2.07) | +0.75 (+0.34 to +1.27) |
| mistral-large-3 | 69.26 (159) | 93.45 (159) | 98.59 (160) | +24.23 (+15.17 to +35.53) | +29.33 (+19.82 to +40.96) | +5.10 (+2.67 to +8.09) |
| gpt-oss-120b | 63.51 (160) | 70.64 (160) | 98.41 (159) | +7.13 (-4.09 to +16.10) | +34.92 (+30.69 to +39.78) | +27.79 (+20.67 to +38.44) |
| gemma3-27b | 29.88 (160) | 87.98 (160) | 96.64 (160) | +58.10 (+40.32 to +79.01) | +66.76 (+45.95 to +91.97) | +8.66 (+3.30 to +15.66) |

**Table C.16.** To Section 6.3: the same trial with every round-run counted, a buyer with an invalid answer staying away: how many of the 160 round-runs have one, and differences in points of the optimum. Against the informed queue the differences of nova-pro as before and of mistral-large-3 without the permission hold zero with all 8 comparisons at once.

| model | round-runs with an invalid answer: as before, without the permission, truth told | less the informed queue: as before | without the permission | truth told | truth told less as before |
|---|---|---|---|---|---|
| kimi-k2.5 | 23, 13, 12 | -11.54 (-18.08 to -6.35) | -5.05 (-8.15 to -2.27) | +2.13 (+0.63 to +3.72) | +13.68 (+8.46 to +20.29) |
| glm-5 | 12, 5, 2 | -18.81 (-26.58 to -12.29) | -9.48 (-13.21 to -6.05) | +2.89 (+1.66 to +4.20) | +21.70 (+14.95 to +29.71) |
| deepseek-v3.2 | 13, 5, 7 | -17.41 (-24.06 to -11.74) | -9.14 (-16.08 to -3.75) | +2.89 (+1.56 to +4.29) | +20.30 (+14.47 to +27.12) |
| qwen3-235b | 3, 4, 3 | -22.26 (-34.86 to -13.10) | +2.78 (+1.38 to +4.24) | +3.54 (+2.30 to +4.92) | +25.81 (+16.64 to +38.37) |
| nova-pro | 7, 2, 0 | +1.61 (+0.05 to +3.13) | +2.53 (+1.09 to +4.04) | +3.58 (+2.45 to +4.88) | +1.98 (+1.14 to +3.01) |
| mistral-large-3 | 1, 1, 0 | -26.97 (-38.61 to -17.42) | -2.87 (-6.06 to -0.15) | +2.35 (+1.13 to +3.72) | +29.32 (+19.81 to +40.96) |
| gpt-oss-120b | 0, 0, 1 | -32.73 (-38.21 to -28.05) | -25.59 (-36.58 to -18.25) | +2.08 (+0.70 to +3.52) | +34.81 (+30.54 to +39.70) |
| gemma3-27b | 0, 0, 0 | -66.36 (-91.81 to -45.14) | -8.25 (-15.63 to -2.52) | +0.41 (-2.83 to +3.14) | +66.76 (+45.95 to +91.97) |

---

## Prüfvermerk

- C.12 bis C.16 (27.12.): aus `agents/round75/auswertung75.py`, `round76/auswertung76.py` und `round76/ungueltig76.py`; der ständige Leser hat C.14 bis C.16 gelesen und die Zellen mit der Ausgabe verglichen, keine falsche Zahl.
- Die Punkte jeder Tabelle sind die Zahlen des Entwurfs (im Skript geprüft); die Intervalle der Pivot-Spalten liegen höchstens 1.5 Punkte neben denen aus Abbildung 3, die aus anderen Ziehungen stammen. Tests und Gegenproben: `tests/test_intervalle.py` und `agents/README.md` in auction, „Intervals for Tables 2 to 5“ (alte Nummern).
- Der frühere Entwurf hat einen eigenen Anhang C (`anhang-c.md`); er gehört nicht zu Paper 1.
