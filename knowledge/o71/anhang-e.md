---
type: draft
title: "Anhang E des Artikels „The Price of Asking“: was das Teilen einer Sitzung spart (englisch)"
status: draft
updated: 2026-12-11
topic: O#71
---

# Anhang E: was das Teilen einer Sitzung spart, über Aufträge und über die Stufen eines Auftrags (Entwurf, 11. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt: `python3 agents/anhang_e.py <datei>` in auction (Zweig `boerse`, 7247560).

---

## Appendix E: what sharing a session saves (trials 31 and 56)

Both measurements use the models' own agent loop (the provider's command-line tool with the tools to read, edit and write files and to run the tests of the task) on three small tasks: a failing test in a small code base is repaired, and a report on the repair is written; a check accepts the result or not. Cost is counted by the tariff (list prices, a write to the cache at the price of the 5-minute cache), as fixed before the series, and where it says so at the price charged (the tool's own count; every session wrote to the cache for one hour, at twice the input price). "zusammen" and "getrennt" in the tables are the names of the two arms of trial 56 (together, apart).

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

---

## Prüfvermerk

- Erzeugt am 11.12. mit `agents/anhang_e.py` (auction 7247560). Das Skript rechnet nichts neu: Es liest `round31/mehrere.json` und `round56/verbund.json` und prüft vor dem Schreiben die Zahlen, die der Artikel nennt, gegen die Angaben im README der Versuche (im Skript eingetragen). Die Tabellen E.2 bis E.10 sind die Zeilen, die `agents/verbund.py` druckt und gegen das README von Versuch 56 prüft (50 Zeilen).
- Die Aussagen gingen vor dem Text an einen unabhängigen Leser ([Teil 13 und 14](gegenpruefung-jaamas-wer-zahlt.md)); geltend sind A151 bis A160. Die Tabellen E.7 bis E.10 halten fest, was er gefunden hat.
- „counted by hand from the raw results“ (266 von 270 Sitzungen lesen ihren Anfang aus einem Cache, den sie nicht schrieben): gezählt aus `usage.iterations` der Rohantworten (`agents/rohdaten/v56.tgz`), der Kontext der letzten Anfrage weniger alles, was die Sitzung selbst in den Cache schrieb; dafür gibt es kein Skript im Repository.
- Nicht geprüft: die Modellversionen; ob der Cache, aus dem die Sitzungen ihren Anfang lasen, von Sitzungen dieser Serie oder von früheren Aufrufen des Kontos stammt.
