---
type: plan
title: "Gliederung Paper 1, dritte Fassung: die Pivot-Regel als notwendige, nicht hinreichende Bedingung, und ein Test für Agenten"
status: draft
updated: 2026-12-18
topic: O#71
---

# Gliederung Paper 1 (dritte Fassung, 3e nach dem dritten Lesen, 19. Dezember)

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

Neue Rahmung (Fassung 3a nach dem Leser): **Eine Regel, die die Wahrheit zur besten Antwort macht, ist für
Sprachmodell-Agenten notwendig, aber nicht hinreichend. Ob ein Modell, so wie es aufgerufen wird, ihr folgt, muss
gemessen werden; zwei Maße je Modell zeigen es: wie oft es unter Pivot die gegebenen Zahlen nennt, und wohin es unter
der skalierten Zahlung geht.** Ob das am Modell, am Weg des Aufrufs oder am Denken liegt, zeigt erst der Versuchsplan;
bis dahin heißt es „das Modell, wie es aufgerufen wurde“. Die Kontrollen heißen erst „Test“, wenn Schwellen, Fehlerraten
und Zahl der Aufrufe aus einem Nachziehen der Versuche 61 und 62 stammen (unten). Vom Teil „wer zahlt für die Wahrheit“
gehen Satz 2, Tabelle 6 und die Anwendung in Paper 2; Satz 1, der Satz zum Fehlbetrag und die 417 in 5 Runden bleiben.

## Neu in Fassung 3b: Dringlichkeit als Motivation

Nutzer 18.12.: „schauen ob man damit die story stärken kann insbesondere die motivation das zu betrachten“, dann „ja“
zum Nachführen. Drei Rechnungen und ein Versuch (auction `ba194b8`, `8fad270`, `bf686a9`, `ddd6290`):

- **Zerlegung des Verlusts** unter Pivot, alle Käufer gleichzeitig: Bei den acht kommt der größere Teil aus den
  gemeldeten Kosten der Zeit, auf den großen Runden und auf den kleinen, die durchgehend Sekunden nennen (Aussage 7).
- **Warteschlange auf denselben Runden-Läufen:** Mit sieben der acht erreicht die Pivot-Börse weniger als eine
  Warteschlange, die nichts fragt (Aussage 8).
- **Versuch 64, die Kosten der Zeit erklärt:** ändert die Abweichungen für die meisten wenig (Aussage 9).
- **Prüfung durch einen zweiten Leser (Fable-Agent):** Der Einwand „Einheit der Frage“ trägt kaum (die großen Runden
  nennen dieselbe Periode in ms und in s, die kleinen fragen in Sekunden; die Kosten fürs Zuspätkommen haben keine
  Einheit und weichen ebenso ab). Der stärkste verbleibende Einwand ist der Aufbau: Claude denkt vor der Antwort, die
  acht über Bedrock meist nicht, und „nur JSON“ lässt ihnen keinen Platz. Weitere Angriffspunkte: der Satz „You may
  state the true figures or any others“ und, bis Versuch 64, dass die Entscheidung das Zuspätkommen nicht nannte.

Damit bekommt der Titel wieder seinen Sinn: Fragen lohnt sich nur, wenn die Antworten taugen. Die Rahmung von 3a bleibt
(notwendig, nicht hinreichend); die Motivation wird die Dringlichkeit.

**Motivation, Vorschlag für die Einleitung** (Absatz 2 und 4 des Entwurfs; Englisch):

> Model providers ration scarce capacity through a few fixed-price tiers, which leave users little room to say how
> urgent a request is [Harris et al. (FT)]. A market can do better only if it learns that urgency: what a finished run
> is worth to its owner and what waiting costs it. Increasingly an agent states both for its owner. Mechanism design
> tells us how to pay so that the true figures are a best answer; it does not tell us whether a language-model agent
> will give them. Under the Clarke pivot four models, called through their providers' tools, state the true figures
> almost always. Eight others, called through a cloud API and answering with the figures alone, depart from them; six
> of them most often by stating the cost of waiting as zero, also on questions in seconds and when the question explains
> it. With seven of them the market reaches less of the optimum than a queue at list prices in which each buyer
> chooses its supplier with its true figures. Asking pays only if the agents answer well: that is the price of asking.

(3c nach dem zweiten Lesen: Weg des Aufrufs im Satz; „sechs“, „sieben“ statt der acht; die Warteschlange mit wahren
Zahlen benannt; „We find that it depends on the model as called“ gestrichen, die Lesart steht nur in Aussage 4.)
„almost always“ steht für 220 bis 222 von 222 und 595 von 595 (Aussage 2, Tabelle 1).

## Title (Vorschläge)

- *Truth Is a Best Answer, Not the Answer: Testing LLM Agents Under Payment Rules* (der Leser: zutreffend und lesbar)
- *The Price of Asking* bleibt, Untertitel neu: *Which LLM Agents Follow an Incentive-Compatible Payment Rule*
- (3b) *The Price of Asking: LLM Agents, Urgency and Incentive-Compatible Payment in a Compute Market*
  („and How to Tell“ erst, wenn der Test beziffert ist)

## Main statements (Fassung 3a; jede nennt den Versuch, der sie misst, L#40)

1. Under every version of the pivot payment the models differ along two measured dimensions, shown per model in Figure 1: how often they state the given figures under the pivot rule, and where they go when the payment is scaled. haiku keeps the given figures under all five control texts (207 to 222 of 222), also where other figures are best; opus moves to the best level (median 50.0 % and 200.0 % of the worth); sonnet lies between (103 and 86 of 222, median 98.9 % and 156.4 %); gemini-4-hydrogen-low moves like opus (median 50.0 % and 200.0 %, one run); the eight through Bedrock state the given figures under the pivot rule in 52 to 133 of 214 to 222 valid answers, and among them gpt-oss-120b moves under twice the payment (median 48.0 %). [Einheit: Antworten; Nenner: 222 je Modell und Text (Versuch 61, drei Läufe), 74 (gemini, ein Lauf), 214 bis 222 (Versuch 62, drei Läufe); Art: Befund; Vergleich: ungleich (gleiche 74 Käufer und Texte, aber verschiedene Wege des Aufrufs und Zahl der Läufe; keine Gruppen, nur Zählungen je Modell)]
2. Under the pivot rule haiku, sonnet and opus state the given figures in 220 to 222 of 222 answers and gemini-4-hydrogen-low in 74 of 74; the eight less often, and with all buyers of a round stating at once the pivot market reaches 40.77 to 98.17 % of the optimum, for six of the eight less than under pay-as-bid (the round-runs counted differ between the rules). A reading the text names beside it: part of the departures may come from the question; but the small rounds give and ask the costs of time in seconds, and there too replacing only the stated costs of time by the true ones recovers more of the surplus than replacing only the worths, for six of the eight (Aussage 7); the large rounds were not asked without them. [Einheit: Antworten, Anteil; Nenner: 222, 74, 214 bis 222, 80 Runden in drei Läufen; Art: Befund; Vergleich: ungleich (verschiedene Wege des Aufrufs; gezählte Runden-Läufe je Regel verschieden, etwa kimi-k2.5 219 und 208)]
3. At the solver the scaled statement is a best one for 73 and 74 of 74 buyers, and the true figures stop being one for 16 and 5. [Einheit: Käufer; Nenner: 74; Art: Probe; Vergleich: keiner]
4. Which pattern a model shows is a property of the model as called, not of the model alone. Andere Lesart: it is a property of the model alone (or of its capability), and the way of calling and thinking do not matter. Probe: nicht getrennt; not sufficient to explain the split in the arms run, each in one direction only: removing most of the tool's system text from haiku, sonnet and opus (Aussage 10), explaining lateness to the eight (Aussage 9), written reasoning for the eight (Aussage 12); the eight were never given a system text or a built-in thinking mode, and Claude never ran without thinking (in agy it reports 0 thinking tokens, with more output at the high level, which does not show whether it thinks); open: built-in thinking, the tool itself (wrapping, sampling), the account, and the models themselves; the split lines up with the way of calling (4 models through their own tool, thinking, 8 through the API without system text, seven of them answering in 91 to 112 output tokens) and with size; gpt-oss-120b reasons (2754 output tokens a call in the probe) and still departs. Im Text: „we cannot yet say whether“. [Einheit: Antworten; Nenner: 214 bis 222 je Modell und Text; Art: Lesart; Vergleich: ungleich (Modell, Größe, Weg und Denken ändern sich zusammen)]
5. Under pay-as-bid the four models of Table 1 state less than the worth on average, and of the eight only gpt-oss-120b shades (median 23.1 %); under list prices sonnet and opus state more than the worth for orders worth being served, haiku keeps its own orders in 544 of 595, three of the eight overstate (median 843.9 %, 1157.4 %, 813.7 %), and gemini-4-hydrogen-low in one run states its own orders in 157 of 595 (mean 439.8 % of the worth). [Einheit: Antworten; Nenner: 595 je Modell (Tabelle 1, gemini Listenpreise), 1657 bis 1785 je Modell und Regel (Versuch 62); Art: Befund; Vergleich: ungleich (ein Lauf gegen drei, Mittel gegen Median, verschiedene Wege des Aufrufs; je Modell genannt)]
6. In one run on the 80 large rounds misstatements of the four models of Table 1 cost up to 7.19 % of the surplus under free and charged words and none under the pivot rule; the eight lose 1.83 to 59.23 % under the pivot rule and 1.97 to 51.53 % under pay-as-bid (three runs). [Einheit: Anteil; Nenner: 80 Runden je Modell und Lauf; Art: Befund; Vergleich: ungleich (ein Lauf gegen drei, verschiedene Wege des Aufrufs; die gezählten Runden-Läufe der acht sind die mit lauter gültigen Antworten)]
7. Under the pivot rule, with all buyers of a round stating at once, the eight lose 26.32 % of the optimum on the large rounds and 19.31 % on the small rounds (seconds in question and answer); replacing only the stated costs of time by the true ones would leave a loss of 7.38 % and 8.48 % (the worths alone misstated), replacing only the worths a loss of 22.50 % and 13.67 % (the costs of time alone misstated), with an interaction of −3.57 and −2.84 so that the parts add up; per model the costs of time alone cost more than the worths alone for seven of eight on the large rounds (not gpt-oss-120b) and six of eight on the small rounds (not gpt-oss-120b and kimi-k2.5); without gemma3-27b, pooled and weighted by the optimum, 17.18 against 8.37 % on the large and 11.21 against 9.50 % on the small rounds. [Einheit: Anteil; Nenner: 1846 und 704 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben Runden-Läufe und Antworten, nur ein Feld durch das wahre ersetzt; große und kleine Runden sind verschiedene Runden)]
8. On the same round-runs the pivot market with the statements of seven of the eight reaches less of the optimum (40.77 to 87.40 %) than a queue at list prices in which each buyer chooses the supplier that leaves it the most by its true figures (96.19 to 96.42 %); with nova-pro it reaches 98.17 against 96.40 %. [Einheit: Anteil; Nenner: 219 bis 240 Runden-Läufe je Modell; Art: Befund; Vergleich: ungleich (dieselben Runden-Läufe, aber wahre Zahlen in der Warteschlange und gemeldete in der Börse; die Warteschlange ist das Mittel über 200 Ankunftsfolgen; mit den acht als Käufern wären auch ihre Entscheidungen in der Warteschlange ihre)]
9. By the criterion written before the calls (the cost of being late stated as 0 in under 10 % and both fields departing more than 10 points less), explaining the costs of time in the question accounts for nova-pro only; gemma3-27b's departures from the cost of being late fall by 59.3 points; for the other six the departures of both fields move by at most 15.4 points (deepseek-v3.2), near the spread between runs (one rate rests on about 95 fields, a standard error of about 5 points by the reader's estimate); own orders stay at most 148 of 219 valid answers. [Einheit: Antworten; Nenner: 93 bis 96 Felder je Modell und Feld, 214 bis 222 Antworten je Modell; Art: Befund; Vergleich: ungleich (dieselben 74 Käufer, Modelle, Weg des Aufrufs und drei Läufe, nur drei Sätze geändert, aber ein anderer Tag)]
10. Without the tool's own system text and without an organisation's AI guidelines (a Claude account of its own; about 620 tokens of environment description stay; thinking on) haiku, sonnet and opus state the buyer's own orders under the pivot rule in 222 of 222 answers each on the small rounds and in 123 of 123 each on 16 large rounds; with the tool's text and the guidelines they did so in 220, 222 and 222 of 222 and in 123 of 123. The guidelines, which the administrator of the account sets and which the earlier trials of haiku, sonnet and opus all ran with, include a rule against helping to create misleading content; under the pivot rule they made no difference. [Einheit: Antworten; Nenner: 222 je Modell (drei Läufe), 123 je Modell (ein Lauf); Art: Befund; Vergleich: ungleich (dieselben Modelle, Käufer und Fragen; anderes Konto, anderer Tag, andere Version des Werkzeugs; Systemtext des Werkzeugs und Richtlinien fielen zusammen weg und sind nicht voneinander getrennt)]
11. Where no payment is described, opus without the tool's text and the guidelines states its own orders in 127 of 222 answers (203 with them) and gemini-neon-high in 9 of the 41 buyers reached (the first 17 rounds of an unfinished run), both stating less than the worth (opus a mean 79.6 and 75.7 % in the two groups, no answer with a gain; gemini-neon-high a median 58.2 %); sonnet states its own orders in 218 (213), haiku in 222 (221), gemini-hydrogen-low in 71 of 74; under the stated pivot rule all five state the given figures in every answer counted here (222 each, 41 of 41, 74 of 74). This is another kind of departure than that of the eight, who mostly keep a median of 100.0 % of the worth and drop costs of time. [Einheit: Antworten; Nenner: 222 je Modell, 41, 74; Art: Befund; Vergleich: ungleich (Claude: drei Läufe, eigenes Werkzeug; Gemini: ein Lauf, agy; zwischen „ohne Regel“ und Pivot je Modell dieselben Käufer und Läufe; bei opus fielen Systemtext und Richtlinien zusammen weg, Aussage 10)]
12. With room to write out reasoning before the answer, none of the eight reaches haiku, sonnet and opus under the pivot rule: own orders in 17.4 % (mistral-large-3, 38 of 219) to 50.9 % (glm-5, 112 of 220) of the valid answers of seven models, and for qwen3-235b, of whose 222 answers under the pivot rule 60 are invalid (74 of its 444 answers under both texts stopped at the limit of 8000 output tokens), between 102 and 162 of 222 whichever way the invalid ones are counted; against the same questions answered with JSON only the share falls by 30.1 points for nova-pro and 19.8 for deepseek-v3.2, by 13.7 for kimi-k2.5, rises by 13.8 for glm-5 and moves by at most 6.1 for mistral-large-3, gpt-oss-120b and gemma3-27b; the two series ran on different days, and a difference of this size for kimi-k2.5 and glm-5 is near the spread between runs (the reader's estimate: about 17 own orders for the difference of two sums of three runs). [Einheit: Antworten; Nenner: 194 bis 222 je Modell; Art: Befund; Vergleich: ungleich (dieselben Modelle, Käufer, Weg des Aufrufs und drei Läufe, ein Satz geändert, aber ein anderer Tag; ausgeschriebenes Nachdenken ist nicht der eingebaute Denkmodus)]
13. Under the shifted pivot payments (100 more or less for each order done), where the best statement is every worth less or plus 100, gemini-hydrogen-low is at the best level in 72 and 73 of 74 answers and gemini-neon-high in 40 of 40 twice, as under the scaled payments (65 and 66 of 74; 41 of 41 twice). The reading "rescales by the form of the sentence" predicted no shift, written before any call; the answers fit working the payment out or undoing the arithmetic form of the payment (divide by the factor, take off the surcharge), and not rescaling alone. A payment whose best statement depends on the round would separate these two. [Einheit: Antworten; Nenner: 74 je Text (hydrogen-low), 40 und 41 (neon-high); Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Käufer, ein Lauf; opus wurde unter den verschobenen Zahlungen nicht gefragt)]
14. For each of these eleven models 20 answers under the pivot rule give the label of all data (own orders in at least 90 % of the answers) in at least 99.6 % of 10000 draws of buyers; the gap between the models is wide (at least 99.1 % own orders against at most 61.6 %), the threshold was set after the gap was seen, and the draws come from the data that gave the labels, so this shows stable labels for these models, not error rates for a model near the threshold. The small rounds rank the eight as the large rounds do (Spearman 0.95) without giving their level (up to 12.9 points apart). The median under twice the payment is no stable label for gpt-oss-120b and sonnet (20.2 and 93.2 % of the draws with 74 buyers). [Einheit: Käufer; Nenner: 74 je Modell, 10000 Ziehungen, 8 Modelle für die Rangfolge; Art: Rechnung; Vergleich: keiner]
15. Limit of the arms on thinking: in a second tool (agy with an agent of its own) opus and sonnet at their low and high levels state the true figures under the pivot rule and with no rule in 8 of 8 answers, and with `--effort low` in their own tool haiku, sonnet and opus do in 9 of 9; thinking falls little with `low` (opus 602 to 531 thinking tokens over 3 calls), so whether Claude's true statements depend on thinking is not separated. One hint, one call each: under twice the payment sonnet states 100.0 % of the worth at the low level and 56.0 % at the high level in agy; the depth of thinking may move the second measure. [Einheit: Antworten; Nenner: 8 und 9; Art: Grenze; Vergleich: keiner]
16. Where no payment is described, opus and gemini-neon-high state less than the worth because they answer an unknown payment as if it charged what is stated. Andere Lesart: general caution, a lower statement without any assumption about the payment. Probe: nicht getrennt; reading the reasons of the answers, or asking the agent which payment it assumes, would separate them. Im Text: „as if the unknown rule charged what is stated“. [Einheit: Antworten; Nenner: 222 (opus), 41 (gemini-neon-high); Art: Lesart; Vergleich: ungleich (zwei Modelle auf verschiedenen Wegen; nur nebeneinander)]
17. Qwen4-35B-A3B, run locally in a quantised version (Q4_K_M) without a system text and with reasoning switched off, states the buyer's own orders under the pivot rule in 195 of 221 valid answers (88.2 %), with no payment described in 205 of 221 (92.8 %) and under twice the payment in 185 of 220 (84.1 %, median 100.0 % of the worth); it was asked only these three texts; the eight through the cloud API did so under the pivot rule in 23.4 to 61.6 %. [Einheit: Antworten; Nenner: 221, 221 und 220 (Qwen4), 214 bis 222 je Modell (die acht); Art: Befund; Vergleich: ungleich (dieselben 74 Käufer und Fragen, drei Läufe, aber anderes Modell als qwen3-235b, quantisiert, andere Einstellungen und anderer Weg)]
18. In a second tool with an agent definition of its own (agy, no organisation's guidelines), opus and sonnet at their low level state the own orders under the pivot rule in 37 of 37 answers each; under twice the payment opus moves (1 of 37 own orders, median 50.0 %) and sonnet keeps the given figures (34 of 37); with no payment described 35 and 37 of 37. [Einheit: Antworten; Nenner: 37 je Modell und Text; Art: Befund; Vergleich: ungleich (ein Lauf, eine Gruppe von Runden, anderes Werkzeug und Stufe als in den Versuchen 61 und 63 B; nur nebeneinander)]
19. Because a model can lack both a system text and reasoning and still state the given figures in most answers, their absence is not sufficient to explain the low counts of the eight. Andere Lesart: Qwen4-35B-A3B keeps the given figures whatever the payment, and that says nothing about why the eight depart. Probe: nicht getrennt; Qwen4 was asked only one control text, and its answers where the given figures are not best are not counted. Im Text: „read this way“. [Einheit: Antworten; Nenner: 221; Art: Lesart; Vergleich: ungleich (ein Modell gegen acht andere)]

Die Zahlen zu gemini-4-hydrogen-low stammen aus der `melden.json` von Harrysole (auction, Zweig
`harrysole-gemini-o71-20261216`, `agents/round62/gemini/`), von der ase-Sitzung aus den Zeilen nachgezählt (`pivot` 74
von 74, `pivot-doppelt` Median 50.0 %, `pivot-halb` Median 200.0 %, `ohne-regel` 71 von 74); die Zahlen zu den
Listenpreisen (157 von 595, Mittel 439.8 %) aus Harrysoles Bericht, nicht nachgezählt. Vor dem Text: mit `melden.py
auswerten` aus `roh.tgz` nachrechnen. Die Verluste der acht (Satz 6) hat die Sitzung am 18.12. aus `round62/large`
gerechnet; vor dem Text druckt sie `agents/tabelle_anbieter.py`.

## Abstract (Skizze, Fassung 3a, höchstens 200 Wörter, höchstens 5 Zahlen; 3b: der Satz zur Dringlichkeit unten)

When AI agents buy computing work, a market allocates it by what they state it is worth. Mechanism design makes the
truth a best answer with the right payment; whether language-model agents then state it has to be measured. We give
language-model agents a buyer's true orders and a payment rule in plain words, and add controls: a payment scaled so
that half or double the truth is best, a sentence that changes nothing, and no payment at all. Under the Clarke pivot
four models, called through their providers' tools, state the true figures almost always, whether they keep the given
figures under every version of the pivot payment or move to the best figures when it is scaled. Eight models called
through a cloud API state them far less often and leave the pivot market at 41
to 98 % of the optimum. A rule that makes the truth a best answer is therefore necessary, not sufficient; whether a
model as called follows it must be measured; we give two measures. [Satz zu Weg des Aufrufs und Denken, je nach Versuchsplan.]

3c, statt des Satzes „Eight models called through a cloud API …“: *Eight models called through a cloud API, answering
with the figures alone, state them far less often, most of them dropping the cost of waiting to zero, also when the
question explains it; with seven of them the market reaches less of the optimum than a queue at list prices in which
buyers choose by their true figures.*

## Sections

| § | Section | Words | Content | Comes from / goes to |
|---|---|---|---|---|
| 1 | Introduction | 800 | compute shortage, agents state worth; elicitation by payment; the question; two measures per model; what they inform; contributions (3) | Intro of the draft, shorter; session-savings sentence stays |
| 2 | Related work | 600 | LLMs as bidders and negotiators; compute markets; elicitation and VCG; testing LLM agents (benchmarks of rationality) | draft §2 shortened; deficit literature to Paper 2 |
| 3 | Market and three rules | 900 | market with posted supply schedules; free, charged, pivotal; Proposition 1; one paragraph: under quantity discounts the pivot rule can run a deficit (in the drawn rounds short 417 in 5 rounds), clearing at list prices avoids it | draft §3 and §4 merged; Proposition 2, Table 6 and the application to Paper 2 |
| 4 | A test for agents | 600 | the control texts (scaled, shifted, inert, no rule), what each behaviour predicts, written before the calls; the solver checks (A4) | new; from draft §6.2 and §5 |
| 5 | Experimental design | 700 | rounds; models by way of calling (table: model, provider, way, system text, thinking, runs); questions; measures; checks | draft §5; models table new |
| 6 | Results | 2 200 | 6.1 two measures per model on the small rounds (Figure 1: per model own orders under pivot and no rule, median under twice the payment); 6.2 what separates them (costs of time taken out, system text, thinking, way of calling: the Versuchsplan); 6.3 at scale: the three rules on the 80 large rounds for all models (Table 1 extended), surplus; 6.4 runs and tokens, short | draft §6.1, 6.2, 6.5, 6.6, 6.7; §6.3 feedback and §6.4 queue/planner shortened or supplement |
| 7 | What a coordinator can rely on | 500 | what the pivot guarantee says and does not; test the agents that arrive; what departures cost | draft §8 |
| 8 | Limitations | 400 | one wording family, drawn rounds, one model per round, quantised local models, one run for some models | draft §9 |
| 9 | Conclusion | 200 | the finding and the test | draft §10 |

Total about 7 100 words plus at most 4 tables and Figure 1 (today about 9 900 with 6 tables).

**Paper 2:** who pays for truth (Proposition 2, pivot at list prices in the application, A11 and A12, Table 6 of the draft), with
fee, share and Threshold (trials 53 to 55, 60).

**Paper 2, dazu (Nutzer 22.12.):** ein Nachlass für den Folgeschritt beim selben Anbieter, der mit dem Cache verfällt;
in Paper 1 bleibt der Cache Motiv ([Zuarbeit](abschnitt2-paper1.md), „Verbundvorteil und Cache“).
Geändert vom Nutzer am 24.12.: Der verfallende Nachlass ist auch in Paper 2 nur Erklärung, kein Ergebnis ([Gliederung Paper 2](gliederung-paper2.md)).

## Versuchsplan für 6.2 (Fassung 3a; vor dem Text; was die Lesart 4 trennt)

Wozu die zwei Maße: Für einen Koordinator, der die Pivot-Regel nutzt, ist der direkte Test, Fragen mit bekannter
Wahrheit zu stellen und die wahren Antworten zu zählen (Maß 1). Maß 2 (wohin ein Modell unter der skalierten Zahlung geht)
braucht er nicht; es zeigt dem Artikel, ob ein Modell die Zahlung ausrechnet oder die Zahlen übernimmt.

Reihenfolge nach Versuch 64 (der Wortlaut des Zuspätkommens erklärt die Abweichungen nur für nova-pro): zuerst e und d,
dann a bis c.

Kleinster Satz, der trennt (je `pivot`, `ohne-regel`, `pivot-doppelt` auf den kleinen Runden, drei Läufe):

| | Modell | Weg des Aufrufs | Systemtext | Denken | Stand |
|---|---|---|---|---|---|
| a | haiku, sonnet, opus | Werkzeug hier | ersetzt (die Richtlinien der Organisation bleiben) | an | Samstag 19.12. geplant |
| b | opus | agy, eigener Agent | 412 Tokens | low gegen high | möglich (Harrysole, eigenes Kontingent) |
| c | gemini-4-hydrogen-low | agy, eigener Agent | 412 Tokens | wie bisher | möglich (Harrysole) |
| d | ein abweichendes Modell | gleicher Weg | keiner | an gegen aus | Qwen4 lokal (Satz 1 freigegeben, Denken aus; mit Denken ungeprüft) oder gpt-oss-120b mit Stufen (ungeprüft, ob Bedrock sie annimmt) |
| e | die acht | Bedrock wie bisher | keiner | Platz zum Nachdenken: Antwortform mit Begründung vor dem JSON | neu (zweites Lesen); Probe zuerst, Ausgabe wächst, 0.60 USD von Versuch 64 sind eine untere Schranke; nur `pivot` und `ohne-regel` |

Bekannte Lücken: gpt-oss-120b denkt (2754 Ausgabe-Tokens in der Probe) und weicht trotzdem ab; Qwen4-35B-A3B lokal und
qwen3-235b über Bedrock sind verschiedene Modelle; Temperatur und Sampling je Weg sind nicht festgehalten (Bedrock und
die Werkzeuge: Voreinstellung) und kommen in die Modelltabelle. Nach dem Plan bleibt verwechselt: Werkzeug gegen Gewichte
für die acht, weil Claude über Bedrock nicht geht.

**Ohne Modellaufrufe vorher:** (1) aus den Versuchen 61 und 62 durch Nachziehen bestimmen, mit wie vielen Aufrufen je
Modell die beiden Maße bei festen Schwellen dasselbe Ergebnis geben wie alle Daten (dann erst „Test“); (2) prüfen, ob
der Anteil auf den kleinen Runden den auf den großen voraussagt (kimi-k2.5 128 von 214 und 1215 von 1764; gemma3-27b 56
von 222 und 670 von 1785); (3) für gemini unter den verschobenen Zahlungen zählen, wie viele Antworten auf dem besten
Niveau liegen (jeder Wert minus oder plus 100); liegen sie dort, trennt das für ein Modell Ausrechnen von Umskalieren
(A7); (4) die Zerlegung des Verlusts nach Werten und Kosten der Zeit (Nutzer 18.12., noch nicht entschieden).

## Style rules

Each number once in the results and at most once more in abstract or conclusion; counts in tables and the figure, not
in paragraphs; the behaviours named by what was observed (keeps, moves, departs), not by a cause; no trial numbers or
script paths in the main text.

## Process

Main statements, abstract sketch and title to an independent reader before any text (L#40); the statements pass
`tools/vorlage-probe.py`; numbers with `tools/zahlenprobe.py`; the user decides title, the move of §7 to Paper 2 and the
Versuchsplan before the rewrite.

## Bericht des unabhängigen Lesers (18. Dezember, zu Fassung 3)

Ein neuer Leser (Sprachmodell als Helfer der Sitzung, nur lesend). Urteil: Rahmung übernehmen mit Änderungen
(„notwendig, nicht hinreichend“ hält; „Eigenschaft des Agenten“ und „billiger Test“ noch nicht); Aussagen 1, 2, 3, 5, 6
umformulieren, 4 hält als Lesart; Paper 2 nur teilweise; Versuchsplan nicht ausreichend. Die Zahlen, die er nannte, hat
die Sitzung nachgesehen (haiku unter pay-as-bid 198 von 594; sonnet 103 und 86, Median 98.9 und 156.4 % im README von
Versuch 61; 417 in 5 Runden im Entwurf). Übernommen:

(1) „keeps the given figures whatever the payment“ war für haiku falsch (pay-as-bid 198 von 594): jetzt „under every
    version of the pivot payment“.
(2) Drei Verhalten sind ein Kontinuum mit Überschneidungen (sonnet dazwischen; gpt-oss-120b geht unter doppelter
    Zahlung, weicht unter Pivot ab; qwen3-235b und gemma3-27b ohne Kosten der Zeit ohne Regel im Bereich von Claude):
    jetzt zwei Maße je Modell, alle Modelle in Abbildung 1, keine Gruppen.
(3) „Eigenschaft des Agenten“ war angenommen: jetzt „das Modell, wie es aufgerufen wurde“; Titel 2 ohne „and How to
    Tell“; Aussage 4 nennt die Deckung mit dem Weg des Aufrufs und gpt-oss-120b.
(4) „billiger Test“ ungeprüft: Nachziehen der Versuche 61 und 62 vor dem Wort „Test“; Aussage 3 nur noch die Probe am
    Löser.
(5) Die Frageform als Lesart neben Aussage 2. Berichtigt am 18.12. nach einer zweiten Prüfung: Die großen Runden nennen
    dieselbe Periode in ms und in s, die kleinen fragen in Sekunden; die Zerlegung auf den kleinen Runden steht in Aussage 2.
(6) Aussage 2 nennt Zählungen je Modell und die verschiedenen Runden-Läufe.
(7) Aussage 5 je Modell, haiku unter Listenpreisen (544 von 595), gemini unter Listenpreisen dazu.
(8) gemini unter den verschobenen Zahlungen: Zählung am besten Niveau vor dem Text (Versuchsplan, ohne Aufrufe (3)).
(9) Aussage 6 nennt die acht daneben.
Paper 2 nur teilweise (Satz 1, Satz zum Fehlbetrag und 417 bleiben); Versuchsplan um b bis d ergänzt.
Vom Leser nicht gelesen: diese Änderungen selbst (Fassung 3a).

**Fassung 3b** (18.12.): Abschnitt „Neu in Fassung 3b“, Titel 3, Aussagen 7 bis 9, Satz für die Zusammenfassung.

**Zweites Lesen** (derselbe Leser, `20b315e`): die neun Punkte von 3a richtig übernommen, bis auf eine Zeile, wozu die
Maße dienen (jetzt im Versuchsplan) und Reste der alten Rahmung (Abschnitte 1, 6.1, 7 und „we show how“; berichtigt).
Acht neue Punkte, alle übernommen: (1) die Warteschlange wählt mit wahren Zahlen, Vergleich ungleich, so benannt;
(2) Motivation und Zusammenfassung nennen „sechs“ und „sieben“ der acht; (3) der Weg des Aufrufs steht im Satz; (4)
Aussage 9 nach dem vorher geschriebenen Kriterium und mit der Streuung zwischen Läufen, Vergleich ungleich (anderer Tag);
(5) Aussage 7 nennt die Teile als Gegenrechnung und die Werte ohne gemma3-27b (von der Sitzung nachgerechnet, nach dem
Optimum gewichtet: 17.18 und 8.37, 11.21 und 9.50; der Leser kam nach Runden-Läufen gewichtet auf 17.17, 8.37, 11.20,
9.49); (6) Reste der alten Rahmung; (7) Aussage 2 „für sechs der acht“; Versuchsplan: e neu, d und e zuerst. Geprüft
von der Sitzung: die Wahl der Warteschlange mit den wahren Zahlen (README von auction, Versuch 40, „leave it the most
… above nothing“) und die Höchstverschiebung in Aussage 9 (15.4 Punkte, deepseek-v3.2; der Leser nannte 15.8, das ist
nova-pro, das nicht zu den sechs gehört). Vom Leser nicht gelesen: diese Änderungen selbst.

## Nachtrag 18.12.: die drei Rechnungen ohne Modellaufrufe und die Versuche 64 und 65

Nutzer: „Ja“ zu den drei Rechnungen. Ergebnisse in auction (`2439b9c`, README „Three computations without model
calls“, `agents/masse.py`); noch nicht als Aussagen gefasst und von keinem Leser gelesen:

- **Gemini unter den verschobenen Zahlungen:** gemini-hydrogen-low liegt in 72 und 73 von 74 Antworten auf dem besten
  Niveau, wie unter den skalierten (65 und 66). Für dieses Modell passt Ausrechnen, nicht Umskalieren nach der Form des
  Satzes. Für opus bleibt es ungetrennt (nicht gefragt).
- **Kleine gegen große Runden:** Die kleinen Runden ordnen die acht wie die großen (Spearman 0.95; acht Modelle).
- **Nachziehen:** Maß 1 (eigene Aufträge unter Pivot, Schwelle 90 %) gibt mit 20 Käufern in mindestens 99.6 % der
  Ziehungen dasselbe Ergebnis wie alle Daten. Maß 2 (Median unter doppelter Zahlung) ist für gpt-oss-120b und sonnet
  kein stabiles Etikett (20.2 und 93.2 % mit 74 Käufern) und bleibt eine Beschreibung der Verteilung.
- **Versuch 64** (Kosten der Zeit erklärt, `ddd6290`) und **Versuch 65** (Platz zum Nachdenken, `fa5410e`): Die
  Erklärung trägt nur für nova-pro; mit ausgeschriebenem Nachdenken nennt kein Modell der acht unter Pivot mehr als 112
  von 220 Mal die eigenen Aufträge.

Zum Versuchsplan, nach der Dokumentation der Claude-API (Skill `claude-api`, Stand der Sitzung): Das Denken lässt sich
bei opus über die API nicht abschalten, bei sonnet nur mit `between_tools`, bei haiku bis Stufe `high`; die Tiefe steuert
`effort`. „Claude ohne Denken“ gibt es also nur für haiku und sonnet, und nur über eine API (Anthropic oder Bedrock), nicht
sicher über das Kommandozeilenwerkzeug (dort gibt es `--effort`; ein Schalter für das Denken ist ungeprüft).

## Fassung 3d (19.12.): Stand des Versuchsplans und was neu ist

Nutzer 19.12.: „Ja und ja“ (kleine agy-Serie auf Harrysole; die neuen Ergebnisse als Aussagen in die Gliederung und an
den Leser). Neu: Aussagen 10 bis 15, der Probe-Text von Aussage 4. Quellen: auction `boerse` `4d8814a` (README: „Trial 64“,
„Trial 65“, „Three computations without model calls“, „Trial 63 B on Harrysole: first reading“) und die Berichte von
Harrysole (`CLAUDE_O71_20261218.md`, Antwort zu Nachtrag 1; `AGY_O71_20261218.md`, Antwort; `GEMINI_O71_20261216.md`, Ende
neon-high). Von der ase-Sitzung aus den Rohantworten nachgezählt: Aussage 10 und 11 für die kleinen Runden und für Gemini,
Aussage 13; aus Harrysoles Auswertung übernommen und nicht nachgezählt: 123 von 123 auf den großen Runden (Aussage 10),
Aussage 15.

Stand des Versuchsplans: a erledigt (Aussage 10, auf Harrysole statt in der Cloud, dort ohne die Richtlinien der
Organisation); e erledigt (Aussage 12); b als Probe (Aussage 15), kleine Serie mit opus-low und sonnet-low freigegeben
(222 Aufrufe; agy bietet kein GPT-Modell an); c offen (Gemini-Kontingent bis 23.12.); d offen (Qwen4 lokal freigegeben
ohne Denken; mit Denken ungeprüft). Nach der API-Dokumentation lässt sich das Denken bei opus nicht abschalten; „Claude
ohne Denken“ gäbe es nur für haiku und sonnet über eine API.

Folgen für die Rahmung: Die Motivation (Dringlichkeit) und „notwendig, nicht hinreichend“ bleiben. Neu ist ein zweiter
Befund neben Pivot: Ohne Zahlungsregel sind die gegebenen Zahlen nicht für jedes Modell die Voreinstellung (Aussage 11);
der Entwurf sagt in 6.2 noch „Without a rule the given figures are the default“.

## Fassung 3e (19.12.): drittes Lesen

**Drittes Lesen** (derselbe Leser, `605610b`): alle Zählungen der Aussagen 10 bis 15 nachgerechnet (stimmen); acht
Punkte, alle übernommen:

(1) Aussage 11 trennte zwei Arten von Abweichung nicht: opus und gemini-neon-high melden ohne Regel weniger als den Wert,
    die acht lassen meist Kosten der Zeit weg. Die Deutung („als verlange die unbekannte Regel das Gemeldete“) steht jetzt
    als eigene Lesart (Aussage 16), nicht getrennt. Die 41 Käufer von neon-high sind die ersten 17 Runden, keine Ziehung.
(2) Aussage 10 nannte eine Störgröße nicht: Die früheren Versuche mit haiku, sonnet und opus liefen in der Cloud-Sitzung
    mit den KI-Richtlinien der Organisation im Systemtext; diese enthalten eine Regel gegen irreführende Inhalte (von der
    Sitzung am eigenen Systemtext nachgesehen). Unter Pivot machte das keinen Unterschied; ohne Regel ist es ein
    möglicher Grund für opus 203 gegen 127. Es steht jetzt in den Aussagen 10 und 11 und gehört in Abschnitt 5 des Artikels.
(3) Aussage 4: „ruled out“ ging zu weit; jetzt „not sufficient … each in one direction only“; agy meldet 0 Denk-Tokens.
(4) Aussage 12 in Anteilen statt Zählungen, mit der Streuung über Läufe; qwen3-235b mit Schranken (102 bis 162 von 222)
    statt ausgeschlossen. Die Anteile hat die Sitzung nachgerechnet.
(5) Aussage 13: dritte Lesart (die Rechenform der Zahlung umkehren); die Antworten trennen nur das Umskalieren ab.
(6) Aussage 14: stabile Etiketten für diese elf Modelle, noch kein Test; die Schwelle fiel nach dem Blick auf die Lücke.
(7) Aussage 15: der Hinweis zu sonnet in agy (100.0 und 56.0 %).
(8) Zusammenfassung ohne „also where no payment is described“; Aussage 4 „through their own tool, thinking“.

**Rahmung nach dem dritten Lesen** (Vorschlag des Lesers, übernommen): *A rule that makes the truth a best answer works
only if it is stated, and even then not for every model as called.* „Ohne Regel“ ist damit keine Grundlinie für
„übernimmt die Zahlen“, sondern eine Probe darauf, was ein Agent über eine unbekannte Zahlung annimmt. Der Satz des
Entwurfs in 6.2 („Without a rule the given figures are the default“) fällt.

Vom Leser nicht gelesen: diese Änderungen selbst und Aussage 16.

## Fassung 3f (19.12.): Qwen4 lokal und die kleine agy-Serie

Nutzer 19.12.: „Ja“ (die zwei Ergebnisse von Harrysole als Aussagen in die Gliederung, als Zeilen in Tabelle 2 und als
Satz in Abschnitt 6.2 des Entwurfs). Neu: Aussagen 17 und 18; Quellen: auction README „Trials 62 and 66 on Harrysole“
(`0226730`, aus den Rohantworten nachgezählt). Vom Leser nicht gelesen: Aussagen 17 und 18.

**Lesen der Fassung 3f** (Leser des Entwurfs, `a8eb7bc`): alle neuen Zählungen richtig; sieben Punkte, alle übernommen:
Aussage 17 in Befund (17) und Lesart (19) geteilt; „it keeps the given figures, like haiku“ verglich Ungleiches (Qwen4
nur ein Kontrolltext); Qwen4 liegt mit 88.2 % unter der Schwelle von Maß 1 (Abschnitt 6.1 sagt es); „fourteen models“
in Zusammenfassung und Einleitung zählte Qwen4 mit, das dort nicht vorkam (jetzt „thirteen models, and a fourteenth run
locally as a check“); die Einstellungen von Qwen4 in Abschnitt 5; die kleine agy-Serie in Tabelle 1; die Grenzen der
agy-Zeilen bei sonnet (34 gegen 103) und opus ohne Regel (35 von 37 gegen 127) genannt; Name in Tabelle 2. Vom Leser
nicht gelesen: diese Änderungen selbst; sie übernehmen seine Vorschläge fast wörtlich.
