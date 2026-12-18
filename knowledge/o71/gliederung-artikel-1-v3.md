---
type: plan
title: "Gliederung Paper 1, dritte Fassung: die Pivot-Regel als notwendige, nicht hinreichende Bedingung, und ein Test für Agenten"
status: draft
updated: 2026-12-18
topic: O#71
---

# Gliederung Paper 1 (dritte Fassung, 18. Dezember)

Anlass: Einschätzung der Sitzung vom 18.12. (Story mittel, Experimente sorgfältig aber nicht als Versuchsplan angelegt,
Form zu lang); Nutzer: „ja“ auf den Vorschlag, eine Gliederung mit neuer Rahmung zu schreiben und an den Leser zu geben.
Grundlage: der Entwurf [entwurf-paper1.md](entwurf-paper1.md) (Stand `ce2480f`, Haupttext mit Tabellen rund 9 900
Wörter, `wc -w` von „Title“ bis vor „Declarations“), die [zweite Gliederung](gliederung-artikel-1.md), die Vorlage
[gegenpruefung-jaamas-paper1.md](gegenpruefung-jaamas-paper1.md) (A1 bis A22) und die Berichte von Harrysole
(`GEMINI_O71_20261216.md`, Antwort zu Nachtrag 1, Zwischenstand; `LLAMA_O71_20261217.md`, Nachtrag 1). Noch keine
Änderung am Entwurf. Englisch wie der Artikel, Anmerkungen deutsch.

## Was sich ändert und warum

Die zweite Gliederung trägt die Aussage: Unter der Pivot-Regel geben ein Agent, der die gegebenen Zahlen übernimmt,
und einer, der zur besten Meldung geht, dieselbe Meldung; welcher ankommt, ist gleich. Seit Versuch 62 gilt das nur für
die Modelle, die eines dieser beiden Verhalten zeigen. Acht Modelle über Bedrock weichen auch dort ab, wo die Wahrheit
eine beste Antwort ist, und ohne jede Zahlungsregel (A17 bis A20). Im Entwurf steht das als Grenze, und die Hauptaussage
wirkt verwässert.

Neue Rahmung: **Eine Regel, die die Wahrheit zur besten Antwort macht, ist für Sprachmodell-Agenten notwendig, aber
nicht hinreichend. Ob ein Agent ihr folgt, ist eine Eigenschaft des Agenten (Modell und Weg des Aufrufs), und die
Kontrollen sind ein Test, der es vor dem Einsatz zeigt.** Die zwölf Modelle tragen damit die Geschichte, statt sie zu
schwächen. Der Teil „wer zahlt für die Wahrheit“ (Fehlbetrag bei Mengenrabatt, Satz 2, Abrechnung zu Listenpreisen)
ist eine zweite Geschichte; er geht in Paper 2 zu Gebühr, Anteil und Threshold, im Paper 1 bleibt ein Absatz.

## Title (Vorschläge)

- *Truth Is a Best Answer, Not the Answer: Testing LLM Agents Under Payment Rules*
- *The Price of Asking* bleibt, Untertitel neu: *Which LLM Agents Follow an Incentive-Compatible Payment Rule, and How to Tell*

## Main statements (Vorschlag; jede nennt den Versuch, der sie misst, L#40)

1. Under the Clarke pivot, where the true figures are a best answer, the agents behave in three ways: they keep the given figures whatever the payment (haiku: own orders in 207 to 222 of 222 answers under all five control texts), they move to the best figures when the payment changes (opus: median 50.0 % and 200.0 % under the scaled payments; gemini-4-hydrogen-low: median 50.0 % and 200.0 %, one run), or they depart from the given figures also where these are best and where no payment is described (the eight models through Bedrock: own orders under the pivot rule in 52 to 133 of 214 to 222 valid answers, with no rule in 48 to 161 of 218 to 222). [Einheit: Antworten; Nenner: 222 je Modell und Text (Versuch 61, drei Läufe), 74 (gemini, ein Lauf), 214 bis 222 (Versuch 62, drei Läufe); Art: Befund; Vergleich: ungleich (gleiche 74 Käufer und Texte, aber verschiedene Wege des Aufrufs und Zahl der Läufe; die drei Verhalten sind Gruppen von Zählungen, je Modell genannt, keine Messung über Modelle)]
2. The first two behaviours give the true statement under the pivot rule (haiku 220, opus 222 of 222; gemini-4-hydrogen-low 74 of 74), so for them the outcome does not depend on which arrives; the third does not, and with all buyers of a round stating at once the pivot market reaches 40.77 to 98.17 % of the optimum, for six of the eight less than under pay-as-bid. [Einheit: Antworten, Anteil; Nenner: 222, 74, 80 Runden in drei Läufen; Art: Befund, Probe; Vergleich: ungleich (verschiedene Wege des Aufrufs; dass die Wahrheit beste Antwort ist, folgt aus Satz 1 und heißt Probe)]
3. The controls tell the behaviours apart with few calls: a scaled payment (best: about half or double the truth), a sentence that names the stated worth and changes nothing, and a question that describes no payment; at the solver the scaled statement is a best one for 73 and 74 of 74 buyers. [Einheit: Käufer; Nenner: 74; Art: Probe; Vergleich: keiner]
4. Which behaviour an agent shows is not a property of the model alone. Andere Lesart: it is a property of the model alone, and the way of calling does not matter. Probe: nicht getrennt bis zu den geplanten Läufen (unten, Versuchsplan); Hinweise: gemma3-27b through Bedrock (670 of 1785 under the pivot rule) and gemini-4-hydrogen-low of the same provider through its tool with thinking (595 of 595 in Table 1) differ also in size. Im Text: „the same model may behave differently when called differently“ nur, wenn der Versuchsplan es zeigt, sonst „we cannot yet say whether“. [Einheit: Antworten; Nenner: 1785 und 595; Art: Lesart; Vergleich: ungleich (Modell, Größe, Weg und Denken ändern sich zusammen)]
5. Under pay-as-bid and list prices the agents that follow the pivot rule also respond to the other rules (down under pay-as-bid for the four models of Table 1, up under list prices for sonnet and opus); most of the eight do not (A22). [Einheit: Antworten; Nenner: 595 je Modell (Tabelle 1), 1657 bis 1785 je Modell und Regel (Versuch 62); Art: Befund; Vergleich: ungleich (ein Lauf gegen drei, Mittel gegen Median, verschiedene Wege des Aufrufs)]
6. Misstatements of the four models of Table 1 cost up to 7.19 % of the surplus in one run under free and charged words, and none under the pivot rule (A10, A1). [Einheit: Anteil; Nenner: 80 Runden; Art: Befund; Vergleich: gleich (dieselben 80 Runden je Modell, ein Lauf)]

Die Zahlen zu gemini-4-hydrogen-low (Satz 1, 2, 4) stammen aus der `melden.json` von Harrysole (auction, Zweig
`harrysole-gemini-o71-20261216`, `agents/round62/gemini/hydrogen-low-fragen.json.gz`), von der ase-Sitzung aus den Zeilen
nachgezählt (`pivot` 74 von 74, `pivot-doppelt` Median 50.0 %, `pivot-halb` Median 200.0 %, `ohne-regel` 71 von 74);
ein Lauf, nicht aus den Rohantworten neu ausgewertet. Vor dem Text: mit `melden.py auswerten` aus `roh.tgz` nachrechnen.

## Abstract (Skizze, höchstens 200 Wörter, höchstens 5 Zahlen)

When AI agents buy computing work, a market allocates it by what they state it is worth. Mechanism design makes the
truth a best answer with the right payment; whether language-model agents then state it has to be measured. We give
twelve models a buyer's true orders and a payment rule in plain words and add controls: a payment scaled so that half
or double the truth is best, a sentence that changes nothing, and no payment at all. Three behaviours appear. Some
agents keep the given figures whatever the rule; some move to the best figures when the payment changes; and some
depart from the given figures even where they are best and where no payment is described. Under the Clarke pivot the
first two state the truth in every case; the third leaves the market at 41 to 98 % of the optimum, below pay-as-bid
for most of them. A rule that makes the truth a best answer is therefore necessary, not sufficient, and the controls
are a cheap test of which agents it can rely on. [Satz zu Weg des Aufrufs und Denken, je nach Versuchsplan.]

## Sections

| § | Section | Words | Content | Comes from / goes to |
|---|---|---|---|---|
| 1 | Introduction | 800 | compute shortage, agents state worth; elicitation by payment; the question; three behaviours; the test; contributions (3) | Intro of the draft, shorter; session-savings sentence stays |
| 2 | Related work | 600 | LLMs as bidders and negotiators; compute markets; elicitation and VCG; testing LLM agents (benchmarks of rationality) | draft §2 shortened; deficit literature to Paper 2 |
| 3 | Market and three rules | 900 | market with posted supply schedules; free, charged, pivotal; Proposition 1; one paragraph: under quantity discounts the pivot rule can run a deficit, clearing at list prices avoids it (Paper 2) | draft §3 and §4 merged; Proposition 2, Table 6 and §7 to Paper 2 |
| 4 | A test for agents | 600 | the control texts (scaled, shifted, inert, no rule), what each behaviour predicts, written before the calls; the solver checks (A4) | new; from draft §6.2 and §5 |
| 5 | Experimental design | 700 | rounds; models by way of calling (table: model, provider, way, system text, thinking, runs); questions; measures; checks | draft §5; models table new |
| 6 | Results | 2 200 | 6.1 three behaviours on the small rounds (Figure 1: per model own orders under pivot and no rule, median under twice the payment); 6.2 what separates them (costs of time taken out, system text, thinking, way of calling: the Versuchsplan); 6.3 at scale: the three rules on the 80 large rounds for all models (Table 1 extended), surplus; 6.4 runs and tokens, short | draft §6.1, 6.2, 6.5, 6.6, 6.7; §6.3 feedback and §6.4 queue/planner shortened or supplement |
| 7 | What a coordinator can rely on | 500 | what the pivot guarantee says and does not; test the agents that arrive; what the third behaviour costs | draft §8 |
| 8 | Limitations | 400 | one wording family, drawn rounds, one model per round, quantised local models, one run for some models | draft §9 |
| 9 | Conclusion | 200 | the finding and the test | draft §10 |

Total about 7 100 words plus at most 4 tables and Figure 1 (today about 9 900 with 6 tables).

**Paper 2:** who pays for truth (deficit, Proposition 2, pivot at list prices, A11 and A12, Table 6 of the draft), with
fee, share and Threshold (trials 53 to 55, 60).

## Versuchsplan für 6.2 (vor dem Text; was die Lesart 4 trennt)

| model | own tool, its system text | own tool, system text replaced | API or local, no system text |
|---|---|---|---|
| haiku, sonnet, opus | trials 61, 47 (thinking on) | Saturday 19.12., planned (`round63/lokal-b.sh`, thinking on) | Bedrock refused; agy with own agent possible (Harrysole, thinking level selectable) |
| gemini-4-hydrogen-low | Harrysole, done (thinking on) | agy with own agent (412 tokens), possible | – |
| Qwen | – | – | qwen3-235b Bedrock (trial 62, no thinking); Qwen4-35B-A3B local, set 1 released (no thinking) |
| gemma3-27b and the other seven | – | – | trial 62, 63 A |

Thinking is the second factor: on for the first two rows, off for most of the eight. Whether thinking can be turned off
in the CLI here and in agy, and on for some models in Bedrock, is ungeprüft. Before more models: fill the empty cells of
one row (Claude) and one column (no system text) and, if possible, thinking on and off for one model.

## Style rules

Each number once in the results and at most once more in abstract or conclusion; counts in tables and the figure, not
in paragraphs; the behaviours named by what was observed (keeps, moves, departs), not by a cause; no trial numbers or
script paths in the main text.

## Process

Main statements, abstract sketch and title to an independent reader before any text (L#40); the statements pass
`tools/vorlage-probe.py`; numbers with `tools/zahlenprobe.py`; the user decides title, the move of §7 to Paper 2 and the
Versuchsplan before the rewrite.
