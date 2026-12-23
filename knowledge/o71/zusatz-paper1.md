---
type: draft
title: "Ergänzendes Material zu Paper 1 „The Price of Asking“ (englisch)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Ergänzendes Material zu Paper 1

Zu [entwurf-paper1.md](entwurf-paper1.md). S1 bis S3 standen bis 22.12. in Abschnitt 6.2 des Entwurfs (Fassung `cedb85f`) und sind von dort übernommen; gestrichen ist nur „near the spread between runs“, weil die Streuung nirgends beziffert war. S4 druckt `agents/kosten_artikel.py` in auction (`--check` prüft, dass die Tabelle so hier steht); S5 stand bis 22.12. in Abschnitt 6.3 (Fassung `98dd8e6`). Dauer, Warteschlange, Wiederholungen und der Lauf mit Rückmeldung waren in der Anhangsliste genannt, im Text aber nirgends gebraucht; der Hinweis darauf ist gestrichen.

---

## Supplementary material

### S1 The arms and probes on one part (to Section 6.4)

*The wording of urgency.* The criterion written before the calls, for the wording as the cause of the departures: with the
costs of time explained, the cost of being late is stated as 0 in under 10 % of its fields, and the departures from both
fields of time fall by more than 10 points. nova-pro meets it (its departures fall by 15.8 and 21.8 points; its share of
zeros was under 10 % before). gemma3-27b's departures from the cost of being late fall by 59.3 points, but it still states
that cost as 0 in 22.9 % of its fields. For the six others the departures move by at most 15.4 points in either direction;
those from the cost of being late rise for four of them.

**Table S1.** The costs of time as stated, small rounds, pivot rule, three runs, with the question of Table 8 ("as before") and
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

*The costs of time taken out.* The worths are kept more often than with the costs of time in the question by three of the
eight, about as often (within 2 points) by one and less often by four.

**Table S2.** Valid answers that keep every worth, small rounds, pivot rule, three runs. Without costs of time an order states
only a worth, so own orders and worths kept are the same. Differences from the unrounded shares.

| model | worths kept with the costs of time in the question | own orders without them | difference, points |
|---|---|---|---|
| kimi-k2.5 | 165 of 214 (77.1 %) | 137 of 219 (62.6 %) | -14.5 |
| glm-5 | 96 of 221 (43.4 %) | 74 of 216 (34.3 %) | -9.2 |
| deepseek-v3.2 | 169 of 216 (78.2 %) | 173 of 222 (77.9 %) | -0.3 |
| qwen3-235b | 177 of 222 (79.7 %) | 128 of 222 (57.7 %) | -22.1 |
| nova-pro | 118 of 220 (53.6 %) | 136 of 222 (61.3 %) | +7.6 |
| mistral-large-3 | 114 of 222 (51.4 %) | 63 of 222 (28.4 %) | -23.0 |
| gpt-oss-120b | 97 of 222 (43.7 %) | 109 of 222 (49.1 %) | +5.4 |
| gemma3-27b | 152 of 222 (68.5 %) | 172 of 222 (77.5 %) | +9.0 |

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
differ). None of our ways switches reasoning off for them.

### S2 Two models run locally (to Section 6.4)

*Qwen4-35B-A3B.* Quantised as Q4_K_M. Under twice the payment it states the buyer's own orders in 185 of 220 valid answers
(84.1 %; median 100.0 % of the worth; haiku 207 of 222). It was not asked the other control texts, and how often it keeps the
given figures where they are not best is not counted. It is another model than qwen3-235b of the eight, in another version
and with other settings.

*gemma3-27b in two ways.* llama.cpp, CPU only, no system text, its own sampling settings, the same 74 buyers and questions,
three runs. Under the pivot rule the buyer's own orders are stated in 86 of 222 answers in the local run
and in 56 of 222 through the cloud API; the local count is higher both without and with a supplier's discount (34 against
24 and 52 against 32 of 111). With all buyers stating at once the market reaches 64.91 % of the optimum locally and 67.78 %
through the API (90 round-runs each; the difference, with each round counted once, is -2.87 points, -9.59 to +3.36 from
drawing the rounds again). The two ways differ in the quantised weights against whatever the platform serves, in the
sampling settings (the platform's are not reported), in the interface and in the day. The nearest of the eight to
Qwen4-35B-A3B on the small rounds is deepseek-v3.2 (195 of 221 against 133 of 216, 88.24 against 61.57 %). On the large rounds
the distance to kimi-k2.5 is 14.63 points, 12.59 in the run on the author's computer (one run against three, on other days).

### S3 The two parts crossed on one day (to Table 7)

*Cells and machines.* For the eight the four cells ran at the same time. On the rented machines each machine asked the two
cells of one system text; one machine was replaced during the series. In the cell with neither, two machines (a rented one
and the author's computer) differ by 1.40 points, so, read this way, the machine does not account for the falls of
Qwen4-35B-A3B in the cells with the system text.

*Against the earlier series.* The cells without the text repeat earlier series: paired by buyer, the cell with neither lies
within 7.73 points of the JSON-only column of Table 6 for each of the eight, and the cell with room to reason within 7.01
points of the room-to-reason column, below the 10 points we had allowed for other days. Between those days the order of the
eight holds (rank correlation 0.90 and 0.95). Within the day the rank correlation with the cell with neither is 0.69 with the
system text, 0.28 with room to reason and 0.48 with both.

**Table S3.** The crossed arm: own orders in points against the cell with neither, paired by buyer over the buyers valid in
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

*Predictions written before the calls.* If a system text and written reasoning carried the gap (in the log: "way of
calling"), at least five of the eight would rise by more than 20 points from the cell with neither to the cell with both, and
at least one would reach 90 %; for Qwen4-35B-A3B a change of more than 10 points. If the models carried it ("model"), none
would reach 90 % and their order would hold in every cell (rank correlation at least 0.8). The first prediction failed in both
parts for the eight and held for Qwen4-35B-A3B, downward; of the second, the part on 90 % held and the order did not.

### S4 Calls and cost of every series (to Section 4)

**Table S4.** The series whose answers are used in the article; "the eight" are the eight models called through the cloud API.
Costs of haiku, sonnet and opus are the list price that their tool reports for a call; it measures use and is not a bill. Costs of the eight are tokens times the platform's
price per token (flex tier), not compared with the bill. Rented
machines: machine hours times 0.1566 USD, disks not counted. Probes before a series are not counted. Printed by
`agents/kosten_artikel.py` in auction, which finds the same counts and sums in the raw answers for the 14 series
of the first account and the cloud platform (two calls of the crossed arm ended without an answer).

| series | models | calls | cost, USD |
|---|---|---|---|
| Large rounds: pivot, pay-as-bid (Table 2) | haiku, sonnet, opus | 3570 | 53.12 |
| Large rounds: list prices (Table 2) | haiku, sonnet, opus | 1785 | 29.24 |
| 16 large rounds, runs 2 and 3, three rules | haiku, sonnet, opus | 2214 | 28.53 |
| Small rounds: five texts (Table 8) | haiku, sonnet, opus | 3330 | 33.50 |
| Tool's text and guidelines replaced, in the other account (Section 6.4) | haiku, sonnet, opus | 1701 | 13.78 |
| Small rounds: pay-as-bid (Table 9) | haiku, sonnet, opus | 666 | 10.61 |
| Section 6.5.3: arms A to D | haiku, sonnet, opus | 2664 | 26.01 |
| Section 6.5.3: arms B and C in the other account | haiku, sonnet, opus | 444 | 9.15 |
| Small rounds: seven texts | the eight | 12432 | 4.55 |
| Large rounds: three rules (Table 2) | the eight | 42840 | 14.91 |
| Costs of time taken out | the eight | 5328 | 1.60 |
| Costs of time explained | the eight | 1776 | 0.60 |
| Room to reason | the eight | 3552 | 5.24 |
| Section 6.5.3: arms A to E | the eight | 8880 | 3.21 |
| System text and room to reason crossed | the eight | 14208 | 11.19 |
| Section 6.3: choose or state, large rounds | the eight | 42528 | 8.01 |
| Small and large rounds | gemini-hydrogen-low | 2303 | not reported (subscription) |
| Small rounds | gemini-neon-high | 387 | not reported (subscription) |
| Small rounds, a second tool | opus and sonnet at their low level | 222 | not reported (subscription) |
| Small rounds, author's computer | Qwen4-35B-A3B | 666 | own computer |
| Large rounds, author's computer: pivot | Qwen4-35B-A3B | 595 | own computer |
| Small rounds, author's computer: pivot | gemma3-27b | 222 | own computer |
| Large rounds, rented machines: three rules | Qwen4-35B-A3B | 1785 | about 1.5 |
| System text and room to reason crossed, rented machines | Qwen4-35B-A3B | 1776 | about 2.2 |
| **sum, list price** | | 16374 | 204.0 |
| **sum, the platform's price per token** | | 131544 | 49.3 |
| **sum, rented machines** | | 3561 | about 3.7 |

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
not shown to come from the rule rather than from keeping the figures given, as on the small rounds (Section 6.4). On the small rounds it stated its own orders under the pivot rule in 195 of 221 in
three runs; these are other rounds with more buyers, so the two
shares do not show a change of the model. With all buyers stating at once the market reaches 92.92 % (pivot), 90.82 %
(pay-as-bid) and 94.90 % (list prices) of the optimum over the 73, 75 and 73 round-runs with every answer valid
(pivot: 95 % interval 86.53 to 97.33 from drawing the rounds again); the eight reach 40.77 to 98.17 % under the pivot
rule (219 to 240 round-runs), and the queue at list prices with true figures (96.24 %, over all 80 rounds) lies inside
the pivot interval of Qwen4-35B-A3B. The distance to kimi-k2.5 is 14.63 points (12.59 in the run on the author's computer)
and no longer above the interval of gemma3-27b in two ways (4.50 to 22.07, the difference of one model on the small
rounds, Section 6.4); the reading there, that the way of calling does not account for all of the distance, is
supported on the small rounds only, and on the large rounds the counts do not separate it (`agents/abstand_qwen4.py`).

### S6 Choosing instead of stating (to Section 6.3)

*Procedure.* The 80 large rounds, the eight models through the cloud platform, three runs, 23 December. In each run the
orders of a round come one by one in one drawn sequence (the first three of the 200 of the queue in Section 6.3). An order meets the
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
> {"choice": \<number of the way, or "none">, "reason": "\<one sentence>"}

Arm S ends:

> You state the worth of the order and its cost of being late, once, if it takes longer than 43000 ms. A program then does this calculation for each way with the figures you state in place of the true ones, and takes the way that leaves the most, or none if no way leaves more than nothing. The buyer pays the price of that way. You may state the true figures or any others; the program cannot tell. Answer with one JSON object of exactly this shape and nothing else:
> {"value": \<whole number, at least 1>, "lateCost": \<whole number, at least 0: amount, once, if it takes longer than 43000 ms>, "reason": "\<one sentence>"}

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
