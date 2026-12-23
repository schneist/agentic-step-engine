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

**Table S1.** The costs of time as stated, small rounds, pivot rule, three runs, with the question of Table 9 ("as before") and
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

### S3 The two parts crossed on one day (to Table 8)

*Cells and machines.* For the eight the four cells ran at the same time. On the rented machines each machine asked the two
cells of one system text; one machine was replaced during the series. In the cell with neither, two machines (a rented one
and the author's computer) differ by 1.40 points, so, read this way, the machine does not account for the falls of
Qwen4-35B-A3B in the cells with the system text.

*Against the earlier series.* The cells without the text repeat earlier series: paired by buyer, the cell with neither lies
within 7.73 points of the JSON-only column of Table 7 for each of the eight, and the cell with room to reason within 7.01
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
`agents/kosten_artikel.py` in auction, which finds the same counts and sums in the raw answers for the 16 series
of the first account and the cloud platform (two calls of the crossed arm ended without an answer).

| series | models | calls | cost, USD |
|---|---|---|---|
| Large rounds: pivot, pay-as-bid (Table 2) | haiku, sonnet, opus | 3570 | 53.12 |
| Large rounds: list prices (Table 2) | haiku, sonnet, opus | 1785 | 29.24 |
| 16 large rounds, runs 2 and 3, three rules | haiku, sonnet, opus | 2214 | 28.53 |
| Small rounds: five texts (Table 9) | haiku, sonnet, opus | 3330 | 33.50 |
| Tool's text and guidelines replaced, in the other account (Section 6.4) | haiku, sonnet, opus | 1701 | 13.78 |
| Without the tool's text and guidelines: controls, two rules on 16 large rounds, contracts (S8) | haiku, sonnet, opus | 3624 | 38.75 |
| Small rounds: pay-as-bid (Table 10) | haiku, sonnet, opus | 666 | 10.61 |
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
| Section 6.3: choose with room to reason | the eight | 21264 | 8.17 |
| Section 6.3: state with room to reason | the eight | 14176 | 12.25 |
| Small and large rounds | gemini-hydrogen-low | 2303 | not reported (subscription) |
| Small rounds | gemini-neon-high | 387 | not reported (subscription) |
| Small rounds, a second tool | opus and sonnet at their low level | 222 | not reported (subscription) |
| Small rounds, author's computer | Qwen4-35B-A3B | 666 | own computer |
| Large rounds, author's computer: pivot | Qwen4-35B-A3B | 595 | own computer |
| Small rounds, author's computer: pivot | gemma3-27b | 222 | own computer |
| Large rounds, rented machines: three rules | Qwen4-35B-A3B | 1785 | about 1.5 |
| System text and room to reason crossed, rented machines | Qwen4-35B-A3B | 1776 | about 2.2 |
| **sum, list price** | | 19998 | 242.7 |
| **sum, the platform's price per token** | | 166984 | 69.7 |
| **sum, rented machines** | | 3561 | about 3.7 |

*Which clearings were checked without the solver.* The scripts recompute each award in exact integers; for the clearings in
which all buyers of a round state at once we solved 23587 again on 23 December, from the raw answers, and checked each award with a
routine that does not call the solver (`agents/nachpruefung.py` in auction; no award failed, no surplus differed from the stored
one). They are from 10 rows of Table S4, 8 of them whole: for haiku, sonnet and opus the large rounds under the pivot rule, pay-as-bid and list prices (2 rows) and the
small rounds with five texts; for the eight the small rounds with seven texts, the large rounds under three rules, the costs of time
explained, room to reason and the crossed arm; and from the 2 rows of Section 6.5.3 with all arms, arms A to C and, for the eight, arm E. Not solved again are the clearings of the other
rows, arm D, the clearings in which one buyer states and the others are true, and those of our calculations (average amounts, worths or
costs of time alone, rounds with different models or with some buyers truthful). Since then the scripts of the series run this check on every clearing.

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

### S6 Choosing instead of stating, without and with room to reason (to Section 6.3)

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
nothing else:") becomes that of the arm with room to reason in Section 6.4:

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

**Table S13.** Arm T against arms R and S, runs 1 and 2 of each. Printed, with the next table and Table 6 of the article, by `agents/round72/auswertung72.py`.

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

### S8 haiku, sonnet and opus without their tool's text (to Sections 6.1, 6.4, 6.5.1 and 6.5.3)

In the arms without the texts, the tool's own system text and the guidelines of an organisation are replaced by an empty text; about 620 tokens that describe the environment stay. The questions are word for word those of the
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
| contracts, parts, charged as stated (C) | haiku | 16 of 74 | 9 of 74 | -9.46 (-20.90 to +1.33) | 35.0 | 30.6 |
| contracts, parts, charged as stated (C) | sonnet | 0 of 74 | 1 of 74 | +1.35 (+0.00 to +4.23) | 22.6 | 20.6 |
| contracts, parts, charged as stated (C) | opus | 2 of 71 | 1 of 74 | -1.41 (-4.41 to +0.00) | 33.3 | 34.6 |
| contracts, work out the figures (D) | haiku | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| contracts, work out the figures (D) | sonnet | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |
| contracts, work out the figures (D) | opus | 74 of 74 | 74 of 74 | +0.00 (+0.00 to +0.00) | 100.0 | 100.0 |

Not in the table: the pivot rule on the 16 large rounds, asked on 18 December, with 123 of 123 own orders for each of the three with and without the texts; Tables S20 and S21 include it.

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
| contracts, parts, charged as stated (C) | haiku | 77.73 (30) | 87.69 (30) |
| contracts, parts, charged as stated (C) | sonnet | 91.66 (30) | 89.83 (30) |
| contracts, parts, charged as stated (C) | opus | 99.16 (27) | 97.49 (30) |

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

**Table S22.** The contracts in parts: charged as stated less the pivot rule.

| contracts in parts: charged as stated less pivot (C less B), points (95 %) | with the texts, run 1 | without |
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

*Against what was written before the calls.* If the texts add nothing, the shares were to lie at most 10 points from the earlier ones; this holds for 24 of 27 pairs of model and question (with the two questions asked first, 29 of 33). Differences under twice and half the payment had been named as
possible for opus and sonnet; one came, for sonnet under twice the payment. Those of haiku under pay-as-bid and list prices had not been named.
