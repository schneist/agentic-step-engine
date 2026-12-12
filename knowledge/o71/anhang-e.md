---
type: draft
title: "Anhang E des Artikels „The Price of Asking“: was das Teilen einer Sitzung spart (englisch)"
status: draft
updated: 2026-12-11
topic: O#71
---

# Anhang E: was das Teilen einer Sitzung spart, über Aufträge und über die Stufen eines Auftrags (Entwurf, 11. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt: `python3 agents/anhang_e.py <datei>` in auction (Zweig `boerse`, ec71dcf).

---

## Appendix E: what sharing a session saves (trials 31, 56, 57 and 58)

Both measurements use the models' own agent loop (the provider's command-line tool with the tools to read, edit and write files and to run the tests of the task) on three small tasks: a failing test in a small code base is repaired, and a report on the repair is written; a check accepts the result or not. Cost is counted by the tariff (list prices, a write to the cache at the price of the 5-minute cache), as fixed before the series, and where it says so at the price charged (the tool's own count; every session wrote to the cache for one hour, at twice the input price). "zusammen" and "getrennt" in the tables are the names of the two arms of trial 56 (together, apart); trial 57 adds "fremd" (a control session whose report is on another task) and "bericht" (a report alone), trial 58 "daneben" (beside: the session of "zusammen" with the second project of "fremd" lying in its directory).

### E.1 Across orders: several orders in one session (trial 31)

A session does 2 or 4 orders one after another, each a copy of one of the three tasks; sonnet and opus, 20 sessions with 60 orders. The base of a session is the sum of the mean single runs of its orders, measured before with the same tasks, tools and models (90 single runs). A line through the complete sessions of 2 and of 4 orders (session = fixed part + orders × part per order) gives the fixed part.

**Table E.1.** Sessions of several orders against single runs.

| model | complete sessions of 2 orders, of 4 | cost of a session of 2 orders over two single runs | of 4 orders over four | fixed part a session, USD | each order, USD | one order by the line, USD | a single run measured before, USD | fixed part of one order by the line |
|---|---|---|---|---|---|---|---|---|
| sonnet | 5, 5 | 0.753 | 0.655 | 0.0227 | 0.0300 | 0.0526 | 0.0541 | 43 % |
| opus | 4, 5 | 0.767 | 0.656 | 0.0681 | 0.0737 | 0.1418 | 0.1376 | 48 % |

Not separated: the shared start of a session and the model learning the pattern of the tasks (the three tasks have the same goal text). The single runs were measured on another day.

### E.2 Across the stages of an order: repair and report in one session or in two (trial 56)

Arm "zusammen": one session repairs and reports. Arm "getrennt": a session with the repair as its goal, then a fresh session with the report as its goal in the work directory the first left; nothing else passes between them. The three tasks with haiku, sonnet and opus, 10 runs; the two arms of a pair (a task, a model, a run) start at the same moment: 270 sessions, 90 pairs started. Fixed before the series: for a model the two stages cost less together than apart (the README of the trial calls this an economy of scope) if the session with both stages costs less than the two in the pairs where both arms are accepted, by the exact sign test (two-sided, p < 0.05); its size is 1 less the ratio of the mean costs.

**Table E.2.** The 77 pairs where both arms are accepted, by model.

| bidder | pairs | `zusammen` cheaper | dearer | exact sign test, two-sided | `zusammen`, USD | `getrennt`, USD | ratio | saving |
|---|---|---|---|---|---|---|---|---|
| haiku | 29 | 29 | 0 | p = 3.7e-09 | 0.0052 | 0.0088 | 0.596 | 40.4 % |
| sonnet | 19 | 19 | 0 | p = 3.8e-06 | 0.0576 | 0.0903 | 0.638 | 36.2 % |
| opus | 29 | 29 | 0 | p = 3.7e-09 | 0.1316 | 0.2140 | 0.615 | 38.5 % |

**Table E.3.** By task and model.

| task | bidder | pairs | `zusammen`, USD | `getrennt`, USD | ratio |
|---|---|---|---|---|---|
| mahnung | haiku | 9 | 0.0054 | 0.0092 | 0.588 |
| mahnung | sonnet | 5 | 0.0580 | 0.0848 | 0.684 |
| mahnung | opus | 9 | 0.1263 | 0.2198 | 0.575 |
| lager | haiku | 10 | 0.0057 | 0.0099 | 0.574 |
| lager | sonnet | 9 | 0.0623 | 0.0977 | 0.638 |
| lager | opus | 10 | 0.1430 | 0.2237 | 0.639 |
| gruss | haiku | 10 | 0.0046 | 0.0072 | 0.635 |
| gruss | sonnet | 5 | 0.0486 | 0.0825 | 0.589 |
| gruss | opus | 10 | 0.1250 | 0.1991 | 0.628 |

**Table E.4.** The stages alone and together. The last two columns are arithmetic across the arms, not a measurement inside a session.

| bidder | repair alone, USD | report alone, USD | both in one session, USD | the report as a second stage (one session less the repair alone), USD | of the report alone |
|---|---|---|---|---|---|
| haiku | 0.0036 | 0.0052 | 0.0052 | 0.0016 | 31.7 % |
| sonnet | 0.0370 | 0.0533 | 0.0576 | 0.0205 | 38.6 % |
| opus | 0.0973 | 0.1167 | 0.1316 | 0.0344 | 29.4 % |

**Table E.5.** The difference by kind of token. A split, not a cause.

| bidder | difference `getrennt` less `zusammen`, USD | output | cache write | cache read | cache, both | input |
|---|---|---|---|---|---|---|
| haiku | 0.0035 | 30.5 % | 24.5 % | 44.9 % | 69.4 % | 0.0 % |
| sonnet | 0.0327 | 24.6 % | 47.8 % | 27.5 % | 75.3 % | 0.1 % |
| opus | 0.0824 | 26.3 % | 39.9 % | 33.8 % | 73.6 % | 0.1 % |

**Table E.6.** Acceptance and duration. The report sessions that were not accepted are an artifact of our harness (Table E.8), not a finding about reports; all sessions of a run ran side by side.

| bidder | `zusammen` accepted | repair session green | `getrennt` accepted (repair and report) | seconds `zusammen` | seconds `getrennt`, both sessions |
|---|---|---|---|---|---|
| haiku | 29 of 30 | 30 of 30 | 30 of 30 | 16.1 | 27.5 |
| sonnet | 30 of 30 | 30 of 30 | 19 of 30 | 15.6 | 23.3 |
| opus | 30 of 30 | 30 of 30 | 29 of 30 | 23.3 | 36.1 |

**Table E.7.** Counted after the series, at the request of an independent reader: the pairs at the price charged, and the run as the unit (the pairs of a run summed; pairs of one run share the same minutes and the provider's cache).

| bidder | pairs | `zusammen` cheaper at the price charged | exact sign test, two-sided | saving at the price charged | runs | runs with `zusammen` cheaper, by the tariff | at the price charged | exact sign test, two-sided |
|---|---|---|---|---|---|---|---|---|
| haiku | 29 | 28 | p = 1.1e-07 | 40.0 % | 10 | 10 | 10 | p = 0.0020 |
| sonnet | 19 | 19 | p = 3.8e-06 | 37.6 % | 9 | 9 | 9 | p = 0.0039 |
| opus | 29 | 29 | p = 3.7e-09 | 39.3 % | 10 | 10 | 10 | p = 0.0020 |

**Table E.8.** Calls the harness refused. Only the exact call of the tests was released; a call with a path, through the shell or with a second command after it was refused. The goal of the report session does not name the call. In every report session that was not accepted a call of the tests was refused.

| bidder | calls the harness refused, a session: `zusammen` | repair session | report session | sessions with a refused call | report sessions not accepted | of them with a refused call |
|---|---|---|---|---|---|---|
| haiku | 2.37 | 2.10 | 2.77 | 90 of 90 | 0 | 0 |
| sonnet | 1.83 | 0.37 | 2.47 | 68 of 90 | 11 | 11 |
| opus | 2.07 | 1.80 | 2.47 | 90 of 90 | 1 | 1 |

**Table E.9.** Run 1 against runs 2 to 10, and where the sessions wrote to the cache.

| bidder | all started pairs at the price charged, ratio: run 1 | runs 2 to 10 | all runs | tokens written to the cache | of them for one hour |
|---|---|---|---|---|---|
| haiku | 0.883 | 0.566 | 0.599 | 920866 | 920866 |
| sonnet | 0.650 | 0.609 | 0.613 | 666233 | 666233 |
| opus | 0.687 | 0.595 | 0.605 | 721771 | 721771 |

**Table E.10.** The fixed part of a session from Table E.1 beside the difference of Table E.5 (two days apart).

| bidder | fixed part of a session in trial 31, USD | difference `getrennt` less `zusammen` here, USD | the fixed part over the difference |
|---|---|---|---|
| sonnet | 0.0227 | 0.0327 | 69.4 % |
| opus | 0.0681 | 0.0824 | 82.7 % |

What trial 56 does not show. Whether the report gains from the repair that went before it in the same session: the fixed part of a session, which any two orders in a session share, is the larger part of the difference (Table E.10), and a control with the repair of one task and a report on another in one session was not run. How much of the saving is the harness: a refused call costs a turn, the arm with two sessions meets it twice, and there is no pair without a refused call. The size without a warm cache: all but 4 sessions read their opening part from a cache they had not written (counted by hand from the raw results), and in run 1, where the 4 are, the saving is smaller (Table E.9). Three small tasks of one kind, one harness, the same model in both sessions, one day.

### E.3 The order or only the session: a control session (trial 57)

Four arms for a task A and the task B after it in the rotation mahnung, lager, folge, so that a run holds repairs of the same three tasks and reports on the same three tasks in the arms "zusammen" and "fremd". "zusammen": one session repairs A and reports on A. "getrennt": a session repairs A, then a fresh session reports on A in the directory the first left. "fremd", the control: one session repairs A and reports on B, which lies in a directory of A's work directory, repaired by a reference repair (the one changed line in each failing file); the goal says that its build is green and that nothing in it is to be changed. "bericht": a fresh session reports on A as the reference repair leaves it. Haiku, sonnet and opus, 10 runs, the 12 arms of a model in a run started at the same moment: 450 sessions, 0 errors. The release of the harness is as in trial 56, but every goal ends with a sentence that names it; no call was refused. Fixed before the series: the unit is a run of a model, its three sessions "zusammen" against its three sessions "fremd", summed at the price charged and counted where all six are accepted; the stages of one order share more than a session if "zusammen" costs less in the runs by the exact sign test (two-sided, p < 0.05). Measured is a report on the project the session has just repaired against a report on another project; a report of another order on the same project would have the same advantage.

**Table E.11.** The reading: the session on one order against the control session, by run.

| bidder | runs counted | `zusammen` cheaper than `fremd` | dearer | exact sign test, two-sided | `zusammen`, USD a run | `fremd`, USD a run | ratio | saving | cheaper by the tariff | reading |
|---|---|---|---|---|---|---|---|---|---|---|
| haiku | 10 | 10 | 0 | p = 0.0020 | 0.0171 | 0.0198 | 0.861 | 13.9 % | 10 | more than a session is shared |
| sonnet | 10 | 10 | 0 | p = 0.0020 | 0.1982 | 0.2405 | 0.824 | 17.6 % | 10 | more than a session is shared |
| opus | 10 | 10 | 0 | p = 0.0020 | 0.4281 | 0.5243 | 0.816 | 18.4 % | 10 | more than a session is shared |

**Table E.12.** Session by session with the same repair. The report of the control session is on another task, of another size; the run, which holds every report once in each arm, is the unit of Table E.11.

| bidder | sessions with the same repair, `zusammen` cheaper than `fremd`: mahnung (`fremd` reports on lager) | lager (`fremd` reports on folge) | folge (`fremd` reports on mahnung) | all |
|---|---|---|---|---|
| haiku | 10 of 10 | 5 of 10 | 10 of 10 | 25 of 30 |
| sonnet | 10 of 10 | 9 of 10 | 10 of 10 | 29 of 30 |
| opus | 10 of 10 | 9 of 10 | 10 of 10 | 29 of 30 |

**Table E.13.** Trial 56 again with a harness that refused no call: one session against a repair session and a report session.

| bidder | pairs | `zusammen` cheaper than `getrennt` | dearer | exact sign test, two-sided | `zusammen`, USD | `getrennt`, USD | saving |
|---|---|---|---|---|---|---|---|
| haiku | 30 | 30 | 0 | p = 1.9e-09 | 0.0057 | 0.0097 | 41.2 % |
| sonnet | 30 | 30 | 0 | p = 1.9e-09 | 0.0661 | 0.1072 | 38.4 % |
| opus | 30 | 30 | 0 | p = 1.9e-09 | 0.1427 | 0.2475 | 42.4 % |

**Table E.14.** The control session against its two parts alone (the repair session of the task and the report alone on the other task).

| bidder | cases | `fremd` cheaper than its two parts alone | dearer | exact sign test, two-sided | `fremd`, USD | repair alone and report alone, USD | saving |
|---|---|---|---|---|---|---|---|
| haiku | 30 | 30 | 0 | p = 1.9e-09 | 0.0066 | 0.0101 | 34.6 % |
| sonnet | 30 | 30 | 0 | p = 1.9e-09 | 0.0802 | 0.1077 | 25.6 % |
| opus | 30 | 30 | 0 | p = 1.9e-09 | 0.1748 | 0.2495 | 29.9 % |

**Table E.15.** The saving of one session over two, split: what the control session saves over its parts as well, the control session less the session on one order, and the report after its own repair less the report alone. Arithmetic over the runs; the three parts sum to the saving.

| bidder | runs with all 15 sessions accepted | `getrennt` less `zusammen`, USD a run | of it: the control session saves as well | `fremd` less `zusammen` | the report after its own repair less the report alone |
|---|---|---|---|---|---|
| haiku | 10 | 0.0120 | 0.0105 (87.4 %) | 0.0027 (22.9 %) | -0.0012 (-10.3 %) |
| sonnet | 10 | 0.1234 | 0.0827 (67.0 %) | 0.0423 (34.3 %) | -0.0016 (-1.3 %) |
| opus | 10 | 0.3145 | 0.2240 (71.2 %) | 0.0963 (30.6 %) | -0.0058 (-1.8 %) |

**Table E.16.** The control session less the session on one order, by kind of token. A split, not a cause.

| bidder | `fremd` less `zusammen` at the price charged, USD a run | output | cache write (one hour) | cache read | input |
|---|---|---|---|---|---|
| haiku | 0.0027 | 0.0008 | 0.0006 | 0.0013 | 0.0000 |
| sonnet | 0.0423 | 0.0161 | 0.0131 | 0.0131 | 0.0000 |
| opus | 0.0963 | 0.0364 | 0.0320 | 0.0278 | 0.0000 |

**Table E.17.** Turns a session.

| bidder | turns a session, all started: `zusammen` | `fremd` | repair session | report session after it | `bericht` |
|---|---|---|---|---|---|
| haiku | 14.6 | 21.5 | 11.7 | 12.8 | 12.6 |
| sonnet | 14.6 | 20.7 | 11.4 | 10.8 | 10.7 |
| opus | 15.1 | 21.8 | 11.2 | 12.7 | 12.7 |

**Table E.18.** Acceptance, refused calls and writes to the cache.

| bidder | accepted: `zusammen` | repair session | `getrennt` | `fremd` | `bericht` | sessions with a refused call | tokens written to the cache | of them for one hour |
|---|---|---|---|---|---|---|---|---|
| haiku | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 0 of 150 | 1806446 | 1806446 |
| sonnet | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 0 of 150 | 1154988 | 1154988 |
| opus | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 30 of 30 | 0 of 150 | 1243177 | 1243177 |

**Table E.19.** Sessions that wrote their opening part to the cache themselves. The sessions of a run that start together do so when the cache is cold (haiku in runs 1 and 2, which ran three hours apart); the report session after a repair starts later and reads it, which moves the third part of Table E.15 for haiku.

| bidder | sessions that wrote more than 20000 tokens to the cache (their opening part) | in the runs | most written by any other session | the report after its own repair less the report alone, sum of those runs, USD | sum of the other runs, USD |
|---|---|---|---|---|---|
| haiku | 24 of 150 | 1, 2 | 13538 | -0.0233 | 0.0110 |
| sonnet | 0 of 150 | none | 12823 | 0.0000 | -0.0164 |
| opus | 0 of 150 | none | 14403 | 0.0000 | -0.0578 |

**Table E.20.** Duration, and run 1 against the later runs.

| bidder | seconds a session: `zusammen` | `getrennt`, both | `fremd` | `bericht` | ratio `zusammen` over `fremd`, all started: run 1 | later runs |
|---|---|---|---|---|---|---|
| haiku | 13.9 | 23.6 | 16.3 | 12.5 | 0.892 | 0.856 |
| sonnet | 13.8 | 21.1 | 18.1 | 10.2 | 0.832 | 0.823 |
| opus | 21.2 | 34.3 | 26.7 | 19.8 | 0.782 | 0.821 |

Counted after the series, at the request of an independent reader (Tables E.21 to E.24); the series, the arms and the reading are unchanged.

**Table E.21.** What a report adds to a repair session ("zusammen" or "fremd" less the repair session of "getrennt"), beside a report session alone.

| bidder | runs | a report added to a repair session, on the project just repaired (`zusammen` less the repair session), USD a run | on another project (`fremd` less the repair session) | a report session alone (`bericht`) | own, of alone | other, of alone | own, of other | output tokens a report: own | other | alone |
|---|---|---|---|---|---|---|---|---|---|---|
| haiku | 10 | 0.0022 | 0.0049 | 0.0154 | 14.2 % | 32.0 % | 0.444 | 1309 | 1846 | 2813 |
| haiku, the runs without a cold start | 8 | 0.0019 | 0.0047 | 0.0132 | 14.3 % | 35.6 % | 0.402 | 1230 | 1790 | 2808 |
| sonnet | 10 | 0.0296 | 0.0720 | 0.1546 | 19.2 % | 46.5 % | 0.412 | 732 | 1269 | 1423 |
| opus | 10 | 0.0784 | 0.1747 | 0.3987 | 19.7 % | 43.8 % | 0.449 | 1005 | 1611 | 2187 |

**Table E.22.** The saving against two sessions that share nothing (the repair session and the report alone), split in two parts that sum to it: what the control session saves as well, and the control session less the session on one order. The share of the second part is given for the runs with the least and the most.

| bidder | runs | repair session and `bericht` less `zusammen`, USD a run | of the two | of it: the control session saves as well | `fremd` less `zusammen` | that share in a run, least | most | pairs with `zusammen` cheaper than the repair session and `bericht` |
|---|---|---|---|---|---|---|---|---|
| haiku | 10 | 0.0132 | 43.6 % | 0.0105 (79.2 %) | 0.0027 (20.8 %) | 8.8 % | 33.6 % | 30 of 30 |
| haiku, the runs without a cold start | 8 | 0.0113 | 43.5 % | 0.0085 (75.1 %) | 0.0028 (24.9 %) | 18.7 % | 33.6 % | 24 of 24 |
| sonnet | 10 | 0.1250 | 38.7 % | 0.0827 (66.1 %) | 0.0423 (33.9 %) | 25.6 % | 51.8 % | 30 of 30 |
| opus | 10 | 0.3203 | 42.8 % | 0.2240 (69.9 %) | 0.0963 (30.1 %) | 21.0 % | 39.2 % | 30 of 30 |

**Table E.23.** The runs in which sessions wrote their opening part themselves against the others. The threshold of 20000 tokens was chosen after the series.

| bidder | runs with a session that wrote its opening part | `zusammen` less than `fremd` there | USD a run | the other runs | `zusammen` less than `fremd` there | USD a run |
|---|---|---|---|---|---|---|
| haiku | 2 | 8.5 % | 0.0025 | 8 | 16.1 % | 0.0028 |
| sonnet | 0 | none | none | 10 | 17.6 % | 0.0423 |
| opus | 0 | none | none | 10 | 18.4 % | 0.0963 |

**Table E.24.** By repair: the turns and streams the control session takes more, beside the number of files its second project has under src/ and test/ and one call of its tests. The streams are a field of the tool's result that we read as requests to the model.

| bidder | repair of | `fremd` reports on | files under its src/ and test/, and one call of its tests | turns, `fremd` less `zusammen` | streams of the model (main_stream_count) | USD a session |
|---|---|---|---|---|---|---|
| haiku | mahnung | lager | 11 | 11.0 | 2.2 | 0.0018 |
| haiku | lager | folge | 5 | 2.7 | 1.5 | 0.0001 |
| haiku | folge | mahnung | 7 | 7.1 | 1.0 | 0.0009 |
| sonnet | mahnung | lager | 11 | 10.7 | 1.4 | 0.0217 |
| sonnet | lager | folge | 5 | 1.0 | 3.2 | 0.0089 |
| sonnet | folge | mahnung | 7 | 6.8 | 0.4 | 0.0117 |
| opus | mahnung | lager | 11 | 10.5 | 0.8 | 0.0384 |
| opus | lager | folge | 5 | 3.2 | 3.7 | 0.0351 |
| opus | folge | mahnung | 7 | 6.3 | 0.6 | 0.0228 |

What trial 57 does not show. Whether the advantage belongs to the order or to the project: a report of another order on the project just repaired was not run. The size elsewhere: the report asks for exactly the files the repair reads, the files are a few lines long, and each task is paired with one other task only, so the 10 runs repeat 3 pairs of tasks. The size with a cold cache: the percentages are percentages with a warm cache (Table E.23), and for sonnet and opus the cache was warm from sessions outside the series. Whether the two arms write the same reports: the reports were checked by keyword and number of lines and were not kept. The second project lies in a directory of the first, and what the directory itself costs (longer paths, a larger listing, two more sentences in the goal) counts against the control session; trial 58 (E.4) measures it. The other project is of the same kind, not another kind of work. Three small tasks, one harness, the same model in every session, one day.

### E.4 The second project being there, or the report being on it (trial 58)

The control session of trial 57 differs from the session on one order in two things: a second project lies in its directory, and its report is on that project. A third arm parts them. "daneben": one session repairs A and reports on A, while B lies repaired in a directory of A's work directory exactly as in "fremd"; its goal is the goal of "zusammen" with the sentence of "fremd" on the second project, and the test calls of both projects are released. So "daneben" and "fremd" differ in the project the report is on, "daneben" and "zusammen" in the second project being there (the directory, one sentence, one more released call). Haiku, sonnet and opus, 3 runs, the 9 sessions of a model in a run started at the same moment: 81 sessions, 0 errors, on the day after trial 57. Fixed before the series: the unit is a run of a model, its three sessions of an arm summed at the price charged and counted where all nine are accepted; the units of the three models are read together by two exact sign tests (two-sided, p < 0.05, which 9 units reach only at 8 or 9 of 9).

**Table E.25.** The reading: the 9 runs of the three models together.

| units (runs of a bidder with all 9 sessions accepted) | `daneben` dearer than `zusammen` | cheaper | exact sign test, two-sided | reading | `fremd` dearer than `daneben` | cheaper | exact sign test, two-sided | reading |
|---|---|---|---|---|---|---|---|---|
| 9 | 5 | 4 | p = 1.0000 | none shown | 9 | 0 | p = 0.0039 | reporting on the other project costs beyond its presence |

**Table E.26.** By model: the control session less the session on one order, split into what the second project being there adds and what the report being on it adds. Arithmetic over 3 runs; the two parts sum to the difference, and a part can be negative or more than the whole.

| bidder | runs counted | `zusammen`, USD a run | `daneben` | `fremd` | `fremd` less `zusammen` | of it: `daneben` less `zusammen` | `fremd` less `daneben` | runs with `daneben` dearer than `zusammen` | runs with `fremd` dearer than `daneben` |
|---|---|---|---|---|---|---|---|---|---|
| haiku | 3 | 0.0145 | 0.0154 | 0.0179 | 0.0034 | 0.0009 (25.7 %) | 0.0025 (74.3 %) | 3 of 3 | 3 of 3 |
| sonnet | 3 | 0.2006 | 0.1968 | 0.2401 | 0.0395 | -0.0038 (-9.6 %) | 0.0433 (109.6 %) | 1 of 3 | 3 of 3 |
| opus | 3 | 0.4367 | 0.4165 | 0.5154 | 0.0787 | -0.0203 (-25.7 %) | 0.0990 (125.7 %) | 1 of 3 | 3 of 3 |

**Table E.27.** Beside the reading: the session on one order against the control session in these runs and in trial 57.

| bidder | runs counted | runs with `fremd` dearer than `zusammen` | `zusammen` less than `fremd` | trial 57, the day before: runs | `zusammen` less than `fremd` |
|---|---|---|---|---|---|
| haiku | 3 | 3 of 3 | 19.0 % | 10 of 10 | 13.9 % |
| sonnet | 3 | 3 of 3 | 16.4 % | 10 of 10 | 17.6 % |
| opus | 3 | 3 of 3 | 15.3 % | 10 of 10 | 18.4 % |

**Table E.28.** Acceptance, refused calls, writes to the cache, turns and streams a session.

| bidder | accepted: `zusammen` | `daneben` | `fremd` | sessions with a refused call | sessions that wrote more than 20000 tokens to the cache | turns a session: `zusammen` | `daneben` | `fremd` | streams (main_stream_count): `zusammen` | `daneben` | `fremd` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| haiku | 9 of 9 | 9 of 9 | 9 of 9 | 0 of 27 | 0 of 27 | 14.4 | 15.1 | 21.7 | 6.00 | 5.89 | 7.33 |
| sonnet | 9 of 9 | 9 of 9 | 9 of 9 | 0 of 27 | 0 of 27 | 14.9 | 14.4 | 20.8 | 6.11 | 6.00 | 7.56 |
| opus | 9 of 9 | 9 of 9 | 9 of 9 | 0 of 27 | 0 of 27 | 15.2 | 14.8 | 21.3 | 5.78 | 5.89 | 7.67 |

**Table E.29.** Sessions and cost.

| sessions with a result | errors set aside | USD by the CLI's count |
|---|---|---|
| 81 | 0 | 6.16 |

Counted after the series, at the request of an independent reader (Tables E.30 to E.32); the series, the arms and the reading are unchanged.

**Table E.30.** The 9 runs one by one.

| bidder | run | `daneben` less `zusammen`, USD | of `zusammen` | `fremd` less `daneben`, USD | of `daneben` |
|---|---|---|---|---|---|
| haiku | 1 | 0.001107 | +7.79 % | 0.001773 | +11.58 % |
| haiku | 2 | 0.000020 | +0.14 % | 0.003320 | +22.58 % |
| haiku | 3 | 0.001501 | +10.24 % | 0.002517 | +15.58 % |
| sonnet | 1 | -0.005722 | -2.74 % | 0.051623 | +25.44 % |
| sonnet | 2 | -0.007799 | -3.91 % | 0.035970 | +18.79 % |
| sonnet | 3 | 0.002135 | +1.10 % | 0.042246 | +21.56 % |
| opus | 1 | -0.020059 | -4.44 % | 0.123517 | +28.59 % |
| opus | 2 | -0.041361 | -9.20 % | 0.054620 | +13.37 % |
| opus | 3 | 0.000619 | +0.15 % | 0.118850 | +29.07 % |

**Table E.31.** By model: the three runs summed, single sessions with the same repair, turns (not calls of the model; those are the streams of Table E.28), and the length of the goals.

| bidder | the 3 runs summed: `daneben` against `zusammen` | sessions of the same repair with `daneben` dearer than `zusammen` | with `fremd` dearer than `daneben` | turns a session, `daneben` less `zusammen` | `fremd` less `daneben` | characters of the goal for the first task: `zusammen` | `daneben` | `fremd` |
|---|---|---|---|---|---|---|---|---|
| haiku | +6.0 % | 7 of 9 | 6 of 9 | +0.67 | +6.56 | 591 | 720 | 781 |
| sonnet | -1.9 % | 3 of 9 | 9 of 9 | -0.44 | +6.33 | 591 | 720 | 781 |
| opus | -4.6 % | 1 of 9 | 8 of 9 | -0.44 | +6.56 | 591 | 720 | 781 |

**Table E.32.** A head start from the probe. A probe of one session a model ran the goal of "daneben" on mahnung and ended 18 s before the series began. In run 1 every session wrote more to the cache than the same session in runs 2 and 3, except the three with the probe's goal; we conjecture that they found the block with their goal in the cache. The last four columns add the gap back: no sign turns.

| bidder | tokens written to the cache less output, run 1 less the mean of runs 2 and 3: the session of the probe's goal (`daneben`, mahnung) | the 8 other sessions of the bidder, mean | least | most | gap, tokens | gap at the price charged for a write less a read, USD | run 1, `daneben` less `zusammen`, USD | with the gap added | run 1, `fremd` less `daneben`, USD | with the gap taken off |
|---|---|---|---|---|---|---|---|---|---|---|
| haiku | +134.0 | +915.6 | +664.0 | +1130.0 | 781.6 | 0.000148 | 0.001107 | 0.001255 | 0.001773 | 0.001625 |
| sonnet | +46.0 | +872.8 | +441.5 | +1434.5 | 826.8 | 0.003224 | -0.005722 | -0.002497 | 0.051623 | 0.048398 |
| opus | -47.5 | +896.0 | +527.5 | +1393.0 | 943.5 | 0.007359 | -0.020059 | -0.012699 | 0.123517 | 0.116157 |

What trial 58 does not show. That the second project being there costs nothing: with 9 units a cost would have shown only if it pointed one way in 8, and a small one, or one for a single model, is not excluded. For haiku the session with the second project beside it is the dearer one in 3 of 3 runs, for sonnet and opus in 1 of 3 (Tables E.26, E.30 and E.31); 3 runs a model cannot test that, and it stands as a count, not as a finding. The shares of Table E.26: the part of the report has its sign in every run, the part of the second project being there has no steady sign. "Being there" is the directory, one sentence in the goal and one more released call together, for a project the goal calls green and not to be changed; by their closing words 22 of the 27 sessions did not run its tests, 2 ran them (haiku) and 3 do not say (read by hand). What "the report is on the other project" holds: files the session has not read for the repair and a second call of tests; the trial does not part another project from files not read yet. Every session found its opening part in the cache, and in run 1 one session a model found more (Table E.32). Otherwise the limits of trial 57 hold.

---

## Prüfvermerk

- Erzeugt am 11.12. mit `agents/anhang_e.py` (auction 7247560). Das Skript rechnet nichts neu: Es liest `round31/mehrere.json` und `round56/verbund.json` und prüft vor dem Schreiben die Zahlen, die der Artikel nennt, gegen die Angaben im README der Versuche (im Skript eingetragen). Die Tabellen E.2 bis E.10 sind die Zeilen, die `agents/verbund.py` druckt und gegen das README von Versuch 56 prüft (50 Zeilen).
- Die Aussagen gingen vor dem Text an einen unabhängigen Leser ([Teil 13 und 14](gegenpruefung-jaamas-wer-zahlt.md)); geltend sind A151 bis A160. Die Tabellen E.7 bis E.10 halten fest, was er gefunden hat.
- „counted by hand from the raw results“ (266 von 270 Sitzungen lesen ihren Anfang aus einem Cache, den sie nicht schrieben): gezählt aus `usage.iterations` der Rohantworten (`agents/rohdaten/v56.tgz`), der Kontext der letzten Anfrage weniger alles, was die Sitzung selbst in den Cache schrieb; dafür gibt es kein Skript im Repository.
- Nicht geprüft: die Modellversionen; ob der Cache, aus dem die Sitzungen ihren Anfang lasen, von Sitzungen dieser Serie oder von früheren Aufrufen des Kontos stammt.
- Versuch 57 (11.12., auction 9c14231): Abschnitt E.3 mit den Tabellen E.11 bis E.24 ist neu; der Kopf nennt jetzt 9c14231, die Zeile oben „Erzeugt am 11.12. … (auction 7247560)“ beschreibt den Stand davor. Die Tabellen sind die Zeilen, die `agents/verbund57.py` druckt und gegen das README von Versuch 57 prüft (81 Zeilen mit der Summe); das Skript des Anhangs liest `round57/verbund57.json` und prüft 10 von 10 Läufen und 13.9, 17.6 und 18.4 % gegen die Angabe im README. Zweiter Weg: `round57/zweiter_weg.py` aus `total_cost_usd` allein, und die Skripte des unabhängigen Lesers. Die Aussagen gingen vor dem Text an den Leser ([Teil 15 und 16](gegenpruefung-jaamas-wer-zahlt.md)); geltend sind A172 bis A184; die Tabellen E.21 bis E.24 halten fest, was er gefunden hat. Die Überschrift von E.3 („The order or only the session“) ist die Frage vor der Serie; gemessen ist das eben reparierte Projekt, nicht der Auftrag (A179).
- Nicht geprüft zu Versuch 57: ob `main_stream_count` die Anfragen ans Modell zählt (Vermutung); was die Berichte der zwei Arme unterscheidet (nicht aufbewahrt); von welchen Sitzungen der warme Cache bei sonnet und opus stammt.
- Versuch 58 (12.12., auction ec71dcf): Abschnitt E.4 mit den Tabellen E.25 bis E.32 ist neu; der Kopf nennt jetzt ec71dcf. Die Tabellen sind die Zeilen, die `agents/verbund58.py` druckt und gegen das README von Versuch 58 prüft (42 Zeilen); das Skript des Anhangs liest `round58/verbund58.json` und prüft 9 Läufe, 5 gegen 4, 9 von 9 und die zwei Teile je Modell gegen die Angabe im README. Zweiter Weg: `round58/zweiter_weg.py` aus `total_cost_usd` allein, und die Skripte des unabhängigen Lesers ([Teil 17 und 18](gegenpruefung-jaamas-wer-zahlt.md)); geltend sind A195 bis A204. Die Tabellen E.30 bis E.32 halten fest, was der Leser gefunden hat (die Läufe einzeln, das Muster je Modell, der Vorsprung aus der Probe). Im Satz zu Versuch 57 heißt es jetzt „trial 58 (E.4) measures it“ statt „a control with an empty directory was not run“. Die Zählung der Schlussworte (22, 2 und 3 von 27) ist von Hand gelesen, kein Skript druckt sie.
