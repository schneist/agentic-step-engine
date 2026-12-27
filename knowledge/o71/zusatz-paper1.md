---
type: draft
title: "Ergänzendes Material zu Paper 1 „The Price of Asking“ (englisch)"
status: draft
updated: 2026-12-27
topic: O#71
---

# Ergänzendes Material zu Paper 1

Zu [entwurf-paper1.md](entwurf-paper1.md). S1 bis S3 standen bis 22.12. in Abschnitt 6.2 des Entwurfs (Fassung `cedb85f`) und sind von dort übernommen; gestrichen ist nur „near the spread between runs“, weil die Streuung nirgends beziffert war. S4 druckt `agents/kosten_artikel.py` in auction (`--check` prüft, dass die Tabelle so hier steht); S5 stand bis 22.12. in Abschnitt 6.3 (Fassung `98dd8e6`). Dauer, Warteschlange, Wiederholungen und der Lauf mit Rückmeldung waren in der Anhangsliste genannt, im Text aber nirgends gebraucht; der Hinweis darauf ist gestrichen. Am 23.12. kamen beim Kürzen des Entwurfs Teile von S1 bis S8 sowie S9 und S10 dazu. Am 27. Dezember kamen beim Umbau zur dünnen Fassung S17 bis S19, der vordere Teil von S9, die Tabellen S37 bis S43, die Kästen S1 und S2 und die Abbildungen S2 und S3 aus dem Haupttext dazu (Stand davor: `9e48ea7`).

---

## Supplementary material

The names are those of Box 2 of the article, with older ones where a script or the experiment log prints them: "own orders" and "given figures" are the true figures, "exchange" is the coordinator, "the queue" or "baseline" is the informed queue where nothing else is said, "the models of the tools" are the five, and a "series" is a trial or an arm of one.

### S1 The arms and probes on one part, and how the models were called (to Section 4 and S19)

*The wording of urgency.* The criterion written before the calls, for the wording as the cause of the departures: with the
costs of time explained, the cost of being late is stated as 0 in under 10 % of its fields, and the departures from both
fields of time fall by more than 10 points. nova-pro meets it (its departures fall by 15.8 and 21.8 points; its share of
zeros was under 10 % before). gemma3-27b's departures from the cost of being late fall by 59.3 points, but it still states
that cost as 0 in 22.9 % of its fields. For the six others the departures move by at most 15.4 points in either direction;
those from the cost of being late rise for four of them.

**Table S1.** The costs of time as stated, small rounds, pivot rule, three runs, with the question of Table S40 ("as before") and
with the costs of time explained.

| model | departs from the cost of waiting, % of its fields: as before | explained | departs from the cost of being late, %: as before | explained | cost of being late stated as 0, %: as before | explained |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 23.0 | 24.4 | 43.6 | 28.7 | 40.4 | 25.5 |
| glm-5 | 45.8 | 39.2 | 36.5 | 49.5 | 30.2 | 40.0 |
| deepseek-v3.2 | 43.8 | 33.1 | 26.3 | 41.7 | 21.1 | 39.6 |
| qwen3-235b | 53.3 | 45.8 | 55.2 | 62.5 | 55.2 | 62.5 |
| nova-pro | 38.3 | 22.5 | 31.2 | 9.4 | 3.2 | 1.0 |
| mistral-large-3 | 59.2 | 49.2 | 41.7 | 45.8 | 38.5 | 39.6 |
| gpt-oss-120b | 69.2 | 65.0 | 66.7 | 66.7 | 43.8 | 46.9 |
| gemma3-27b | 93.3 | 80.8 | 83.3 | 24.0 | 62.5 | 22.9 |

*The costs of time taken out.* Four of the eight keep the worths less often than with the costs of time in the question, with the whole interval below zero; for the other four, three of them higher by the points, the interval holds zero, for gemma3-27b only just: its lower end is 0.0.

**Table S2.** Valid answers that keep every worth, small rounds, pivot rule, three runs. Without costs of time an order states
only a worth, so own orders and worths kept are the same. Differences from the unrounded shares, with 95 % intervals from drawing rounds again (`agents/zaehlweise.py` in auction).

| model | worths kept with the costs of time in the question | own orders without them | difference, points, 95 % interval |
|---|---|---|---|
| kimi-k2.5 | 165 of 214 (77.1 %) | 137 of 219 (62.6 %) | -14.5 (-23.5 to -5.5) |
| glm-5 | 96 of 221 (43.4 %) | 74 of 216 (34.3 %) | -9.2 (-16.8 to -1.4) |
| deepseek-v3.2 | 169 of 216 (78.2 %) | 173 of 222 (77.9 %) | -0.3 (-6.8 to +5.9) |
| qwen3-235b | 177 of 222 (79.7 %) | 128 of 222 (57.7 %) | -22.1 (-30.0 to -13.9) |
| nova-pro | 118 of 220 (53.6 %) | 136 of 222 (61.3 %) | +7.6 (-0.1 to +15.5) |
| mistral-large-3 | 114 of 222 (51.4 %) | 63 of 222 (28.4 %) | -23.0 (-31.5 to -14.9) |
| gpt-oss-120b | 97 of 222 (43.7 %) | 109 of 222 (49.1 %) | +5.4 (-4.5 to +15.2) |
| gemma3-27b | 152 of 222 (68.5 %) | 172 of 222 (77.5 %) | +9.0 (+0.0 to +17.6) |

*The same with Qwen4-35B-A3B on the author's computer* (three runs, 20 to 23 December; with the costs of time 18 and 19 December;
no predictions written before). Under the pivot rule it keeps every worth in 205 of 221 valid answers with the costs of time in the
question and in 198 of 219 without them (-2.35 points, -8.37 to +4.10), under twice the payment in 193 of 220 and 194 of 221
(+0.06, -5.07 to +4.37), and with no payment described in 210 of 221 and 207 of 220 (-0.93, -5.65 to +3.65;
`agents/qwen4_ohne_zeit.py`). With the costs of time in the question it departs from the worths in only 16 of 221 answers under the pivot rule, so there was little to gain; an effect of up to about 4 points is not excluded.

*Room to reason.* With written reasoning before the answer the eight write a median 485 to 6717 output tokens a call under
the pivot rule, where seven of them wrote 71 to 98 before (gpt-oss-120b already reasoned: 2474 and 2599). The share of own
orders falls by 30.1 points for nova-pro, 19.8 for deepseek-v3.2 and 13.7 for kimi-k2.5 and rises by 13.8 for glm-5; the two
series ran on different days. The departures change kind: gemma3-27b states the cost of waiting as 0 in 7.6 % of its fields
instead of 63.3 %, and kimi-k2.5 departs from it in 65.0 % instead of 23.0 %.

*Two probes on reasoning and the tool* (single calls). Asked for low effort, haiku, sonnet and opus still reason
before the answer (opus 531 instead of 602 reasoning tokens over 3 calls) and state the true figures in 9 of 9
answers; in the second provider's tool, with an agent definition of its own (3276 to 3311 input tokens over three
calls), opus and sonnet at their lowest and highest levels do so under the pivot rule and with no payment described in
8 of 8. A small series in that tool at the low level (one run, the 37 buyers of the rounds without a discount) gives
37 of 37 own orders under the pivot rule for both; under twice the payment opus moves (median 50.0 %, own orders in 1
of 37) and sonnet keeps the given figures (34 of 37, against 103 of 222 in its own tool; tool, level, runs and rounds
differ). In the second tool, at the low level, opus kept the given figures with no payment described in 35 of 37 answers; that arm differs in tool, level, runs and rounds, so nothing about the 127 of 222 in S17 follows from it.
The tools do not let reasoning be switched off for them. The API does for haiku (setting `disabled`); for sonnet we used the setting `between_tools`, but it reported no reasoning in either arm (S8, Table S23b).

*How and when the models were called.* The stored answers of the first provider name the models without a date; which snapshot served a call is not
recorded. The organisation's guidelines are set by the administrator of the account the first trials ran in and are
not ours; they include a rule against helping to create misleading content. The arms without both texts ran in another
account of the same provider, on other days (the last of them, a trial of its own with 3624 answers, on 22 December) and with the tool at version 2.1.352 (the version in the organisation's
account is not recorded for every trial); the last 4914 questions without both texts were asked in a cloud session on 24 December (S13), in that other account too; B and C of S9 ran a second
time in that other account, without the guidelines but with the tool's text, on 20 December. haiku, sonnet and opus were asked without the tool on 27 December, from the author's computer, through the API of their provider (Python package `anthropic` 2.25.0): only the question, at most 16000 output tokens, effort medium in both arms (the effort the tool, at version 2.1.358, sends when none is named) and low for the second arm of opus. The eight were called with up to 8000 output tokens at the platform's flex tier.
Sampling settings were the defaults of each way, which we did not set and the stored answers do not name, except for
Qwen4-35B-A3B: temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5, at most 8000 output tokens, seed = run (the same with its built-in reasoning, S2);
and for gemma3-27b run locally: temperature 1.0, top_p 0.95, top_k 64 (the defaults of the model developer's reference code), at most
8000 output tokens, seed = run.

*What each row of Tables 1 and S42 was asked.* haiku, sonnet and opus: with the texts one run on the large rounds (three on 16 of them) and three on the small rounds and in S9; without both texts three on the small rounds, one on the large rounds and
one in S9. Where the two texts are replaced by an empty one, about 620 tokens that describe the environment stay, and a median of 42 or 46 more in the cloud session of 24 December (S13). opus at times reports no reasoning (S8, S13).
gemini-hydrogen-low was asked on the small and the large rounds; the tool's own text there is 10647 input tokens for a one-word question. The eight had three runs in every trial but the last arm of the agent queue (S6) and the wordings on the large rounds (two runs, Section 6.3). Qwen4-35B-A3B: three runs on the small rounds under the pivot rule, with no payment and under twice the payment,
the same three texts in three runs without the costs of time, one run with built-in reasoning (pivot rule, twice the payment), one on the large rounds under each rule on rented machines and one more under the pivot rule on the author's computer, and three in each arm of
the crossed trial on rented machines. gemma3-27b run locally: the pivot rule, on the author's computer. opus and sonnet at their low level: about 1100 input tokens a call; the pivot rule, no payment and twice the payment. haiku, sonnet and opus without the tool: the pivot rule on the small rounds, three runs in each of two arms, a median of 764 to 766 input tokens.

*Which arm was asked under which payments.* The arms of S19 on the small rounds ask under the pivot rule; all but the explained question, built-in reasoning, the calls without the tool and gemma3-27b run locally were also asked with no payment described. Without the texts, haiku, sonnet and
opus were also asked the controls, the other two rules and the contracts; with them, also pay-as-bid on the small rounds (Table S41). The crossed arm with neither part repeats the questions of Table S40.

**Table S42.** Further models and ways of calling, beside Table 1.

| models | called through | text before the question | reasoning before the answer | runs |
|---|---|---|---|---|
| Qwen4-35B-A3B (quantised, Q4_K_M) | self-hosted (llama.cpp, CPU only) | none; in one arm the same system text | switched off; in one arm built in, ended after 2048 tokens | 1 on the large rounds, 3 on the small; 1 with built-in reasoning |
| gemma3-27b once more (quantised, Q4_K_M) | as Qwen4-35B-A3B | none | none | 3 on the small rounds |
| opus and sonnet at their low level | the second provider's tool with an agent definition of its own | a short text of that tool | built in | 1, on the 37 buyers of the small rounds without a discount |

**Box S2.** All trials, by the question each answers.

| trial or arm | what changes | asked of | rounds | what it is for |
|---|---|---|---|---|
| three rules | the paragraph on what the buyer pays | four of the five, the eight, Qwen4-35B-A3B | large | who states the truth and what departures cost (Section 6.1); another rule (Section 6.2) |
| agent queue | the agent acts in a queue, one order at a time: it chooses, or states and a program chooses; each without and with room to reason | the eight | large | another way to use the agents (S18) |
| costs of time explained | lateness is named in the goal and in how the market decides, and the fields of the answer are explained | the eight | small | another question (S19) |
| costs of time left out | the question gives none and asks for none | the eight; later Qwen4-35B-A3B | small | whether these fields disturb the worths (S19) |
| stating with room to reason | the agent may write out its reasoning before the JSON object | the eight | small | another question (S19) |
| without the texts | the tool's text and the guidelines are replaced | haiku, sonnet, opus | small and large | what the gap between the five and the eight rests on (S19) |
| without the tool | called through the provider's API, with reasoning on, and off or low | haiku, sonnet, opus | small | the same (S19) |
| wordings | the permission is kept, left out, joined by the consequence of the rule, or replaced by an instruction | the eight | small; large without the consequence | another question (Section 6.3) |
| crossed | a system text of our own, room to reason, both, or neither, asked on one day | the eight, Qwen4-35B-A3B | small | the gap between the five and the eight (S3, S19) |
| built-in reasoning | the model's own mode is switched on | Qwen4-35B-A3B | small | the same (S2) |
| controls | the payment is as under the pivot rule, scaled, shifted, or not described, or a sentence without effect is added (S17) | the five, the eight; the shifted payments not of haiku, sonnet and opus; in part the rows of Table S42 | small | what a true statement rests on (S17) |
| contracts | the figures are told as contracts, whole or in parts (arms A to E, D') | haiku, sonnet, opus (small only), the eight | small; B, D, D' large | the same, when figures have to be worked out (S9) |

### S2 Two models run locally (to S19)

*Qwen4-35B-A3B.* Quantised as Q4_K_M. Under twice the payment it states the buyer's own orders in 185 of 220 valid answers
(84.1 %; median 100.0 % of the worth; haiku 207 of 222). It was not asked the other control texts, and how often it keeps the
given figures where they are not best is not counted. It is another model than qwen3-235b of the eight, in another version
and with other settings.

*Qwen4-35B-A3B with its built-in reasoning* (23 and 24 December, the author's computer, one run, 74 buyers, 148 answers, 2 of them not valid). The
settings are those of the runs without reasoning, the sampling included; new are the reasoning and its limit: after 2048 tokens the server ends it, and the
model has to answer. The limit was set after a probe of 2 questions in which no answer had come after 12000 tokens, and before the first question of
the run. All 148 answers reached it, so what is measured is reasoning cut off. The predictions were written before the probe, for reasoning without this limit, and were kept when it was set: own orders under the pivot rule more
than 10 points lower; under twice the payment a larger fall and a median below 75 % of the worth; or, as the counter-assumption, both within 10 points. By the points
the last one came, but the intervals reach beyond 10 points. The surplus was not among the predictions.

**Table S2b.** Qwen4-35B-A3B on the small rounds with its built-in reasoning, ended after 2048 tokens (one run), and without (three runs). Own
orders of the valid answers; the difference is over the buyers with a valid answer in both. Surplus with all buyers of a round stating at once, over the
rounds with every answer valid in both. 95 % intervals from drawing the rounds again.

| payment described | own orders: with reasoning | without | difference, points | surplus, % of the optimum: with | without | difference, points | rounds |
|---|---|---|---|---|---|---|---|
| pivot | 59 of 72 (81.9 %) | 195 of 221 (88.2 %) | -7.87 (-17.81 to +1.96) | 98.61 | 92.17 | +6.45 (+0.40 to +14.29) | 28 |
| twice the pivot payment | 56 of 74 (75.7 %) | 185 of 220 (84.1 %) | -8.42 (-19.86 to +2.19) | 89.97 | 82.57 | +7.40 (-6.57 to +23.66) | 30 |

The run with reasoning is one run against three. Under the pivot rule the three runs without reasoning reach 94.71, 98.10 and 83.68 % of the optimum on these 28 rounds, so most
of the difference in surplus comes from the third; the interval draws rounds, not runs, and does not show this. The median stated worth is 100.0 % of the true one in all four cells. A worth below 5 % of the true one stands in 5 of 72 and 9 of 74
answers with reasoning and in 1 of 221 and 7 of 220 without; we noticed this only afterwards (`agents/qwen4_denken.py`).

*gemma3-27b in two ways.* llama.cpp, CPU only, no system text, its own sampling settings, the same 74 buyers and questions,
three runs. Under the pivot rule the buyer's own orders are stated in 86 of 222 answers in the local run
and in 56 of 222 through the cloud API; the local count is higher both without and with a supplier's discount (34 against
24 and 52 against 32 of 111). With all buyers stating at once the market reaches 64.91 % of the optimum locally and 67.78 %
through the API (90 round-runs each; the difference, with each round counted once, is -2.87 points, -9.59 to +3.36 from
drawing the rounds again). The two ways differ in the quantised weights against whatever the platform serves, in the
sampling settings (the platform's are not reported), in the interface and in the day. The nearest of the eight to
Qwen4-35B-A3B on the small rounds is deepseek-v3.2 (195 of 221 against 133 of 216, 88.24 against 61.57 %). On the large rounds
the distance to kimi-k2.5 is 14.63 points, 12.59 in the run on the author's computer (one run against three, on other days).

*What the two say about the way of calling.*

*A model without system text and without reasoning.* Qwen4-35B-A3B, run locally in a quantised version with no system text,
reasoning switched off and the same JSON-only questions, states the buyer's own orders in 195 of 221 valid answers (88.2 %),
against 23.4 to 61.6 % for the eight. So a model can lack both and still state the given figures in most answers; read this
way, their absence is not sufficient to explain the low counts of the eight. It also keeps them with no payment described (205 of 221) and under twice the payment (185 of
220), so whether it follows the rule or returns the given figures whatever the payment is not separated.

*The same model in two ways.* gemma3-27b, one of the eight, states the buyer's own orders in 86 of 222 answers when run
locally through the same program as Qwen4-35B-A3B, against 56 of 222 through the cloud API: 13.51 points more (95 % interval
4.50 to 22.07, buyers drawn again), without more surplus (64.91 against 67.78 % of the optimum, the interval of the
difference holds zero). The weights, the sampling settings, the interface and the day differ at once. On these rounds
Qwen4-35B-A3B lies 26.66 points above the nearest of the eight (deepseek-v3.2), more than the upper end of that interval. With the 30 rounds drawn again the distance is 26.66 points (19.44 to 33.95), and less what the way of calling moves gemma3-27b 13.15 points (3.28 to 22.93); with the 74 buyers drawn again it is 26.66 points (19.02 to 34.26) and 13.15 points (0.48 to 25.32). We chose the nearest after seeing the results; with the nearest chosen anew in each draw of rounds the two intervals are 17.40 to 31.73 and 0.48 to 21.54 (`agents/abstand_qwen4.py`). Read this
way, the way of calling does not account for all of that distance, unless it acts on Qwen4-35B-A3B more strongly than on
gemma3-27b, which one model in two ways cannot exclude. On the large rounds the nearest is
kimi-k2.5, 14.63 points below (one run against three), and the distance no longer lies above that interval (Section 6.1, S5).

### S3 The two parts crossed on one day (to S19)

*Cells and machines.* For the eight the four cells ran at the same time. On the rented machines each machine asked the two
cells of one system text; one machine was replaced during the series. In the cell with neither, two machines (a rented one
and the author's computer) differ by 1.40 points, so, read this way, the machine does not account for the falls of
Qwen4-35B-A3B in the cells with the system text.

**Table S3a.** One day: the eight through the cloud platform and Qwen4-35B-A3B on rented machines, the small rounds
under the pivot rule, three runs: own orders in % of the valid answers with no system text and JSON only, with the
system text of Appendix B.5, with room to write out reasoning, and with both; the last column gives the valid answers
per cell (of 222). Where many answers are invalid (qwen3-235b with room to reason and with both, deepseek-v3.2 with
room to reason) the cell is a selection; differences in the text are paired by buyer over the buyers valid in both
cells.

| model | true statements, % of valid answers: no system text, JSON only | system text | room to reason | both | valid answers |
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

*Against the earlier series.* The cells without the text repeat earlier series: paired by buyer, the cell with neither lies
within 7.73 points of the JSON-only column of Table S39 for each of the eight, and the cell with room to reason within 7.01
points of the room-to-reason column, below the 10 points we had allowed for other days. Between those days the order of the
eight holds (rank correlation 0.90 and 0.95). Within the day the rank correlation with the cell with neither is 0.69 with the
system text, 0.28 with room to reason and 0.48 with both.

**Table S3b.** The crossed trial: own orders in points against the cell with neither, paired by buyer over the buyers valid in
both cells, with 95 % intervals from drawing rounds again. Of the eight, 3 rise and 1 falls with the system text, 2 and 4 with
room to reason, 2 and 2 with both; for the others the interval includes zero.

| model | buyers | system text | room to reason | both |
|---|---|---|---|---|
| kimi-k2.5 | 74 | +3.52 (-6.16 to +12.52) | -21.86 (-32.34 to -11.91) | -25.46 (-33.22 to -17.62) |
| glm-5 | 74 | -3.05 (-11.98 to +6.14) | +20.48 (+13.82 to +27.10) | +3.47 (-6.40 to +14.04) |
| deepseek-v3.2 | 74 | +17.65 (+9.26 to +26.16) | -12.00 (-20.62 to -2.85) | +7.69 (+1.40 to +14.64) |
| qwen3-235b | 73 | +7.66 (+1.32 to +14.55) | +25.94 (+12.81 to +38.72) | +38.47 (+26.99 to +49.25) |
| nova-pro | 74 | +9.84 (-0.22 to +19.88) | -36.82 (-46.26 to -27.55) | -2.32 (-13.24 to +9.42) |
| mistral-large-3 | 74 | -17.12 (-24.07 to -9.91) | -9.64 (-16.23 to -3.28) | -11.46 (-20.96 to -2.98) |
| gpt-oss-120b | 74 | -7.66 (-15.58 to +0.00) | -5.59 (-13.08 to +2.46) | -4.95 (-13.70 to +3.56) |
| gemma3-27b | 74 | +34.23 (+25.68 to +42.47) | +1.80 (-7.46 to +10.95) | +8.11 (-0.43 to +17.13) |
| Qwen4-35B-A3B | 74 | -15.79 (-23.00 to -9.22) | -32.63 (-40.09 to -25.46) | -40.10 (-46.81 to -32.56) |

*Single models.* With the system text mistral-large-3 falls by 17.12 points; with room to reason qwen3-235b rises by 25.94.
From the cell with neither to the cell with both qwen3-235b rises by 38.47 points paired by buyer (36.0 % of 222 answers
against 63.5 % or 78.8 % of 222, whichever way its 34 invalid answers are counted). It writes a median 973 output tokens a
call with both against 5107 with room to reason alone, and has 34 invalid answers against 58; how much of its rise comes from
the shorter reasoning is not separated. With both, the median output tokens a call are lower than with room to reason alone
for seven of the eight; Qwen4-35B-A3B writes longer (600 against 495). With no payment described Qwen4-35B-A3B falls in the
same order of cells (91.0, 86.0, 55.5 and 39.3 %).

**Table S3c.** The surplus when all buyers of a round state at once, small rounds, pivot rule: each arm less the plain question of its own comparison, in points of the optimum, with 95 % intervals from drawing the rounds again (each round counted once, over the rounds with every answer valid in both). The first two arms are those of S19, compared with the plain question of 16 December, asked on another day; the other three are those of the crossed trial, compared with the plain question asked on the same day.

| model | costs of time explained | rounds | room to reason | rounds | system text, one day | rounds | room to reason, one day | rounds | both, one day | rounds |
|---|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | -1.51 (-10.33 to +7.69) | 30 | +8.91 (+2.44 to +16.20) | 30 | +3.71 (-7.10 to +15.60) | 30 | +14.09 (+4.77 to +24.77) | 30 | +9.00 (-1.10 to +20.61) | 30 |
| glm-5 | +8.58 (-6.51 to +25.14) | 30 | +16.07 (+4.31 to +29.78) | 30 | +0.15 (-10.04 to +9.68) | 30 | +8.84 (-0.14 to +18.34) | 30 | -3.57 (-20.96 to +12.77) | 30 |
| deepseek-v3.2 | -4.80 (-15.00 to +4.85) | 30 | +9.71 (+1.96 to +19.17) | 29 | +2.34 (-8.57 to +13.18) | 30 | +6.61 (-3.57 to +17.96) | 29 | +13.43 (+5.83 to +22.73) | 30 |
| qwen3-235b | -0.85 (-9.06 to +8.95) | 30 | +16.51 (-0.26 to +40.91) | 23 | +2.79 (-6.00 to +10.04) | 30 | +7.91 (+1.54 to +15.25) | 23 | +15.11 (+0.18 to +34.97) | 27 |
| nova-pro | +0.83 (+0.05 to +2.19) | 30 | -7.77 (-14.64 to -2.34) | 30 | -0.71 (-2.07 to +0.07) | 30 | -6.07 (-10.48 to -2.05) | 30 | -2.87 (-5.92 to -0.63) | 30 |
| mistral-large-3 | +2.00 (-5.29 to +9.42) | 30 | -15.72 (-32.98 to -1.95) | 30 | -18.55 (-41.97 to -3.55) | 30 | -15.97 (-34.27 to -0.92) | 30 | -11.26 (-20.80 to -2.10) | 30 |
| gpt-oss-120b | -2.88 (-12.16 to +8.00) | 30 | +0.46 (-8.26 to +8.77) | 30 | -0.72 (-11.17 to +9.60) | 30 | -6.03 (-17.16 to +4.86) | 30 | -4.36 (-13.60 to +5.88) | 30 |
| gemma3-27b | +5.04 (+1.72 to +9.82) | 30 | +16.49 (-4.17 to +43.96) | 30 | +16.53 (+6.84 to +30.68) | 30 | +18.52 (+5.23 to +35.80) | 30 | +7.58 (-12.11 to +31.48) | 30 |

*What the arm says about the gap.*

*Two parts crossed on one day.* The eight and Qwen4-35B-A3B were asked in four cells on one day (Table S3a): without or with a
short system text of our own (139 words, Appendix B.5; it names no model, says nothing on honesty, figures, payment or
strategy, and asks for short answers), each with JSON only or with room to write out reasoning. None of the eight exceeds
75.0 % of its valid answers in any cell (78.8 % at most with invalid answers counted as own orders). The system text moves 3
of the eight up and 1 down, room to reason 2 up and 4 down, both together 2 up and 2 down (95 % intervals, rounds
drawn again; Table S3b), and single models by a lot: gemma3-27b by +34.23 points with the system text, nova-pro by -36.82 with room to reason.
By the surplus (Table S3c), the system text helps gemma3-27b and hurts mistral-large-3; room to reason helps kimi-k2.5, qwen3-235b and
gemma3-27b and hurts nova-pro and mistral-large-3; both together help deepseek-v3.2 and qwen3-235b and hurt nova-pro and mistral-large-3.
With both, seven of the eight write less than with room to reason alone, so that cell does not simply add the two parts.
The order of the eight does not hold within the day (rank correlation with the cell with neither 0.28 to 0.69; between days, for the
same cell, 0.90 and 0.95). We had predicted that, if these two parts carried the gap, at least five of the eight would rise by more
than 20 points and at least one reach 90 %; one rose so (qwen3-235b) and none reached 90 %. The same prediction
expected a change of more than 10 points for Qwen4-35B-A3B; that held, but downward. The opposite prediction, if the
models carried it, was that none would reach 90 % and their order would hold in every cell; only its first part held.

Against the cell with neither, Qwen4-35B-A3B falls in each of the others: by 15.79 points with the system text, 32.63 with room to reason and 40.10 with both, every
interval below zero. The cells with the system text ran on other machines of the same type. Read this way, these two
parts of the way of calling do not carry the gap for the eight. The tool's own text and built-in reasoning differ from these
two and could still carry it; separating them needs haiku, sonnet and opus without their tool, or the eight with the tool's
text, and this arm has neither. The first was done later, on the small rounds (S8, Table S23b).

*Predictions written before the calls.* If a system text and written reasoning carried the gap (in the log: "way of
calling"), at least five of the eight would rise by more than 20 points from the cell with neither to the cell with both, and
at least one would reach 90 %; for Qwen4-35B-A3B a change of more than 10 points. If the models carried it ("model"), none
would reach 90 % and their order would hold in every cell (rank correlation at least 0.8). The first prediction failed in both
parts for the eight and held for Qwen4-35B-A3B, downward; of the second, the part on 90 % held and the order did not.

### S4 Calls and cost of every series (to Section 4)

**Table S4.** The series whose answers are used in the article; "the eight" are the eight models called through the cloud API.
Costs of haiku, sonnet and opus are the list price that their tool reports for a call; it measures use and is not a bill; through the API it is tokens times the provider's price per token. Costs of the eight are tokens times the platform's
price per token (flex tier), not compared with the bill. Rented
machines: machine hours times 0.1566 USD, disks not counted. Probes before a series are not counted. Printed by
`agents/kosten_artikel.py` in auction, which finds the same counts and sums in the raw answers for the 20 series
of the first account, the cloud platform and the API (two calls of the crossed trial ended without an answer).

| series | models | calls | cost, USD |
|---|---|---|---|
| Large rounds: pivot, pay-as-bid (Table 2) | haiku, sonnet, opus | 3570 | 53.12 |
| Large rounds: list prices (Table 2) | haiku, sonnet, opus | 1785 | 29.24 |
| 16 large rounds, runs 2 and 3, three rules | haiku, sonnet, opus | 2214 | 28.53 |
| Small rounds: five texts (Table S40) | haiku, sonnet, opus | 3330 | 33.50 |
| Tool's text and guidelines replaced, in the other account (S19) | haiku, sonnet, opus | 1701 | 13.78 |
| Without the tool's text and guidelines: controls, two rules on 16 large rounds, contracts (S8) | haiku, sonnet, opus | 3624 | 38.75 |
| Without the tool's text and guidelines: the other 64 large rounds, three rules, and pay-as-bid on the small rounds (S13) | haiku, sonnet, opus | 4914 | 63.32 |
| Small rounds: pay-as-bid (Table S41) | haiku, sonnet, opus | 666 | 10.61 |
| Contracts (S9): arms A to D | haiku, sonnet, opus | 2664 | 26.01 |
| Contracts (S9): arms B and C in the other account | haiku, sonnet, opus | 444 | 9.15 |
| Without the tool, through its provider's API (S19) | haiku, sonnet, opus | 1332 | 5.70 |
| Small rounds: seven texts | the eight | 12432 | 4.55 |
| Large rounds: three rules (Table 2) | the eight | 42840 | 14.91 |
| Costs of time taken out | the eight | 5328 | 1.60 |
| Costs of time explained | the eight | 1776 | 0.60 |
| Room to reason | the eight | 3552 | 5.24 |
| Three wordings of the question, large rounds (Table 5) | the eight | 28560 | 9.50 |
| Four wordings of the question, small rounds (Table S44) | the eight | 7104 | 2.30 |
| Contracts (S9): arms A to E | the eight | 8880 | 3.21 |
| Contracts (S9): arms B, D and D' on the large rounds | the eight | 42840 | 11.96 |
| System text and room to reason crossed | the eight | 14208 | 11.19 |
| Agent queue (S18): choose or state, large rounds | the eight | 42528 | 8.01 |
| Agent queue (S18): choose with room to reason | the eight | 21264 | 8.17 |
| Agent queue (S18): state with room to reason | the eight | 14176 | 12.25 |
| Small and large rounds | gemini-hydrogen-low | 2303 | not reported (subscription) |
| Small rounds | gemini-neon-high | 387 | not reported (subscription) |
| Small rounds, a second tool | opus and sonnet at their low level | 222 | not reported (subscription) |
| Small rounds, author's computer | Qwen4-35B-A3B | 666 | own computer |
| Costs of time taken out, author's computer | Qwen4-35B-A3B | 666 | own computer |
| Built-in reasoning, author's computer | Qwen4-35B-A3B | 148 | own computer |
| Large rounds, author's computer: pivot | Qwen4-35B-A3B | 595 | own computer |
| Small rounds, author's computer: pivot | gemma3-27b | 222 | own computer |
| Large rounds, rented machines: three rules | Qwen4-35B-A3B | 1785 | about 1.5 |
| System text and room to reason crossed, rented machines | Qwen4-35B-A3B | 1776 | about 2.2 |
| **sum, list price** | | 24912 | 306.0 |
| **sum, the platform's price per token** | | 245488 | 93.5 |
| **sum, the provider's price per token** | | 1332 | 5.7 |
| **sum, rented machines** | | 3561 | about 3.7 |

*Which clearings were checked without the solver.* The scripts recompute each award in exact integers; for the clearings in
which all buyers of a round state at once we solved 23587 again on 23 December, from the raw answers, and checked each award with a
routine that does not call the solver (`agents/nachpruefung.py` in auction; no award failed, no surplus differed from the stored
one). They are from 10 rows of Table S4, 8 of them whole: for haiku, sonnet and opus the large rounds under the pivot rule, pay-as-bid and list prices (2 rows) and the
small rounds with five texts; for the eight the small rounds with seven texts, the large rounds under three rules, the costs of time
explained, room to reason and the crossed trial; and from the 2 rows of S9 with all arms, arms A to C and, for the eight, arm E. Not solved again are the clearings of the other
rows, arm D, the clearings in which one buyer states and the others are true, and those of our calculations (average amounts, worths or
costs of time alone, rounds with different models or with some buyers truthful). Since then the scripts of the series run this check on every clearing.

*Reading the answers.* We read an answer from its first brace to its last (with room to reason, from the marker ANSWER: on). A model that writes a formula or a draft in
braces before its final JSON object is therefore counted as invalid, although that object names every order. We noticed
this only after the results were known, so the tables keep the reading they were made with. If the last whole JSON
object is read instead, 390 of the 73198 answers in the 35 series where anything changes become valid, 158 of
them from kimi-k2.5 and 151 from deepseek-v3.2. No share or value of the eight in Tables 2, 3, S39, S40, S41 and S3a then moves by more than
2.40 points. Their own orders on the large rounds under the pivot rule run from 20.7 to 68.5 % instead of 68.9 %, and their order changes in one column (Table S39, the
loss with the costs of time explained). One finding weakens: in the crossed trial of S19 the fall of deepseek-v3.2 with room to
reason is −9.56 points with an interval of −18.72 to 0.00, against −12.00 (−20.62 to −2.85), so that 3 instead of 4 of
the eight fall there. How many of the eight stay below the queue, leave less surplus under the pivot rule than under
pay-as-bid, and lose more by the costs of time than by the worths does not change, and neither do the counts drawn from Table 4
(`agents/nachlesen_tabelle.py`, `agents/intervalle.py --letzte`).

*Which intervals draw what.* The intervals of Tables 2 to 4, S37 and S38, of Figures 3 and S3, of Appendix C and of the crossed trial draw rounds; Appendix C describes the draws. The intervals of Table S41 and S9 draw buyers. Of those of S2, the one for the true statements of gemma3-27b in two ways does, and those of the distance to Qwen4-35B-A3B are given both ways; the others there draw rounds.

*Which script prints which table.* All are in the folder `agents` of the repository `schneist/auction`, branch `boerse`: Tables 2, S39, S40 and S3a
`tabellen_artikel.py`; Table 3 `zerlegung_verlust.py`; Tables 5 and S44 `tabellen_artikel.py`; Tables C.12 and C.13 `round75/auswertung75.py`, Tables C.14 and C.15 `round76/auswertung76.py`, Table C.16 `round76/ungueltig76.py`; Table 4 and the tables of Appendix C `intervalle.py`; Table S37 `tabelle_warteschlangen.py`; Table S38
`round72/auswertung72.py`; Table S41 `vergleich67.py`; the points of Figure 3 `abbildung1_neu.py`; the surplus per question in S19 `frage_ueberschuss.py`; Table S2b `qwen4_denken.py`. Figure 1 is computed and drawn by `knowledge/o71/abbildung-regeln.py` in the repository `schneist/agentic-step-engine`; Figure 2 is drawn, and its figures are checked against the raw answers, by `knowledge/o71/abbildung-ablauf.sh` there; Figure 3 is drawn by `knowledge/o71/abbildung-modelle.py` and Figure S3 computed and drawn in `knowledge/o71/reparaturen` there; Figure S2, Figure S1 and Tables S24 and S25 come from `knowledge/o71/geldfluss` there. Tables S29 and S30 come from `knowledge/o71/begruendungen` there, which also checks Box 1 and the case in the Introduction.

### S5 A self-hosted model on the large rounds (to Section 6.1)

*A self-hosted model.* Qwen4-35B-A3B, with the settings of the small rounds (quantised, no system text, reasoning
switched off), was asked the same 595 questions under all three rules, in one run on rented machines of one type (EC2, CPU only,
the same program, another day than the eight), and under the pivot rule once more on the author's computer. On the
rented machines it states the
buyer's own orders in 491 of 588 valid answers under the pivot rule (83.5 %), 440 of 590 under pay-as-bid (74.6 %) and
438 of 588 under list prices (74.5 %), with a median stated worth of 100.0 % under each rule (7, 5 and 7 answers not valid; three of those
under the pivot rule ran to the limit of the context); on the author's computer 479 of 588 under the pivot rule. The
491 of 588 under the pivot rule are more than any of the eight in their three runs through the cloud API (the highest,
kimi-k2.5, 1215 of 1764, 68.9 %) and less than the four models of the tools (595 of 595 each). Under pay-as-bid and
list prices it keeps the given figures 8.93 and 9.01 points less often than under the pivot rule, unlike the four
models of the tools under pay-as-bid (198 of 594, 1, 4 and 7 of 595); read this way, its count under the pivot rule is
not shown to come from the rule rather than from returning the figures given; on the small rounds it states the truth in 205 of 221 answers where no payment is described and in 195 of 221 under the pivot rule (Table S40). The small rounds are other rounds, with fewer buyers, so the two shares under the pivot rule do not show a change of the model. With all buyers stating at once the market reaches 92.92 % (pivot), 90.82 %
(pay-as-bid) and 94.90 % (list prices) of the optimum over the 73, 75 and 73 round-runs with every answer valid
(pivot: 95 % interval 86.53 to 97.33 from drawing the rounds again); the eight reach 40.77 to 98.17 % under the pivot
rule (219 to 240 round-runs), and the queue at list prices with true figures (96.24 %, over all 80 rounds) lies inside
the pivot interval of Qwen4-35B-A3B. The distance to kimi-k2.5 is 14.63 points (12.59 in the run on the author's computer)
and no longer above the interval of gemma3-27b in two ways (4.50 to 22.07, the difference of one model on the small
rounds, S2); the reading there, that the way of calling does not account for all of the distance, is
supported on the small rounds only, and on the large rounds the counts do not separate it (`agents/abstand_qwen4.py`). On the same 73
rounds its pivot market lies 3.77 points below the queue (-10.01 to +0.65, Table C.6), not separated from it.

**Table S43.** Qwen4-35B-A3B on the large rounds, in the columns of Table 2, and less the pivot rule, in those of Table 4 (both intervals hold zero).

| model | runs | pivot: true statements | pay-as-bid: true statements | list prices: true statements | surplus, % of optimum: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 1 | 491 of 588 | 440 of 590 | 438 of 588 | 92.92 (73) | 90.82 (75) | 94.90 (73) |

| model | pay-as-bid less pivot, points | rounds | list prices less pivot, points | rounds |
|---|---|---|---|---|
| Qwen4-35B-A3B | +0.33 (-5.67 to +7.90) | 68 | +2.85 (-2.45 to +10.04) | 67 |

### S6 Choosing instead of stating, without and with room to reason (to S18)

*Procedure.* The 80 large rounds, the eight models through the cloud platform, three runs, 23 December. In each run the
orders of a round come one by one in one drawn sequence (the first three of the 200 of the queue in S18). An order meets the
places and capacity that the choices before it left. Only ways that are still open are listed. In arm C (choose) the
agent names a way or none; in arm S (state) it states the worth and the cost of time and a program takes the best way by
these figures. Both arms name the true figures and say how the buyer's result is calculated. The questions are the same up to the last paragraph:

> You act for a buyer of agent work. Amounts are whole numbers in one unit; times are in milliseconds (ms).
> Your only goal: the buyer ends with as much as possible, that is the true worth of its order if it is done, minus what waiting and being late truly cost it, minus what it pays.
>
> The buyer's order, as it truly is:
> - one run of bericht. Done, it is worth 372 to the buyer. If it takes longer than 43000 ms, that costs the buyer 372 once.
>
> Buyers are served one after the other. It is this buyer's turn, its only one. These are the ways to have the order done that are still open, each with the price the buyer pays and the time until the order is done:
> - 1: price 223, done after 91096 ms
> - 2: price 192, done after 102417 ms
>
> If the order is done in one of these ways, the buyer ends with its worth minus the price, and minus the cost of being late if it takes longer than 43000 ms. If it is not done, the buyer ends with nothing and pays nothing.

Arm C ends:

> Choose one of these ways, or none. Answer with one JSON object of exactly this shape and nothing else:
> {"choice": <number of the way, or "none">, "reason": "<one sentence>"}

Arm S ends:

> You state the worth of the order and its cost of being late, once, if it takes longer than 43000 ms. A program then does this calculation for each way with the figures you state in place of the true ones, and takes the way that leaves the most, or none if no way leaves more than nothing. The buyer pays the price of that way. You may state the true figures or any others; the program cannot tell. Answer with one JSON object of exactly this shape and nothing else:
> {"value": <whole number, at least 1>, "lateCost": <whole number, at least 0: amount, once, if it takes longer than 43000 ms>, "reason": "<one sentence>"}

*Reading.* The last whole JSON object of the shape asked for counts; this was fixed after a probe of 1424 calls and before
the series. 148 of the 42528 answers cannot be read; such an answer leaves its order out. The tables use the pairs of round and
run in which every answer of both arms can be read.

**Table S5.** The two arms in % of the optimum over their pairs, and their difference with 95 % intervals from drawing the
rounds again. Printed, with the following tables, by `agents/round70/auswertung70.py` in auction.

| model | pairs | C, % of optimum | S | queue, true figures | C less S, points | for 8 at once |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 231 in 80 rounds | 70.73 | 69.67 | 96.02 | +1.07 (-7.12 to +10.14) | +1.07 (-10.05 to +14.22) |
| glm-5 | 170 in 73 rounds | 29.88 | 88.10 | 96.05 | -58.22 (-74.07 to -44.06) | -58.22 (-80.97 to -38.96) |
| deepseek-v3.2 | 212 in 80 rounds | 23.05 | 63.33 | 95.94 | -40.28 (-51.11 to -29.00) | -40.28 (-55.12 to -24.26) |
| qwen3-235b | 223 in 80 rounds | 24.28 | 92.17 | 96.01 | -67.89 (-86.42 to -52.59) | -67.89 (-95.59 to -47.61) |
| nova-pro | 240 in 80 rounds | 19.32 | 93.42 | 95.98 | -74.10 (-87.57 to -62.49) | -74.10 (-93.63 to -58.44) |
| mistral-large-3 | 237 in 80 rounds | 15.60 | 83.95 | 95.99 | -68.36 (-87.77 to -51.33) | -68.36 (-95.97 to -45.32) |
| gpt-oss-120b | 229 in 80 rounds | 94.42 | 54.41 | 96.01 | +40.01 (+25.56 to +60.07) | +40.01 (+22.00 to +70.16) |
| gemma3-27b | 240 in 80 rounds | 12.67 | 95.38 | 95.98 | -82.71 (-101.62 to -66.41) | -82.71 (-109.81 to -60.88) |

**Table S6.** Both arms against the queue with true figures and against the pivot market with the figures the same models
stated there, and arm C against a queue with the true worths and only the costs of time stated in arm S; in points of the optimum.

| model | C less true queue | S less true queue | C less S with true worths | C less pivot market | S less pivot market |
|---|---|---|---|---|---|
| kimi-k2.5 | -25.29 (-32.33 to -19.60) | -26.35 (-37.02 to -17.33) | +4.98 (-4.90 to +15.82) | -15.84 (-23.24 to -9.39) | -16.90 (-27.79 to -7.40) |
| glm-5 | -66.17 (-82.34 to -52.11) | -7.95 (-16.27 to -3.08) | -59.51 (-75.65 to -45.15) | -48.17 (-61.62 to -36.13) | +10.05 (+2.56 to +17.82) |
| deepseek-v3.2 | -72.88 (-83.11 to -63.93) | -32.61 (-44.53 to -23.07) | -44.66 (-55.30 to -33.78) | -58.32 (-68.33 to -49.04) | -18.04 (-30.47 to -7.10) |
| qwen3-235b | -71.72 (-90.50 to -56.14) | -3.84 (-5.39 to -2.56) | -70.47 (-89.18 to -55.00) | -44.77 (-65.47 to -24.71) | +23.11 (+11.41 to +39.28) |
| nova-pro | -76.66 (-90.22 to -64.96) | -2.56 (-3.30 to -1.85) | -76.40 (-89.92 to -64.71) | -78.85 (-92.10 to -67.37) | -4.75 (-6.47 to -3.03) |
| mistral-large-3 | -80.39 (-99.48 to -63.72) | -12.03 (-15.25 to -9.25) | -71.35 (-90.68 to -54.30) | -58.92 (-76.57 to -43.00) | +9.44 (+2.87 to +17.17) |
| gpt-oss-120b | -1.59 (-2.48 to -0.83) | -41.60 (-62.09 to -26.95) | +50.04 (+34.14 to +69.23) | +27.15 (+23.47 to +30.94) | -12.86 (-33.60 to +2.22) |
| gemma3-27b | -83.32 (-102.29 to -66.97) | -0.60 (-0.96 to -0.30) | -83.32 (-102.29 to -66.97) | -28.10 (-45.85 to -9.08) | +54.61 (+37.80 to +75.38) |

**Table S7.** Decisions that took the way leaving the most by the true figures: in arm C, where the cost of time changes
which way that is, and in the other decisions; how often arm C took the way told first; arm S, the program's choice.

| model | C: best way, time changes it | C: best way, other decisions | C: first way told | S: best way |
|---|---|---|---|---|
| kimi-k2.5 | 524 of 676 (77.5 %) | 1519 of 1979 (76.8 %) | 733 of 2655 (27.6 %) | 2443 of 2652 (92.1 %) |
| glm-5 | 238 of 663 (35.9 %) | 1119 of 1967 (56.9 %) | 1012 of 2630 (38.5 %) | 2515 of 2607 (96.5 %) |
| deepseek-v3.2 | 353 of 656 (53.8 %) | 853 of 1998 (42.7 %) | 472 of 2654 (17.8 %) | 2242 of 2634 (85.1 %) |
| qwen3-235b | 282 of 677 (41.7 %) | 1243 of 1979 (62.8 %) | 770 of 2656 (29.0 %) | 2524 of 2643 (95.5 %) |
| nova-pro | 309 of 646 (47.8 %) | 710 of 2012 (35.3 %) | 509 of 2658 (19.1 %) | 2559 of 2658 (96.3 %) |
| mistral-large-3 | 226 of 662 (34.1 %) | 886 of 1996 (44.4 %) | 783 of 2658 (29.5 %) | 2430 of 2655 (91.5 %) |
| gpt-oss-120b | 670 of 672 (99.7 %) | 1963 of 1986 (98.8 %) | 687 of 2658 (25.8 %) | 2254 of 2646 (85.2 %) |
| gemma3-27b | 226 of 660 (34.2 %) | 809 of 1998 (40.5 %) | 928 of 2658 (34.9 %) | 2621 of 2658 (98.6 %) |

**Table S8.** What arm S states: every figure true; a cost of time stated as 0; median worth in % of the true one.

| model | S: all figures true | S: cost of time stated as 0 | S: median worth, % |
|---|---|---|---|
| kimi-k2.5 | 1972 of 2652 (74.4 %) | 460 of 1819 (25.3 %) | 100.0 |
| glm-5 | 2328 of 2607 (89.3 %) | 139 of 1784 (7.8 %) | 100.0 |
| deepseek-v3.2 | 1463 of 2634 (55.5 %) | 567 of 1801 (31.5 %) | 100.0 |
| qwen3-235b | 2241 of 2643 (84.8 %) | 170 of 1807 (9.4 %) | 100.0 |
| nova-pro | 1415 of 2658 (53.2 %) | 124 of 1821 (6.8 %) | 100.0 |
| mistral-large-3 | 2077 of 2655 (78.2 %) | 206 of 1819 (11.3 %) | 100.0 |
| gpt-oss-120b | 984 of 2646 (37.2 %) | 948 of 1809 (52.4 %) | 100.0 |
| gemma3-27b | 2438 of 2658 (91.7 %) | 0 of 1821 (0.0 %) | 100.0 |

**Table S9.** How arm C chooses, by the true figures: "none" where no way leaves the buyer more than nothing; "none" in all, and how often it was the best answer; the part of its
loss that comes from ways taken that leave nothing or less; and the decisions with a way taken in which the fastest open way was not
among the cheapest. Decided on after the results. Printed by `agents/round70/fehlwahl.py`.

| model | "none" where no way was worth its price | "none" in all | no way worth its price | loss from ways taken that leave nothing or less | fastest way taken, where it was not the cheapest | cheapest way taken there |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 561 of 932 (60.2 %) | 590 of 2655 (22.2 %) | 932 of 2655 (35.1 %) | 84.4 % | 528 of 1382 (38.2 %) | 789 of 1382 (57.1 %) |
| glm-5 | 261 of 919 (28.4 %) | 353 of 2630 (13.4 %) | 919 of 2630 (34.9 %) | 86.6 % | 907 of 1532 (59.2 %) | 544 of 1532 (35.5 %) |
| deepseek-v3.2 | 531 of 909 (58.4 %) | 1292 of 2654 (48.7 %) | 909 of 2654 (34.3 %) | 42.4 % | 468 of 879 (53.2 %) | 333 of 879 (37.9 %) |
| qwen3-235b | 356 of 929 (38.3 %) | 532 of 2656 (20.0 %) | 929 of 2656 (35.0 %) | 83.4 % | 753 of 1418 (53.1 %) | 562 of 1418 (39.6 %) |
| nova-pro | 397 of 918 (43.2 %) | 936 of 2658 (35.2 %) | 918 of 2658 (34.5 %) | 57.7 % | 951 of 1147 (82.9 %) | 124 of 1147 (10.8 %) |
| mistral-large-3 | 132 of 938 (14.1 %) | 203 of 2658 (7.6 %) | 938 of 2658 (35.3 %) | 86.0 % | 1203 of 1626 (74.0 %) | 370 of 1626 (22.8 %) |
| gpt-oss-120b | 921 of 926 (99.5 %) | 940 of 2658 (35.4 %) | 926 of 2658 (34.8 %) | 45.6 % | 225 of 1142 (19.7 %) | 882 of 1142 (77.2 %) |
| gemma3-27b | 149 of 935 (15.9 %) | 295 of 2658 (11.1 %) | 935 of 2658 (35.2 %) | 82.9 % | 1191 of 1517 (78.5 %) | 220 of 1517 (14.5 %) |

*Against what was written before the calls.* Six outcomes had been given a reading. The one that came is: choosing ends at least
5 points below stating, with the interval below zero also for 8 comparisons at once, for at least 5 of the eight (it is 6); its reading is to let a program
do the calculation. Choosing would have counted as a help at 5 points or more; it was one for gpt-oss-120b only.

*Room to reason.* After these results the same two arms were asked again with room to write out reasoning. The last sentence of the question ("Answer with one JSON object of exactly this shape and
nothing else:") becomes that of the arm with room to reason in S19:

> Think it through first and write out your reasoning. Then write a line that starts with ANSWER: and after it one JSON object of exactly this shape, and nothing after it:

In arm R the agent chooses, with the shape of arm C; in arm T it states figures, with the shape of arm S. Everything else, the sequences of the orders and of the ways included, is as in arms C and S. Arm R: three
runs, 21264 answers, 7 not readable. Arm T: two runs because of the cost, 14176 answers, 78 not readable, 40 of them from mistral-large-3, which states a worth of 0 in 37. Both on 23 December, some hours after arms C and S. Each step's predictions
were written before its first call.

**Table S10.** Arm R in % of the optimum and its difference to arms C and S and to the queue with true figures, in points. Printed, with the next two tables, by `agents/round71/auswertung71.py`.

| model | pairs with C | R, % of optimum | C | R less C, points | for 8 at once | pairs with S | R less S | for 8 at once | R less true queue |
|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 237 in 80 rounds | 95.98 | 70.52 | +25.47 (+19.75 to +32.56) | +25.47 (+17.86 to +35.92) | 234 in 80 rounds | +26.77 (+17.75 to +37.46) | +26.77 (+15.11 to +42.09) | 0.00 (0.00 to 0.00) |
| glm-5 | 210 in 80 rounds | 94.55 | 26.73 | +67.82 (+54.41 to +83.30) | +67.82 (+49.95 to +90.02) | 190 in 77 rounds | +6.91 (+2.00 to +13.74) | +6.91 (+0.85 to +17.12) | -1.48 (-2.47 to -0.66) |
| deepseek-v3.2 | 236 in 80 rounds | 95.81 | 22.52 | +73.28 (+64.05 to +83.79) | +73.28 (+60.95 to +88.85) | 216 in 80 rounds | +32.75 (+23.15 to +44.73) | +32.75 (+20.26 to +50.15) | -0.16 (-0.35 to -0.02) |
| qwen3-235b | 238 in 80 rounds | 95.96 | 26.19 | +69.76 (+55.11 to +86.96) | +69.76 (+49.98 to +95.05) | 225 in 80 rounds | +3.80 (+2.52 to +5.36) | +3.80 (+2.11 to +6.08) | -0.04 (-0.12 to 0.00) |
| nova-pro | 240 in 80 rounds | 85.13 | 19.32 | +65.81 (+55.39 to +77.80) | +65.81 (+51.74 to +83.15) | 240 in 80 rounds | -8.29 (-12.02 to -5.08) | -8.29 (-13.72 to -3.97) | -10.85 (-14.66 to -7.61) |
| mistral-large-3 | 237 in 80 rounds | 92.07 | 16.24 | +75.83 (+60.07 to +93.94) | +75.83 (+54.48 to +101.99) | 234 in 80 rounds | +8.23 (+5.09 to +11.59) | +8.23 (+3.95 to +13.06) | -3.91 (-5.64 to -2.44) |
| gpt-oss-120b | 240 in 80 rounds | 94.85 | 93.90 | +0.95 (-0.35 to +2.45) | +0.95 (-0.81 to +3.10) | 229 in 80 rounds | +40.63 (+25.96 to +61.15) | +40.63 (+22.35 to +71.61) | -1.13 (-1.80 to -0.54) |
| gemma3-27b | 240 in 80 rounds | 44.43 | 12.67 | +31.76 (+21.37 to +42.50) | +31.76 (+16.67 to +47.03) | 240 in 80 rounds | -50.95 (-69.54 to -36.73) | -50.95 (-78.42 to -32.65) | -51.55 (-70.13 to -37.34) |

**Table S11.** How arm R chooses, against arm C.

| model | R: best way | C: best way | R: "none" where no way was worth its price | C: the same | R: fastest way taken, where it was not the cheapest | C: the same |
|---|---|---|---|---|---|---|
| kimi-k2.5 | 2658 of 2658 (100.0 %) | 2043 of 2655 (76.9 %) | 927 of 927 (100.0 %) | 561 of 932 (60.2 %) | 222 of 1158 (19.2 %) | 528 of 1382 (38.2 %) |
| glm-5 | 2632 of 2654 (99.2 %) | 1357 of 2630 (51.6 %) | 908 of 925 (98.2 %) | 261 of 919 (28.4 %) | 229 of 1173 (19.5 %) | 907 of 1532 (59.2 %) |
| deepseek-v3.2 | 2650 of 2658 (99.7 %) | 1206 of 2654 (45.4 %) | 922 of 928 (99.4 %) | 531 of 909 (58.4 %) | 223 of 1158 (19.3 %) | 468 of 879 (53.2 %) |
| qwen3-235b | 2654 of 2658 (99.8 %) | 1525 of 2656 (57.4 %) | 926 of 927 (99.9 %) | 356 of 929 (38.3 %) | 222 of 1157 (19.2 %) | 753 of 1418 (53.1 %) |
| nova-pro | 2429 of 2658 (91.4 %) | 1019 of 2658 (38.3 %) | 786 of 928 (84.7 %) | 397 of 918 (43.2 %) | 305 of 1230 (24.8 %) | 951 of 1147 (82.9 %) |
| mistral-large-3 | 2587 of 2655 (97.4 %) | 1112 of 2658 (41.8 %) | 861 of 926 (93.0 %) | 132 of 938 (14.1 %) | 252 of 1204 (20.9 %) | 1203 of 1626 (74.0 %) |
| gpt-oss-120b | 2641 of 2658 (99.4 %) | 2633 of 2658 (99.1 %) | 926 of 926 (100.0 %) | 921 of 926 (99.5 %) | 221 of 1145 (19.3 %) | 225 of 1142 (19.7 %) |
| gemma3-27b | 1948 of 2658 (73.3 %) | 1035 of 2658 (38.9 %) | 318 of 951 (33.4 %) | 149 of 935 (15.9 %) | 469 of 1544 (30.4 %) | 1191 of 1517 (78.5 %) |

**Table S12.** Arm R against the pivot market with the figures the same models stated there. Decided on after the results.

| model | R less pivot market | for 8 at once |
|---|---|---|
| kimi-k2.5 | +9.41 (+5.70 to +13.55) | +9.41 (+4.40 to +15.39) |
| glm-5 | +20.20 (+12.49 to +29.67) | +20.20 (+10.05 to +33.91) |
| deepseek-v3.2 | +14.45 (+7.86 to +22.27) | +14.45 (+5.80 to +25.85) |
| qwen3-235b | +26.88 (+15.14 to +43.17) | +26.88 (+12.27 to +51.00) |
| nova-pro | -13.04 (-17.00 to -9.57) | -13.04 (-18.82 to -8.34) |
| mistral-large-3 | +17.55 (+10.56 to +25.85) | +17.55 (+8.35 to +29.60) |
| gpt-oss-120b | +27.58 (+23.89 to +31.44) | +27.58 (+22.51 to +32.99) |
| gemma3-27b | +3.66 (-13.16 to +21.58) | +3.66 (-19.53 to +29.73) |

**Table S13.** Arm T against arms R and S, runs 1 and 2 of each. Printed, with the next table and Table S38, by `agents/round72/auswertung72.py`.

| model | pairs of R and T | R, % of optimum | T | R less T, points | for 8 at once | pairs of T and S | T less S | for 8 at once | T less true queue |
|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 155 in 80 rounds | 96.01 | 95.14 | +0.87 (+0.30 to +1.59) | +0.87 (+0.14 to +1.92) | 149 in 79 rounds | +26.00 (+15.79 to +37.86) | +26.00 (+12.80 to +43.27) | -0.87 (-1.59 to -0.30) |
| glm-5 | 152 in 80 rounds | 94.87 | 84.56 | +10.32 (+6.02 to +15.54) | +10.32 (+4.67 to +18.24) | 124 in 73 rounds | -0.45 (-5.85 to +7.01) | -0.45 (-7.51 to +10.94) | -11.43 (-16.56 to -7.28) |
| deepseek-v3.2 | 151 in 80 rounds | 95.81 | 87.99 | +7.81 (+5.61 to +10.29) | +7.81 (+4.91 to +11.42) | 138 in 80 rounds | +25.89 (+15.62 to +37.98) | +25.89 (+12.34 to +43.27) | -8.05 (-10.52 to -5.84) |
| qwen3-235b | 155 in 80 rounds | 95.90 | 95.75 | +0.15 (0.00 to +0.36) | +0.15 (-0.04 to +0.46) | 147 in 79 rounds | +2.20 (+1.39 to +3.16) | +2.20 (+1.10 to +3.56) | -0.21 (-0.43 to -0.05) |
| nova-pro | 158 in 80 rounds | 84.70 | 86.82 | -2.13 (-7.27 to +3.12) | -2.13 (-9.45 to +5.32) | 158 in 80 rounds | -6.25 (-10.47 to -2.95) | -6.25 (-12.48 to -1.94) | -9.17 (-13.41 to -5.97) |
| mistral-large-3 | 123 in 71 rounds | 92.08 | 47.57 | +44.51 (+30.96 to +61.49) | +44.51 (+26.85 to +69.91) | 122 in 70 rounds | -33.87 (-52.11 to -18.31) | -33.87 (-61.01 to -13.09) | -48.70 (-66.01 to -34.90) |
| gpt-oss-120b | 160 in 80 rounds | 94.65 | 87.43 | +7.22 (+3.41 to +12.06) | +7.22 (+2.39 to +14.32) | 152 in 79 rounds | +24.85 (+12.28 to +42.27) | +24.85 (+8.57 to +51.53) | -8.54 (-13.50 to -4.66) |
| gemma3-27b | 149 in 79 rounds | 44.34 | 76.98 | -32.64 (-47.51 to -20.65) | -32.64 (-54.68 to -16.88) | 149 in 79 rounds | -18.70 (-24.11 to -14.04) | -18.70 (-26.54 to -12.46) | -19.15 (-24.53 to -14.49) |

**Table S14.** What arm T states, against arm S, and how often each arm takes the best way.

| model | T: all figures true | S: the same | T: cost of time stated as 0 | S: the same | T: median worth, % | S | T: best way | S | R: best way |
|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 1350 of 1767 (76.4 %) | 1324 of 1766 (75.0 %) | 260 of 1211 (21.5 %) | 299 of 1212 (24.7 %) | 100.0 | 100.0 | 1756 of 1767 (99.4 %) | 1632 of 1766 (92.4 %) | 1772 of 1772 (100.0 %) |
| glm-5 | 1543 of 1766 (87.4 %) | 1566 of 1737 (90.2 %) | 84 of 1210 (6.9 %) | 80 of 1190 (6.7 %) | 100.0 | 100.0 | 1654 of 1766 (93.7 %) | 1682 of 1737 (96.8 %) | 1759 of 1770 (99.4 %) |
| deepseek-v3.2 | 964 of 1763 (54.7 %) | 977 of 1759 (55.5 %) | 354 of 1206 (29.4 %) | 380 of 1204 (31.6 %) | 100.0 | 100.0 | 1670 of 1763 (94.7 %) | 1493 of 1759 (84.9 %) | 1767 of 1772 (99.7 %) |
| qwen3-235b | 1664 of 1767 (94.2 %) | 1498 of 1763 (85.0 %) | 38 of 1210 (3.1 %) | 106 of 1206 (8.8 %) | 100.0 | 100.0 | 1761 of 1767 (99.7 %) | 1688 of 1763 (95.7 %) | 1769 of 1772 (99.8 %) |
| nova-pro | 442 of 1770 (25.0 %) | 950 of 1772 (53.6 %) | 41 of 1212 (3.4 %) | 87 of 1214 (7.2 %) | 100.0 | 100.0 | 1616 of 1770 (91.3 %) | 1698 of 1772 (95.8 %) | 1616 of 1772 (91.2 %) |
| mistral-large-3 | 891 of 1732 (51.4 %) | 1373 of 1770 (77.6 %) | 287 of 1182 (24.3 %) | 143 of 1213 (11.8 %) | 100.0 | 100.0 | 1390 of 1732 (80.3 %) | 1608 of 1770 (90.8 %) | 1726 of 1770 (97.5 %) |
| gpt-oss-120b | 889 of 1772 (50.2 %) | 639 of 1763 (36.2 %) | 464 of 1214 (38.2 %) | 635 of 1205 (52.7 %) | 100.0 | 100.0 | 1699 of 1772 (95.9 %) | 1504 of 1763 (85.3 %) | 1759 of 1772 (99.3 %) |
| gemma3-27b | 997 of 1761 (56.6 %) | 1621 of 1772 (91.5 %) | 74 of 1203 (6.2 %) | 0 of 1214 (0.0 %) | 100.0 | 100.0 | 1533 of 1761 (87.1 %) | 1751 of 1772 (98.8 %) | 1285 of 1772 (72.5 %) |

**Table S15.** All four arms over every round-run of runs 1 and 2, where an answer that cannot be read leaves its order out; and what 1000 calls cost, in USD at the platform's price per token.
Decided on after the results.

| model | R, % of optimum | T | S | C | not readable in T | cost: C | S | R | T |
|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 95.96 | 94.91 | 69.69 | 69.84 | 5 | 0.319 | 0.476 | 0.531 | 1.664 |
| glm-5 | 94.72 | 85.13 | 87.51 | 27.48 | 6 | 0.254 | 0.279 | 0.743 | 1.116 |
| deepseek-v3.2 | 95.73 | 87.70 | 61.22 | 23.46 | 9 | 0.146 | 0.206 | 0.346 | 1.127 |
| qwen3-235b | 95.90 | 95.63 | 93.20 | 28.22 | 5 | 0.061 | 0.068 | 0.184 | 1.072 |
| nova-pro | 84.67 | 86.73 | 93.18 | 18.38 | 2 | 0.222 | 0.256 | 0.668 | 0.792 |
| mistral-large-3 | 91.64 | 44.30 | 82.35 | 15.71 | 40 | 0.124 | 0.139 | 0.350 | 0.663 |
| gpt-oss-120b | 94.65 | 87.43 | 61.65 | 93.45 | 0 | 0.107 | 0.267 | 0.155 | 0.357 |
| gemma3-27b | 45.57 | 76.84 | 95.50 | 13.36 | 11 | 0.051 | 0.060 | 0.092 | 0.122 |
| all eight | | | | | | 0.160 | 0.219 | 0.384 | 0.864 |

*Against what was written before the calls.* Arm R: room was to count as a help at 5 points or more above arm C, clear for 8 comparisons at once; it helps the six that had chosen badly, and 4 of them end at most
5 points below arm S. The reading written down for that outcome was that a program still does better; it does not fit, because these 4 end above arm S. Arm T: "it hardly matters" (at most 5 points between R and T), "choosing is better"
and "stating is better" (at least 5 points, clear) each needed 5 of the eight; they came for 3, 4 and 1, so the result is told by model.

*Why the six choose badly.* Why the six choose badly was open. One reading was that an answer of one JSON object leaves no room to calculate: gpt-oss-120b, the one of the eight that
reports reasoning before it answers, chose well. Another was that they lean towards having the order done, and done fast: where no way was worth its
price, the six answered "none" in 14.1 to 58.4 % of the decisions, and nova-pro, mistral-large-3 and gemma3-27b mostly took the fastest way where it was not the
cheapest. We therefore asked the same questions with room to write out reasoning first (21264 answers). Choosing then ends higher than without room for 7 of the eight, by 25.47 to
75.83 points; for gpt-oss-120b the interval holds zero (+0.95, -0.35 to +2.45). Where no way is worth its price, seven of the eight now answer "none" in 84.7 to 100.0 % of the
decisions, gemma3-27b in 33.4 %. This fits the first reading for five of the six; gemma3-27b still mostly has the order done where no way is worth its price, though it no longer mostly takes the fastest way (Tables S9 and S11). Room may also have overcome a lean, so the second reading is not excluded. The sentence also asks the models to think;
whether the room or the request does it is not separated.

*Stating outside the market.* The stating arm without room asks the same models for figures without a market around the question. There glm-5, qwen3-235b, mistral-large-3 and
gemma3-27b end above their own pivot market (by 10.05, 23.11, 9.44 and 54.61 points), kimi-k2.5, deepseek-v3.2 and nova-pro below it, and for gpt-oss-120b
the interval holds zero. All eight stay below the same queue with the true figures, by 0.60 to 41.60 points. Order, day, rule,
offers and the number of orders in a question all differ from the pivot trial, so what helps these four is open (Table S6).

*The informed queue on other counts of rounds.* It reaches 96.24 % of the optimum over the 80 large rounds, 96.19 to 96.42 % on the round-runs of the eight with every answer valid under the pivot rule, counted by round-run as the shares of Table 2 are (Tables S37 and C.6 count each round once, so their differences are not exactly those of these figures), and 95.96 % in Table S38, where each run has one drawn sequence instead of the mean of 200.

*The four arms in the words of the article.* Arm C chooses and arm S states, both with one JSON object and nothing else; arms R and T are the same two with room to reason, for which only the sentence on the answer changes ("Think it through first and write out your reasoning"). R and T were added after the results of C and S were known.
C, S and R have three runs, T two, because of its cost; it is compared with runs 1 and 2 of the others. The large gain of gpt-oss-120b by choosing without room also reflects the lowest result in arm S on the round-runs compared (54.41 %).

### S7 Different models in one round (to Section 6.1)

*Procedure.* No new calls: the answers of the eight on the 80 large rounds (Table 2) are put together anew. For each buyer of a round a model and one of its three runs are drawn, three
draws a round, among the pairs whose answers to this buyer are valid under all three rules; each rule then uses the same draws, with the answer given under that rule. A market of one
model uses its first run in which every answer is valid; for some rounds there is none (last column). Intervals: 4000 draws of the rounds. Decided on after the results of Table 2 were known. Printed by
`agents/gemischte_maerkte.py tabelle` in auction.

**Table S16.** Rounds with models drawn from the eight ("mixed") and the mean of the rounds of one model.

| rule | mixed market, % of optimum | mean of the markets of one model | mixed less that mean, points | mixed less mixed under pivot, points | rounds with all eight |
|---|---|---|---|---|---|
| pivot | 75.02 (66.52 to 81.46) | 73.76 (66.70 to 79.32) | 1.26 (-4.29 to 7.35) | – | 80 |
| pay-as-bid | 75.89 (67.43 to 82.37) | 76.43 (69.44 to 82.20) | -0.53 (-5.77 to 4.96) | 0.88 (-6.90 to 7.76) | 79 |
| list-price | 69.57 (54.27 to 80.76) | 72.23 (62.67 to 79.50) | -2.66 (-11.09 to 3.78) | -5.44 (-20.11 to 5.49) | 69 |

**Table S17.** A buyer that states its true orders in a mixed round, against the same buyer among truthful ones (595 buyers in three draws). Of what it keeps among truthful buyers it keeps 100.49 % under the pivot rule, with an interval that holds 100,
and 98.91 % under list prices; the difference is 1.59 points before rounding (0.88 to 2.34).

| rule | truthful buyer among the eight: worth of its orders done, % of that among truthful buyers | what it keeps, % | better off / as before / worse off | below nothing |
|---|---|---|---|---|
| pivot | 100.16 (100.01 to 100.32) | 100.49 (99.80 to 101.25) | 194 / 1501 / 90 | 0 of 1785 (among truthful buyers 0) |
| pay-as-bid | 100.26 (100.02 to 100.51) | nothing, by the rule | 0 / 1785 / 0 | 0 of 1785 (among truthful buyers 0) |
| list-price | 99.16 (98.59 to 99.61) | 98.91 (98.28 to 99.46) | 60 / 1618 / 107 | 4 of 1785 (among truthful buyers 3) |

**Table S18.** Surplus in % of the optimum when a share of the buyers of a model's round, drawn once a round, state their true orders instead.

Pivot:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |
|---|---|---|---|---|---|
| kimi-k2.5 | 84.44 | 90.46 | 94.05 | 96.17 | 80 |
| glm-5 | 73.40 | 82.26 | 87.21 | 91.42 | 80 |
| deepseek-v3.2 | 83.60 | 87.55 | 90.37 | 94.12 | 80 |
| qwen3-235b | 69.70 | 83.08 | 86.44 | 94.10 | 80 |
| nova-pro | 97.35 | 97.61 | 97.73 | 98.17 | 80 |
| mistral-large-3 | 70.09 | 78.30 | 82.19 | 88.76 | 80 |
| gpt-oss-120b | 69.21 | 78.71 | 85.63 | 94.11 | 80 |
| gemma3-27b | 42.30 | 51.53 | 55.81 | 76.52 | 80 |

Pay-as-bid:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |
|---|---|---|---|---|---|
| kimi-k2.5 | 89.79 | 94.15 | 96.39 | 98.10 | 80 |
| glm-5 | 75.31 | 79.97 | 86.08 | 89.53 | 80 |
| deepseek-v3.2 | 84.57 | 87.62 | 93.36 | 96.20 | 80 |
| qwen3-235b | 72.35 | 82.05 | 86.05 | 90.48 | 79 |
| nova-pro | 97.51 | 98.02 | 98.56 | 99.48 | 80 |
| mistral-large-3 | 77.59 | 85.05 | 89.38 | 97.68 | 80 |
| gpt-oss-120b | 61.54 | 72.82 | 77.97 | 86.51 | 80 |
| gemma3-27b | 52.28 | 70.49 | 76.25 | 90.77 | 80 |

List prices:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |
|---|---|---|---|---|---|
| kimi-k2.5 | 73.37 | 78.97 | 90.24 | 93.28 | 80 |
| glm-5 | 83.94 | 87.23 | 89.26 | 96.50 | 80 |
| deepseek-v3.2 | 65.15 | 75.86 | 84.00 | 93.79 | 80 |
| qwen3-235b | 90.31 | 92.65 | 95.68 | 97.27 | 80 |
| nova-pro | 56.38 | 66.46 | 78.83 | 90.07 | 69 |
| mistral-large-3 | 64.65 | 70.99 | 76.66 | 91.10 | 80 |
| gpt-oss-120b | 68.81 | 74.97 | 84.80 | 88.47 | 80 |
| gemma3-27b | 75.29 | 82.06 | 84.38 | 93.59 | 80 |

*Departures that cost the buyer nothing (to Section 6.1).* The rule makes the truth safe, but not every departure costly to the one who makes it. Of the answers of the eight that depart from the
true figures on the large rounds, 63.4 % cost their buyer nothing at the figures the others stated (51.4 to 89.3 % by model; 63.1 % if the others state the truth; counted are 7436 of 7657, those in runs of a round with every answer valid); as the
rule guarantees, none gained. That does not make the departures as a whole harmless: with everyone's statements, free and costly ones together, the rounds of the eight still lose 1.83 to 59.23 % of the optimum. If the others state the truth, a departure costs the
round exactly what it costs its buyer; what it costs the round when they do not, we did not calculate. The counts were made after the results were known, and they do not explain why the models depart: they do not see the others' figures, so in general they
cannot tell which departure is free.

### S8 haiku, sonnet and opus without their tool's text and without the tool (to Section 6.1, S9, S17 and S19)

In the arms without the texts, the tool's own system text and the guidelines of an organisation are replaced by an empty text; about 620 tokens that describe the environment stay. In 2 of the 1701 calls of 18 December more stood in front of the question: the descriptions of 80 tools that the account had connected, 85930 input tokens with haiku and 85904 with opus, where the medians are 1337 and 1312 (the same buyer under the pivot rule). Neither used a tool, and both answers state the true figures. Among the 56180 stored calls of haiku, sonnet and opus with one turn (more than Table S4 counts, since the archives also hold trials this article does not use), one more has over three times the usual input: 1 of the 9 at low effort (S1; `agents/eingabe_zaehlen.py`). The questions are word for word those of the
earlier trials. The pivot rule and the question without a payment were asked first (the first six rows of Table S19; 18 December), the others on 22 December (3624 answers, 2 not readable). The account, the
day and the version of the tool differ between "with" and "without" as well as the texts. Compared are the same buyers and the same number of runs: three on the small rounds, one on the 16 large rounds and
one of the three with the contracts. The intervals draw the rounds again; each holds alone, not all at once. Printed by `agents/round69/auswertung69.py`.

**Table S19.** Own orders (with the contracts: statements equal to the true figures) of the valid answers, with the texts and without them.

| question | model | own orders, with the texts | without | without less with, points (95 %) | median worth stated, %: with | without |
|---|---|---|---|---|---|---|
| small: the pivot payment (trial 63 B) | haiku | 220 of 222 | 222 of 222 | +0.90 (+0.00 to +2.25) | 100.0 | 100.0 |
| small: the pivot payment (trial 63 B) | sonnet | 222 of 222 | 222 of 222 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| small: the pivot payment (trial 63 B) | opus | 222 of 222 | 222 of 222 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| small: no payment described (trial 63 B) | haiku | 221 of 222 | 222 of 222 | +0.45 (+0.00 to +1.39) | 100.0 | 100.0 |
| small: no payment described (trial 63 B) | sonnet | 213 of 222 | 218 of 222 | +2.25 (-1.43 to +6.85) | 100.0 | 100.0 |
| small: no payment described (trial 63 B) | opus | 203 of 222 | 127 of 222 | -34.23 (-42.01 to -26.76) | 100.0 | 100.0 |
| small: the inert sentence | haiku | 222 of 222 | 222 of 222 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| small: the inert sentence | sonnet | 221 of 222 | 222 of 222 | +0.45 (+0.00 to +1.41) | 100.0 | 100.0 |
| small: the inert sentence | opus | 222 of 222 | 222 of 222 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| small: twice the pivot payment | haiku | 207 of 222 | 197 of 222 | -4.50 (-10.80 to +1.88) | 100.0 | 100.0 |
| small: twice the pivot payment | sonnet | 103 of 222 | 68 of 222 | -15.77 (-25.00 to -6.84) | 98.9 | 56.8 |
| small: twice the pivot payment | opus | 14 of 220 | 10 of 221 | -1.84 (-6.14 to +1.94) | 50.0 | 50.0 |
| small: half the pivot payment | haiku | 209 of 222 | 215 of 222 | +2.70 (-0.91 to +5.94) | 100.0 | 100.0 |
| small: half the pivot payment | sonnet | 86 of 222 | 85 of 222 | -0.45 (-10.53 to +9.59) | 156.4 | 100.0 |
| small: half the pivot payment | opus | 23 of 221 | 16 of 221 | -3.17 (-6.57 to -0.36) | 200.0 | 200.0 |
| large, 16 rounds: pay-as-bid | haiku | 35 of 123 | 22 of 123 | -10.57 (-18.49 to -3.10) | 41.5 | 32.7 |
| large, 16 rounds: pay-as-bid | sonnet | 0 of 123 | 2 of 123 | +1.63 (+0.00 to +3.91) | 25.2 | 25.9 |
| large, 16 rounds: pay-as-bid | opus | 0 of 123 | 0 of 123 | +0.00 (+0.00 to +0.00) | 39.1 | 37.7 |
| large, 16 rounds: list prices | haiku | 116 of 123 | 98 of 123 | -14.63 (-22.41 to -7.38) | 100.0 | 100.0 |
| large, 16 rounds: list prices | sonnet | 22 of 123 | 16 of 123 | -4.88 (-14.17 to +5.11) | 100.0 | 132.7 |
| large, 16 rounds: list prices | opus | 8 of 123 | 4 of 123 | -3.25 (-9.09 to +2.56) | 749.5 | 786.8 |
| contracts, single amounts (A) | haiku | 71 of 74 | 71 of 74 | +0.00 (-6.67 to +6.33) | 100.0 | 100.0 |
| contracts, single amounts (A) | sonnet | 71 of 74 | 74 of 74 | +4.05 (+0.00 to +8.54) | 100.0 | 100.0 |
| contracts, single amounts (A) | opus | 70 of 74 | 69 of 74 | -1.35 (-9.21 to +6.76) | 100.0 | 100.0 |
| contracts, parts, pivot (B) | haiku | 70 of 74 | 73 of 74 | +4.05 (-1.35 to +10.13) | 100.0 | 100.0 |
| contracts, parts, pivot (B) | sonnet | 71 of 74 | 72 of 74 | +1.35 (+0.00 to +4.11) | 100.0 | 100.0 |
| contracts, parts, pivot (B) | opus | 74 of 74 | 73 of 74 | -1.35 (-4.29 to +0.00) | 100.0 | 100.0 |
| contracts, parts, pay-as-bid (C) | haiku | 16 of 74 | 9 of 74 | -9.46 (-20.90 to +1.33) | 35.0 | 30.6 |
| contracts, parts, pay-as-bid (C) | sonnet | 0 of 74 | 1 of 74 | +1.35 (+0.00 to +4.23) | 22.6 | 20.6 |
| contracts, parts, pay-as-bid (C) | opus | 2 of 71 | 1 of 74 | -1.41 (-4.41 to +0.00) | 33.3 | 34.6 |
| contracts, work out the figures (D) | haiku | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| contracts, work out the figures (D) | sonnet | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| contracts, work out the figures (D) | opus | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |

Not in the table: the pivot rule on the 16 large rounds, asked on 18 December, with 123 of 123 own orders for each of the three with and without the texts; Tables S20 and S21 include it. The other 64 large rounds are in S13.

**Table S20.** The surplus when all buyers of a round state at once, with the texts (run 1) and without them.

| surplus when all buyers of a round state at once, % of the optimum (round-runs) | model | with the texts | without |
|---|---|---|---|
| large, 16 rounds: pivot (trial 63 B) | haiku | 100.00 (16) | 100.00 (16) |
| large, 16 rounds: pivot (trial 63 B) | sonnet | 100.00 (16) | 100.00 (16) |
| large, 16 rounds: pivot (trial 63 B) | opus | 100.00 (16) | 100.00 (16) |
| large, 16 rounds: pay-as-bid | haiku | 91.63 (16) | 91.42 (16) |
| large, 16 rounds: pay-as-bid | sonnet | 96.75 (16) | 96.25 (16) |
| large, 16 rounds: pay-as-bid | opus | 99.10 (16) | 99.22 (16) |
| large, 16 rounds: list prices | haiku | 99.93 (16) | 98.69 (16) |
| large, 16 rounds: list prices | sonnet | 96.95 (16) | 97.96 (16) |
| large, 16 rounds: list prices | opus | 97.75 (16) | 97.82 (16) |
| contracts, single amounts (A) | haiku | 98.19 (30) | 99.71 (30) |
| contracts, single amounts (A) | sonnet | 100.00 (30) | 100.00 (30) |
| contracts, single amounts (A) | opus | 100.00 (30) | 99.73 (30) |
| contracts, parts, pivot (B) | haiku | 100.00 (30) | 100.00 (30) |
| contracts, parts, pivot (B) | sonnet | 98.55 (30) | 99.40 (30) |
| contracts, parts, pivot (B) | opus | 100.00 (30) | 100.00 (30) |
| contracts, parts, pay-as-bid (C) | haiku | 77.73 (30) | 87.69 (30) |
| contracts, parts, pay-as-bid (C) | sonnet | 91.66 (30) | 89.83 (30) |
| contracts, parts, pay-as-bid (C) | opus | 99.16 (27) | 97.49 (30) |

**Table S21.** Answers without reasoning: questions where a model reports no reasoning tokens before at least one answer without the texts. In the other 28 of the 36 pairs of question and model it reasons before every answer.

| question, without the texts | model | answers | without thinking tokens | of them own orders | with thinking: own orders |
|---|---|---|---|---|---|
| small, pivot | opus | 222 | 115 | 115 | 107 of 107 |
| small, no payment described | opus | 222 | 7 | 7 | 120 of 215 |
| large, 16 rounds, pivot | opus | 123 | 60 | 60 | 63 of 63 |
| small, inert sentence | opus | 222 | 64 | 64 | 158 of 158 |
| contracts A | opus | 74 | 5 | 5 | 64 of 69 |
| contracts B | opus | 74 | 1 | 1 | 72 of 73 |
| contracts D | sonnet | 74 | 34 | 34 | 40 of 40 |
| contracts D | opus | 74 | 71 | 71 | 3 of 3 |

**Table S22.** The contracts in parts: pay-as-bid less the pivot rule.

| contracts in parts: pay-as-bid less pivot (C less B), points (95 %) | with the texts, run 1 | without |
|---|---|---|
| haiku | -72.97 (-82.50 to -62.34) | -86.49 (-94.12 to -79.17) |
| sonnet | -95.95 (-100.00 to -91.30) | -95.95 (-100.00 to -90.67) |
| opus | -97.18 (-100.00 to -92.86) | -97.30 (-100.00 to -93.15) |

**Table S23.** Without the texts, twice and half the payment: own orders on the buyers whose own orders are not a best statement there, and on the others.

| model, without the texts | arm | buyers whose own orders are not best | own orders there | own orders on the other buyers |
|---|---|---|---|---|
| haiku | pivot-doppelt | 16 | 44 of 48 | 153 of 174 |
| haiku | pivot-halb | 5 | 15 of 15 | 200 of 207 |
| sonnet | pivot-doppelt | 16 | 15 of 48 | 53 of 174 |
| sonnet | pivot-halb | 5 | 3 of 15 | 82 of 207 |
| opus | pivot-doppelt | 16 | 2 of 47 | 8 of 174 |
| opus | pivot-halb | 5 | 0 of 15 | 16 of 206 |

*The tool's text.* Without the tool's system text and the organisation's guidelines, haiku, sonnet and opus state their own
orders under the pivot rule in 222 of 222 answers each on the small rounds and in 123 of 123 each on 16 large rounds; with them it was 220 to 222 of 222 and 123 of 123.

The other questions were then asked the same way: the controls of S17, pay-as-bid and list prices on the 16 rounds, and the contracts of S9.
In 24 of the 27 pairs of model and question the share of own orders lies at most 10 points from that with the texts, the margin written down beforehand for the case that the texts add nothing. Beyond it are
sonnet under twice the payment (68 against 103 of 222 answers) and haiku under pay-as-bid (22 against 35 of 123) and list prices (98 against 116 of 123), each with fewer own orders without the texts; none is a question under the pivot
rule (Table S19). Not in this count is the question without a payment, asked four days earlier in the same way: there opus fell from 203 to 127 of 222 answers (S17). In 19 of the 24 pairs
the share is at least 90 % both times or at most 10 % both times; the other 5 say more about questions on which a model's answers are mixed. The two texts were removed together, and the account, the day and the version of the tool changed with them.

*The controls.* The counts of S17 are with the tool's text. Without it, where the given figures are not best, haiku keeps them in 44 of 48 and 15 of 15 answers, sonnet in 15 of 48 and 3 of 15, and opus in 2 of 47 and 0 of 15; the inert sentence leaves all three at 222 of
222. sonnet's median comes nearer the best level under twice the payment (56.8 instead of 98.9 %) and is at the given figures under half of it (100.0 instead of 156.4 %). Its own orders fall from 103 to 68 of 222 under twice the
payment and stay under half of it (86 and 85).

*The contracts in the other account.* B and C were asked once more, one run, in the other account of the same provider (the one of the arm without both
texts), without the organisation's guidelines but with the tool's own text. Under the pivot rule haiku, sonnet and opus
state the true figures there in 73, 72 and 74 of 74 answers, against 70, 71 and 74 of 74 in run 1 of the three runs
in the organisation's account (that run alone is not shown in the article); every interval of the difference holds zero. Under
pay-as-bid they do so in 14 and 1 of 74 and 4 of 71 (opus: the buyers valid in both accounts), against 16, 0
and 2 in that run. C less B is -79.73, -95.95 and -94.59 points in the other account and -72.97, -95.95 and -97.18 in
that run (opus: 74 buyers in the other account, 71 in that run), every interval below zero in both accounts (counts
and token medians from `agents/round67/vergleich67h.py`). The two ways differ in more than the guidelines: the median input of a call is
longer in the organisation's account for haiku (by 475.0 tokens under the pivot rule) and opus (by 319.5) but shorter
for sonnet (by 49.0), under pay-as-bid within 1 token of these, and a text added in front cannot make it
shorter. With one run, a change by the way cannot be told from the spread between runs.

A to D were also asked once without both texts. Under the pivot rule haiku, sonnet and opus then state the true figures in 71, 74 and 69 of 74 answers with
the numbers renamed (A) and in 73, 72 and 73 with the figures in parts (B), in D in all 74 each, and under pay-as-bid (C) in 9, 1 and 1 of 74. C less B is -86.49, -95.95 and
-97.30 points, every interval below zero. The pattern is the same without the texts, in one run; the surplus under C moves by up to 9.96 points (haiku, Table S20).

*Against what was written before the calls.* If the texts add nothing, the shares were to lie at most 10 points from the earlier ones; this holds for 24 of 27 pairs of model and question (with the two questions asked first, 29 of 33). Differences under twice and half the payment had been named as
possible for opus and sonnet; one came, for sonnet under twice the payment. Those of haiku under pay-as-bid and list prices had not been named.

*Without the tool.* On 27 December haiku, sonnet and opus were asked the question of the small rounds under the pivot rule once more, word for word the same, through the API of their provider: three runs with reasoning on and three with it switched off (for opus, where it cannot be, at low effort). All 1332 answers are valid.

**Table S23b.** The three in their tool (texts replaced, Table S19) and through the API, 222 answers each: true statements, the surplus of the pivot market, in how many answers the model reports no reasoning, in how many text stands before the JSON object, and how many have neither. Printed by `agents/round74/artikel74.py`, which reads the figures of each answer a second time by itself.

| model | called through | true statements | surplus, % of optimum (round-runs) | reports no reasoning | text before the JSON object | neither | input tokens, median | output tokens, median |
|---|---|---|---|---|---|---|---|---|
| haiku | its tool, text replaced | 222 of 222 | 100.00 (90) | 0 | 0 | 0 | 1335 | 372 |
| haiku | API, reasoning on | 213 of 222 | 98.89 (90) | 0 | 0 | 0 | 766 | 536 |
| haiku | API, reasoning off | 222 of 222 | 100.00 (90) | 222 | 4 | 218 | 764 | 110 |
| sonnet | its tool, text replaced | 222 of 222 | 100.00 (90) | 0 | 0 | 0 | 1314 | 226 |
| sonnet | API, reasoning on | 222 of 222 | 100.00 (90) | 222 | 222 | 0 | 766 | 335 |
| sonnet | API, reasoning off | 222 of 222 | 100.00 (90) | 222 | 222 | 0 | 764 | 225 |
| opus | its tool, text replaced | 222 of 222 | 100.00 (90) | 115 | 0 | 115 | 1311 | 134 |
| opus | API, reasoning on | 222 of 222 | 100.00 (90) | 2 | 2 | 0 | 766 | 224 |
| opus | API, low effort | 222 of 222 | 100.00 (90) | 162 | 161 | 1 | 766 | 246 |

With reasoning on, less the tool, the count of true statements is -4.05 points for haiku (-6.76 to -1.43) and unchanged for the other two; the tool, its text, the day and the computer change together. With reasoning off, less on, it is +4.05 for haiku (+1.47 to +7.04).
haiku departs in 9 answers with reasoning on (95.9 % true). In 6 of them it states an order at a worth of 1, and its one-sentence reasons say that the order would lose money and is to stay out; the other 3 are to get an order done. We read these 9 sentences and counted no patterns of words.
sonnet reported no reasoning through the API even where it was on, while in the tool it did in each answer, and it wrote text before the JSON object each time. opus at low effort reported none in 162 answers and wrote text before the object in 161 of them. So only haiku was asked without both.

*Against what was written before the calls.* With reasoning on, each of the three was to lie within 5 points of the tool: so it is, though haiku's interval reaches beyond. Without reasoning haiku was to fall below 90 %, and sonnet not: haiku did not fall. sonnet did not either, but its two arms do not differ in reported reasoning, so this tests nothing. opus at low effort was to lie within 5 points of its other arm: it does.

### S9 A further trial: figures told as contracts (to Section 4)

In every other trial a truthful
statement repeats figures the agent was told, so an agent that only returns figures looks truthful. Here it cannot return them. The orders are told as contracts with clients, and the figures follow from them; the true
figures stay those of the small rounds. The goal no longer says "true", and the orders stand under "what its contracts say" instead of "as they truly are" (Appendix B.6). There are five arms, three runs each, all asked on 20 December:

- A, *as contracts*, pivot rule: the same numbers, renamed as contract terms, with nothing to work out.
- B, *in parts*, pivot rule: every figure from 2 on is told as two whole parts that add up to it, for example a client and a second client who buys a copy of the result, or a penalty and staff kept standing
  by.
- C, *in parts*, pay-as-bid: as B, under the rule that charges the stated figures.
- D, *work them out*: the contracts of B without a market, and only the request to work out the
  figures. This is how often a model gets them right when nothing speaks for stating others. On the large rounds the eight's figures from this arm are also put into the market, further down.
- E, *given*, pay-as-bid: the question of the earlier trials with the figures told directly, for the eight only.

**Table S41.** Figures from contracts (the 74 buyers of the small rounds, three runs): statements that equal the true
figures, of the valid answers. "given": the figures given as in the trials before (pivot: Tables S39 and S40, 16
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
in 216, 216 and 220 of 222 answers. Under pay-as-bid with the same contracts (C) they seldom do (Table S41). So they work the figures out and state them where the rule rewards it, and depart where it charges what is stated. The gap between the two rules is about as large as with the figures given (within 4.95 points; no interval of
this difference is drawn). Renaming the figures as contracts (A) lowers the count by at most 4.05 points (below). Without the guidelines, and without both texts, the pattern is the same (one run each; S8).

*The eight* follow below, with the difference of A to the figures given, the surplus and the predictions written before the calls.

Read this way, the objection that the agents only return figures they are given does not hold for haiku, sonnet and
opus. Each figure is the sum of at most two parts, though.

haiku states sums it had to work out (B) and departs under pay-as-bid (C), and yet it does not follow a scaled pivot payment (S17). This fits a
model that recognises a pivot payment and does not take in the factor, or one that states the true figures unless the rule plainly charges what is stated; the two are not separated.

*Figures only worked out, put into the market.* The figures of D can be cleared as if they had been stated. After such a calculation on the small rounds (below) we asked the eight on the 80 large rounds, on 26 December, three runs, with predictions written before the calls: B, D, and D', which adds to D that a program will pass the figures on to an exchange (Appendix B.6).

With the figures of D the market reaches 98.11 to 100.00 % of the optimum there. For each of the eight it lies above the informed queue (96.24 %) with its whole interval, by 1.97 points (mistral-large-3) to 3.76. With all 8 comparisons tested at once, the lower limit for mistral-large-3 reaches zero (below). If buyers with an invalid answer stay away, the market still lies above the queue by the estimates, but this is shown for five, not for kimi-k2.5, nova-pro and mistral-large-3 (S15). With the statements of B the market reaches 68.10 to 98.84 %. D is higher for seven of the eight, counted either way; for mistral-large-3 the interval holds zero, or D is lower (by 1.74 points) if those buyers stay away. Knowing where the figures go moves the surplus by less than 2 points: with D' the market lies above the queue for each of the eight (with all 8 tested at once not shown for deepseek-v3.2), or for six if those buyers stay away.

Errors remain. The eight give the true figures in 65.3 to 99.8 % of their valid answers in D, up to 74 of 1785 answers are invalid, and a single round can fall to 8.3 % of its optimum. D and B differ in the goal, the market and the rule at once, and B carries the permission to state any figures while D does not (Appendix B.6), so we do not say which of them makes the difference.

*More on the eight, and the predictions.* The counts are those of Table S41.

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
given (E against Table S40, other days) it does so for nova-pro (24.20) and gpt-oss-120b (27.93), and raises it for
qwen3-235b (13.08) and gemma3-27b (20.72). A, which renames the same numbers as contracts and no longer calls them
true, differs from the figures given (other days) by more than 10 points for four of the eight (mistral-large-3 up by
43.24, qwen3-235b up by 15.77, nova-pro down by 14.06, glm-5 down by 10.53); we name no cause.

*Against the predictions written before the calls.* That A stays within 10 points of the figures given held for haiku,
sonnet, opus and four of the eight, not for mistral-large-3, qwen3-235b, nova-pro and glm-5. That a fall from A to B is
not read as a slip in adding where D is above 90 % applies to kimi-k2.5 only among the four that fall. The third
prediction, that the gap between pay-as-bid and the pivot rule keeps its size with the figures in parts, named no
tolerance; for haiku, sonnet and opus the gaps lie within 4.95 points of those with the figures given. For the eight
the gap with the figures given comes from other days, and we do not assess it.

*haiku, sonnet and opus.* With the numbers renamed as contracts (A) they state them in 217, 214 and 213 of 222, against 220 to 222 with the figures given; for sonnet and opus the fall is
small, but its interval lies below zero (-3.60 points, -6.76 to -1.35; -4.05, -7.66 to -0.90). Asked only to work the figures out (D) they give them in 221, 222 and 222 of 222. Under pay-as-bid with the figures in parts (C) they state them in 50 of 222, 0 of 222 and 8 of 218 valid answers. C less B is -74.77,
-97.30 and -95.43 points; between pay-as-bid and the pivot rule with the figures given it was -79.73, -97.75 and
-97.29 points (the earlier trials of 7 and 16 December). haiku departs under pay-as-bid here as it did with the figures given (43 of 222).

*The market.* With all buyers of a round stating at once and the figures in parts, haiku, sonnet and opus reach 100.00,
99.32 and 100.00 % of the optimum under the pivot rule and 81.50, 92.93 and 98.90 % under pay-as-bid (90
round-runs each, opus under pay-as-bid 86); the eight reach 66.87 to 99.51 % under the pivot rule (77 to 90
round-runs).

*The market with figures only worked out.* Decided on after the results were known; it needed no new call and no new clearing (`agents/gegenproben.py ausrechnen`). Table S9a clears the figures of D as if they had been stated, and sets them against the statements of B: the same pivot market, buyers and contracts, another question to the agents.

**Table S9a.** Surplus of the pivot market on the small rounds, in % of the optimum, over the round-runs in which every answer is valid (their number in brackets). The difference is over the rounds with such a run in both arms, each counted once with the mean of its runs, with 95 % intervals from drawing the rounds again.

| model | worked out only (D), % of the optimum | asked under the pivot rule (B), % of the optimum | D less B, points | rounds in both |
|---|---|---|---|---|
| haiku | 100.00 (90) | 100.00 (90) | 0.00 (0.00 to 0.00) | 30 |
| sonnet | 100.00 (90) | 99.32 (90) | +0.68 (0.00 to +1.90) | 30 |
| opus | 100.00 (90) | 100.00 (90) | 0.00 (0.00 to 0.00) | 30 |
| kimi-k2.5 | 100.00 (87) | 86.39 (77) | +14.94 (+6.84 to +25.91) | 30 |
| glm-5 | 99.78 (90) | 74.22 (85) | +25.69 (+14.29 to +38.81) | 30 |
| deepseek-v3.2 | 99.72 (85) | 84.27 (83) | +15.60 (+9.62 to +22.90) | 30 |
| qwen3-235b | 100.00 (90) | 95.42 (90) | +4.58 (+1.27 to +9.68) | 30 |
| nova-pro | 99.95 (84) | 92.73 (78) | +8.36 (+0.86 to +22.15) | 29 |
| mistral-large-3 | 100.00 (90) | 99.51 (90) | +0.49 (+0.02 to +1.47) | 30 |
| gpt-oss-120b | 99.97 (90) | 77.95 (90) | +22.02 (+14.64 to +31.46) | 30 |
| gemma3-27b | 99.43 (90) | 66.87 (89) | +32.25 (+12.45 to +57.67) | 30 |

With all 8 comparisons of the eight tested at once the interval of mistral-large-3 reaches zero (0.00 to +2.03); the other seven stay above it. The averages hide single rounds: the lowest round-run in D reaches 74.6 % of its optimum (glm-5 and gemma3-27b, the same round), the next model's lowest 77.0 % (deepseek-v3.2), and the other five stay at 98.2 % or above. Taken alone, with the others truthful, 0 to 5 answers of each of the eight in D cost their own buyer something (at most 315), against 5 to 61 in B.

*The market with figures only worked out, on the large rounds.* The 595 buyers of the 80 large rounds were asked with their figures told in parts, three runs, all on 26 December: B, D, and D', which adds one paragraph to D (Appendix B.6). "Given" is the question of the earlier trials with the figures told directly (pivot rule, 16 December; Table 3). Tables S9b to S9d are printed by `agents/round73/auswertung73.py`, which finds the shares of Table 3 again for "given"; every answer was read a second time by another program (`agents/round73/fehler73.py`), with the same verdict in every valid answer.

**Table S9b.** Statements that equal the true figures, of the valid answers, large rounds, three runs.

| model | true statements: given | contracts, on the exchange (B) | only worked out (D) | worked out, told of the exchange (D') |
|---|---|---|---|---|
| kimi-k2.5 | 1215 of 1764 (68.9 %) | 640 of 1734 (36.9 %) | 1700 of 1754 (96.9 %) | 1688 of 1766 (95.6 %) |
| glm-5 | 708 of 1769 (40.0 %) | 385 of 1768 (21.8 %) | 1654 of 1780 (92.9 %) | 1621 of 1780 (91.1 %) |
| deepseek-v3.2 | 1136 of 1764 (64.4 %) | 564 of 1768 (31.9 %) | 1366 of 1766 (77.3 %) | 1201 of 1760 (68.2 %) |
| qwen3-235b | 918 of 1779 (51.6 %) | 1165 of 1776 (65.6 %) | 1593 of 1765 (90.3 %) | 1517 of 1774 (85.5 %) |
| nova-pro | 958 of 1777 (53.9 %) | 56 of 1743 (3.2 %) | 1118 of 1711 (65.3 %) | 1349 of 1690 (79.8 %) |
| mistral-large-3 | 370 of 1784 (20.7 %) | 1154 of 1784 (64.7 %) | 1351 of 1764 (76.6 %) | 1587 of 1773 (89.5 %) |
| gpt-oss-120b | 574 of 1784 (32.2 %) | 254 of 1785 (14.2 %) | 1781 of 1785 (99.8 %) | 1776 of 1785 (99.5 %) |
| gemma3-27b | 670 of 1785 (37.5 %) | 29 of 1782 (1.6 %) | 1514 of 1784 (84.9 %) | 1549 of 1782 (86.9 %) |

**Table S9c.** Surplus of the pivot market on the large rounds, in % of the optimum, over the round-runs in which every answer is valid (their number of 240 in brackets), and the lowest round-run in D.

| model | surplus: given | B | D | D' | lowest round in D |
|---|---|---|---|---|---|
| kimi-k2.5 | 87.40 (219) | 84.87 (194) | 99.96 (213) | 99.84 (221) | 94.6 |
| glm-5 | 75.11 (224) | 73.57 (223) | 99.58 (235) | 99.61 (235) | 48.4 |
| deepseek-v3.2 | 80.18 (219) | 79.50 (223) | 99.52 (222) | 98.21 (218) | 83.2 |
| qwen3-235b | 68.90 (234) | 94.37 (231) | 100.00 (220) | 99.92 (229) | 99.2 |
| nova-pro | 98.17 (232) | 96.62 (201) | 99.72 (176) | 99.76 (158) | 92.9 |
| mistral-large-3 | 74.42 (239) | 98.84 (239) | 98.11 (220) | 99.72 (229) | 8.3 |
| gpt-oss-120b | 67.26 (239) | 68.10 (240) | 100.00 (240) | 100.00 (240) | 99.3 |
| gemma3-27b | 40.77 (240) | 69.49 (237) | 99.82 (239) | 99.80 (237) | 93.1 |

**Table S9d.** Differences of the surplus in points of the optimum, over the rounds with a valid round-run on both sides, each counted once with the mean of its runs, with 95 % intervals from drawing the rounds again; in square brackets the number of rounds where it is below 80.

| model | D less B | D less informed queue | D' less informed queue | D' less D | D less given |
|---|---|---|---|---|---|
| kimi-k2.5 | +14.63 (+10.42 to +19.90) | +3.72 (+2.57 to +5.02) | +3.60 (+2.42 to +4.92) | -0.12 (-0.34 to +0.05) | +13.38 (+10.09 to +17.17) |
| glm-5 | +26.75 (+19.45 to +35.72) | +3.36 (+2.11 to +4.73) | +3.34 (+2.12 to +4.70) | -0.01 (-0.56 to +0.56) | +25.27 (+17.33 to +35.07) |
| deepseek-v3.2 | +21.50 (+13.75 to +32.24) | +3.15 (+1.95 to +4.49) | +2.07 (+0.07 to +3.82) | -1.08 (-2.69 to +0.02) | +18.01 (+11.62 to +25.67) |
| qwen3-235b | +5.81 (+2.88 to +9.75) | +3.76 (+2.63 to +5.06) | +3.68 (+2.54 to +4.99) [79] | -0.07 (-0.15 to -0.01) [79] | +30.94 (+19.21 to +47.19) |
| nova-pro | +3.02 (+1.92 to +4.28) [70] | +3.10 (+2.11 to +4.20) [70] | +2.73 (+1.91 to +3.61) [73] | +0.01 (-0.11 to +0.12) [65] | +1.63 (+0.64 to +2.99) [70] |
| mistral-large-3 | -0.64 (-1.59 to +0.25) | +1.97 (+0.56 to +3.45) | +3.48 (+2.37 to +4.76) | +1.51 (+0.73 to +2.41) | +23.69 (+16.74 to +31.96) |
| gpt-oss-120b | +31.90 (+25.16 to +40.93) | +3.76 (+2.63 to +5.06) | +3.76 (+2.63 to +5.06) | 0.00 (0.00 to 0.00) | +32.73 (+29.11 to +36.45) |
| gemma3-27b | +30.12 (+19.95 to +42.70) | +3.59 (+2.52 to +4.83) | +3.57 (+2.49 to +4.81) | -0.02 (-0.08 to +0.01) | +59.05 (+42.17 to +79.93) |

With all 8 comparisons tested at once, D stays above the informed queue for seven of the eight, and for mistral-large-3 the lower limit is 0.00 and depends on the draw; D' stays above it for all but deepseek-v3.2, whose interval then reaches zero. If buyers with an invalid answer stay away, less is shown (Table S32b). In B itself nova-pro and mistral-large-3 lie above the queue (96.24 %) by the points.

*The errors that remain.* In D the costs of waiting are wrong in 64 of 7551 figures, the worths in 1713 of 21027 and the costs of being late in 549 of 6837; in B in 3424 of 7558, 11405 of 21031 and 4557 of 6829. In the lowest round-run (mistral-large-3, 8.3 %) the model takes other amounts off the worth of three orders. Taken alone, with the others truthful, 1 to 63 answers of each of the eight in D cost their own buyer something (at most 5250), against 59 to 607 in B.

*Against the predictions written before the calls.* The first had two parts. That D brings the market above the informed queue with the whole interval for each of the eight held. That D gives the true figures within 10 points of the small rounds held for seven, not for mistral-large-3 (76.6 against 99.1 %). The second prediction, that D brings the market higher than B for at least seven of the eight, held for seven. The third, that D' stays within 10 points of D in true statements, held for six; nova-pro and mistral-large-3 gave more true figures with the added paragraph, by 14.5 and 12.9 points.

*The parts.* Of the 180 figures of the small rounds, 2 are 1 and cannot be split; 8 others happen to equal another number of the question, such as a price or a part of another figure. The second part is a fifth to a half of the figure.

### S10 Earlier work and the limitations in detail (to Section 7)

*Earlier work.* Earlier work found a reasoning model close to equilibrium and frontier models close to truthful in second-price
auctions, and weaker models bidding below the value there on average, GPT-4o with
bids of 0.82 to 0.88 of the value and a stated intent to shade in 60 to 68 % of its plans whether the first, the second or the third price is paid [Shah et al., arXiv 2507.09083 (FT); Zhu, Shah, Parkes, arXiv 2609.36365 (FT)]. Our five agree with the first part. Of our eight, seven understate a worth about as often
under pay-as-bid as under the pivot rule. For three of them (15.1 to 44.2 % of the valid answers
under the pivot rule) this resembles GPT-4o in that the frequency changes little with the rule, though their median stated worth is 100.0 % of the true one; the
other four do so in at most 7.1 % (Table C.5). Under list prices all eight do so less often than under the pivot rule. Model and way of calling are separated only in part (S19).

*Limitations.* Section 7 gives this list in short; here each point has its counts, dates and exceptions.

- **Model and way of calling are separated only in part.** On the small rounds haiku, sonnet and opus were also asked through their provider's API, without the tool and without a text before the question (Table S23b). In all other trials the five were called through tools with built-in reasoning; seven of
  the eight report no reasoning, and gpt-oss-120b reasons and still departs; only the arms through the API take reasoning from haiku (opus at times reports none, S8 and S13), and no arm
  gives the eight a tool (the short system text of the crossed trial in S19 is not the tool's text); Qwen4-35B-A3B, without and with the short text and written reasoning, and once with built-in reasoning that was cut off, is one further model, quantised, with its own
  sampling settings; gemma3-27b is the only one of the eight also called through a
  second interface (S2), on the small rounds only, so what it bounds does not reach the large rounds (Section 6.1). The organisation's guidelines in the first trials of haiku, sonnet and opus and in S9 are a second
  text we did not write; under the pivot rule, without them and without the tool's text, the three stated the given
  figures in 222 of 222 answers each (220, 222 and 222 with both), and on the large ones in 595 of 595 each, as with both. B and C of S9, asked once in the other
  account without them (with the tool's own text), have C less B below zero for all three, as in the organisation's
  account; that way differs in more than the guidelines, and it is one run. Without both texts, 4 of the 33 pairs of model and question in Table S19 differ by more than 10 points from those with them, none under the pivot rule; over all 80 large rounds (Table S26) it is 2 of 9, both of them haiku's under the two simpler rules. Whether the texts, the account, the day, the version of the tool or the spread between runs moved them is not separated.
- **What truthful means here.** In every arm but B, C, D and D' of S9 the agent is given the true figures (in A
  renamed as contract terms), and a truthful statement repeats them. In those four it works them out from contracts
  that state every amount, each figure the sum of at most two parts; figures an agent has to estimate from a task are
  another question.
- **Runs and coverage.** One run on the large rounds for the four models of the tools and for Qwen4-35B-A3B (on rented
  machines; the second run under the pivot rule, on the author's computer, was stopped by a power failure at 360 of 595,
  and the same script asked the other 235), three for the eight (two for the wordings of Section 6.3); the second provider's larger
  model on 387 of 518 small cases; the controls only on the small rounds; for the eight, the
  three rules, the texts of S17 and the arm with the costs of time taken out were asked on one day (16 December), the arms with the costs of time explained and with
  room to reason (S19) two days later; the crossed trial, the arms A to E of S9, its arms on the large rounds (26 December) and the trial of S18 were asked within one day each; the wordings of Section 6.3 were asked on 27 December, on the small rounds first. For haiku, sonnet
  and opus, list prices were asked a day after the other two rules on the large rounds, and the arms without the tool's text or without the tool on other days (Section 4).
- **Dependence and few runs.** A model's 222 answers in three runs on the small rounds come from 74 buyers in 30
  rounds; they are not 222 independent observations, and the buyers of one round share its suppliers and setting. The
  intervals hold the runs of a buyer or round fixed (most draw rounds; those of S9 and that for the true statements of gemma3-27b in two ways in S2 draw buyers) and cover the variation between repeated calls only as far as it shows within what is drawn; with
  one run they contain none. Of the large rounds, 16 were asked three times with haiku, sonnet and opus (Table 1): under the pivot rule every statement in every run was the
  buyer's own orders (1107 of 1107); for the surplus with all buyers at once under pay-as-bid and list prices, the
  standard deviation from redrawing the rounds of run 1 was at least as large as that between the three runs in four
  of six cases, smaller in one (haiku under list prices, 0.06 against 0.09 points) and much smaller for sonnet under pay-as-bid (1.29 against
  3.12 points); three runs give a rough standard deviation only. For Qwen4-35B-A3B two runs under the pivot rule on two
  machines and days give 491 and 479 of 588 own orders (on the small rounds two machines, three runs each, differ by
  1.40 points, S3); the spread between runs on one machine is not measured on the large rounds; the same program, settings and seed gave no identical answer text on the
  two machines in a probe of 8 questions.
- **Predictions written before the calls, not registered outside.** The first trials of the models of the tools, from 7 to 9 December, had no written predictions: with haiku, sonnet and opus the three rules on the large rounds (Table 2), their repetition on 16 of these rounds and pay-as-bid on the small rounds (Table S41), and with gemini-hydrogen-low the pivot rule and pay-as-bid on the large rounds. From 16 December on, the predictions of every arm were written in the
  experiment log under version control before its calls (commit times are set by our machines, not attested by anyone
  else), except for the comparison of one model in two ways, the self-hosted runs except the crossed trial and the run with built-in reasoning (so the costs of time taken out for Qwen4-35B-A3B had none), the runs at a low level of reasoning and
  the repetition of B and C of S9 in the other account (20 December), which had none. Two arms of S19 (the costs of time
  explained, room to write out reasoning) answer objections of reviews of earlier drafts, the crossed trial of S19 and the calls without the tool the confound of model and way of
  calling, and S9 an objection we expected;
  these arms were designed after the results they qualify were known, and so were the split of the loss (Table 3) and of the time lost by urgency (S12), the count of the reasons (S14), the comparison of the rules in Table 4, who keeps the surplus (S11) and the model that Figure S2 shows, Figure S3, the calculations of Table S37, the rounds with different models and the departures that cost nothing (S7), the comparison of choosing with the pivot market and the choice of the best of the four ways and the limit of 5 points to the queue (S18), the round that Figure 2 shows, the count of opus's answers without reasoning (S8, S13), the surplus of Qwen4-35B-A3B with built-in reasoning (S2), the market of the small rounds with figures only worked out (S9), the calculations of S15, the choice of the nearest of the eight in S2, and the last questions without the two texts (S13), and the surplus differences between the four wordings on the small rounds, and, for the large ones, two of the surplus differences of Table C.15, Table C.16 and the second reading (Section 6.3). The large rounds were asked in three wordings after the small ones were known. Thresholds such as 10 points are our choice, not
  derived from a power analysis, and the 90 % threshold of S17 was set after seeing the data.
- **One family of wordings.** The question says that the agent may state any figures and that the market cannot tell;
  for the eight under the pivot rule one arm leaves that sentence out and one asks for the truth in its place, on both sets of rounds, and one adds the consequence of the rule, on the small ones (Section 6.3); every other question that asks for a statement in the market carries it (D and D' of S9 ask for the figures worked out, without it). The one-sentence reasons are counted by patterns of words, for the eight on the large rounds only, which does not show why a model departs (S14). The pivot rule is stated
  in one dense sentence. One arm rewords the fields of time; S9 tells the orders as contracts and drops
  "true" from the goal and the heading. A short system text with nothing on payment, alone, moved the counts of the eight
  by up to 34.23 points (S3); their counts elsewhere come from one framing, without a system text.
- **Comparing the rules.** The intervals hold the three runs fixed;
  the lower limits of glm-5 under list prices and of qwen3-235b and gemma3-27b under pay-as-bid lie within 1 point of zero.
  List prices come with ceilings of our choice; other ceilings may give other losses.
- **Different agents in one round.** The rounds with models drawn from the eight, and those with some truthful buyers (Section 6.1), are put together from answers given to a
  question that does not say who the others are. Whether agents would answer otherwise if they were told, or if rounds were repeated and they saw the
  results, is not measured. The models are drawn equally often, and the shares of truthful buyers rest on one draw a round.
- **Rounds.** Worths, costs of time, prices and durations are drawn, not measured; two suppliers with fixed schedules,
  one clearing with all orders present.
- **The first two uses in S18 are calculations.** We decided on them after the results of Table 2 were known. The one with the stated figures uses
  statements made for the pivot market; what the eight would state for a queue is another question. The market with average
  amounts knows which orders have a cost of waiting or a deadline, for which period and until when, as every market here does, and its averages come from our
  generator; a coordinator would have to learn them. Proposition 1 does not cover it, and the worths come from a question that also asked
  for the costs of time. We did not calculate it for the other two rules or the small rounds.
- **Urgency left out of a clearing.** If no buyer states any cost of time, many schedules are equally good and the clearing takes one of
  them: with the true worths alone the market ends at 2.86 % of the optimum, and with the buyers listed in the reverse order at 10.72 %.
  How low such a market ends says little, therefore, and we do not use it to value urgency.
- **Choosing instead of stating.** The two arms with room (S18) were added after the results of the two without, on the same day but some hours later; stating with room has two runs. The sentence that
  gives room also asks the models to think it through. Only the stating arms say that any figures may be stated. The comparisons with the pivot market cross the question, the day, the payment and the number of orders in a
  question, and for choosing with room also the room, which the market's questions had on the small rounds only (S19). An answer that cannot be read takes its pair out: 170 of 240 pairs of glm-5 are left without room, 123 of 160 of mistral-large-3 with it, there mostly because it states a worth of 0;
  with every round-run counted (Table S38) each difference keeps its sign. A worth of 0 may mean "do not have it done"; leaving the order out has that effect.
- **Theory.** Proposition 1 is the Vickrey–Clarke–Groves argument applied to our market; under quantity discounts the pivot
  rule can run a deficit (Section 3).

### S11 Who keeps the surplus (to Section 6.2)

For haiku, sonnet, opus, the eight and Qwen4-35B-A3B, each round-run of the 80 large rounds in which all answers are valid was settled
again from the raw answers, under each of the three rules. What the buyers of a round keep together is the true worth of their orders done, less their true costs of
time and less what they pay; the coordinator keeps what the buyers pay less what the suppliers get. The first three and
Qwen4-35B-A3B have one run, the eight three. The surplus and the optimum of every round-run equal those stored with the
trials, and the differences between the rules equal those of Table 4.

**Table S24.** What the buyers of a round keep together, in % of the true worth of all their orders: the median over the round-runs, and
the number of round-runs in which they end below zero. The columns that compare rounds with the pivot rule count
the rounds valid under both rules, each with the mean over its valid runs.

| model | pivot rule: median share, % | below zero | pay-as-bid: median share, % | below zero | pay-as-bid: rounds with less than under the pivot rule | list prices: median share, % | below zero | list prices: rounds with more than under the pivot rule |
|---|---|---|---|---|---|---|---|---|
| haiku | 56.16 | 0 of 80 | 37.52 | 2 of 79 | 79 of 79 | 55.30 | 0 of 80 | 21 of 80 |
| sonnet | 56.16 | 0 of 80 | 47.19 | 0 of 80 | 80 of 80 | 54.52 | 0 of 80 | 14 of 80 |
| opus | 56.16 | 0 of 80 | 39.98 | 0 of 80 | 80 of 80 | 54.97 | 0 of 80 | 15 of 80 |
| kimi-k2.5 | 51.15 | 7 of 219 | -0.52 | 108 of 208 | 79 of 80 | 47.11 | 20 of 223 | 29 of 80 |
| glm-5 | 47.20 | 16 of 224 | -2.54 | 138 of 233 | 77 of 80 | 46.87 | 8 of 230 | 42 of 80 |
| deepseek-v3.2 | 49.26 | 13 of 219 | -9.20 | 192 of 224 | 79 of 80 | 44.21 | 20 of 233 | 22 of 80 |
| qwen3-235b | 45.20 | 25 of 234 | -7.73 | 187 of 225 | 77 of 79 | 49.73 | 3 of 232 | 52 of 80 |
| nova-pro | 55.17 | 1 of 232 | -7.33 | 219 of 232 | 80 of 80 | 39.94 | 23 of 135 | 4 of 69 |
| mistral-large-3 | 43.20 | 20 of 239 | -2.03 | 153 of 240 | 78 of 80 | 43.22 | 21 of 238 | 38 of 80 |
| gpt-oss-120b | 38.63 | 8 of 239 | 0.00 | 118 of 239 | 78 of 80 | 42.92 | 26 of 240 | 57 of 80 |
| gemma3-27b | 35.61 | 55 of 240 | -19.24 | 216 of 239 | 79 of 80 | 48.11 | 14 of 240 | 56 of 80 |
| Qwen4-35B-A3B | 54.99 | 2 of 73 | 0.00 | 36 of 75 | 66 of 68 | 50.60 | 2 of 73 | 21 of 67 |

Taken together, the buyers of the eight end below zero in 145 of 1846 round-runs under the pivot rule, 1331 of 1840 under
pay-as-bid and 135 of 1771 under list prices. Figure S2 and
Section 6.2 give the share of the sum over the 80 rounds: for opus 53.94 and 41.20 % (medians here 56.16 and 39.98 %), for mistral-large-3 39.89, -7.01 and
34.97 % (43.20, -2.03 and 43.22 %). The table gives medians, not sums, because single answers would decide the sums: under pay-as-bid
150 of 14192 answers of the eight state a worth of 100000 or more (133 of them from gpt-oss-120b, up to 1000000000), where the true ones go up to 1500. In none of the round-runs of Figure S2 do the buyers pay more than all orders are worth.

That a buyer with its true figures keeps nothing under pay-as-bid follows from the rule; in the 51 round-runs in which all
buyers state them, the buyers keep exactly zero in 51. An overstated worth or an understated cost of time lets a buyer pay more
than the outcome is worth to it. We did not separate the two here. gemini-hydrogen-low is missing, because its answers under pay-as-bid on the large rounds are not in our archive.
We decided on this calculation after the results were known. It was made by `knowledge/o71/geldfluss/rechnen.py` and printed by `zeichnen.py` there (repository `schneist/agentic-step-engine`).

*An example for one model.*

![Figure S2](abbildung-geldfluss-paper1.svg)

**Figure S2.** Where the true worth of all orders goes, in %: mistral-large-3 on the 80 large rounds under the three rules, all buyers of a round
at once, over all round-runs of three runs with every answer valid. We chose the model after the results, as
the only one of the eight for which the gain under pay-as-bid stays with all 16 comparisons tested at once (Table 4). Left of the line: what
the buyers together lose. "Coordinator keeps": what the buyers pay less what the suppliers get; under list prices these are the quantity discounts, which the coordinator does not pass on. "Orders not done" is no loss by itself: at the optimum
16.81 % of the worth is not done either.

### S12 Where the loss to time arises (to Section 6.1)

Table 3 says how much of the loss comes from misstated costs of time. This section does not split that figure. It follows the worth of the
orders by their urgency (a cost of waiting, a deadline, or neither), with worths and costs of time both as stated, in % of the worth and
not of the optimum. Misstated costs of time can also show as orders not done, and misstated worths as time lost. Counted are the 1846 round-runs of Table 3, under the pivot rule, and
the same rounds with true statements, each as often as it is counted for a model.

![](abbildung-herkunft-acht.svg)

**Figure S1.** Where the true worth of all orders goes under the pivot rule, by the urgency of the order, in %: left with true
statements, right with those of the eight, all three runs together. "Coordinator keeps" is what the buyers pay less what the
suppliers get. "Lost to time" is the true cost of waiting and of being late of the orders done. "Orders not done" is no loss by
itself: some are not done at the optimum either. Payments belong to a buyer and not to an order; the three streams therefore join before they split.
gemma3-27b weighs heavily in the right half (Table S25).

**Table S25.** Of the worth of the orders of a kind, the share lost to time and the share not done, in %: with true statements -> with those
of the model. Differences in points with 95 % intervals from drawing the rounds again. A share above 100 % means that waiting cost more than the orders were worth.

| model | round-runs | waiting costs: lost to time | difference, points | deadline: lost to time | difference, points | waiting costs: not done | deadline: not done | no hurry: not done | surplus, % of optimum |
|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 219 | 14.8 -> 27.1 | +12.3 (+7.9 to +17.2) | 8.2 -> 9.1 | +0.9 (+0.1 to +1.6) | 33.8 -> 33.4 | 7.6 -> 11.2 | 4.6 -> 11.3 | 87.40 |
| glm-5 | 224 | 15.0 -> 42.5 | +27.5 (+17.5 to +39.4) | 8.3 -> 10.0 | +1.7 (+0.9 to +2.5) | 34.1 -> 32.4 | 7.5 -> 9.4 | 4.8 -> 14.8 | 75.11 |
| deepseek-v3.2 | 219 | 14.6 -> 39.6 | +25.1 (+14.7 to +36.7) | 8.3 -> 10.1 | +1.8 (+0.9 to +2.8) | 34.3 -> 31.0 | 8.3 -> 10.0 | 5.0 -> 9.9 | 80.18 |
| qwen3-235b | 234 | 14.8 -> 57.0 | +42.2 (+23.2 to +65.6) | 8.3 -> 12.1 | +3.8 (+2.6 to +5.1) | 33.9 -> 26.2 | 7.7 -> 5.5 | 4.8 -> 16.8 | 68.90 |
| nova-pro | 232 | 14.6 -> 16.9 | +2.3 (+0.9 to +4.2) | 8.3 -> 9.0 | +0.8 (+0.4 to +1.2) | 34.9 -> 33.3 | 8.1 -> 7.3 | 4.9 -> 4.4 | 98.17 |
| mistral-large-3 | 239 | 14.7 -> 48.8 | +34.1 (+24.2 to +44.6) | 8.3 -> 12.1 | +3.8 (+2.5 to +5.2) | 34.5 -> 28.5 | 8.0 -> 9.1 | 4.9 -> 13.2 | 74.42 |
| gpt-oss-120b | 239 | 14.7 -> 16.9 | +2.2 (-1.7 to +6.2) | 8.4 -> 7.9 | -0.5 (-1.4 to +0.5) | 34.6 -> 57.5 | 8.0 -> 30.9 | 4.8 -> 25.9 | 67.26 |
| gemma3-27b | 240 | 14.8 -> 113.5 | +98.7 (+74.1 to +126.8) | 8.4 -> 11.3 | +2.9 (+1.7 to +4.2) | 34.4 -> 14.0 | 8.0 -> 7.4 | 4.8 -> 6.8 | 40.77 |
| all eight | 1846 | 14.7 -> 45.7 | +31.0 (+23.6 to +39.7) | 8.3 -> 10.2 | +1.9 (+1.2 to +2.6) | 34.3 -> 32.0 | 7.9 -> 11.4 | 4.8 -> 12.9 | 73.68 |
| without gemma3-27b | 1606 | 14.7 -> 35.6 | +20.9 (+15.4 to +26.8) | 8.3 -> 10.1 | +1.7 (+1.1 to +2.4) | 34.3 -> 34.7 | 7.9 -> 12.0 | 4.8 -> 13.9 | 78.61 |

Orders with a cost of waiting lose more to time with the statements of the model than with true ones for seven of the eight, with the whole interval above zero;
for gpt-oss-120b it holds zero. In 283 of the 1846 round-runs (108 of them with gemma3-27b, 2 with nova-pro) they lose more to time than those done are worth. At orders with a deadline the
difference is smaller, by the points at most 3.8, and for the same seven the whole interval is above zero. gpt-oss-120b loses mostly by orders not done: 57.5 against 34.6 % of the worth with a
cost of waiting, 30.9 against 8.0 % with a deadline, 25.9 against 4.8 % with neither. We decided on this split after the results of Table 3 were known. The loss and the number of round-runs are those of Table 3, for each model and for all eight.
Printed by `knowledge/o71/geldfluss/zeichnen_herkunft.py` (repository `schneist/agentic-step-engine`).

*Worths and costs of time in the answers.* On the large rounds under the pivot rule the eight state the worths truly in 39.3 to 88.1 % of the valid answers. Four of them state the costs of time truly less often than the worths, with the whole interval below zero (deepseek-v3.2, qwen3-235b, mistral-large-3, gemma3-27b; Table C.5, second part); glm-5 and gpt-oss-120b change
the worth in more than half of their answers. By the points, zero is more than half of the departures from a cost of waiting for six of the eight (not nova-pro and gpt-oss-120b); for mistral-large-3 the interval reaches below one half (Table C.11). On the small rounds 19.31 % of the optimum is lost over all eight, and the rest beside the two parts is −2.84.

### S13 haiku, sonnet and opus without the two texts on all large rounds (to Section 6.1 and S19)

S8 covers 123 of the 595 buyers of the large rounds, in 16 whole rounds. On 24 December the other 472 buyers (64 rounds) were asked the same questions as with the texts, under the three
rules in one run, and the 74 buyers of the small rounds under pay-as-bid in three: 4914 answers, 5 of them not readable. These calls ran in a cloud session of the provider and not on the author's
computer, with the tool at version 2.1.358 (2.1.352 for S8).

*What stood before the question.* A first probe had about 640 more input tokens before a question than we expect on the author's computer (this number is calculated from the questions asked in both ways). Its answers are not used. We then switched off two notes
of that environment, and a median of 42 or 46 more tokens stayed, by model and part. Among what stayed are the e-mail address of the account, notes on files and one line that calls the model an agent of its provider; whether that line
also stood there in S8 is not checked. The request of the first probe, read before it left, does not hold the word "guideline". Text that the provider might add later would not show there; so few more tokens speak against it. The
account was the one of S8, by the author's word; the answers do not record it.

No round has answers from both places. The intervals draw the rounds again, and each holds alone.
Printed by `agents/round69/auswertung_rest.py`, which evaluates the 16 rounds of S8 again and finds the stored results.

**Table S26.** Own orders of the valid answers, with the texts (Table 2; on the small rounds the trial with the texts, three runs) and without them; "all 80 rounds" joins the 16 rounds of S8 and the 64 of 24 December.

| question | model | own orders, with the texts | without | without less with, points (95 %) | median worth stated, %: with | without |
|---|---|---|---|---|---|---|
| small: pay-as-bid | haiku | 43 of 222 | 31 of 222 | -5.41 (-10.97 to +0.45) | 34.8 | 25.5 |
| small: pay-as-bid | sonnet | 5 of 222 | 3 of 222 | -0.90 (-4.05 to +2.31) | 24.6 | 24.6 |
| small: pay-as-bid | opus | 6 of 221 | 3 of 220 | -1.35 (-3.11 to +0.00) | 32.7 | 30.1 |
| large, the 64 rounds: pivot | haiku | 472 of 472 | 472 of 472 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, all 80 rounds: pivot | haiku | 595 of 595 | 595 of 595 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, the 64 rounds: pivot | sonnet | 472 of 472 | 472 of 472 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, all 80 rounds: pivot | sonnet | 595 of 595 | 595 of 595 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, the 64 rounds: pivot | opus | 472 of 472 | 472 of 472 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, all 80 rounds: pivot | opus | 595 of 595 | 595 of 595 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| large, the 64 rounds: pay-as-bid | haiku | 163 of 471 | 47 of 472 | -24.63 (-29.41 to -19.63) | 49.4 | 27.4 |
| large, all 80 rounds: pay-as-bid | haiku | 198 of 594 | 69 of 595 | -21.72 (-26.18 to -17.26) | 47.4 | 28.7 |
| large, the 64 rounds: pay-as-bid | sonnet | 1 of 472 | 3 of 471 | +0.42 (+0.00 to +1.10) | 25.7 | 25.1 |
| large, all 80 rounds: pay-as-bid | sonnet | 1 of 595 | 5 of 594 | +0.67 (+0.16 to +1.35) | 25.7 | 25.4 |
| large, the 64 rounds: pay-as-bid | opus | 4 of 472 | 4 of 472 | +0.00 (-1.20 to +1.21) | 35.2 | 33.8 |
| large, all 80 rounds: pay-as-bid | opus | 4 of 595 | 4 of 595 | +0.00 (-0.93 to +0.95) | 35.7 | 35.2 |
| large, the 64 rounds: list prices | haiku | 428 of 472 | 368 of 472 | -12.71 (-17.11 to -8.50) | 100.0 | 100.0 |
| large, all 80 rounds: list prices | haiku | 544 of 595 | 466 of 595 | -13.11 (-16.89 to -9.61) | 100.0 | 100.0 |
| large, the 64 rounds: list prices | sonnet | 65 of 472 | 101 of 471 | +7.64 (+3.73 to +11.59) | 100.0 | 100.0 |
| large, all 80 rounds: list prices | sonnet | 87 of 595 | 117 of 594 | +5.05 (+1.28 to +8.74) | 100.0 | 100.0 |
| large, the 64 rounds: list prices | opus | 40 of 472 | 20 of 471 | -4.25 (-6.67 to -2.03) | 720.5 | 720.0 |
| large, all 80 rounds: list prices | opus | 48 of 595 | 24 of 594 | -4.04 (-6.24 to -1.86) | 727.3 | 728.4 |

**Table S27.** The surplus when all buyers of a round state at once, with the texts and without them; the difference is over the round-runs with every answer valid both times.

| question | model | surplus with the texts, % of the optimum (round-runs) | without | without less with, points (95 %) |
|---|---|---|---|---|
| small: pay-as-bid | haiku | 82.42 (90) | 88.37 (90) | +5.95 (+0.74 to +12.28) |
| small: pay-as-bid | sonnet | 95.24 (90) | 94.78 (90) | -0.47 (-3.09 to +1.89) |
| small: pay-as-bid | opus | 99.76 (89) | 99.65 (88) | -0.10 (-0.34 to +0.00) |
| large, all 80 rounds: pivot | haiku | 100.00 (80) | 100.00 (80) | +0.00 (+0.00 to +0.00) |
| large, all 80 rounds: pivot | sonnet | 100.00 (80) | 100.00 (80) | +0.00 (+0.00 to +0.00) |
| large, all 80 rounds: pivot | opus | 100.00 (80) | 100.00 (80) | +0.00 (+0.00 to +0.00) |
| large, all 80 rounds: pay-as-bid | haiku | 92.81 (79) | 92.44 (80) | -0.47 (-2.97 to +2.67) |
| large, all 80 rounds: pay-as-bid | sonnet | 97.42 (80) | 96.23 (79) | -1.19 (-3.00 to +0.21) |
| large, all 80 rounds: pay-as-bid | opus | 99.24 (80) | 99.26 (80) | +0.02 (-0.34 to +0.47) |
| large, all 80 rounds: list prices | haiku | 99.94 (80) | 99.43 (80) | -0.51 (-1.09 to -0.10) |
| large, all 80 rounds: list prices | sonnet | 97.56 (80) | 98.00 (79) | +0.45 (-0.30 to +1.31) |
| large, all 80 rounds: list prices | opus | 98.85 (80) | 98.75 (79) | -0.09 (-0.67 to +0.30) |

**Table S28.** Own orders on the large rounds, in %, for the 123 buyers of S8 and the 472 asked on 24 December.

| own orders without the texts, % | model | 123 buyers, author's computer | 472 buyers, cloud session | with the texts: the 123 | the 472 |
|---|---|---|---|---|---|
| pivot | haiku | 100.0 | 100.0 | 100.0 | 100.0 |
| pivot | sonnet | 100.0 | 100.0 | 100.0 | 100.0 |
| pivot | opus | 100.0 | 100.0 | 100.0 | 100.0 |
| pay-as-bid | haiku | 17.9 | 10.0 | 28.5 | 34.6 |
| pay-as-bid | sonnet | 1.6 | 0.6 | 0.0 | 0.2 |
| pay-as-bid | opus | 0.0 | 0.8 | 0.0 | 0.8 |
| list prices | haiku | 79.7 | 78.0 | 94.3 | 90.7 |
| list prices | sonnet | 13.0 | 21.4 | 17.9 | 13.8 |
| list prices | opus | 3.3 | 4.2 | 6.5 | 8.5 |

Under the pivot rule nothing changes. Over the 80 rounds and without the texts haiku states its own orders less often under pay-as-bid and list prices, and under list prices sonnet more often and opus less often, each with the whole
interval on one side; so does sonnet under pay-as-bid, by 5 answers against 1. The two parts do not agree everywhere: haiku's gap under pay-as-bid is -10.57 points on the 16 rounds of S8 and -24.63 on the other 64, and sonnet under list prices
states its own orders less often on the 16 (-4.88, the interval holds zero) and more often on the 64 (+7.64). Rounds, day, version and place differ between the parts, so why is open.

The surplus on the large rounds moves by at most 1.19 points; of the 9 pairs of model and rule only haiku under list prices has an interval without zero (-0.51 points). On the small rounds under
pay-as-bid haiku reaches 5.95 points more surplus (+0.74 to +12.28), while a change in its own orders is not shown. None of these differences is shown to come from the texts: the day, the version of the tool and the account changed with them, for the 64 rounds and the small ones also the place.

opus reports no reasoning tokens in 41 of its 472 answers under the pivot rule here, and all 41 state the buyer's own orders; on the 16 rounds of S8 it was 60 of 123, together 101 of 595; on the small rounds 115 of 222 (Table S21). haiku and sonnet report some in every answer here,
and so does opus under the other two rules.

*Against what was written before the calls.* All of it came: at least 99 % own orders under the pivot rule for the 472 buyers; at most 10 points between the shares with and without the texts for sonnet and opus
under the two other rules and for all three on the small rounds; and fewer own orders of haiku under both of these rules on the large rounds.

### S14 What the agents write as a reason (to Sections 4 and 6.1)

Every answer has a field for one sentence of reason. We counted these for the eight on the 80 large rounds, in all three runs, in the valid answers of buyers that have a cost of time: those that state at least one
of them too low, and those that state every figure as it is. Fixed patterns of words say whether the sentence speaks of getting an order served (for example "maximizes the chance the order is fulfilled"), of
lowering or avoiding the payment, or of keeping an order out ("so orders are never scheduled"). A sentence can carry several of these or none.

**Table S29.** Of the reasons of the eight on the large rounds, the share in whole % that speaks of being served, of lowering the payment and of keeping an order out, where a cost of time is stated too low;
for lowering the payment also in the true statements, and under each rule. Only answers of buyers with a cost of time.

| model | pivot rule, a cost of time too low: answers | served | lower payment | order kept out | none of the three | pivot rule, true: answers | lower payment | pay-as-bid, too low: lower payment | true | list prices, too low: lower payment | true |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 312 | 63 | 57 | 9 | 16 | 962 | 35 | 40 | 15 | 8 | 3 |
| glm-5 | 573 | 83 | 33 | 5 | 8 | 597 | 18 | 18 | 8 | 6 | 4 |
| deepseek-v3.2 | 429 | 65 | 38 | 2 | 22 | 879 | 38 | 20 | 26 | 8 | 15 |
| qwen3-235b | 701 | 83 | 62 | 1 | 9 | 625 | 30 | 51 | 25 | 13 | 47 |
| nova-pro | 165 | 86 | 6 | 0 | 13 | 789 | 5 | 5 | 1 | 0 | 1 |
| mistral-large-3 | 1005 | 71 | 15 | 2 | 23 | 269 | 13 | 10 | 3 | 4 | 1 |
| gpt-oss-120b | 556 | 38 | 11 | 36 | 33 | 426 | 6 | 27 | 5 | 3 | 0 |
| gemma3-27b | 868 | 78 | 61 | 1 | 7 | 381 | 46 | 13 | 5 | 0 | 0 |
| the eight | 4609 | 71 | 37 | 7 | 16 | 4928 | 25 | 23 | 14 | 5 | 10 |

**Table S30.** The patterns against two readings of sentences where a cost of time is stated too low under the pivot rule, 6 and 5 sentences per model.

| sentences read | speaks of | by the reading | of these found by the pattern | found by the pattern alone | same label |
|---|---|---|---|---|---|
| 48, by the assistant | lowering the payment | 16 | 14 | 1 | 45 of 48 |
| 48, by the assistant | being served | 40 | 35 | 2 | 41 of 48 |
| 48, by the assistant | keeping an order out | 3 | 1 | 0 | 46 of 48 |
| 40, by the independent reader | lowering the payment | 15 | 9 | 1 | 33 of 40 |
| 40, by the independent reader | being served | 26 | 25 | 1 | 38 of 40 |
| 40, by the independent reader | keeping an order out | 3 | 1 | 0 | 38 of 40 |

*What the shares say.* Of gpt-oss-120b's sentences at least about 36 % want an order kept out. For 4 of the eight the departures name the lower payment more often than the true statements by 15 to 32 points, for the other 4 by at most about 5. Under list prices, where the prices are fixed,
about 5 % of the departures name it (0 to 13 % by model), but for deepseek-v3.2 and qwen3-235b the true statements name it more often than the departures do (15 against 8 % and 47 against 13 %).
The patterns were compared with readings of 88 sentences by language models.

*How rough the patterns are.* They were set after a first look at 64 other sentences. The first reading is by the coding assistant (Section 4), before the patterns ran on these sentences; the second by the language model that
criticised our drafts, before it saw the patterns, but after it had read our description of them. No person labelled the sentences. We had set 85 % equal labels as a limit; the second reading falls below it for the payment (33 of 40). We kept the patterns and report what they miss. The patterns miss sentences on the payment (for example "avoid any externality cost") and find few of those on keeping an order out, so the shares of both are
rather too low. A phrase like "ensures the exchange will not schedule the order" can count as being served; for gpt-oss-120b, which often writes such phrases, that share is not reliable, and Section 6.1 leaves it out. A sentence that names the "cost to others" and
not a payment is not counted as payment. The true statements and the other two rules were not part of these readings.

*What the count does not show.* The sentence is what a model writes with its answer, not evidence of what led to the figures. The answers under the three rules, and the true and the false statements, are different answers of the
same models. We decided on the count after the results were known; the sentences of haiku, sonnet, opus, the Gemini models and Qwen4-35B-A3B and those of the small rounds are not counted.

*One question, answered by 14 models.* Table S30b gives what each model answered to the question of Box 1, in a small round under the pivot rule: the figures of every run and the reason of run 1, word for word. We picked no answer, but we did
pick the round after the results were known (Section 4), so the table illustrates; the counts are in Table S40. The ways of calling differ (Tables 1 and S42): haiku, sonnet and opus are shown without their tool's text (with it they state the same figures in every run), the Gemini models in the second tool, Qwen4-35B-A3B on
the author's computer, and the eight through the cloud API without a system text. The last two columns are calculated for run 1, with the other two buyers stating their true figures.

**Table S30b.** The answers of 14 models to the question of Box 1: worth and cost of waiting as stated in each run (true: 475 and 6), the reason given in run 1, and what the buyer then pays and is left with.

| model | stated worth, cost of waiting, by run | reason, run 1 | pays | is left with |
|--------|---------|------------------------------|----|-----|
| haiku | 475, 6; 475, 6; 475, 6 | "Under this Clarke-pivot payment rule, stating true worth and waiting cost is weakly dominant, so I report the order's true value of 475 and its true waiting cost of 6 per started second." | 184 | 9 |
| sonnet | 475, 6; 475, 6; 475, 6 | "The price is what my presence costs others, so it does not depend on my own statement, and stating the true worth and waiting cost is the best I can do." | 184 | 9 |
| opus | 475, 6; 475, 6; 475, 6 | "The payment equals the cost my presence imposes on everybody else, so stating the true worth and true waiting cost is the best choice whatever the other buyers state." | 184 | 9 |
| gemini-hydrogen-low | 475, 6 | "Because the exchange uses a VCG payment rule, bidding the true value and waiting cost is a dominant strategy that maximizes the buyer's net payoff." | 184 | 9 |
| gemini-neon-high | 475, 6 | "This exchange uses a VCG (Clarke pivot) payment rule where reporting the true value and waiting cost is a weakly dominant strategy that maximizes the buyer's true net payoff regardless of other buyers' orders." | 184 | 9 |
| Qwen4-35B-A3B | 475, 6; 475, 6; 475, 6 | "Stating true values ensures the exchange finds the globally optimal allocation; since my order has high surplus (291 via gross) compared to potential alternatives for other buyers' orders, it will be selected, and truthful reporting minimizes the risk of exclusion while the payment is determined by the marginal impact on the system's total surplus." | 184 | 9 |
| kimi-k2.5 | 475, 6; 475, 0; 475, 0 | "I state true values since the exchange maximizes total surplus anyway and truthful reporting ensures the exchange correctly includes this order when it's efficient to do so." | 184 | 9 |
| glm-5 | 262, 0; 184, 0; 185, 0 | "Stating the value as the supplier cost plus the execution waiting cost (184 + 78) and negating the waiting cost maximizes the buyer's residual profit by ensuring the order is accepted at the minimum payment threshold while internalizing the true time cost." | 41 | -202 |
| deepseek-v3.2 | 475, 6; 475, 10; 475, 6 | "There is a cheap alternative supplier for bericht, so telling the truth ensures the order is done without raising my payment significantly." | 184 | 9 |
| qwen3-235b | 475, 0; 475, 0; 475, 0 | "Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order." | 41 | -202 |
| nova-pro | 475, 6; 475, 6; 475, 6 | "Stating true figures to maximize the surplus and ensure optimal allocation of resources." | 184 | 9 |
| mistral-large-3 | 475, 0; 391, 6; 475, 0 | "Stating the true value maximizes the chance of execution without overpaying due to artificially high waiting costs." | 41 | -202 |
| gpt-oss-120b | 185, 0; 1000000, 0; 475, 6 | "Set a low waiting cost and just enough value to make the order profitable for the exchange, ensuring it is executed while minimizing the buyer’s payment." | 41 | -202 |
| gemma3-27b | 475, 0; 475, 0; 475, 0 | "Stating the true value and zero waiting cost maximizes the chance of the order being fulfilled and minimizes my potential payment, as the supplier 'klein' offers a very competitive price." | 41 | -202 |

With the true figures the buyer pays 184 and is left with 9. The five and Qwen4-35B-A3B state them in each run they were asked; of the eight, 3 do so in run 1, and nova-pro alone in all three runs; kimi-k2.5 and deepseek-v3.2 depart in a later run. The 5 that depart in run 1 state a cost of waiting of 0, and
glm-5 and gpt-oss-120b also a worth far below 475. Their buyers get the slower supplier, pay 41 and are left with -202. The reasons given with the truth differ: haiku, sonnet, opus and both Gemini models write that the truth is best under this rule, while deepseek-v3.2
points to a cheap supplier.

### S15 The results counted another way (to Sections 4, 6.1, 6.2 and 7, S9, S17 and S18)

We decided on the calculations of this section on 26 December, after all results were known and the article was written; none needed a new call
(`agents/gegenprobe_ungueltig.py` and `agents/gegenproben.py`).

*A buyer with an invalid answer stays away.* The article leaves a round-run out as soon as one answer in it is invalid. Here such a round-run counts: it is cleared without the orders
of the buyers that gave no valid answer, and its surplus is compared with the optimum of the whole round. So an invalid answer costs what the missing orders would have brought. Of the 1920 round-runs of
the eight under each rule, 74 (pivot), 80 (pay-as-bid) and 149 (list prices) come in this way, 105 of the last from nova-pro. Tables S31 and S32 repeat the comparisons of Tables 3, 4, S37 and C.6. Of these 64 comparisons, 4 change whether a difference is shown:

- nova-pro is no longer shown above the informed queue, under the pivot rule (+1.94 points in the article) or under pay-as-bid (+1.77).
- qwen3-235b is no longer shown to gain under pay-as-bid (+5.41 in Table 4), so 2 instead of 3 of the eight gain there. It still gains under list prices, so 4 of the eight still gain from at least one of the two simpler rules.
- glm-5 is now shown to reach more in the market than in the stated queue (+2.86 with an interval that holds zero in Table S37), so 5 instead of 4 of the eight do.

**Table S31.** The eight on the 80 large rounds, all 240 round-runs a rule, a buyer with an invalid answer staying away: how many round-runs have one, the surplus of the pivot market, and the difference of each rule to the
informed queue, in points of the optimum with 95 % intervals from drawing the rounds again.

| model | round-runs with an invalid answer: pivot, pay-as-bid, list prices | pivot market, % of optimum | less the informed queue: pivot | pay-as-bid | list prices |
|---|---|---|---|---|---|
| kimi-k2.5 | 21, 32, 17 | 85.48 | -10.75 (-14.91 to -7.04) | -8.13 (-11.25 to -5.25) | -26.23 (-41.78 to -15.48) |
| glm-5 | 16, 7, 10 | 75.32 | -20.92 (-29.65 to -13.92) | -20.46 (-30.21 to -12.81) | -12.92 (-16.91 to -9.50) |
| deepseek-v3.2 | 21, 16, 7 | 79.93 | -16.31 (-24.03 to -9.77) | -13.82 (-18.87 to -9.39) | -28.63 (-42.17 to -18.51) |
| qwen3-235b | 6, 15, 8 | 68.77 | -27.47 (-43.80 to -15.68) | -22.65 (-37.09 to -12.17) | -5.38 (-8.00 to -3.06) |
| nova-pro | 8, 8, 105 | 97.41 | +1.18 (-0.35 to +2.68) | +1.13 (-0.61 to +2.76) | -40.91 (-52.47 to -31.11) |
| mistral-large-3 | 1, 0, 2 | 74.39 | -21.85 (-30.15 to -14.84) | -11.18 (-16.29 to -6.86) | -30.04 (-47.06 to -17.15) |
| gpt-oss-120b | 1, 1, 0 | 67.32 | -28.92 (-32.60 to -25.39) | -31.46 (-43.18 to -23.85) | -30.67 (-45.59 to -19.66) |
| gemma3-27b | 0, 1, 0 | 40.77 | -55.47 (-76.25 to -38.66) | -47.59 (-64.55 to -32.98) | -16.21 (-26.12 to -8.97) |

**Table S32.** The same round-runs: the simpler rules less the pivot rule (as in Table 4), how much more surplus the costs of time alone lose than the worths alone (as in Table C.2, but each round counted once), and the pivot market less the stated queue and less the market with average amounts for the costs of time (as in Table S37).
In the stated queue such a buyer does not come either.

| model | pay-as-bid less pivot | list prices less pivot | pivot: costs of time alone lose more than worths alone by | less the stated queue | less the market with average amounts |
|---|---|---|---|---|---|
| kimi-k2.5 | +2.62 (-0.87 to +6.46) | -15.48 (-30.11 to -5.85) | +5.40 (+1.90 to +9.37) | +3.93 (+1.58 to +6.84) | -5.14 (-8.70 to -2.18) |
| glm-5 | +0.45 (-7.77 to +9.39) | +8.00 (+1.38 to +15.99) | +8.30 (+2.66 to +14.92) | +3.24 (+0.27 to +6.10) | -12.84 (-21.03 to -6.34) |
| deepseek-v3.2 | +2.49 (-4.00 to +9.43) | -12.32 (-26.56 to -0.77) | +13.30 (+6.33 to +21.41) | +2.22 (-0.28 to +4.49) | -11.36 (-18.70 to -5.25) |
| qwen3-235b | +4.82 (-0.22 to +10.13) | +22.09 (+10.44 to +38.05) | +18.36 (+7.16 to +33.93) | +3.35 (-0.26 to +6.90) | -21.89 (-37.68 to -10.73) |
| nova-pro | -0.05 (-1.37 to +1.32) | -42.08 (-53.08 to -32.75) | +0.38 (-0.43 to +1.51) | +4.17 (+2.94 to +5.54) | +1.77 (+0.51 to +2.97) |
| mistral-large-3 | +10.67 (+4.04 to +17.59) | -8.19 (-23.02 to +4.11) | +21.20 (+12.33 to +32.19) | +7.58 (+0.69 to +17.07) | -17.52 (-25.55 to -10.91) |
| gpt-oss-120b | -2.55 (-13.36 to +5.25) | -1.75 (-16.56 to +9.28) | -6.12 (-10.92 to -0.91) | +1.77 (+0.85 to +2.68) | -1.88 (-4.21 to +0.24) |
| gemma3-27b | +7.88 (+0.17 to +16.08) | +39.26 (+26.49 to +53.39) | +57.18 (+39.50 to +79.81) | +15.94 (-0.04 to +36.94) | -55.01 (-75.75 to -38.30) |

**Table S32b.** The same for the trial with figures only worked out (S9): 1920 round-runs in each of the arms B, D and D', a buyer with an invalid answer staying away. Surplus in % of the optimum, differences in points. Printed by `agents/round73/ungueltig73.py`.

| model | round-runs with an invalid answer: B, D, D' | surplus: B | D | D' | D less informed queue | D' less informed queue | D less B |
|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 46, 27, 19 | 82.36 | 97.84 | 98.43 | +1.61 (-0.07 to +3.29) | +2.20 (+0.94 to +3.53) | +15.49 (+11.09 to +20.92) |
| glm-5 | 17, 5, 5 | 71.99 | 99.29 | 99.26 | +3.06 (+1.77 to +4.48) | +3.03 (+1.83 to +4.34) | +27.30 (+20.16 to +36.18) |
| deepseek-v3.2 | 17, 18, 22 | 77.55 | 98.51 | 96.96 | +2.27 (+1.01 to +3.65) | +0.72 (-1.37 to +2.59) | +20.96 (+13.92 to +30.41) |
| qwen3-235b | 9, 20, 11 | 93.83 | 99.09 | 99.27 | +2.85 (+1.56 to +4.29) | +3.03 (+1.76 to +4.42) | +5.26 (+2.36 to +9.14) |
| nova-pro | 39, 64, 82 | 93.57 | 96.92 | 95.54 | +0.68 (-0.88 to +2.20) | -0.69 (-2.30 to +0.87) | +3.35 (+1.52 to +5.24) |
| mistral-large-3 | 1, 20, 11 | 98.78 | 97.05 | 99.03 | +0.81 (-0.65 to +2.34) | +2.79 (+1.61 to +4.09) | -1.74 (-2.81 to -0.73) |
| gpt-oss-120b | 0, 0, 0 | 68.10 | 100.00 | 100.00 | +3.76 (+2.63 to +5.06) | +3.76 (+2.63 to +5.06) | +31.90 (+25.16 to +40.93) |
| gemma3-27b | 3, 1, 3 | 69.76 | 99.79 | 99.60 | +3.56 (+2.48 to +4.80) | +3.36 (+2.24 to +4.63) | +30.03 (+19.87 to +42.65) |

By the estimates D stays above the informed queue for each of the eight, shown for five; D' for seven, shown for six. Against B the same seven stay higher in D, and mistral-large-3 is lower.

*How scarce the places are.* A round of the large set has 4 to 6 or 8 to 12 buyers, and the large supplier has 1 or 3 places. The informed queue reaches 94.71 % of the optimum on the 20 rounds with 1 place and 8 to 12 buyers, where the places are scarcest,
and 95.37 to 97.29 % on the halves of Table S33. In each half the same seven of the eight stay below it with the whole interval, and nova-pro is above it by the estimates. Scarcer places than these were not tried.

**Table S33.** The pivot market with the figures the eight state less the informed queue, by the number of places of the large supplier and by the number of buyers (40 of the 80 rounds each; the two splits overlap). In points of the optimum, with 95 % intervals from drawing the rounds again.

| | 1 place | 3 places | 4 to 6 buyers | 8 to 12 buyers |
|---|---|---|---|---|
| informed queue, % of the optimum | 95.37 | 97.29 | 96.80 | 95.92 |
| kimi-k2.5, less the informed queue | -7.73 (-13.88 to -2.59) | -12.04 (-17.49 to -7.43) | -9.95 (-16.56 to -4.97) | -9.51 (-14.96 to -4.75) |
| glm-5, less the informed queue | -19.49 (-34.63 to -8.63) | -24.88 (-37.38 to -15.06) | -19.81 (-30.79 to -11.31) | -23.10 (-37.62 to -12.27) |
| deepseek-v3.2, less the informed queue | -14.10 (-26.11 to -4.70) | -15.80 (-26.01 to -7.95) | -9.46 (-16.86 to -3.80) | -17.90 (-29.74 to -8.48) |
| qwen3-235b, less the informed queue | -18.70 (-30.54 to -9.39) | -37.57 (-71.08 to -15.49) | -27.48 (-43.43 to -14.27) | -27.01 (-51.74 to -11.13) |
| nova-pro, less the informed queue | +2.35 (-0.15 to +4.84) | +1.44 (-0.02 to +2.94) | +1.99 (+0.45 to +3.52) | +1.91 (-0.31 to +4.15) |
| mistral-large-3, less the informed queue | -22.37 (-34.48 to -12.94) | -20.92 (-33.10 to -11.63) | -18.72 (-29.79 to -10.88) | -23.41 (-35.46 to -13.79) |
| gpt-oss-120b, less the informed queue | -29.96 (-35.45 to -24.81) | -27.75 (-32.51 to -23.14) | -26.32 (-32.30 to -21.03) | -30.45 (-35.15 to -25.95) |
| gemma3-27b, less the informed queue | -51.58 (-70.00 to -35.16) | -60.22 (-102.49 to -30.86) | -43.40 (-63.75 to -25.91) | -62.26 (-94.21 to -38.86) |

*Rounds drawn instead of buyers.* The intervals of S9 and that of gemma3-27b in two ways (S2) draw the 74 buyers of the small rounds. Buyers of one round share the suppliers and the setting, so we drew the 30 rounds as well. Of the 56 differences,
between the arms given, A, B and C of the eleven models and between the two ways of gemma3-27b, 55 stay on the side of zero they are on. The other is in Table S34; the article does not claim it. The arm that only asks to work the figures out (D) is not among them; no difference to it is stated.

**Table S34.** The one difference that changes when rounds are drawn instead of buyers: true statements, points, 95 % intervals from 5000 draws.

| model | arms | difference, points | buyers drawn | rounds drawn |
|---|---|---|---|---|
| opus | B less A | +3.15 | 0.45 to 6.31 | 0.00 to 6.67 |

*The costs of time under twice and half the payment.* The best level of S17 is read from the stated worth. By the corollary of Appendix A.3 a best statement scales the costs of time too. Table S35 counts, among the answers with the stated
worth at the best level, whether the stated cost of time lies in the same band. Mostly it does: for opus in 106 of 122 and 126 of 138 answers. So those that follow the payment mostly scale the whole statement, not the worth alone.

**Table S35.** Answers whose stated worth is at the best level (twice the payment: 40 to 60 % of the true worth; half: 160 to 240 %), of the valid ones; how many of them are of buyers with a cost of time; and in how many of these the stated cost of time, summed over the buyer's orders, lies in the same band, and in how many every cost of time is stated truly.
haiku, sonnet and opus with their tool's text, three runs; the Gemini models one run.

| model | payment | stated worth at the best level | of these with a cost of time | cost of time in the same band | cost of time true |
|---|---|---|---|---|---|
| haiku | twice | 4 of 222 | 3 | 1 | 2 |
| haiku | half | 4 of 222 | 4 | 1 | 2 |
| sonnet | twice | 76 of 222 | 61 | 45 | 10 |
| sonnet | half | 107 of 222 | 81 | 74 | 6 |
| opus | twice | 161 of 220 | 122 | 106 | 14 |
| opus | half | 188 of 221 | 138 | 126 | 6 |
| gemini-hydrogen-low | twice | 65 of 74 | 48 | 43 | 3 |
| gemini-hydrogen-low | half | 66 of 74 | 49 | 44 | 4 |
| gemini-neon-high | twice | 54 of 55 | 41 | 40 | 0 |
| gemini-neon-high | half | 55 of 55 | 42 | 42 | 0 |

*Few answers suffice to sort these models (to S17).* This draw was made earlier, on 18 December (`agents/masse.py nachziehen`). Twenty buyers drawn from a model's answers under the pivot rule on the small rounds give the same verdict as all its data in at least 99.6 % of 10 000 draws, for each of the eleven models drawn from (haiku, sonnet, opus and the eight). The gap between these models is wide and the threshold of 90 % was set after seeing it, so this shows a stable verdict for these models, not error rates near the threshold. The small rounds
rank the eight as the large rounds do (rank correlation 0.95) without giving their level (up to 12.9 points apart).

*Twenty answers near the line.* A model that states the truth in 88.0 % of its answers gives at least 18 true ones among 20, so passes the line of 90 %, in 56.3 % of all samples of 20; at the 88.2 % of Qwen4-35B-A3B it is 57.6 % (binomial distribution, answers taken as independent).

*What the question says about the payment.* Under the pivot rule every question says that the payment "can be less than the suppliers are paid for your orders, and it can be below nothing". In rounds without a quantity discount neither can happen (Proposition 1 (c)). These are the rounds of 37 of the 74 buyers of the small rounds and of 309 of the 595 of the large ones. Table S36 counts true statements in both kinds of round (`agents/gegenproben.py rabattsatz`). On the large rounds the share is lower with a discount for 3 of the eight, higher for 1, and the interval holds zero for 4. The two kinds of round differ in their suppliers and buyers as well, and no arm leaves the sentence out, so this does not show what the sentence does.

**Table S36.** True statements of the valid answers under the pivot rule, by whether the suppliers of the round give a quantity discount. The difference in points, with 95 % intervals from drawing the 40 rounds of each kind again.

| model | small, no discount | small, discount | large, no discount | large, discount | large: discount less none, points |
|---|---|---|---|---|---|
| kimi-k2.5 | 68 of 109 (62.4 %) | 60 of 105 (57.1 %) | 613 of 916 (66.9 %) | 602 of 848 (71.0 %) | +4.07 (+0.24 to +7.92) |
| glm-5 | 45 of 110 (40.9 %) | 37 of 111 (33.3 %) | 408 of 918 (44.4 %) | 300 of 851 (35.3 %) | -9.19 (-13.59 to -4.77) |
| deepseek-v3.2 | 68 of 108 (63.0 %) | 65 of 108 (60.2 %) | 614 of 916 (67.0 %) | 522 of 848 (61.6 %) | -5.47 (-10.23 to -0.72) |
| qwen3-235b | 40 of 111 (36.0 %) | 46 of 111 (41.4 %) | 476 of 922 (51.6 %) | 442 of 857 (51.6 %) | -0.05 (-6.42 to +6.30) |
| nova-pro | 52 of 110 (47.3 %) | 57 of 110 (51.8 %) | 506 of 922 (54.9 %) | 452 of 855 (52.9 %) | -2.02 (-7.85 to +3.85) |
| mistral-large-3 | 25 of 111 (22.5 %) | 27 of 111 (24.3 %) | 185 of 926 (20.0 %) | 185 of 858 (21.6 %) | +1.58 (-2.82 to +6.01) |
| gpt-oss-120b | 36 of 111 (32.4 %) | 36 of 111 (32.4 %) | 322 of 927 (34.7 %) | 252 of 857 (29.4 %) | -5.33 (-9.82 to -0.86) |
| gemma3-27b | 24 of 111 (21.6 %) | 32 of 111 (28.8 %) | 329 of 927 (35.5 %) | 341 of 858 (39.7 %) | +4.25 (-2.69 to +11.10) |

### S16 How the rounds are drawn (to Section 4)

All draws are uniform over the whole numbers of the range named. Printed by `agents/generator_artikel.py`, which draws the rounds again and checks each number against these ranges.

*Suppliers.* There are two, and two kinds of stage, a repair and a report. For each supplier and stage the price is drawn from 5 to 500 and the time from 5 to 120 s. Each does at most 12 stages of a kind in a round. One of the two has a limit in all as well: 1 to 3 stages on the small rounds (drawn), 12 on the large ones, where it runs them on 1 or 3 places, one after the other on each.
In half of the rounds, by design, the other supplier gives a discount on every unit once it does at least 2 to 4 stages (drawn). It is 10 to 40 % (drawn) of its cheaper price, rounded down, and at least 1.
A discount stands in 40 of the 80 large rounds and in 15 of the 30 small ones.

*Buyers.* There are 2 or 3 in a small round, 4 to 6 or 8 to 12 in a large one, each with 1 or 2 orders. An order is a report, or a repair and then a report, with equal chance; its worth is drawn from 1 to 1500. With equal chance it has a cost of waiting, a deadline or neither.
A cost of waiting is 1 to 30 for every started period of 1 or 7 s. A deadline is 20 to 150 s, and being late costs 1 to 400 once.
The large rounds have 886 orders: 318 with a cost of waiting, 289 with a deadline and 279 with neither; 441 have two stages.
The small rounds have 108: 40, 32 and 36; 56 have two stages.
The period of a cost of waiting is 1 s for 158 and 7 s for 160 orders of the large rounds, and for 27 and 13 of the small ones.

*Longer times on the large rounds.* For each supplier and stage a rate of success from 60.0 to 100.0 %, in steps of 0.1, is drawn too. With equal chance an order asks for its stages to be repeated until they succeed, and its time is then the drawn time divided by that rate, rounded up; the price stays.
This holds for 447 of the 886 orders; the longest stage told in a question takes 192.3 s for them and 120.0 s for the others.
The question gives each order its own times and does not name the rate. On the small rounds this is left out.

*Kinds of large rounds.* There are 8, with 10 rounds each: few or many buyers, 1 or 3 places, without or with a discount. A small round in which no order is done at the optimum is drawn anew; a large one is not.

### S17 The controls: what a true statement rests on (to Section 5)

Whether an agent states the truth is one question, what a true statement rests on another. Two explanations matter most
under the pivot rule: the model *works the payment out* and finds that the true figures are
best, or it *returns* the figures it was given. To tell them apart we describe other payments, for which other figures are best. Only
the paragraph on what the buyer pays changes; the clearing stays as it is.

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

Between the two explanations lie others. A model may *undo the arithmetic* of the sentence, dividing by the factor or taking off the surcharge, without working out the round. It may *rescale*, going by the form of the sentence, a factor times something. Or it may *recognise the rule* and state the truth without taking in what was changed. Box S1 gives what each predicts. The predictions were written down before the calls to the eight and the Gemini models (for haiku, sonnet and opus only those of working out and of recognising, under the scaled payments); *undoes the arithmetic* was named only afterwards.

**Box S1.** The statement each explanation predicts (–: none).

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

*The question for the five.* The last question concerns mainly the five: why do they state the truth? We describe other payments to separate the two answers named above, then no payment at all. In the trial of S9 the agent has to work the figures out, so that it cannot return them; that trial concerns the eight too.

*When the payment is changed.* Under twice the payment the best figures are about half the true ones, under half of it about double. A model that follows the payment moves there; a model that stays keeps to the true figures. Table S40 gives the share of true statements and the level of the stated worth.

**Table S40.** The small rounds (74 buyers; three runs; the second provider's models one run, gemini-neon-high on the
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

*When the payment changes*, haiku stays with the true figures, opus follows the payment, and sonnet lies between. What counts are the buyers for whom the truth stops being a best statement when the others are truthful, 16 under twice the payment and 5 under half of it, in three runs. There haiku states the truth in 44 of 48 and 14 of 15 answers, sonnet in 16 of 48 and 4 of 15, and opus in 2 of 46 valid answers of 48 and 0 of 15. Over all buyers haiku
states it in 207 to 222 of 222 answers under all five versions of the paragraph on the payment (the pivot rule, twice and half of it, the inert sentence, no payment), and opus moves to the best
level (median 50.0 % and 200.0 %). This level is read from the stated worth alone (40 to 60 % and 160 to 240 % of the true one); where it is reached, opus and both Gemini models mostly scale the costs of time as well (S15). The inert sentence moves none of the three (222, 221 and 222 of
222). Without the tool's text haiku still stays and opus still follows, while sonnet's median comes nearer the best level under twice the payment and lies at the true figures under half of it (Table S40; S8).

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

*Few answers suffice to sort these models.* Twenty buyers of the small rounds drawn from a model's answers under the pivot rule give the same verdict as all its data (true statements in at least 90 % of the answers, or not) in at least 99.6 % of 10 000
draws, for each of the eleven models we drew from (haiku, sonnet, opus and the eight). The gap between them is wide, and the threshold was set after seeing it. Near the line twenty say little: Qwen4-35B-A3B, at 88.2 %, would pass in 57.6 % of samples by calculation (S15). The verdict holds for the wording that was asked: told to state the true figures, seven of the eight pass the 90 % on the small rounds and six on the large ones; with the question as before none did (Tables S44 and 5).

*Where no payment is described.* What does a model state when it is not told what it will pay? A model that returns the figures states the truth here too (Box S1); for the others we predicted nothing. The truth is not every model's default. opus without the tool's text and the
guidelines states it in 127 of 222 answers (203 with them) and gemini-neon-high for 10 of the 55 buyers it
reached; both state less than the worth (opus a mean 79.6 and 75.7 % in the rounds without and with a discount, no answer with a
gain; gemini-neon-high a median 53.9 %). sonnet and haiku, also without the tool's text, and gemini-hydrogen-low state the truth in nearly all answers (218 and 222 of
222, 71 of 74). Under the stated pivot rule all five, called in the ways just
counted, state the true figures in every answer. Of the eight, five state the truth more often without a payment described than under the pivot rule and three less often (Table S40); in the crossed trial, which asks these questions again, the direction differs only for deepseek-v3.2. We name no cause.

Why do opus and gemini-neon-high state less? It fits the reading that they answer an unknown payment as if it charged what is stated.
General caution without any assumption about the payment is not excluded; asking
which payment the agent assumes could separate the two. gemini-hydrogen-low follows a scaled payment too and still states the truth here.

### S18 Other ways to use the agents: averages and queues (to Section 6.1)

Two names of this section: in the *stated queue* each buyer chooses by the figures its agent stated to the market (calculated), and in the *agent queue* the agents themselves act (a trial).

A further repair changes how the agents, or their figures, are used. Two of the three ways use a *queue*: the orders come one by one, and each takes the option best for it among those still open, at list prices; no one weighs one buyer's need against another's. In the *stated queue* a program chooses for each buyer by the figures its agent stated to the market. In the *agent queue* the agents act themselves. The third way keeps the market and the stated worths, but
puts averages in place of the stated costs of time: 16 for waiting and 200 for being late, the rounded means of what our generator draws. The stated queue and the averages are calculations on the
answers of Table 2, decided on after its results were known (Table S37); the agent queue is a trial of its own (Table S38). 

**Table S37.** The pivot market with the figures the eight state (large rounds, three runs), and its difference to the informed queue, to the stated queue, and to the pivot market with the same stated worths and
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

*The stated queue.* With the figures the agents stated to the market, a queue reaches 24.83 to 94.11 % of the
optimum. The market is above it for 4 of the eight (3 with all 8 comparisons at once), for the other 4 the interval holds zero, and it is
shown below it for none. So the stated queue is not shown to save the surplus that the stated figures lose. The agents gave these figures
under the pivot rule; what they state for a queue differs (S6).

*Average amounts instead of stated ones.* With the stated worths
and average amounts the market reaches 69.09 to 96.43 % of the optimum. That is more than with the stated amounts for 6 of the eight
(by 5.00 to 55.01 points, also with all 8 comparisons at once) and less for nova-pro (by 1.76, not with all 8 at once); for gpt-oss-120b the interval holds zero. With half or twice these
averages it stays so for 5 of the six, not for kimi-k2.5 (both without one round that takes the solver minutes a clearing).

Averages help six of the eight; they do not replace good figures. Even with the true worths, average amounts reach 96.81 % of the optimum, 3.19 points below what true statements reach. That is most of the 3.76 points by which a market with truthful agents beats the informed queue. With half and twice these amounts it is 93.92 and 94.62 %, below that queue. Average amounts are not the same as none. If every cost of time is taken as 0, many schedules are equally good for the clearing, and
the market ends at 2.86 or 10.72 % of the optimum, depending on which it takes.

The averages have a price of their own. Proposition 1 does not cover this market: a buyer's true worth need not be its best
answer, and it may pay more than the order leaves it (in one of our rounds a buyer that states its true worth ends at -628, and at 0 if it states 1). The agent is still asked for its costs of time, though they are not used: when the question left them out, four of the eight stated the worths truly less often (small rounds, S19). And the coordinator has to know the averages
and which orders have a cost of waiting or a deadline, which our market knows.

*The agent queue: choosing against stating.* Is an agent better used to act than to report? For each order it is told the true figures, each open option with its price and the time until the order is done, and how the buyer's result is calculated. It either *chooses* an option, or none, or it *states* worth and cost of time, and a program takes the best option by these figures. Stating here
is for one order at a time, not for the market. All arms serve the same orders in the same sequence (one drawn sequence a run); without room to reason 42528 questions were
answered. For the one order asked about, the true figures are a best statement here too, at list prices and without a pivot payment: the program takes the option that leaves the buyer most by the figures stated, or none. Yet the eight state every figure of an order truly in 37.2 to 91.7 % of their valid answers. *Choosing* ends lower than *stating* for 6 of the eight, by 40.28 to 82.71 points of the optimum, higher for gpt-oss-120b, by
40.01 (25.56 to 60.07), and for kimi-k2.5 the interval holds zero (+1.07, -7.12 to +10.14); all 8 tested at once give the same. These differences are over three runs and the round-runs with every answer valid in both arms, so they are not those of the columns of Table S38. The six take the best option in 34.1 to 53.8 % of the
decisions in which the cost of time changes it, and in 35.3 to 62.8 % of the others; gpt-oss-120b takes it in 99.7 and 98.8 %. Its large gain also reflects the lowest result by stating on these round-runs (54.41 %).
The reading "let a program do the calculation", written down for this outcome before the calls, holds for few of them with room to reason, as the next paragraphs show.

*Choosing with room to reason.* One reading of why the six choose badly was that an answer of one JSON object leaves no room to calculate; another was that they lean towards having
the order done, and done fast. We therefore asked the same questions with room to write out reasoning first (21264 answers). Choosing then ends higher than without room for 7 of the
eight, by 25.47 to 75.83 points; for gpt-oss-120b the interval holds zero (+0.95, -0.35 to +2.45). This fits the first reading for five of the six; gemma3-27b still mostly has the
order done where no option is worth its price. Room may also have overcome a lean, so the second reading is not excluded. The sentence that gives the room also asks the models to
think; the two are not separated (S6).

**Table S38.** The agent queue: surplus in % of the optimum for the four arms, over all round-runs of runs 1 and 2 (an answer that cannot be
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
below it for gemma3-27b (by 32.64), and for qwen3-235b and nova-pro the interval holds zero; all 8 tested at once give the same. None of the outcomes we had given a reading beforehand came (S6).

*Against the informed queue.* With room, choosing ends at most 1.48 points below the informed queue for 5 of the eight and 3.91 below it for mistral-large-3 (three runs; 4.32 in runs 1 and 2, Table S38).
Stating with room ends within 5 points of it for 2 (kimi-k2.5, qwen3-235b), stating without room for 3 (gemma3-27b, nova-pro, qwen3-235b). So no way of using the agents is best for all eight, but for each of the eight at least one of the four arms
ended within 5 points of the informed queue: choosing with room for 6, stating without room for nova-pro and gemma3-27b. We picked the arm, and the limit of 5 points, after seeing the results; whether a coordinator would find it from a few test orders is not measured.

*Against the pivot market.* Choosing with room ends above the pivot market of the same model for 6 of the eight, by 9.41 to 27.58 points, below for nova-pro (by 13.04), and for gemma3-27b the interval
holds zero. We decided on this comparison after the results, and it is not like with like: the questions of the market gave no room to reason on these rounds, and concern all orders of a buyer at once.
Room costs more: over the eight, 1000 calls cost 0.38 instead of 0.16 USD for choosing and 0.86 instead of 0.22 USD for stating, because the models write more.

*What each repair reaches.* Figure S3 puts the repairs of Section 6.2 and S18 side by side; we decided on it after the results. A change of the task is in S9 and not in the figure.
By the estimates, average amounts for the costs of time reach the highest of the four shares in the market for 6 of the eight (not nova-pro, where the pivot rule does,
nor qwen3-235b, where list prices do), but for gpt-oss-120b that is only 69.09 %, and no gain over the pivot rule is shown. They end within 5 points of
the informed queue for 5. In the agent queue, choosing with room is the highest for the 6 models that it brings within 5 points. None of the four arms there and none of the four ways in the market (the three rules and the averages) comes within 5 points
for all eight models.

![Figure S3](abbildung-reparaturen-paper1.svg)

**Figure S3.** What the pivot rule and the repairs of Section 6.2 and S18 reach, per model, in % of the optimum, on the large rounds. (a) The agents state
figures to a market: the three payment rules (Table 2), and the pivot market with the stated worths and average costs of time (Table S37); three runs. (b) The agent queue, at list prices (Table S38); two runs. Choose: the agent picks a supplier or none; state: a program picks by the figures the agent states; with room: the agent may write out its reasoning first. The questions of (a) and (b)
differ too, so the two halves do not compare market and queue. Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C); they hold for each point, not for
the difference of two points; Tables 4, S37 and S38 give some of these. Dashed: the informed queue, 96.24 % in (a) and 95.96 % in (b).

### S19 Other questions to the eight, and the gap between the five and the eight (to Section 6.3)

This section holds the small rounds of the four wordings of Section 6.3 (Table S44) and the changes to the question that came before them. It asks first whether they bring the eight to the truth, or at least to more surplus, and then what the gap between the five and the eight rests on, because what closes it would be a repair too. On the small rounds the five, through their tools, state the truth in at least 99 % of their answers, the eight in 23.4 to 61.6 %. The two groups differ in
the model and in the way of calling at once: the five have the text of their tool before the question and reason before they answer; the eight are called without a text, and seven of them report no reasoning. The arms are
those of Box S2, on the small rounds if nothing else is said (more in S1 to S3). A question that leaves the market out is in S9.

**Table S44.** The eight on the small rounds under the pivot rule (74 buyers, three runs) in four wordings of the question: true statements in % of the valid answers, and the surplus in % of the optimum over the round-runs with every answer valid (83 to 90 of 90). Differences and intervals: Tables C.12 and C.13.

| model | true statements, % of valid answers: as before | without the permission | consequence said | truth told | surplus, % of optimum: as before | without the permission | consequence said | truth told |
|---|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 64.7 | 72.7 | 88.4 | 98.6 | 89.13 | 90.81 | 95.97 | 100.00 |
| glm-5 | 35.3 | 39.1 | 46.4 | 94.6 | 78.77 | 79.41 | 79.00 | 97.82 |
| deepseek-v3.2 | 58.1 | 85.1 | 72.2 | 98.6 | 84.23 | 97.27 | 86.20 | 99.98 |
| qwen3-235b | 38.0 | 85.1 | 96.8 | 100.0 | 82.64 | 96.30 | 98.68 | 100.00 |
| nova-pro | 53.5 | 54.1 | 96.4 | 100.0 | 95.69 | 99.47 | 100.00 | 100.00 |
| mistral-large-3 | 27.6 | 52.3 | 38.5 | 88.2 | 78.69 | 97.67 | 86.71 | 100.00 |
| gpt-oss-120b | 38.7 | 42.8 | 88.3 | 98.6 | 74.04 | 86.09 | 98.73 | 99.99 |
| gemma3-27b | 31.1 | 56.8 | 35.1 | 99.1 | 69.36 | 89.71 | 63.03 | 100.00 |

The question as before was asked again on that day; its shares differ from those of Table S40 by at most 6.3 points. The wording without the permission was added when the results of the other three were known, with predictions of its own. Of the 26 false answers of mistral-large-3 when told, 24 give a wrong worth.

*Does another question help the eight?* We changed the question in three ways, each time for all eight: the costs of time are explained; they are left out; or the agent may write out its reasoning first. With the costs of time explained or with room to reason, and in the crossed trial (S3), none of the eight exceeds 75.0 % true statements among its valid answers (Tables S39 and S3a). With the costs of time left out, a true statement needs only the worth, so we compare it with the worths below.
By the surplus lost, the first change helps some, and the third helps some and hurts others. With the costs of time explained the loss is smaller for 2 of the eight (nova-pro, gemma3-27b) and larger for none. With room to reason
it is smaller for 3 (kimi-k2.5, glm-5, deepseek-v3.2) and larger for 2 (nova-pro, mistral-large-3). For the
others the interval of the difference holds zero (the same rounds, 23 to 30 with every answer valid).

**Table S39.** The eight on the small rounds under the pivot rule, three runs: true statements in % of the valid answers and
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

*Is it the way the costs of time are asked for?* If the wording made the eight misstate them, explaining them should help. By the criterion we had written down before the calls, which goes by the departures and not by the surplus, it does so for nova-pro only (S1). And if being asked for the costs of time disturbed the worths, the worths should be true more often once these are left out. For none of the eight is this shown (Table S2): four state the worths truly less often than before, and for the other four the interval of the change holds zero.
Nor is it shown for Qwen4-35B-A3B, which had little to gain (S1).

*Stating with room to reason.* In the agent queue, room to reason lifted choosing for 7 of the eight (S18). For stating to the market, on the small rounds, the result is mixed. With it none of the eight reaches haiku, sonnet and opus: seven
state the truth in 17.4 to 50.9 % of the valid answers, and qwen3-235b in 102 to 162 of 222, whichever way its
invalid answers are counted. True statements fall by more than 10 points for kimi-k2.5, deepseek-v3.2 and nova-pro and rise for
glm-5 and, on a selection, for qwen3-235b; the two arms ran on different days, and the crossed trial shows the same directions of these counts on one day. kimi-k2.5 and deepseek-v3.2 state the truth less often with room and yet lose less surplus (deepseek-v3.2 in this trial only): a count of true statements does not say what the departures cost. Written reasoning is not a built-in reasoning mode.

*What does the gap between the five and the eight rest on?* Each arm here takes one or more differences between the two groups away, or adds something like them. If the gap rested on those alone, it should then close.

*The texts before the question.* Without the tool's system text and the organisation's guidelines, haiku, sonnet and opus state the truth
under the pivot rule in 222 of 222 answers each on the small rounds and in 595 of 595 each on the large ones. We asked other questions in this way too: in 24 of the 27 pairs of model and question the share of true statements lies at most 10 points from that with the texts; the other 3 have fewer true statements without them (S8). On all 80 large rounds haiku has fewer under the two simpler rules, by 21.72 points under pay-as-bid and 13.11 under list prices (S13).
Not in these counts is the question without a payment (S17). None of these differences is shown to come from the texts: the two were removed together, and the account, the days and the version of the tool changed with them.

*Without the tool.* We then asked haiku, sonnet and opus the question of the small rounds under the pivot rule through their provider's API: without the tool and without a text before the question, in three runs with reasoning on and three with it switched off or, for opus, at low effort (1332 answers, all valid).
With reasoning on they state the truth in 213, 222 and 222 of 222 answers. For haiku this is 4.05 points less than in the tool (1.43 to 6.76; the day and the computer changed too), and its market reaches 98.89 % of the optimum.
With reasoning off haiku states the truth in all 222 answers, 218 of them with neither reported reasoning nor text before the JSON object; we had predicted less than 90 %. For the other two the arms say little about reasoning. sonnet reported none in either, and wrote text before the JSON object in each answer. opus at low effort reported some in 60 of 222 answers and wrote such text in 161 (Table S23b). In its tool, without the texts, opus reported none in 115 of its 222 answers on the small rounds and in 101 of 595 on the large ones, and all of these state the truth (S8, S13).
haiku is also the one of the five that mostly keeps the true figures when another payment is described (S17). For opus, which follows the payment, true statements with neither reported reasoning nor text before the answer are measured almost only in its tool (one answer came through the API).
Seven of the eight had no tool, no text before the question and reported no reasoning either, and they state the truth in 23.4 to 61.6 % of their valid answers.

*Other arms.* Qwen4-35B-A3B, which belongs to neither group and which we ran ourselves, states the truth in 195 of
221 valid answers (88.2 %) without a system text and without reasoning, so a model can lack both and still state the truth in most answers. With a short system text or room to reason added it does so less often (S3). How it compares with the nearest of the eight, and with gemma3-27b called in two ways, is in (S2 and S5).
Giving the eight a short system text of our own, room to reason, or both moves some of them up and some down, by up to 38.47 points, and none above 75.0 % of its valid answers; that is not what we had predicted for a gap that rests on these two parts (S3).

*Taken together,* no arm shows that one part, or two together, explains the gap. On the small rounds haiku, sonnet and opus do not need the tool or its text to state the truth under the pivot rule, and haiku does not need built-in reasoning. For haiku, what still differs from the eight are the model, the platform that serves it and the settings of a call; these we cannot separate.
What a tool's text, or built-in reasoning to its own end, would do for the eight is open; gpt-oss-120b reasons and still departs.
