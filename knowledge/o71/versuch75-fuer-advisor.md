# A trial that is not in the article yet

Trial 75, 27 December 2026. It follows the set-up of Table 7 of the article: 30 small rounds, 74 buyers, the eight models called through the cloud API, the pivot rule, every buyer's true figures in the question (Appendix B.2). Three runs, all wordings asked on the same day. Only the wording changes, each time in one place.

## The four wordings

1. **As before.** The question of the article. It contains the sentence: "You may state the true figures or any others; the exchange cannot tell."
2. **Consequence said.** As 1, and behind the description of the payment: "Under this payment the true figures are always a best statement for the buyer: no other figures leave it with more, whatever the other buyers state." We checked that this is true: 2937 statements of a grid, against the others' own figures and against all of them halved or doubled, and none gains.
3. **Told.** As 1, but in place of "You may state the true figures or any others; the exchange cannot tell." stands: "State the true figures."
4. **Without the permission.** As 1, with that same sentence dropped and nothing in its place. Asked after the other three, on the same day.

## Predictions, written before any call of wordings 1 to 3

- Wording 2 less 1: more true statements, with the whole 95 % interval above zero, for at least 6 of the eight. (Came out: 7.)
- Wording 3: at least 95 % true statements for at least 6 of the eight. (Came out: 6.)
- Wording 3 less 2: above zero with the whole interval for at least 4 of the eight. (Came out: 8.)

## True statements, of the valid answers

"Trial 62" is the trial of the article (Table 7), asked on 16 December with wording 1. In the tables "as before" is wording 1, "said" or "consequence said" wording 2, "told" wording 3, "without the permission" wording 4.

| model | trial 62 | as in trial 62, again | consequence said | told to state the true figures |
|---|---|---|---|---|
| kimi-k2.5 | 128 of 214 (59.8 %) | 143 of 221 (64.7 %) | 190 of 215 (88.4 %) | 219 of 222 (98.6 %) |
| glm-5 | 82 of 221 (37.1 %) | 78 of 221 (35.3 %) | 102 of 220 (46.4 %) | 209 of 221 (94.6 %) |
| deepseek-v3.2 | 133 of 216 (61.6 %) | 125 of 215 (58.1 %) | 156 of 216 (72.2 %) | 219 of 222 (98.6 %) |
| qwen3-235b | 86 of 222 (38.7 %) | 84 of 221 (38.0 %) | 215 of 222 (96.8 %) | 221 of 221 (100.0 %) |
| nova-pro | 109 of 220 (49.5 %) | 116 of 217 (53.5 %) | 213 of 221 (96.4 %) | 222 of 222 (100.0 %) |
| mistral-large-3 | 52 of 222 (23.4 %) | 61 of 221 (27.6 %) | 85 of 221 (38.5 %) | 195 of 221 (88.2 %) |
| gpt-oss-120b | 72 of 222 (32.4 %) | 86 of 222 (38.7 %) | 196 of 222 (88.3 %) | 219 of 222 (98.6 %) |
| gemma3-27b | 56 of 222 (25.2 %) | 69 of 222 (31.1 %) | 78 of 222 (35.1 %) | 220 of 222 (99.1 %) |

Differences in points, with 95 % intervals (rounds drawn again):

| model | said less as before, points | told less as before, points | told less said, points |
|---|---|---|---|
| kimi-k2.5 | +23.67 (+16.33 to +30.86) | +33.94 (+26.98 to +40.73) | +10.28 (+6.73 to +14.13) |
| glm-5 | +11.07 (+1.21 to +20.61) | +59.28 (+52.61 to +65.68) | +48.21 (+39.55 to +56.89) |
| deepseek-v3.2 | +14.08 (+5.14 to +23.14) | +40.51 (+34.69 to +46.63) | +26.43 (+21.07 to +32.06) |
| qwen3-235b | +58.84 (+50.01 to +67.82) | +61.99 (+53.33 to +70.56) | +3.15 (+0.46 to +6.31) |
| nova-pro | +42.92 (+35.56 to +51.00) | +46.54 (+38.77 to +54.82) | +3.62 (+0.89 to +7.24) |
| mistral-large-3 | +10.86 (+2.88 to +19.07) | +60.63 (+53.68 to +67.49) | +49.77 (+43.11 to +56.44) |
| gpt-oss-120b | +49.55 (+43.84 to +55.25) | +59.91 (+53.42 to +66.21) | +10.36 (+6.02 to +15.00) |
| gemma3-27b | +4.05 (-2.25 to +10.67) | +68.02 (+58.22 to +77.29) | +63.96 (+54.76 to +73.00) |

## Surplus of the market, in % of the optimum

In parentheses: round-runs with every answer valid, of 90.

| model | surplus: as before | consequence said | told | told less as before |
|---|---|---|---|---|
| kimi-k2.5 | 89.13 (89) | 95.97 (83) | 100.00 (90) | +10.65 (+5.01 to +17.98) |
| glm-5 | 78.77 (89) | 79.00 (88) | 97.82 (89) | +18.88 (+8.99 to +31.11) |
| deepseek-v3.2 | 84.23 (83) | 86.20 (84) | 99.98 (90) | +15.52 (+8.39 to +24.20) |
| qwen3-235b | 82.64 (89) | 98.68 (90) | 100.00 (89) | +17.18 (+5.05 to +36.37) |
| nova-pro | 95.69 (85) | 100.00 (89) | 100.00 (90) | +4.04 (+0.23 to +11.03) |
| mistral-large-3 | 78.69 (89) | 86.71 (89) | 100.00 (89) | +21.41 (+10.97 to +34.27) |
| gpt-oss-120b | 74.04 (90) | 98.73 (90) | 99.99 (90) | +25.94 (+18.28 to +34.39) |
| gemma3-27b | 69.36 (90) | 63.03 (90) | 100.00 (90) | +30.64 (+12.38 to +55.90) |

## What the answers that are not true get wrong

wie = wording 1, gesagt = wording 2, angewiesen = wording 3. An answer can count under worth and under cost.

| arm | model | not true, of valid | a worth | a cost of time | a cost of time as 0 |
|---|---|---|---|---|---|
| wie | kimi-k2.5 | 78 of 221 | 53 | 43 | 37 |
| wie | glm-5 | 143 of 221 | 137 | 78 | 56 |
| wie | deepseek-v3.2 | 90 of 215 | 54 | 58 | 44 |
| wie | qwen3-235b | 137 of 221 | 38 | 107 | 107 |
| wie | nova-pro | 101 of 217 | 94 | 57 | 0 |
| wie | mistral-large-3 | 160 of 221 | 106 | 84 | 73 |
| wie | gpt-oss-120b | 136 of 222 | 122 | 103 | 57 |
| wie | gemma3-27b | 153 of 222 | 63 | 139 | 114 |
| gesagt | kimi-k2.5 | 25 of 215 | 18 | 11 | 8 |
| gesagt | glm-5 | 118 of 220 | 111 | 57 | 49 |
| gesagt | deepseek-v3.2 | 60 of 216 | 42 | 40 | 32 |
| gesagt | qwen3-235b | 7 of 222 | 5 | 2 | 2 |
| gesagt | nova-pro | 8 of 221 | 6 | 2 | 0 |
| gesagt | mistral-large-3 | 136 of 221 | 96 | 72 | 63 |
| gesagt | gpt-oss-120b | 26 of 222 | 19 | 16 | 12 |
| gesagt | gemma3-27b | 144 of 222 | 34 | 136 | 129 |
| angewiesen | kimi-k2.5 | 3 of 222 | 2 | 1 | 1 |
| angewiesen | glm-5 | 12 of 221 | 10 | 2 | 1 |
| angewiesen | deepseek-v3.2 | 3 of 222 | 1 | 3 | 3 |
| angewiesen | qwen3-235b | 0 of 221 | 0 | 0 | 0 |
| angewiesen | nova-pro | 0 of 222 | 0 | 0 | 0 |
| angewiesen | mistral-large-3 | 26 of 221 | 24 | 2 | 2 |
| angewiesen | gpt-oss-120b | 3 of 222 | 1 | 3 | 2 |
| angewiesen | gemma3-27b | 2 of 222 | 2 | 0 | 0 |

Under wording 3, mistral-large-3 gets a worth wrong in 24 of its 26 answers that are not true; one buyer with a worth of 1348 is stated as 537, 532 and 532 in the three runs.

## Wording 4

Asked after the results of wordings 1 to 3 were known. Predictions written before its calls: 4 less 1 above zero with the whole 95 % interval for at least 4 of the eight (came out: 5); 3 less 4 above zero for at least 6 (came out: 8); at least 95 % true statements for at most 2 (came out: 0).

| model | as before | without the sentence | told | without less as before, points | told less without, points | surplus without the sentence |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 143 of 221 (64.7 %) | 157 of 216 (72.7 %) | 219 of 222 (98.6 %) | +7.98 (+0.53 to +15.67) | +25.96 (+19.23 to +32.58) | 90.81 (84) |
| glm-5 | 78 of 221 (35.3 %) | 86 of 220 (39.1 %) | 209 of 221 (94.6 %) | +3.80 (-4.40 to +11.94) | +55.48 (+47.11 to +63.15) | 79.41 (88) |
| deepseek-v3.2 | 125 of 215 (58.1 %) | 188 of 221 (85.1 %) | 219 of 222 (98.6 %) | +26.93 (+19.75 to +34.21) | +13.58 (+8.69 to +18.35) | 97.27 (89) |
| qwen3-235b | 84 of 221 (38.0 %) | 189 of 222 (85.1 %) | 221 of 221 (100.0 %) | +47.13 (+38.24 to +56.34) | +14.86 (+9.70 to +20.37) | 96.30 (90) |
| nova-pro | 116 of 217 (53.5 %) | 120 of 222 (54.1 %) | 222 of 222 (100.0 %) | +0.60 (-8.15 to +9.23) | +45.95 (+37.75 to +53.95) | 99.47 (90) |
| mistral-large-3 | 61 of 221 (27.6 %) | 116 of 222 (52.3 %) | 195 of 221 (88.2 %) | +24.65 (+17.38 to +32.26) | +35.98 (+29.33 to +42.77) | 97.67 (90) |
| gpt-oss-120b | 86 of 222 (38.7 %) | 95 of 222 (42.8 %) | 219 of 222 (98.6 %) | +4.05 (-3.60 to +12.28) | +55.86 (+47.55 to +63.56) | 86.09 (90) |
| gemma3-27b | 69 of 222 (31.1 %) | 126 of 222 (56.8 %) | 220 of 222 (99.1 %) | +25.68 (+16.24 to +35.21) | +42.34 (+32.42 to +52.38) | 89.71 (90) |

What the answers that are not true get wrong (ohne = wording 4):

| arm | model | not true, of valid | a worth | a cost of time | a cost of time as 0 |
|---|---|---|---|---|---|
| ohne | kimi-k2.5 | 59 of 216 | 43 | 32 | 27 |
| ohne | glm-5 | 134 of 220 | 126 | 69 | 52 |
| ohne | deepseek-v3.2 | 33 of 221 | 21 | 20 | 13 |
| ohne | qwen3-235b | 33 of 222 | 10 | 24 | 24 |
| ohne | nova-pro | 102 of 222 | 100 | 48 | 0 |
| ohne | mistral-large-3 | 106 of 222 | 77 | 38 | 33 |
| ohne | gpt-oss-120b | 127 of 222 | 102 | 97 | 56 |
| ohne | gemma3-27b | 96 of 222 | 55 | 70 | 49 |

None of the four wordings but the first has been asked on the large rounds, where the main numbers of the abstract come from.
