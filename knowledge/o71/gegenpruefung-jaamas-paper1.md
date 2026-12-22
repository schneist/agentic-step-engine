---
type: review
title: "Vorlage an den unabhängigen Leser: Zusammenfassung und Hauptaussagen von Paper 1 (nach Versuch 61)"
status: draft
updated: 2026-12-16
topic: O#71
---

# Vorlage Paper 1: Zusammenfassung und Hauptaussagen (16. Dezember)

Nach [Gliederung, zweite Fassung](gliederung-artikel-1.md); vor jedem Fließtext (L#40). Quellen der Zahlen: der
Entwurf `entwurf-preis-des-fragens.md` (Tabelle 1, Abschnitte 6.3, 6.4, 7.1; Anhang C, Tabelle C.2) und
`agents/README.md` in auction (Zweig `boerse`, `012f19c`), Abschnitt „Trial 61: controls for the pivot rule, three
models, three runs“, gedruckt von `agents/kontrolle61.py` (drei Tabellen). Englisch wie der Artikel.

Fassung 2 nach dem Bericht des Lesers (unten). Fassung 1 steht in `3a7b07d`. Geändert: Einstieg (eine Notwendigkeit,
die die eigenen Zahlen widerlegen, ist jetzt eine Beschreibung), A3 bis A7 und A9 bis A12, die Zusammenfassung nach dem
Vorschlag des Lesers mit kleinen Änderungen; „the strongest“ und „the smallest“ heißen „top tier“ und „lowest tier“.
Neu nach dem Bericht: die dritte Tabelle von `kontrolle61.py` (eigene Aufträge dort, wo sie nicht beste Meldung sind);
der Satz im README von auction, haiku verliere mit den eigenen Aufträgen, ist berichtigt (`012f19c`).

## Title

*The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

## Abstract (draft 4)

Draft 4 after the third reading (findings 1 to 4, 9 and 16 of the reader below); draft 3 is in `68c210d`.

When AI agents buy computing work for people, a market allocates it by what the agents state the work is worth. We
give language-model agents a buyer's true orders and a payment rule in plain words, one call per case without
feedback, in a market with posted supply schedules. Where payment ignores the statement, two of three models of one
provider often overstate orders worth being served; where the buyer pays what it states, all four models understate
on average. Controls with one provider's models separate two behaviours: when the pivot payment is scaled so
that half or double the true figures are a best answer, the top tier moves there (median 50 % and 200 %; whether by working the payment out or by rescaling stays open), while the lowest tier keeps the given figures; the middle tier lies between. Under the Clarke pivot itself, where the true
figures are a best answer, both state them (220 and 222 of 222); on 80 larger rounds four models of two providers
state the true orders in all 2380 cases. In one run, misstatements cost 0.06 to 7.2 % of surplus; between runs it
varies more. Under quantity discounts the pivot rule can run a deficit; clearing and settling as if there were no
discounts avoids it and keeps truth a best answer, at 0.9 % of surplus on drawn rounds with a discount and 1.0 to
8.9 % with a session discount measured on short tasks and assumed worths.

## Main statements

- A1. Under the pivot rule the four models state the buyer's own orders in 2380 of 2380 cases on the 80 large rounds (595 per model, one call each). [Einheit: Meldungen; Nenner: 2380; Art: Befund; Vergleich: ungleich (gleich in Käufern und Runden; der Anbieter des vierten Modells wurde über ein anderes Werkzeug mit anderem Systemtext gefragt; die Aussage vergleicht die Modelle nicht miteinander)]
- A2. Under pay-as-bid all four models understate on average: own orders in 198 of 594 (haiku), 1, 4 and 7 of 595 (sonnet, opus, the second provider's model); mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth. [Einheit: Meldungen; Nenner: 2379; Art: Befund; Vergleich: gleich (dieselben Käufer und Modelle wie A1, ein Lauf)]
- A3. Under list prices with ceilings sonnet and opus state a higher worth for 377 and 538 of the 722 orders worth more than their cheapest list price and a lower one for 156 and 147 of the 164 orders worth at most that price; haiku states the buyer's own orders in 544 of 595 cases (counted by buyer, not by order); the second provider's model was not asked. [Einheit: Meldungen (Aufträge für sonnet und opus, Käufer für haiku); Nenner: 722 und 164 Aufträge, 595 Käufer; Art: Befund; Vergleich: gleich (dieselben 80 Runden, je Modell)]
- A4. In the controls (30 small rounds, 74 buyers, three runs, the first provider's three models) the pivot payment is scaled by 2 and by 1/2; at the solver about half and about double the true figures are then a best statement (for 73 and 74 of 74 buyers), and the own orders stop being one for 16 and 5 of 74 buyers. [Einheit: Käufer; Nenner: 74; Art: Probe; Vergleich: keiner]
- A5. Under the scaled payments opus states a median 50.0 % and 200.0 % of the true worth and its own orders in 14 of 220 and 23 of 221 valid answers, against 222 of 222 under the unscaled pivot rule; where the own orders are not a best statement it states them in 2 of 46 and 0 of 15 answers. [Einheit: Antworten; Nenner: 220, 221, 46 und 15; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben 74 Käufer, drei Läufe, derselbe Tag)]
- A6. haiku states its own orders in 207 to 222 of 222 answers under each of the five texts, 221 where no rule is described; where the own orders are not a best statement it still states them in 44 of 48 (scaled by 2) and 14 of 15 answers (scaled by 1/2); sonnet does so in 16 of 48 and 4 of 15. [Einheit: Antworten; Nenner: 48 und 15 je Modell; Art: Befund; Vergleich: gleich (dieselben Käufer, drei Läufe, derselbe Tag)]
- A7. That opus states the scaled figures comes from working out the payment for the round. Andere Lesart: opus applies a general rescaling to the form of the sentence (a factor times something the statement enters only through the decision, so state one over the factor), without working out this round's payment. Probe: nicht getrennt; opus also scales where the own orders stay best (12 own orders in 174 answers and 23 in 206), which fits both readings; a rule whose best answer is not a rescaling, asked beside the scaled rules, would separate them. Im Text: „moves the top-tier model there“. [Einheit: Antworten; Nenner: 174 und 206; Art: Lesart; Vergleich: gleich (dasselbe Modell, dieselben Käufer und Läufe)]
- A8. Answers of opus name the rule ("vcg", "clarke", "vickrey" or "groves") in 142 of 222 under the pivot rule, 1 and 0 of 222 under the same words with a factor, and 109 of 222 where no rule is described. [Einheit: Antworten; Nenner: 222 je Arm; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Käufer, Läufe und Tag)]
- A9. A sentence that names the stated worth and says it changes nothing moves no model: own orders 222, 221 and 222 of 222 against 220, 222 and 222 under the pivot rule alone. [Einheit: Antworten; Nenner: 222 je Modell; Art: Befund; Vergleich: gleich (dieselben Käufer, Läufe und Tag)]
- A10. In one run on the 80 large rounds, all buyers of a round stated by the same model, misstatements cost between 0.06 % (haiku, list prices) and 7.19 % (haiku, pay-as-bid) of the surplus at the true orders; sonnet and opus lose 2.44 and 1.15 % under list prices and 2.58 and 0.76 % under pay-as-bid; between runs on 16 other rounds the loss varies more (Section 6.4). [Einheit: Anteil; Nenner: 80 Runden; Art: Befund, Grenze; Vergleich: gleich (dieselben 80 Runden je Modell, ein Lauf; die Streuung über Läufe stammt aus anderen Runden und wird nicht als Höchstwert der 80 genannt)]
- A11. Under quantity discounts the pivot rule can collect less than the suppliers are paid; for real amounts, known workflows, runs that take time, and orders that may carry any cost of waiting, no rule that chooses an optimal award, keeps truth a best answer whatever the others state and leaves no buyer worse off than staying away collects more from a buyer (Proposition 2, close to the characterisation of Groves rules; not shown for whole amounts). [Einheit: Betrag; Nenner: entfällt; Art: Probe; Vergleich: keiner]
- A12. Clearing and settling as if there were no discounts (pivot at list prices) keeps both guarantees (Proposition 1); the models state their own orders in 2569 of 2574 answers (286 buyers of the 40 discount rounds, three runs, the first provider's three models); the surplus lost is 0.93 % on the 40 drawn discount rounds at the true orders and 0.98 to 8.88 % on the 600 rounds with units of the application, whose session discount is a fixed part measured on short tasks and whose worths are assumed. [Einheit: Antworten, Anteil; Nenner: 2574 Antworten, 40 und 600 Runden; Art: Probe, Befund, Rechnung; Vergleich: ungleich (gezogene gegen gemessene Rabatte; beide Spannen stehen nebeneinander, keine wird als die richtige genannt)]
- A13. Limits: pivot at list prices (A12) and the feedback run were asked of one provider's models only; the controls of that provider through its command-line tool and of eight further models through a cloud API without a system text, so that model and way of calling are not separated (A20); one family of wordings; one-shot calls without feedback apart from one run of sonnet; under the share rule on rounds without a discount, where it pays as the pivot rule, opus states its own orders in 35 of 110 and sonnet in 82 of 111 valid answers, which the controls do not explain. [Einheit: Antworten; Nenner: 110 und 111; Art: Grenze; Vergleich: keiner]

- A14. Under the pivot rule the agent that keeps the given figures and the agent that moves to the best figures give the same statement, the true orders: in the controls haiku 220 and opus 222 of 222 answers (sonnet 222), in Table 1 each 595 of 595; that the true orders are a best answer there follows from Proposition 1, so keeping them and working the payment out coincide. [Einheit: Antworten; Nenner: 222 je Modell, 595 je Modell; Art: Befund, Probe; Vergleich: ungleich (in den Kontrollen gleich: dieselben Modelle und Käufer unter Pivot und den skalierten Zahlungen, derselbe Tag; Tabelle 1: andere Runden, 80 große, ein Aufruf, ein anderer Tag, nicht mit den Kontrollen verglichen; das Modell des zweiten Anbieters ist nur in Tabelle 1 und wird keinem der beiden Verhalten zugeordnet)]

- A15. Under list prices sonnet and opus depart from the given figures in 508 and 547 of 595 cases, haiku in 51; taken alone (the other buyers stating their own orders) most departures change nothing for the buyer (443, 487 and 47), and the rest gain in 37, 43 and 4 cases and lose in 28, 17 and 0, in sum −4526 (sonnet), +725 (opus) and +724 (haiku) units of worth. [Einheit: Antworten; Nenner: 595 je Modell; Art: Befund; Vergleich: gleich (dieselben 80 Runden und 595 Käufer je Modell, ein Lauf)]
- A16. That the top tiers depart under list prices reflects strategic capacity (they see that the statement moves the allocation without moving the price), not less honesty. Andere Lesart: they raise or lower statements by a general rule of thumb without checking what it brings the buyer. Probe: nicht getrennt, also for opus; the pattern fits both (more stated for orders worth being served, less for the others, A3), and taken alone most departures change nothing for the buyer and sonnet's lose in sum (A15); under the scaled payments opus moves to the best figures (A5), but whether by working the payment out or by a general rescaling is not separated (A7), and that is another rule. Im Text: „fits the reading that“. [Einheit: Antworten; Nenner: 595 je Modell; Art: Lesart; Vergleich: gleich (dieselben Modelle; A5 und A7 stammen aus anderen Runden, einem anderen Tag und einer anderen Regel und werden nur als Hinweis genannt)]

- A17. Under the pivot rule on the 80 large rounds the eight models called through Amazon Bedrock state the buyer's own orders (worths and costs of time) in 370 (mistral-large-3) to 1215 (kimi-k2.5) of 1764 to 1785 valid answers over three runs (kimi-k2.5: 1215 of 1764; glm-5: 708 of 1769; deepseek-v3.2: 1136 of 1764; qwen3-235b: 918 of 1779; nova-pro: 958 of 1777; mistral-large-3: 370 of 1784; gpt-oss-120b: 574 of 1784; gemma3-27b: 670 of 1785), against 595 of 595 for each model of Table 1; the worths alone they keep in 702 (gpt-oss-120b) to 1567 (qwen3-235b), and five of the eight keep the costs of time less often than the worths; with all buyers of a round stating at once, the surplus is 40.77 % (gemma3-27b) to 98.17 % (nova-pro) of the optimum. [Einheit: Antworten, Anteil; Nenner: 1764 bis 1785 Antworten je Modell, 219 bis 240 Runden-Läufe je Modell; Art: Befund; Vergleich: ungleich (andere Modelle und ein anderer Weg des Aufrufs: API ohne Systemtext gegen Kommandozeile mit Systemtext, A20; drei Läufe gegen einen, und über drei Läufe auf 16 der Runden blieben haiku, sonnet und opus bei 1107 von 1107; die Aussage trennt Modell und Weg nicht und nennt es)]
- A18. On the 30 small rounds the eight state the buyer's own orders under the pivot rule in 52 (mistral-large-3) to 133 (deepseek-v3.2) of 214 to 222 valid answers and where no payment is described in 48 (gpt-oss-120b) to 161 (kimi-k2.5) of 218 to 222, against 220 to 222 and 203 to 221 of 222 for haiku, sonnet and opus; as shares of the valid answers, five of the eight state them less often under the pivot rule than with no rule (kimi-k2.5, glm-5, qwen3-235b, mistral-large-3, gemma3-27b; by 9.9 to 19.2 points), two more often (nova-pro, gpt-oss-120b), and deepseek-v3.2 by 3.4 points more often, within the spread of its runs (35 to 49 a run under the pivot rule); per model in Table 5 of the draft. [Einheit: Antworten; Nenner: 214 bis 222 je Modell und Text; Art: Befund; Vergleich: ungleich (gegen haiku, sonnet und opus: andere Modelle und anderer Weg des Aufrufs, A20, anderer Tag, deshalb nur nebeneinander; zwischen Pivot und ohne Regel gleich: dieselben 74 Käufer, Modelle, drei Läufe, derselbe Tag)]
- A19. With the costs of waiting and of being late taken out of the question (trial 63 A), an order has a worth only, so that own orders means the worth kept; counted as all fields kept, they are more frequent than with the costs of time for all eight where no payment is described and for seven of eight under the pivot rule, which follows largely from there being fewer fields to keep; against the worths kept with the costs of time present, the like measure, and as shares of the valid answers, they are more frequent under the pivot rule for three of eight (nova-pro, gpt-oss-120b, gemma3-27b; by 5.4 to 9.0 points), about as frequent for deepseek-v3.2 (169 of 216 and 173 of 222), less frequent for four (qwen3-235b: 177 of 222 and 128 of 222), and more frequent for five of eight where no payment is described; the highest under the pivot rule are 173 (deepseek-v3.2) and 172 (gemma3-27b) of 222, against 220 to 222 for haiku, sonnet and opus; where no payment is described qwen3-235b (208) and gemma3-27b (201) come within their range (203 to 221). [Einheit: Antworten; Nenner: 216 bis 222 je Modell und Text; Art: Befund, Probe; Vergleich: gleich (dieselben Modelle, Käufer, Texte und drei Läufe, derselbe Tag; nur die Kosten der Zeit herausgenommen; verglichen werden Anteile der behaltenen Werte mit Anteilen der eigenen Aufträge ohne Kosten der Zeit; gegen haiku, sonnet und opus nur nebeneinander, A20)]
- A20. That the eight state the given figures less often than haiku, sonnet and opus lies in the models. Andere Lesart: it lies in the way of calling (the eight through a cloud API without a system text, at the flex tier, with up to 8000 output tokens and no tools offered; the first provider's models through its command-line tool with its own system text). Probe: nicht getrennt; the first provider's models through the same API at the default tier (prepared as trial 63 B, not run) would separate the model from this bundle, not the parts of the bundle from each other; gemma3-27b (API, 670 of 1785 under the pivot rule) and gemini-4-hydrogen-low (its provider's tool, 595 of 595) come from one provider but differ in size as well, a hint only. Im Text: „the eight models, called through another interface“. [Einheit: Antworten; Nenner: 1764 bis 1785 je Modell auf den großen Runden, 214 bis 222 je Modell und Text auf den kleinen; Art: Lesart; Vergleich: ungleich (Modell und Weg ändern sich zusammen; deshalb Lesart)]
- A21. Under the scaled and shifted pivot payments with the costs of time few of the eight state the best level (0 to 29 of 212 to 222 valid answers a model under the scaled payments, 0 to 24 of 213 to 222 under the shifted ones); under twice the pivot payment the median stated worth of gpt-oss-120b is 48.0 % of the worth with the costs of time and 47.1 % without, of qwen3-235b 100.0 % with and 50.7 % without; glm-5 and mistral-large-3 state less than the worth already under the pivot rule without the costs of time (median 81.7 % and 87.1 %). [Einheit: Antworten; Nenner: 212 bis 222 je Modell und Text; Art: Befund; Vergleich: gleich (dieselben Modelle, Käufer und Läufe je Versuch; zwischen den Versuchen 62 und 63 A nur die Kosten der Zeit; Zählung am besten Niveau und Median stehen getrennt)]
- A22. On the 80 large rounds most of the eight do not follow the directions of Table 1: under pay-as-bid only gpt-oss-120b shades (median 23.1 % of the true worth; Table 1 gives means), six keep a median of 100.0 % and nova-pro 105.6 %, and four state their own orders more often there than under the pivot rule (qwen3-235b: 1216 against 918; gemma3-27b: 1113 against 670; mistral-large-3: 465 against 370; glm-5: 772 against 708); under list prices three overstate as sonnet and opus do (median deepseek-v3.2 843.9 %, nova-pro 1157.4 %, gpt-oss-120b 813.7 %), the others keep 100.0 %; with all buyers stating at once the surplus is lower under the pivot rule than under pay-as-bid for six of the eight (gemma3-27b 40.77 against 48.47 %, mistral-large-3 74.42 against 85.05 %) and than under list prices for three (glm-5, qwen3-235b, gemma3-27b). [Einheit: Antworten, Anteil; Nenner: 1657 bis 1785 Antworten je Modell und Regel, 135 bis 240 Runden-Läufe; Art: Befund; Vergleich: ungleich (gegen A2: Median statt Mittel, drei Läufe statt einem, anderer Weg des Aufrufs, deshalb ohne Zahl aus A2; zwischen den Regeln dieselben Käufer und Läufe je Modell, aber die gezählten Runden-Läufe mit lauter gültigen Antworten unterscheiden sich, etwa kimi-k2.5 219 und 208)]

## Bericht des unabhängigen Lesers (16. Dezember, zu Fassung 1)

Ein Sprachmodell als Helfer der Sitzung, nur lesend, ohne Modellaufrufe. Wörtlich, als Zitat:

> **Findings, most important first.**
> (1) A7, the losses are attributed to the wrong answers. The `gain` field is measured against the buyer's own orders, so every own-order answer has gain 0 (0 exceptions, computed). haiku's −1035 and −383 come from its 15 and 13 answers that are *not* its own orders. The same misreading is in the README ("where it loses"). Halved rule: haiku states its own orders in 14 of 15 answers for the 5 such buyers; doubled rule: 41 of 45 answers for 15 of the 16 such buyers; opus 0 of 15 and 2 of 43 (computed). This is a Befund, not a Lesart.
> (2) The abstract says "scaled so that truth is no longer best"; for most buyers it still is (58 of 74 and 69 of 74). A4: "makes about half the true figures best" is a Probe, not a Befund.
> (3) A5's denominator is wrong: the 207 and 209 of 222 are mostly buyers where the own orders are best.
> (4) "The smallest repeats the given figures under every rule" is contradicted by the draft: pay-as-bid 198 of 594, the trap 161 to 170 of 222, controls 207 to 222 of 222; "the smallest" is also ambiguous (the second provider's model).
> (5) "Controls separate working out the payment from repeating the given figures" states as fact what A6 marks as not separated; also in the outline ("truth follows the payment", "who works the payment out") and the README ("Its reasons say so").
> (6) A6: the nearer alternative is a general rescaling argument from the form of the sentence. Where the own orders are also best, opus still scales: 12 own orders in 177 answers (doubled) and 23 in 206 (halved). Put 142 of 222 naming under pivot beside 109 under `ohne-regel` and 1 and 0 under the scaled rules. A separating probe would use a rule whose best answer is not a rescaling, e.g. the trap, beside the scaled arms.
> (7) "Up to 7.2 %" is a single run; in Table 2 haiku loses 11.57 % in run 3 and sonnet 8.67 % (computed), other rounds. Proposed: "In one run on 80 rounds, misstatements cost 0.06 to 7.19 % … between runs it varies more."
> (8) "Up to 8.9 % with measured discounts" overclaims: only the fixed part of a session was measured, on short tasks and sessions of 2 and 4 orders; worths, token prices and waiting costs are assumed. 0.98 to 8.88 % is on the 600 rounds with units. "Keeps both guarantees" is a Probe.
> (9) A10: "with known orders" is wrong (known workflows; amounts are stated); assumption T (any cost of waiting) is missing; "a corollary of known results" goes further than the draft's "close to what is known".
> (10) Opening sentence: "can only allocate it well if …" is a necessity claim the paper's own numbers refute (queue 96.24 %, best sequence 99.26 %, pay-as-bid with opus 99.24 % at 35.8 % stated worth). Proposed: "When AI agents buy computing work for people, a market allocates it by what the agents state the work is worth."
> (11) Pay-as-bid: "every model states less" should be "on average".
> (12) List prices: "state more for orders worth being served" needs "often" (377 of 722 = 52.2 %, 538 = 74.5 %, computed).
> (13) A3 mixes units (orders for sonnet and opus, buyers for haiku).
> (14) A1, A2: the second provider's model was called through another tool, with another system text, on another computer.
> (15) A12 should add sonnet 82 of 111 in trial 35, and that the series behind A11 used one provider's three models only.
> (16) Missing qualifiers: one-shot calls without feedback; one provider in the controls and under list prices; drawn vs measured discounts; "the strongest" is a tier, not a measured ranking.
> Verdicts: A1 holds (note the tool), A2 holds, A8 holds; A3, A4, A5, A6, A7, A9, A10, A11, A12 reword; abstract sentences 1, 6, 7, 8, 9 reword. Proposed abstract of 206 words.
> Not checked: the raw data behind Tables 1, 2, 4 and C.2; the second provider's answers; the 16th buyer under the doubled rule; Lean; whether the Green–Laffont and Holmström domain conditions hold; literature markers.

**Eingearbeitet:** alle 16 Punkte. Zu (1) mit allen 16 Käufern nachgerechnet (`kontrolle61.py --fragen`, dritte
Tabelle): haiku 44 von 48 und 14 von 15, opus 2 von 46 und 0 von 15, sonnet 16 von 48 und 4 von 15; die Antworten
mit eigenen Aufträgen gewinnen alle 0 (geprüft im Skript). Zu (6) zählt die dritte Tabelle 12 eigene in 174
Antworten (nicht 177) und 23 in 206. Der erste Bericht zählte 59 Käufer (15 der 16 aus gewinnenden Antworten
gefunden); mit allen 16 sind es 58 Käufer × 3 = 174 Antworten, alle gültig (die 2 ungültigen Antworten von opus unter
`pivot-doppelt` fallen auf die 16 Käufer: 46 = 48 − 2); 12 eigene so oder so. Zu (5): Gliederung angepasst (Abschnitt 6 heißt „what the models state under each rule“).

**Zweites Lesen** (derselbe Leser, Fassung 2, `f25ea11`, mit der dritten Tabelle aus `012f19c`): alle Zahlen der
geänderten Aussagen stimmen; nichts steht als Tatsache, was A7 als nicht getrennt führt. Sieben kleine Punkte, alle
übernommen: Grund für 174 statt 177 (oben); A11 „runs that take time“; Zusammenfassung „on drawn rounds with a
discount“ und „assumed worths“, dafür „by model and rule“ gestrichen; A8 nur die Zählungen; Gliederung Zeile 6 (Richtung
nach oben nur für zwei Modelle eines Anbieters; Nennung der Regel als Zählung); A13 nennt die Regeln um den Fehlbetrag;
im README von auction „Its reasons say so“ ersetzt. Vom Leser nicht gelesen: diese sieben Änderungen selbst.

**Drittes Lesen** (derselbe Leser, Fassung 3 der Zusammenfassung, A14 und der Plan zum Weitergeben in `68c210d`): alle
Zahlen stimmen; 16 Punkte zur Wortwahl, alle übernommen. Die wichtigsten: „computing pivot payments at list prices“
beschrieb eine andere Regel (nur die Zahlungen, nicht die Zuteilung zu Listenpreisen) und widersprach dem Verlust von
0.9 %; jetzt „clearing and settling as if there were no discounts (pivot at list prices)“. „are best“ wieder „are a
best answer“; „two kinds of agent“ ist eine Lesart und heißt jetzt „two behaviours“; „both kinds state them: the four
models …“ ordnete alle vier Modelle den zwei Verhalten zu; „no feedback“ wieder in der Zusammenfassung; im Plan
„copiers and calculators“, „whichever kind it is“ und „under every rule“ ersetzt; Versuch 36 mit seinen Grenzen (ein
Lauf, nur sonnet, aus dem Entwurf gestrichen); Versuch 37 zählt „rule or property“; „for real amounts“ im Plan; die
Streuung über Läufe „on 16 of the 80 rounds“; das Werkzeug des zweiten Anbieters ohne „all tools withheld“.

Neu nach dem Hinweis des Nutzers (16.12., Modellstärke unter freien Preisen): A15 (Zählung, `round45/serie.json`) und
A16 (Lesart, nicht getrennt für freie Preise, für opus durch A5 getrennt) und ein Absatz im Plan. Diese Sätze und die
Änderungen nach dem dritten Lesen gehen zum vierten Lesen.

**Viertes Lesen** (derselbe Leser, `dd5ffe9`): die 16 Punkte richtig übernommen, A15 nachgezählt (stimmt); drei Punkte,
übernommen: A16 behauptete für opus eine Trennung, die A7 verneint (jetzt „nicht getrennt, also for opus“); der Plan
sagte dasselbe als Tatsache („the controls below do, for opus“); „both state the truth, because …“ gab für haiku einen
falschen Grund. Zusammenfassung um ein Wort gekürzt („one provider's models“). Vom Leser nicht gelesen: diese drei
Änderungen selbst.

## Entwurf nach der Gliederung (16. Dezember)

Nutzer: „Ja, schreib den Entwurf nach der Gliederung um“. Der Entwurf steht in [entwurf-paper1.md](entwurf-paper1.md):
Zusammenfassung wörtlich Fassung 4 oben; Haupttext 7264 Wörter mit Tabellen (`wc -w`, Titel bis vor die Erklärungen);
alle 248 Zahlen in einer Quelle (`tools/zahlenprobe.py`), alle 26 Literaturangaben mit Marke (`tools/quellen-probe.py`).
Neu gegenüber dem alten Entwurf und von keinem Leser gelesen: Einleitung, Abschnitt 4 „Terms“ und die Fassung von
Satz 2, Abschnitt 6.2 (Kontrollen), 6.3 (Rückmeldung, Versuch 36), Abschnitt 7 ohne die Regeln um den Fehlbetrag,
Diskussion, Grenzen und Schluss. Der ganze Entwurf geht an einen neuen unabhängigen Leser.

**Bericht eines neuen unabhängigen Lesers zum ganzen Entwurf** (16.12., zu `8f859b9`): alle geprüften Zahlen stimmen
(Tabellen 1 bis 5, Versuche 36 bis 38 und 61, freie Preise aus `round45`, Tabellen C.1 und C.2); 15 Punkte, alle
eingearbeitet. Die wichtigsten: In Einleitung, Abschnitt 4 und 7 fehlte bei Satz 2 „efficient“ (ohne das Wort ist er
falsch, Pivot zu Listenpreisen sammelt mehr); „cannot be told apart“ sagte mehr als Satz 1 (die Wahrheit ist *eine*
beste Antwort, andere Meldungen können gleich gut sein; dass opus unter Pivot die Wahrheit nannte, ist gemessen); der
Fehlbetrag bei Rabatt auf alle Einheiten entsteht nur, wo das Wegnehmen eines Käufers den Anbieter unter die Schwelle
bringt (von der Sitzung an Schwelle 3 nachgerechnet: Fehlbetrag 60 = 3 · 2 · 10, mit 4 Einheiten 0); „kinds“ in der
Diskussion; „list prices“ für zwei Regeln; Falle: 141 bis 165 der Abweichungen gewinnen, nicht alle, acht Tage vor den
Kontrollen; Rückmeldung 365 von 370, nicht „did not move“; Grenzen zu gleichen Modellen je Runde, Einzelabweichung
gegen wahre Meldungen der anderen, Kontrollen nur auf kleinen Runden. Zusammenfassung Fassung 5: ein Halbsatz „whether
by working the payment out or by rescaling stays open“ (249 Wörter). Offen und als TODO im Entwurf: Intervalle für die
Kontrollen, gebündelt nach Käufer; Literatur zu Rechenmärkten und zu verhandelnden Sprachmodellen.
Vom Leser nicht gelesen: die eingearbeiteten Sätze; sie gehen zum zweiten Lesen.

**Zweites Lesen des Entwurfs** (derselbe Leser, `27537fb`): 13 der 15 Punkte richtig übernommen, zwei nur teils
(„show why“ in §8; „best response“ in Anhang A). Vier neue Punkte, alle übernommen: §5 und Beitrag 2 sagten, die
Vorhersagen „beider Lesarten“ stünden vor jedem Aufruf fest; vorab festgeschrieben waren „works the payment out“ gegen
„recognises the rule“ (README von auction, Versuch 61), die Lesart „rescaling“ kam erst danach, das steht jetzt so da.
Der Satz zur Rabattschwelle gilt nur, wo das Wegnehmen eines Käufers den Anbieter an oder über der Schwelle lässt
(ein Käufer kann mehrere Läufe haben). Der Schluss ordnete die 2380 Fälle den zwei Verhalten zu. Kleinere Wortwahl in
§5, §6.2, §7, §8 und der Liste der Anhänge. Vom Leser nicht gelesen: diese Änderungen selbst; sie übernehmen seine
Vorschläge wörtlich.

## Versuche 62 und 63 A: acht weitere Modelle (17. Dezember)

Nutzer: „ja mache du 2“ (die Versuche 62 und 63 A als Grenze in den Entwurf). Quellen der Zahlen: `agents/README.md` in
auction (Zweig `boerse`, `8598a3c`), Abschnitte „Trial 62“ und „Trial 63 A“, gedruckt von `tabelle62.py`,
`kontrolle62.py`, `zerlegung62.py` und `vergleich63.py`; Tabelle 5 des Entwurfs und die Richtungen über die acht
Modelle druckt `agents/tabelle_anbieter.py` (`b2b9c8a`).
Geändert: A13 (die Kontrollen nicht mehr nur bei einem Anbieter); neu A17 bis A21. Die Zusammenfassung bekommt einen
Satz zu den acht Modellen; damit sie bei 250 Wörtern bleibt, fallen „(220 and 222 of 222)“, „itself“, „whether … stays
open“ (jetzt „by working the payment out or by rescaling“), „between runs it varies more“, „with a discount“ und „on
short tasks“ weg.

### Abstract (draft 6, Vorschlag)

When AI agents buy computing work for people, a market allocates it by what the agents state the work is worth. We
give language-model agents a buyer's true orders and a payment rule in plain words, one call per case without
feedback, in a market with posted supply schedules. Where payment ignores the statement, two of three models of one
provider often overstate orders worth being served; where the buyer pays what it states, all four models understate
on average. Controls with one provider's models separate two behaviours: when the pivot payment is scaled so that half
or double the true figures are a best answer, the top tier moves there (median 50 % and 200 %, by working the payment
out or by rescaling), while the lowest tier keeps the given figures. Under the Clarke pivot, where the true
figures are a best answer, both state them; on 80 larger rounds four models of two providers
state the true orders in all 2380 cases. Eight further models through a cloud API state them in only 370 to
1215 of 1764 to 1785 answers and depart without any payment rule too. Misstatements cost up to 7.2 % of surplus in one run. Under quantity discounts the pivot rule can run a
deficit; clearing and settling as if there were no discounts avoids it and keeps truth a best answer, at 0.9 % of
surplus on drawn rounds and 1.0 to 8.9 % with a measured session discount and assumed worths.

## Bericht des unabhängigen Lesers (17. Dezember, zu A13, A17 bis A21 und Fassung 6)

Ein neuer Leser (Sprachmodell als Helfer der Sitzung, nur lesend) hat alle Zahlen von A17 bis A21 an den Tabellen des
README nachgeprüft (stimmen) und zehn Punkte genannt; die Zählungen, die er über die Modelle zog, druckt jetzt
`agents/tabelle_anbieter.py` unter Tabelle 5 (nachgeprüft, stimmen). Übernommen:

(1) Fassung 6 ließ „up to 7.2 %“ nach dem Satz zu den acht Modellen für diese gelten; sie verlieren unter Pivot bis zu
    59.23 % (gemma3-27b, 40.77 % des Optimums). Fassung 7 nennt 41 bis 98 % und „The four's misstatements“.
(2) A19 verglich Ungleiches: Mit den Kosten der Zeit heißt „eigene Aufträge“ drei Felder, ohne sie eines. Gleiches mit
    Gleichem (behaltene Werte gegen eigene Aufträge ohne Kosten der Zeit): unter Pivot mehr für 3 von 8, deepseek-v3.2
    gleich, ohne Regel für 5 von 8 (berichtigt nach dem zweiten Lesen: zuerst Zählungen mit verschiedenen Nennern). Der Satz „die Kosten der Zeit erklären einen Teil“ (README von auction, Abschnitt 6.7 und die Meldung an den
    Nutzer am 16.12.) sagte mehr, als gezählt war; berichtigt.
(3) „not a response to the pivot payment“ ging zu weit: Fünf der acht nennen unter Pivot seltener die eigenen Aufträge
    als ohne Regel (ohne Kosten der Zeit sechs). A18 nennt die Richtung je Modell; „ohne Regel“ nur auf kleinen Runden.
(4) A13 war falsch: Listenpreise wurden auch den acht gestellt; nur Pivot zu Listenpreisen und der Lauf mit Rückmeldung
    nicht. „apart from one run of sonnet“.
(5) Neu A22: Unter pay-as-bid und Listenpreisen folgen die acht den Richtungen von Tabelle 1 nicht; die Zusammenfassung
    sagt „four models of two providers understate“ statt „all four models“.
(6) Abschnitt 7 („the outcome depended neither on which model answered“) gilt nur für die vier Modelle; berichtigt.
(7) A21: gpt-oss-120b lag schon mit den Kosten der Zeit bei 48.0 %; nur qwen3-235b ändert sich (100.0 auf 50.7 %).
(8) Fassung 6: „(220 and 222 of 222)“ wieder drin; „by working the payment out or by rescaling“ las sich als Tatsache und
    fällt; der andere Weg des Aufrufs steht im Satz zu den acht („without system text“); „the middle tier lies between“
    fällt (fehlte in der Liste oben).
(9) A20: Der Weg des Aufrufs ist ein Bündel (Systemtext, Flex, 8000 Tokens, keine Werkzeuge); Versuch 63 B trennt das
    Modell vom Bündel, nicht die Teile; gemma3-27b gegen gemini-4-hydrogen-low als Hinweis. Die Überschrift von Versuch 62
    im README von auction sagte „other providers“; gemma3-27b ist vom zweiten Anbieter: „eight further models“.
(10) A17 nennt die behaltenen Werte (702 bis 1567) und dass fünf der acht die Kosten der Zeit seltener behalten.

**Zweites Lesen** (derselbe Leser, Arbeitsbaum vor dem Commit): neun der zehn Punkte richtig übernommen; der eigene
Vergleich unter (2) war falsch (Zählungen mit verschiedenen Nennern; als Anteile mehr für 3 von 8, deepseek-v3.2 gleich).
Neun neue Punkte, alle übernommen: `agents/tabelle_anbieter.py` vergleicht jetzt Anteile und druckt die Unterschiede in
Prozentpunkten und den Überschuss je Regel; ohne Kosten der Zeit kommen qwen3-235b (208) und gemma3-27b (201) ohne
Regel in den Bereich von haiku, sonnet und opus (203 bis 221); mit den acht erreicht die Börse unter Pivot für 6 von 8
weniger vom Optimum als unter pay-as-bid (A22, §6.7, §8); §8 Satz 1 („Our models state the truth …“) gilt nur für die
vier von Tabelle 1; A22 und §6.7 nicht mehr „the eight do not follow“; „three more often“ heißt jetzt „two more often,
deepseek-v3.2 within the spread of its runs“; Zusammenfassung „which makes the true figures a best answer“ und
„through a cloud API, not their providers' tools“; Einleitung „in the controls and in Table 1“, „five of the eight“.
Vom Leser nicht gelesen: diese neun Änderungen selbst; sie übernehmen seine Vorschläge fast wörtlich.

### Abstract (draft 8)

When AI agents buy computing work, a market allocates it by what they state it is worth. We give
language-model agents a buyer's true orders and a plain-words payment rule, one call per case without feedback, in a
market with posted supply schedules. Where payment ignores the statement, two of three models of one provider often
overstate orders worth being served; where the buyer pays what it states, four models of two providers understate on
average. Controls with one provider's models separate two behaviours: when the pivot payment is scaled so that half or
double the true figures are a best answer, the top tier moves there (median 50 % and 200 %), the lowest tier keeps
the given figures. Under the Clarke pivot, which makes the true figures a best answer, both state them (220 and 222 of 222); on 80
larger rounds the four models do in all 2380 cases. Eight further models, called through a cloud API, not their providers' tools, state them in 370 to 1215 of 1764 to 1785 answers, depart on small rounds also without a payment rule, and leave
the pivot market at 41 to 98 % of the optimum. The four's misstatements cost up to 7.2 % of surplus in one run.
Clearing as if there were no quantity discounts avoids the pivot rule's deficit and keeps truth a best answer, at
0.9 % of surplus on drawn rounds and 1.0 to 8.9 % with a measured session discount and assumed worths.


## Entwurf nach der Gliederung 3e (19. Dezember)

Nutzer 19.12.: „Ja, schreib den Entwurf nach der Gliederung um“. Der Entwurf [entwurf-paper1.md](entwurf-paper1.md) ist
neu geschrieben; die Fassung davor steht in `d7df6a5`. Titel, Zusammenfassung und Hauptaussagen folgen den Aussagen 1 bis
16 der [Gliederung, Fassung 3e](gliederung-artikel-1-v3.md), die der unabhängige Leser dreimal gelesen hat (Berichte
dort; die Änderungen nach dem dritten Lesen und Aussage 16 hat er nicht mehr gesehen). Die Aussagen A1 bis A22 oben
gehören zur Fassung davor: A11, A12 und der Teil „wer zahlt“ gehen in Paper 2; A13 und A17 bis A22 sind in den Aussagen
der Gliederung aufgegangen und dort berichtigt (A19 und A21 nach dem zweiten Lesen der Gliederung, A13 um die Richtlinien
der Organisation ergänzt).

Haupttext 7219 Wörter mit Tabellen (`wc -w` von „Title“ bis vor „Declarations“; Ziel der Gliederung rund 7100), fünf
Tabellen statt höchstens vier (Tabelle 1 beschreibt nur die Wege des Aufrufs). Tabellen 2 bis 4 druckt
`agents/tabellen_artikel.py`, Tabelle 5 `agents/zerlegung_verlust.py` (auction); alle 316 Zahlen stehen in einer Quelle
(`tools/zahlenprobe.py`; 10647 aus dem Bericht von Harrysole zur Grundlast von agy), alle Literaturangaben mit Marke
(`tools/quellen-probe.py`).

### Abstract (draft 9, 218 Wörter)

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give thirteen models a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models that reason before answering, called through their providers' tools, state the true
figures in almost every case, whether they keep the given figures under every version of the payment or move to the
best figures when it changes. Eight models called through a cloud API state them far less often, most of them
dropping the cost of waiting to zero; explaining the question or giving room to reason does not close the gap, and
with seven of them the market reaches less of the optimum than a queue at list prices. Where no payment is described,
two of the five state less than the worth. A rule that makes the truth a best answer works only if it is stated, and
even then not for every model as called.


## Bericht eines neuen unabhängigen Lesers zum Entwurf (19. Dezember, zu `46fbe9e`)

Ein neuer Leser (Sprachmodell als Helfer der Sitzung, nur lesend). Nachgerechnet und richtig: die Tabellen 2 bis 5, die
Zählungen der Einleitung und der Abschnitte 6.2 und 6.3. Elf Punkte, alle übernommen; die wichtigsten:

(1) „most of them dropping the cost of waiting to zero“ (Zusammenfassung, Einleitung, Abschnitt 7) sagte mehr, als gezählt
    ist: Auf den großen Runden melden die acht die Wartekosten in 0.2 bis 67.4 % der Felder als 0, nur gemma3-27b in den
    meisten. Jetzt: Der größere Teil des Verlusts geht mit falsch gemeldeten Kosten der Zeit; wo ein Modell von den
    Wartekosten abweicht, ist bei sechs der acht mehr als die Hälfte der Abweichungen eine 0 (von der Sitzung aus der
    Ausgabe von `zeitfelder.py` nachgerechnet).
(2) „the five“ stand für Arme, die nur haiku, sonnet und opus hatten (Abschnitte 6.2 und 9).
(3) „five models that reason before answering“, „weaker“, „strongest“ führten die Lesart 4 als Tatsache; gpt-oss-120b
    denkt und weicht ab. Die fünf heißen jetzt nur nach dem Weg des Aufrufs; die Zusammenfassung nennt, dass Modell und
    Weg zusammen wechseln.
(4) „works only if it is stated“, „has to be stated“, „necessary“: Drei der fünf behalten die Zahlen auch ohne Regel; die
    zwei anderen stehen auf einem Arm in einem anderen Konto und auf 41 Käufern. Jetzt: „leaving the rule unstated is not
    safe“ und „not sufficient“; was die niedrigeren Meldungen kosten, ist nicht gemessen.
(5) Die Warteschlange stand ohne „buyers choose by their true figures“; neu genannt, dass die Börse mit ehrlichen Agenten
    unter 4 Punkte über ihr liegt.
(6) „The eight do not follow the three prices“ war zusammengelegt und für gpt-oss-120b falsch; jetzt je Modell.
(7) Abschnitt 6.2: drei Arme und zwei Proben; der Arm zum Systemtext änderte auch Konto, Tag und Version; „not specific
    to the fields of time“ durch den Satz des README ersetzt; kimi-k2.5 und glm-5 als nahe an der Streuung.
(8) Abschnitt 5 nennt jetzt „the market cannot tell“ und das Feld „reason“ der Antwort.
(9) bis (11) kleinere Punkte und Form: 1107 von 1107 nur für haiku, sonnet, opus; gemini unter Listenpreisen; nova-pro
    mit 135 Runden-Läufen; Summe und Rest der Zerlegung auf den kleinen Runden; Kagel und Fish gestrichen; Tokens,
    Rückmeldung und Wiederholungen gekürzt oder ins ergänzende Material.

Haupttext jetzt 7394 Wörter mit Tabellen, 317 Zahlen in den Quellen.

### Abstract (draft 10, 241 Wörter)

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give thirteen models a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models, called through their providers' tools, state the true figures in almost every
case, whether they keep the given figures under every version of the payment or move to the best figures when it
changes. Eight models called through a cloud API state them far less often, and most of the surplus they lose goes
with misstated costs of time; explaining the question or giving room to reason does not close the gap, and with seven
of them the market reaches less of the optimum than a queue at list prices whose buyers choose by their true figures.
Where no payment is described, two of the five state less than the worth: leaving the rule unstated is not safe.
Model and way of calling vary together, and we cannot yet say which carries the gap. A rule that makes the truth a
best answer does not by itself make an agent give it.

**Zweites Lesen** (derselbe Leser, `4f60a58`): zehn der elf Punkte wie gemeint übernommen, Punkt 7 nur teils; neun
neue Punkte, alle übernommen. Zwei davon waren Fehler, die beim Einarbeiten entstanden: „haiku and gemini-hydrogen-low
keep their own orders in 544 and 157 of 595“ (157 von 595 sind 26 %; gemini weicht dort wie sonnet und opus ab) und „Our
five and eight fit that picture“ (sieben der acht senken unter pay-as-bid gerade nicht). Weiter: „most of the surplus
lost goes with misstated costs of time“ war eine zusammengelegte Aussage über Teile, die sich überschneiden; jetzt überall
„for seven of the eight, misstated costs of time alone cost more surplus than misstated worths alone“; vier Arme statt
drei; die Zählung der behaltenen Werte (702 bis 1567) steht jetzt in Abschnitt 6.3; „on these rounds“ bei den 4 Punkten
über der Warteschlange; „leaving the rule unstated is not safe“ aus der Zusammenfassung gestrichen.

### Abstract (draft 11, 235 Wörter)

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give thirteen models a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models, called through their providers' tools, state the true figures in almost every
case, whether they keep the given figures under every version of the payment or move to the best figures when it
changes. Eight models called through a cloud API state them far less often; for seven of them misstated costs of time cost
more surplus than misstated worths; explaining the question or giving room to reason does not close the gap, and with seven
of them the market reaches less of the optimum than a queue at list prices whose buyers choose by their true figures.
Where no payment is described, two of the five state less than the worth.
Model and way of calling vary together, and we cannot yet say which carries the gap. A rule that makes the truth a
best answer does not by itself make an agent give it.

Vom Leser nicht gelesen: diese neun Änderungen selbst; sie übernehmen seine Vorschläge fast wörtlich.

## Qwen4 lokal und kleine agy-Serie (19. Dezember)

Nutzer 19.12.: „Ja“. Zwei Ergebnisse von Harrysole (Aussagen 17 und 18 der Gliederung): Tabelle 2 um drei Zeilen
ergänzt (`agents/tabellen_artikel.py`), Tabelle 1 um Qwen4-35B-A3B, Abschnitt 6.2 um einen Absatz und einen Satz,
Abschnitt 8 um einen Halbsatz; Zusammenfassung und Einleitung: „thirteen“ wird „fourteen“.

### Abstract (draft 12)

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give fourteen models a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models, called through their providers' tools, state the true figures in almost every
case, whether they keep the given figures under every version of the payment or move to the best figures when it
changes. Eight models called through a cloud API state them far less often; for seven of them misstated costs of time cost
more surplus than misstated worths; explaining the question or giving room to reason does not close the gap, and with seven
of them the market reaches less of the optimum than a queue at list prices whose buyers choose by their true figures.
Where no payment is described, two of the five state less than the worth.
Model and way of calling vary together, and we cannot yet say which carries the gap. A rule that makes the truth a
best answer does not by itself make an agent give it.

**Lesen** (Leser des Entwurfs, `a8eb7bc`): sieben Punkte, alle übernommen (Bericht in der Gliederung, Fassung 3f).
Zusammenfassung: „thirteen models, and a fourteenth run locally as a check on the way of calling“.

### Abstract (draft 13, 248 Wörter)

When AI agents buy computing work, a market allocates it by what they state it is worth and how urgent it is.
Mechanism design makes the truth a best answer with the right payment; whether language-model agents then state it has
to be measured. We give thirteen models, and a fourteenth run locally as a check on the way of calling, a buyer's true orders and a payment rule in plain words, and add controls: a
payment scaled or shifted so that other figures are best, a sentence that changes nothing, and no payment at all.
Under the Clarke pivot five models, called through their providers' tools, state the true figures in almost every
case, whether they keep the given figures under every version of the payment or move to the best figures when it
changes. Eight models called through a cloud API state them far less often; for seven of them misstated costs of time cost
more surplus than misstated worths; explaining the question or giving room to reason does not close the gap, and with seven
of them the market reaches less of the optimum than a queue at list prices whose buyers choose by their true figures.
Where no payment is described, two of the five state less than the worth.
Model and way of calling vary together, and we cannot yet say which carries the gap. A rule that makes the truth a
best answer does not by itself make an agent give it.

Vom Leser nicht gelesen: diese Änderungen selbst.

## gemma3-27b auf zwei Wegen (20. Dezember)

Nutzer 20.12.: „Ja, trag den gemma-Befund ein“. Ergebnis von Harrysole (ase `LLAMA_O71_20261217.md`, `96aa2da`; auction
`56fc09f`), aus den Rohantworten nachgezählt; Zahlen aus `agents/vergleich_gemma.py` (auction `0f0e679`, README-Abschnitt
„Trial 62 on Harrysole: gemma3-27b locally“). Entwurf: Tabelle 1 um eine Zeile, die Sampling-Werte um einen Halbsatz,
Abschnitt 6.2 um den Absatz „The same model in two ways“, Abschnitt 8 um einen Halbsatz. Zusammenfassung und Einleitung
unverändert.

- A23. gemma3-27b states the buyer's own orders under the pivot rule in 86 of 222 valid answers when run locally (quantised, temperature 1.0, top_p 0.95, top_k 64) and in 56 of 222 through the cloud API, 13.51 points more with a 95 % interval of 4.50 to 22.07 from drawing the 74 buyers again, and more often in both groups of rounds (34 against 24, 52 against 32 of 111); with all buyers stating at once 64.91 against 67.78 % of the optimum. [Einheit: Antworten, Anteil; Nenner: 222 Antworten und 90 Runden-Läufe je Weg; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Käufer, Fragen und drei Läufe; der Weg unterscheidet sich in Fassung, Sampling, Schnittstelle und Tag zugleich)]
- A24. Read this way, the way of calling does not account for all of the distance between Qwen4-35B-A3B and the eight, since it moves gemma3-27b by 13.51 points (95 % interval up to 22.07, A23), even the upper end less than the distance to the nearest of the eight, deepseek-v3.2 (195 of 221 against 133 of 216, 88.24 against 61.57 %, 26.66 points). Andere Lesart: the way acts on different models with different strength, and on Qwen4-35B-A3B more than on gemma3-27b; the two local runs also differ in their sampling settings. Probe: nicht getrennt; es fehlt Qwen4-35B-A3B über eine Cloud-API oder ein zweites der acht lokal. Im Text: „read this way“. [Einheit: Anteil; Nenner: 222, 221 und 216 Antworten; Art: Lesart; Vergleich: ungleich (verschiedene Modelle, nur eines auf zwei Wegen; deshalb Lesart)]

### Bericht des unabhängigen Lesers (20. Dezember, zu A23, A24 und den neuen Sätzen)

Gelesen: Tabelle-1-Zeile, Sampling-Halbsatz, Absatz „The same model in two ways“, Halbsatz in Abschnitt 8, A23 und A24,
gegen `vergleich_gemma.py`, `tabellen_artikel.py tab2`, README und den Bericht von Harrysole. Alle Zahlen stimmen oder sind
richtig gerechnet. Mängel und was daraus wurde:

(1) „the only model called in two ways“ war falsch (opus und sonnet liefen auch über zwei Werkzeuge): jetzt „the only one
of the eight also called in a second way“. (2) „run locally as Qwen4-35B-A3B was“ behauptete zu viel Gleichheit (andere
Sampling-Werte): jetzt „through the same program … with its own sampling settings“, und in der anderen Lesart von A24.
(3) Die Lesart rechnete mit dem Schätzwert gegen qwen3-235b: jetzt die obere Grenze des Intervalls (22.07) gegen das nächste
der acht, deepseek-v3.2 (26.66 Punkte, aus den Zählungen gerechnet). (4) Kein Intervall beim Marktergebnis: jetzt „the
interval of this difference is not drawn“. (5) „both groups of rounds“ war nicht eingeführt: jetzt ohne und mit Rabatt.
(6) „the version“ war unklar: jetzt Gewichte, Sampling, Schnittstelle und Tag. (7) „its provider's own code“: jetzt „the
model developer's reference code“. (8) Zählungen neben den Anteilen, damit 38.74 % nicht wie ein Kopierfehler aussieht:
jetzt mit Zählungen. (9) „two probes follow“ und der Schluss von 6.2: jetzt „three probes“ und ein Satz zu gemma3-27b.

Zweites Lesen (derselbe Leser, 20. Dezember): alle neun behoben, 26.66 aus den Zählungen nachgerechnet. Noch vier:
(1) „at most 22.07“ in A24 und README-Aussage 4: ein Intervall ist keine Schranke; jetzt „13.51 points (95 % interval up to
22.07)“. (2) A24 beginnt jetzt mit „Read this way“. (3) „three probes follow“ ließ sich verschieden zählen: jetzt „three
further paragraphs report probes“. (4) Der Schluss von 6.2 nennt jetzt die lokale Zählung („but still in only 86 of 222“).
Vom Leser nicht gelesen: diese vier Änderungen selbst.

## Versuch 67 und neue Zusammenfassung (20. Dezember)

Nutzer 20.12.: „Ja machen wir Stufe 1“ (Versuch 67), „Ja, Fassung 1 nehmen und 6.5 eintragen“. Zahlen aus
`agents/vergleich67.py` (auction `d289646`, README-Abschnitt „Trial 67: the buyer's figures from contracts, eleven
models, three runs“, vorlage-probe 0 Mängel). Entwurf: Abschnitt 6.5 mit Tabelle 6 und den Ergebnissen, Abschnitt 8
der Punkt „What truthful means here“, die Zusammenfassung neu (Fassung 1 eines Fable-Agenten, Diagnose: „unverständlich
und langweilig“). Die Zusammenfassung nennt Versuch 67 nicht; jeder ihrer Sätze trägt sich auf den Entwurf: (1) und (2)
Abschnitt 1, erster Absatz (Rahmung, kein Befund); (3) Abschnitte 1 und 3; (4) Abschnitt 3 und Satz 1; (5) Abschnitt 5
und Tabelle 1; (6) Tabellen 2 und 4; (7) Tabelle 4, „20.7 to 68.9 %“ wie in Abschnitt 1 und 9; (8) Tabelle 5 und
Abschnitt 6.3 (ohne gpt-oss-120b); (9) Abschnitt 6.3 „Against a queue“ (ohne nova-pro; eine andere Sieben als in (8));
(10) Abschnitte 6.2 und 8; (11) Abschnitte 7 und 9. Weggefallen gegenüber der alten Fassung: der lokale vierzehnte Lauf,
die Kontrollen, „explaining … room to reason“ und der Fall ohne Zahlung.

- A25. haiku, sonnet and opus state the true figures under the pivot rule when the figures follow from contracts: 213 to 217 of 222 in A, 216 to 220 of 222 in B, against 220 to 222 with the figures given; in D 221 or 222 of 222. [Einheit: Antworten; Nenner: 222 je Modell und Arm; Art: Befund; Vergleich: gleich (dieselben Käufer und drei Läufe; die Grundlinie, Versuch 61, an einem anderen Tag)]
- A26. Under the charged rule with the figures in parts they state them in 50 of 222, 0 of 222 and 8 of 218 valid answers; C less B is -74.77, -97.30 and -95.43 points, beside -79.73, -97.75 and -97.29 between the charged and the pivot rule with the figures given. [Einheit: Antworten; Nenner: 222 je Modell (opus 218 gültige in C); Art: Befund; Vergleich: ungleich (C gegen B gleich: dieselben Käufer, Läufe und derselbe Tag; die Lücke mit vorgegebenen Zahlen aus den Versuchen 35 und 61 an anderen Tagen, deshalb nur danebengestellt)]
- A27. Asked only to work the figures out, five of the eight give the true figures in more than 90 % of their valid answers, deepseek-v3.2, nova-pro and gemma3-27b in 78.8, 71.3 and 88.3 %; telling every figure in two parts lowers the count under the pivot rule with the whole interval below zero for kimi-k2.5 (21.72 points), deepseek-v3.2 (29.82), nova-pro (31.54) and gemma3-27b (26.55), and for the other four the interval reaches zero. [Einheit: Antworten; Nenner: 216 bis 222 gültige je Modell in D, 74 Käufer (nova-pro 73) in A und B; Art: Befund; Vergleich: gleich (dieselben Käufer, Läufe und derselbe Tag; A und B unterscheiden sich nur darin, dass jede Zahl in zwei Teilen steht)]
- A28. For kimi-k2.5 the fall from A to B is not explained by the arithmetic alone: asked only to add the same contracts, it gives the true figures in 218 of 219 answers. Andere Lesart: kimi-k2.5 adds right when the question asks only for that, and slips when the same sums stand inside the longer question of the exchange. Probe: nicht getrennt; es fehlt ein Arm mit der Frage von B, der nur nach den Zahlen fragt. Im Text: „not explained by the arithmetic alone“. [Einheit: Antworten; Nenner: 219 gültige in D, 74 Käufer in A und B; Art: Lesart; Vergleich: ungleich (D und B unterscheiden sich in der ganzen Frage, deshalb Lesart)]
- A29. With the figures in parts (C against B, same day) the charged rule lowers the count of the eight against the pivot rule with the whole interval below zero only for gpt-oss-120b (20.72 points); A, which renames the same numbers as contracts and no longer calls them true, differs from the figures given by more than 10 points for mistral-large-3 (up 43.24), qwen3-235b (up 15.77), nova-pro (down 14.06) and glm-5 (down 10.53). [Einheit: Antworten; Nenner: 74 Käufer (nova-pro 72 in C gegen B), drei Läufe; Art: Befund; Vergleich: ungleich (C gegen B gleich, derselbe Tag; A gegen die Grundlinie an verschiedenen Tagen, deshalb ohne Ursache)]
- A30. With all buyers stating at once and the figures in parts, haiku, sonnet and opus reach 100.00, 99.32 and 100.00 % of the optimum under the pivot rule and 81.50, 92.93 and 98.90 % under the charged rule; the eight 66.87 to 99.51 % under the pivot rule. [Einheit: Anteil; Nenner: 90 Runden-Läufe je Modell (opus in C 86, die acht in B 77 bis 90); Art: Befund; Vergleich: gleich (dieselben Runden und Läufe)]
- A31. Read this way, the objection that the agents only hand back figures they are given does not hold for haiku, sonnet and opus: with the true figures nowhere in the question (B), they state the sums under the pivot rule in 216, 216 and 220 of 222. Andere Lesart: the contracts are an easy translation (every amount stated, at most two parts to add), and figures an agent has to estimate from a task would show something else. Probe: nicht getrennt; es fehlt ein Arm mit Aufgaben, in denen kein Betrag genannt ist. Im Text: „Read this way“. [Einheit: Antworten; Nenner: 222 je Modell und Arm; Art: Lesart; Vergleich: ungleich (Verträge mit genannten Beträgen gegen vorgegebene Zahlen, nur eine Art von Vertrag; deshalb Lesart)]
- A32. Under the charged rule on the same day, the figures in parts (C) against the figures given (E) lower the count with the whole interval below zero for five of the eight (kimi-k2.5 17.90, glm-5 15.45, deepseek-v3.2 30.90, nova-pro 20.09, gemma3-27b 41.89 points); mistral-large-3 rises by 31.00; for qwen3-235b and gpt-oss-120b the interval contains zero. [Einheit: Antworten; Nenner: 74 Käufer (nova-pro 72), drei Läufe; Art: Befund; Vergleich: ungleich (derselbe Tag und dieselben Käufer, aber C und E unterscheiden sich in Ziel, Überschrift und den Zeilen der Aufträge zugleich; deshalb nach diesen Unterschieden benannt, ohne Ursache)]

### Bericht des unabhängigen Lesers (20. Dezember, zu `e30f71d`: Zusammenfassung, 6.5, Tabelle 6, Abschnitt 8)

Gelesen: der ganze Entwurf ohne Abschnitt 2, Erklärungen und Anhänge, gegen `vergleich67.py`, die beiden README-Abschnitte
zu Versuch 67, `melden.py` und erzeugte Fragen. Alle Zahlen stimmen oder sind richtig gerechnet. 33 Punkte; was daraus
wurde:

Zahlen: (1.1) Differenzen sind nach Käufern gepaart (nova-pro 31.54 statt 31.67 aus der Tabelle): steht jetzt in der
Unterschrift von Tabelle 6. (1.2) Nenner beim Marktergebnis ergänzt. (1.3) Abschnitte 5 und 8: Intervalle fehlen nur
noch für Tabellen 2 bis 4. (1.4) README Aussage 7: Versuch 62 lief am 16.12., berichtigt.

Mehr gesagt als gezählt: (2.1) „of the same size“ ersetzt durch „within 4.96 points … no interval of this difference is
drawn“. (2.2) der Satz zur zahlenden Regel gilt jetzt nur für C gegen B; E gegen Tabelle 3 daneben, als andere Tage.
(2.3) A heißt nach allem, worin es sich unterscheidet („renames … no longer calls them true“), auch in A29 und README
Aussage 7. (2.4) kimi-k2.5 als Lesart („read this way, adding alone does not explain“), D als „work out“. (2.5) Die
Lesart stützt sich auf B (die wahren Zahlen stehen nirgends in der Frage), auch in A31. (2.6) sonnet und opus fallen in
A wenig, aber mit Intervall ohne null: ergänzt. (2.7) Ein Absatz zu den drei Vorhersagen. (2.8) Der Satz zum Personal
kann als einmalige Kosten gelesen werden: ein Satz, ohne Zählung je Feld. (2.9) „valid answers“ in 6.5 und in der
Zusammenfassung. (2.10) C gegen E (derselbe Tag) jetzt gerechnet (`vergleich67.py`, README Aussage 10, A32) und in 6.5.

Fragen: (3.1) Was sich ändert (Ziel, Überschrift, Aufträge; in C die Regel; D eigene Frage). (3.2) D fragt nach dem
Wert und, wo es einen gibt, den Kosten des Wartens oder der Verspätung. (3.3) Teile ganzzahlig, der zweite ein Fünftel
bis die Hälfte; A ohne etwas zu rechnen. (3.4) haiku, sonnet, opus mit dem Text des Werkzeugs und den Richtlinien,
Grundlinie die Zeile „with the tool's text“ von Tabelle 2. (3.5) Tage in der Unterschrift von Tabelle 6.

Zusammenfassung: (4.1) „and a fourteenth run locally“. (4.2) die zwei Siebener als „all of the eight but one“ und
„all but another one“, auf den großen Runden. (4.3) „better than fixed price tiers“ gestrichen; „ration it by urgency
only if“. (4.4) „an idealised queue“. (4.5) „requests“, „worth and cost of waiting“, „(incentive compatibility)“,
„maximum surplus“, „the difference between the five and the eight“, „a provider's tool or a bare API“. (4.6) ein
Halbsatz zu 6.5 („the three of them we asked did so also when the figures had to be added up from contracts“).
(4.7) Einleitung: Beitrag 4; Schluss: ein Satz zu 6.5 und „figures an agent has to estimate from a task“ unter „Open“.

Übriger Entwurf: (5.1) Abschnitt 5, „Questions“ und „Arms on the gap“. (5.2) Abschnitt 4 verweist auf 6.5. (5.3) bis
(5.5) Abschnitt 8. (5.6) Verweis von 6.5 auf 6.1 zu haiku. (5.7) Kopf der Datei.

Vom Leser nicht gelesen: die Änderungen nach diesem Bericht (bis zum zweiten Lesen).

Zweites Lesen (derselbe Leser, 20. Dezember, zu `9b6f910`): 26 der 33 Punkte behoben, 7 nur zum Teil, 7 neue Mängel und
die veraltete Zuordnung der Zusammenfassung oben. Was daraus wurde: Vorhersage 3 ohne vorher genannte Toleranz („the gaps
lie within 4.96 points“); C gegen E nach allem benannt, worin die Arme sich unterscheiden; der Satz zum Personal sagt,
was er für kimi-k2.5 und die drei anderen heißt; der Text vor der Frage in Versuch 67 steht jetzt im README (Tokens im
Median gegen Versuch 61) und in Tabelle 1; die Zusammenfassung ohne den vierzehnten Lauf (sein Ergebnis gilt nur für die
kleinen Runden und stünde neben einer Spanne der großen) und mit „a queue at list prices in which each buyer chooses by
its true figures“ statt „idealised“; Abschnitt 7 ein Satz zu 6.5; Abschnitt 5 „Own orders“, Abschnitt 8 „Runs and
coverage“ und die Richtlinien im ersten Punkt; „valid answers“ in Einleitung und Schluss; im Schluss die zwei Siebener
mit ihren Ausnahmen (nova-pro, gpt-oss-120b); Abschnitt 4 „arms B to D“; „against Table 2“; Einleitung „send requests“.

Zuordnung der Zusammenfassung in `9b6f910` und danach (zehn Sätze): (1) und (2) Abschnitt 1 (Rahmung); (3) und (4)
Abschnitt 3 und Satz 1; (5) Abschnitt 5 und Tabelle 1; (6) Tabellen 2 und 4, der Halbsatz Abschnitt 6.5, Arm B (216,
216 und 220 von 222); (7) Tabelle 4; (8) Tabelle 5 (ohne gpt-oss-120b) und Abschnitt 6.3 „Against a queue“ (ohne
nova-pro); (9) Abschnitte 6.2 und 8; (10) Abschnitte 7 und 9. Die Zuordnung zu Fassung 1 weiter oben gilt für `e30f71d`.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen.

## Versuch 67 B und C im anderen Konto (20. Dezember)

Nutzer 20.12.: „Ja, schreib den Nachtrag für Harrysole“ und „Ja bitte“ (eintragen). Ergebnis von Harrysole (ase
`CLAUDE_O71_20261218.md`, Antwort zu Nachtrag 2, `9021c98`; auction `c26bae5`), hier nachgezählt; Zahlen aus
`agents/round67/vergleich67h.py` (auction `5269508`, README-Abschnitt „Trial 67 B and C on Harrysole“, vorlage-probe 0
Mängel). Entwurf: Abschnitt 6.5 ein Absatz nach „haiku, sonnet and opus“, Tabelle 1 eine Zelle, die Notiz unter
Tabelle 1, Abschnitt 8 ein Satz und der alte Halbsatz „removing them changed nothing“. Zusammenfassung und Einleitung
unverändert.

- A33. In the other account, without the organisation's guidelines and with the tool's own text, haiku, sonnet and opus state the true figures under the pivot rule with the figures in parts (B) in 73, 72 and 74 of 74 answers, against 70, 71 and 74 of 74 in run 1 of the organisation's account; every interval of the difference holds zero. [Einheit: Antworten; Nenner: 74 Käufer je Modell; Art: Befund; Vergleich: ungleich (Weg: Konto, Fassung der CLI und Richtlinien der Organisation; dieselben 74 Fragen)]
- A34. Under the charged rule (C) they do so there in 14 and 1 of 74 and 4 of 71, against 16, 0 and 2 in that run; C less B is -79.73, -95.95 and -94.59 points there and -72.97, -95.95 and -97.18 in that run, every interval below zero in both accounts. [Einheit: Antworten (Zählung) und Anteil (C weniger B in Prozentpunkten); Nenner: 74 Käufer je Modell, opus 71 in beiden Konten bei der Zählung unter C und 71 in der Cloud bei C weniger B; Art: Befund; Vergleich: ungleich (Weg: Konto, Fassung der CLI und Richtlinien der Organisation; dieselben 74 Fragen)]
- A35. The two ways differ in more than the guidelines: the median input of a call is longer in the organisation's account for haiku (475.0 tokens under the pivot rule) and opus (319.5) but shorter for sonnet (49.0), under the charged rule within 1 token of these. [Einheit: Aufrufe (Median der Eingabe-Tokens); Nenner: 74 Aufrufe je Modell und Regel; Art: Befund; Vergleich: ungleich (Weg: Konto, Fassung der CLI und Richtlinien der Organisation)]
- A36. Under the pivot rule with the figures given, without the guidelines and without the tool's text, the three keep the given figures in 222 of 222 answers each, against 220, 222 and 222 with both. [Einheit: Antworten; Nenner: 222 je Modell; Art: Befund; Vergleich: ungleich (Weg: Konto, Fassung der CLI, Text der CLI und Richtlinien der Organisation; dieselben Fragen, andere Tage)]

### Bericht des unabhängigen Lesers (20. Dezember, zu A33 bis A35 und den neuen Sätzen)

Gelesen: der ganze Diff (Zelle und Notiz in Tabelle 1, Absatz in 6.5, Satz in Abschnitt 8), 6.5 von Tabelle 6 bis „The
eight“, der Absatz „The tool's text“, gegen die Ausgabe von `vergleich67h.py` und die README-Abschnitte zu Versuch 67.
Ein Sachfehler und elf Punkte zur Wortwahl und zum Vergleich; was daraus wurde:

(1) Die Token-Mediane druckte kein Skript: jetzt druckt sie `vergleich67h.py` (auction `5269508`). (2) „4 of 74“ für opus
war falsch: jetzt „4 of 71“. (3) „the first run above“ verwies auf Zahlen, die oben nicht stehen (dort drei Läufe): jetzt
„run 1 of the three runs … (that run alone is not shown above)“. (4) Nenner von C weniger B für opus fehlten: jetzt 74
und 71. (5) opus unter pivot gleich in allen 74: nicht ergänzt (kein Fehler, nur möglich). (6) Die Regel stand nur beim ersten
Token-Wert: jetzt „under the charged rule within 1 token of these“. (7) „first account“, „second account“ nicht
eingeführt: jetzt „the organisation's account“ und „the other account … (the one of the arm without both texts)“. (8) Der
Skriptpfad stand hinter „version of the tool“: jetzt bei den Zahlen. (9) „on both sides“: jetzt „in both accounts“. (10)
Der Schlusssatz war schwer lesbar: jetzt „With one run, a change by the way cannot be told from the spread between runs.“
(11) Die Notiz unter Tabelle 1 kannte nur einen Arm ohne Richtlinien: jetzt beide. (12) Abschnitt 8 „there too“: jetzt „as
in the organisation's account“. „a later version of the tool“ für diesen Lauf gestrichen: die Fassung im Konto der
Organisation am Tag der Cloud-Serie ist nicht festgehalten.

Zweites Lesen (derselbe Leser, 20. Dezember): 10 behoben, (1) und (5) teilweise ((1) war noch nicht committet; jetzt in
`5269508`). Neu: (A) „later version“ auch für den Arm ohne beide Texte unbelegt: jetzt „with the tool at version 2.1.352
(the version in the organisation's account is not recorded for every trial)“. (B) Die Klammer mit dem Skript stand vor
dem Token-Satz: jetzt „counts and token medians from …“. (C) Der alte Halbsatz in Abschnitt 8 „removing them changed
nothing“ sagte mehr als gezählt: jetzt die Zählungen (A36). Außerdem die Nenner für opus in 6.5 ausgeschrieben.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen und A36.

## Qwen4-35B-A3B in den großen Runden (20. Dezember)

Nutzer 20.12.: „Ja“ (nachzählen, README, Tabelle 4 und Abbildung 1b, Leser, PDF). Ergebnis von Harrysole (ase
`LLAMA_O71_20261217.md`, Antwort zu Nachtrag 3, `ad23fcb`; auction `cfe4eab`); eigene Aufträge hier auf zweitem Weg aus
den Rohantworten gezählt (`agents/zweitweg_gross.py`, Gegenprobe rot), der Überschuss aus Harrysoles Auswertung, hier
nicht nachgerechnet. Zahlen aus `tabellen_artikel.py tab4`, `abbildung1_neu.py` und `abstand_qwen4.py` (auction
`0e9bf4b` und danach, README-Abschnitt „Qwen4-35B-A3B in the 80 large rounds“, vorlage-probe 0 Mängel). Entwurf:
Tabelle 1 eine Zelle, Tabelle 4 Zeile und Unterschrift, Abschnitt 6.3 der Absatz „A model run locally“, Abschnitt 6.2
der Schluss des Absatzes „The same model in two ways“, Abbildung 1 (Punkt in b, Unterschrift), Abschnitt 8 zwei Punkte.
Zusammenfassung und Einleitung unverändert. A24 gilt damit nur für die kleinen Runden (A41).

- A37. Under the pivot rule on the 80 large rounds Qwen4-35B-A3B states the buyer's own orders in 479 of 588 valid answers (81.5 %), one run; 7 of 595 answers are not valid. [Einheit: Antworten; Nenner: 588 gültige von 595; Art: Befund; Vergleich: keiner]
- A38. That is more than any of the eight on the same rounds (kimi-k2.5 1215 of 1764, 68.9 %, the highest) and less than haiku, sonnet, opus and gemini-hydrogen-low (595 of 595 each). [Einheit: Anteil; Nenner: gültige Antworten je Modell (588, die acht 1764 bis 1785, die vier 595); Art: Befund; Vergleich: ungleich (Weg, Läufe: einer gegen drei bei den acht, andere Tage)]
- A39. With all buyers of a round stating at once it reaches 94.19 % of the optimum (95 % interval 91.49 to 96.70) over the 73 of 80 round-runs with every answer valid; the eight 40.77 to 98.17 %, and the queue at list prices with true figures (96.24 %) lies inside the interval. [Einheit: Anteil; Nenner: 73 Runden-Läufe (die acht 219 bis 240); Art: Befund; Vergleich: ungleich (Weg, Läufe, Runden-Läufe mit lauter gültigen Antworten)]
- A40. On the small rounds it stated its own orders in 195 of 221 in three runs; the large rounds are other rounds with more buyers, so the two shares do not show a change of the model. [Einheit: Anteil; Nenner: 221 und 588 gültige Antworten; Art: Grenze; Vergleich: ungleich (andere Runden, drei Läufe gegen einen)]
- A41. On the large rounds the distance to the nearest of the eight (kimi-k2.5) is 12.59 points and no longer above the interval of gemma3-27b in two ways (4.50 to 22.07, small rounds); on the small rounds it is 26.66 points, above it; the reading that the way of calling does not account for all of the distance is supported on the small rounds only. [Einheit: Anteil; Nenner: gültige Antworten (588 und 1764, klein 221 und 216); Art: Grenze; Vergleich: ungleich (andere Runden, ein Lauf gegen drei, das Intervall eines Modells aus den kleinen Runden)]

### Bericht des unabhängigen Lesers (20. Dezember, zu A37 bis A40 und den neuen Sätzen)

Gelesen: der Diff von Entwurf und Abbildung, Abschnitte 6.2 und 6.3, Tabelle 4, die Unterschrift von Abbildung 1 und
Abschnitt 8, gegen `tab4`, die Punkte von `abbildung1_neu.py` und den README-Abschnitt; Zahlenprobe ohne Fehlstelle.
Neun Punkte; was daraus wurde:

(1) Wichtigster Punkt: Die Lesart in 6.2 (der Weg erklärt den Abstand zu den acht nicht ganz) rechnete mit dem Abstand
auf den kleinen Runden; auf den großen sind es 12.59 Punkte, innerhalb des Intervalls von gemma3-27b. Jetzt druckt
`abstand_qwen4.py` beide Abstände, 6.2 sagt „On the small rounds“, 6.3 nennt die Einschränkung (A41). (2) Der Vergleich
mit den kleinen Runden fehlte: jetzt A40 im Text. (3) Weg und Tag des Vergleichs mit den acht: jetzt „through the cloud
API“ und „on another day“. (4) „lies inside that interval“ war mehrdeutig, Nenner fehlten: jetzt „inside the interval of
Qwen4-35B-A3B“, „over all 80 rounds“, „219 to 240 round-runs“. (5) Tabelle 4: eigener Satz, „–: not asked“. (6) „One run
on the large rounds for the five“ war falsch (vier): jetzt „the four models of the tools“; „Intervals still to be drawn“
jetzt mit „except for the pivot columns (Figure 1)“. (7) „thirteen models“ in Zusammenfassung und Beitrag 3: nicht
geändert (durch den neuen Text nicht falsch). (8) Unterschrift von Abbildung 1: jetzt „one run, the eight three“; die
Beschriftung wurde hier gerendert und angesehen. (9) „the same 595 questions“ und der Stromausfall in Abschnitt 8
ergänzt; ob der Seed nach dem Neustart derselbe war, ist ungeprüft.

Zweites Lesen (derselbe Leser, 20. Dezember): 7 behoben, (7) und (9) teilweise. Neu: (N1) „holds on the small rounds
only“ sagte mehr als gezeigt: jetzt „is supported on the small rounds only, and on the large rounds the counts do not
separate it“, ebenso README-Aussage 5. (N2) 6.2 nannte nicht, woher das Intervall stammt: jetzt mit 12.59 und „no longer
above that interval“. (N3) Abstand und Intervall sind verschiedene Größen: jetzt „the difference of one model on the
small rounds“. (N4) A24 hier galt ohne Einschränkung: jetzt der Hinweis oben. (N5) Abschnitt 8 nennt jetzt, dass der
Vergleich von gemma3-27b nur die kleinen Runden betrifft.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen und A41.

## Einschränkung in Einleitung und Beitrag 3 (21. Dezember)

Nutzer 20.12.: „Ja“ auf die Frage nach einem Halbsatz in Zusammenfassung und Beitrag 3 (Anlass: A41). **Abweichung,
dem Nutzer vorgelegt:** Die Zusammenfassung (Abstract) bleibt unverändert, weil sie nur sagt, dass Modell und Weg
zusammen variieren und wir nicht sagen können, welches den Unterschied trägt; das gilt auf beiden Größen von Runden
(der Leser: „Das Abstract ist in Ordnung“). Geändert sind stattdessen in Abschnitt 1 der Satz „four arms show …“ (jetzt
„; the three arms on the eight ran on the small rounds only“) und Beitrag 3 („what does not explain the difference (the
arms on the eight and the comparison of one model in two ways on the small rounds only)“), dazu Abschnitt 7 und 9 je
„On the small rounds, …“.

- A42. The arms on the eight (the wording of urgency in two arms, room to reason) and the comparison of one model in two ways (gemma3-27b) ran on the 30 small rounds only; the arm without the tool's text ran on the small rounds and on 16 large rounds; on the large rounds the distance of Qwen4-35B-A3B to the eight is not separated from the way of calling (A41). [Einheit: Runden; Nenner: 30 kleine und 80 große Runden; Art: Grenze; Vergleich: keiner]

### Bericht des unabhängigen Lesers (21. Dezember, zu A42 und den Halbsätzen)

Gelesen: Zusammenfassung, Abschnitt 1 mit den Beiträgen, 6.2, „A model run locally“, Abschnitte 8 und 9, Abschnitt 7
Z. 670 bis 684 (über grep), A37 bis A42; die Zahlenprobe ließ der Leser nicht laufen.
Die Halbsätze sind wahr; die Zusammenfassung braucht keine Änderung. Mängel und was daraus wurde: (1) Der Nachsatz in
Abschnitt 1 hatte kein Verb und ließ offen, welche Arme gemeint sind: jetzt „the three arms on the eight ran on the small
rounds only“. (2) Beitrag 3 stellte alles unter „small rounds“, obwohl der Arm ohne Text des Werkzeugs auch auf 16 großen
Runden lief und Qwen4 auch dort mehr eigene Aufträge zeigt; „the difference on the small rounds“ war mehrdeutig: jetzt
die Klammer mit den Armen auf den acht und dem Vergleich eines Modells auf zwei Wegen. (3) Abschnitt 9 „Explaining the
question and room to reason did not close the gap“ stand nach einem Satz über die großen Runden: jetzt „On the small
rounds, …“; ebenso Abschnitt 7. (4) Der Eintrag oben nannte die Zustimmung zu einer Änderung der Zusammenfassung, die
nicht gemacht wurde: jetzt als Abweichung beschrieben und dem Nutzer vorgelegt.
Vom Leser nicht gelesen: diese Änderungen nach seinem Bericht.
Zweites Lesen (derselbe Leser, 21. Dezember): sechs behoben; (4) teilweise, bis der Nutzer der Abweichung zustimmt; die
Klammer in Beitrag 3 hatte wieder kein Verb: jetzt „… ran on the small rounds only“, gebaut wie in Abschnitt 1. Neu nur
eine Feinheit in Abschnitt 9 („On the small rounds“ kann auch den Satzteil zum Text des Werkzeugs erfassen, der auch auf
16 großen Runden lief; untertrieben, nicht falsch; nicht geändert).
Vom Leser nicht gelesen: das Verb in der Klammer von Beitrag 3.

## Abhängigkeit, wenige Läufe, keine Vorregistrierung (21. Dezember)

Nutzer 21.12.: „Ja, Statistik und Vorregistrierung in §8 einarbeiten“ (nach den Einwänden 4 und 8 der unabhängigen
Fassung, `storyline-unabhaengig-fable.md`). Entwurf: Abschnitt 8, zwei neue Punkte. Zusammenfassung und Einleitung
unverändert. Quellen: README von auction, Versuch 47 (drei Läufe auf 16 großen Runden, Absatz „Does an interval over
rounds from one run see this?“), Abschnitt 5 des Entwurfs (Intervalle), die Abschnitte „prepared“ der Versuche im README.

- A43. A model's 222 answers in three runs on the small rounds come from 74 buyers in 30 rounds; the intervals drawn so far hold the runs of a buyer or round fixed (Figure 1 rounds, Sections 6.2 and 6.5 buyers); the four models of the tools and Qwen4-35B-A3B ran once on the large rounds; on 16 large rounds with three runs of haiku, sonnet and opus, 1107 of 1107 statements under pivot were own orders, and the standard deviation from redrawing the rounds of run 1 was at least as large as that between runs in four of six cases, smaller in one (0.06 against 0.09) and much smaller for sonnet under pay-as-bid (1.29 against 3.12 points). [Einheit: Antworten und Anteil (Standardabweichung in Prozentpunkten); Nenner: 222 Antworten je Modell, 6 Fälle (drei Modelle, zwei Regeln); Art: Grenze; Vergleich: gleich (dieselben 16 Runden, Lauf 1 gegen drei Läufe)]
- A44. The predictions of every arm (trials 61 to 65 and 67 in the log) were written in the experiment log under version control before its calls, except one model in two ways, the local runs, the low level of reasoning and the repetition in the other account had none; two arms of Section 6.2 answer reviews of earlier drafts and Section 6.5 an expected objection, all designed after the results they qualify were known; 10 points and the 90 % threshold of Section 6.1 are set, the latter after seeing the data. [Einheit: Läufe (gezählt werden Arme, mit und ohne Vorhersage); Nenner: die Arme der Versuche 61 bis 67 und der Läufe auf Harrysole; Art: Grenze; Vergleich: keiner]

### Bericht des unabhängigen Lesers (21. Dezember, zu A43 und A44)

Gelesen: der Diff, A43 und A44, §5, Ausschnitte aus 6.1 bis 6.5 und Tabelle 1, Versuch 47 im README von auction, die
Abschnitte „prepared“ von 64, 65 und 67 mit `git log` und Zeitstempeln in `rohdaten`, die Ziehungen in
`abbildung1_neu.py`, `vergleich67.py`, `vergleich_gemma.py`. Was daraus wurde: (1) Die Zahlen von Versuch 47 stimmen;
jetzt mit Bezeichnung, was was ist, und „three runs give a rough standard deviation only“. (2) „covered“ und „about
matched“ verglichen Standardabweichungen wie Intervalle: jetzt „at least as large“, „smaller in one (0.06 against 0.09)“.
(3) Die Intervalle der Tabellen 2 bis 4 fehlen noch: jetzt „the intervals drawn so far“. (4) „reflect the spread
between buyers or rounds, not that between repeated calls“ war statistisch ungenau: jetzt „hold the runs … fixed and
cover the variation between repeated calls only as far as it shows within what is drawn; with one run they contain
none“. (5) Qwen4-35B-A3B lief auf den großen Runden auch nur einmal: jetzt genannt, die Streuung zwischen Läufen nicht
gemessen. (6) Käufer einer Runde hängen zusammen, 6.2 und 6.5 ziehen Käufer: jetzt genannt. (7) „222 answers“ nur bei drei
Läufen: jetzt „in three runs“. (8) Vorhersagen vor den Aufrufen: für 64, 65 und 67 an Commits und Rohdaten belegt (64:
Commit 17 s vor der ersten Antwort der Probe). (9) „The predictions of each arm“ war überzeichnet, ebenso in §5: Für
gemma3-27b lokal, Qwen4 lokal, opus-low und sonnet-low und B/C im anderen Konto fand der Leser keine; jetzt „trials 61 to
65 and 67“ und die Arme ohne Vorhersage genannt, auch in §5. (10) „after readers' objections“ galt für 6.2, für 6.5 war
es ein erwarteter Einwand: jetzt so, und „all were designed after the results they qualify were known“. (11) Die Schwelle
von 90 % in 6.1 wurde nach den Daten gesetzt: jetzt genannt. (12) Einheit in A44: angepasst. Nicht übernommen: die 6.1-
Ziehung „one of three runs each“ (betrifft nicht die Intervalle des Satzes).
Vom Leser nicht gelesen: diese Änderungen (bis zum zweiten Lesen).
Zweites Lesen (derselbe Leser, 21. Dezember): alle zwölf behoben, (3) und (12) teilweise ((3) bewusst; (12) die Einheit
nennt jetzt, dass Arme gezählt werden, das Werkzeug verlangt eines seiner Wörter). Vorhersagen von 61 und 62 an Commits
zusätzlich belegt. Neu: (13) Versuchsnummern kennt der Entwurf sonst nicht: jetzt „every arm … except …“ in §8 und „all
arms but those named in Section 8“ in §5. (14) Doppelung mit „Runs and coverage“: der Satz gestrichen. (15) „all“ jetzt
„these arms“, „room to write out reasoning“ wie in §5, das Modell zu „smaller in one“ (haiku unter Listenpreis) genannt.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen.

## Qwen4-35B-A3B in den großen Runden auf EC2 (21. Dezember)

Nutzer 21.12.: „Ja, Qwen4 große Runden in README und Tabelle 4“. Serie auf EC2 (pivot, pay-as-bid, Listenpreis, ein
Lauf; auction README „Qwen4-35B-A3B in the 80 large rounds on EC2“, `24a4e7e`, vorlage-probe 0 Mängel). Entwurf: Tabelle 4
die Zeile von EC2 mit Unterschrift, Tabelle 1 eine Zelle, 6.3 „A model run locally“ neu gefasst, 6.2 ein Satz,
Abbildung 1b (Punkt von EC2), Abschnitt 8 zwei Stellen. Zusammenfassung und Einleitung unverändert. Ersetzt A37 bis A39
und A41 in ihren Zahlen für die großen Runden (Harrysole bleibt als zweiter Lauf unter pivot).

- A45. On EC2 Qwen4-35B-A3B states its own orders in 491 of 588 valid answers under pivot, 440 of 590 under pay-as-bid and 438 of 588 under list prices, median stated worth 100.0 % under each rule; on Harrysole 479 of 588 under pivot. [Einheit: Antworten; Nenner: 588, 590 und 588 gültige Antworten auf EC2, 588 auf Harrysole; Art: Befund; Vergleich: ungleich (Harrysole: andere Maschine, anderer Tag; sonst dieselben Fragen und Einstellungen)]
- A46. With all buyers at once the market reaches 92.92, 90.82 and 94.90 % of the optimum (pivot, pay-as-bid, list prices) over 73, 75 and 73 round-runs; the queue (96.24 %) lies inside the pivot interval 86.58 to 97.31. [Einheit: Anteil; Nenner: 73, 75 und 73 Runden-Läufe; Art: Befund; Vergleich: ungleich (die Warteschlange über alle 80 Runden)]
- A47. The distance to kimi-k2.5 on the large rounds is 14.63 points on EC2 and 12.59 on Harrysole, both inside the interval of gemma3-27b in two ways; in a probe of 8 questions the same program, settings and seed gave no identical answer text on the two machines. [Einheit: Anteil (Abstand in Prozentpunkten) und Antworten (8 Fragen); Nenner: 588 und 1764 gültige Antworten, 8 Fragen; Art: Grenze; Vergleich: ungleich (zwei Maschinen, das Intervall aus den kleinen Runden)]
- A48. Under pay-as-bid and list prices Qwen4-35B-A3B keeps its own orders in 440 of 590 and 438 of 588 (median 100.0 %), while the four models of the tools under pay-as-bid keep them in 198 of 594, 1, 4 and 7 of 595; read this way, its 491 of 588 under the pivot rule is not shown to come from the rule rather than from keeping the figures given. Andere Lesart: it reads the pivot rule and states the figures for that reason, and keeps them under the other rules for another reason. Probe: nicht getrennt; es fehlen auf den großen Runden die verschobenen Arme (doppelte oder halbe Zahlung) für Qwen4. Im Text: „read this way“. [Einheit: Antworten; Nenner: 588, 590 und 588 gültige Antworten, die vier je 594 oder 595; Art: Lesart; Vergleich: ungleich (andere Modelle, andere Wege)]

### Bericht des unabhängigen Lesers (21. Dezember, zu A45 bis A47)

Gelesen: der Diff, alle Stellen zu Qwen4, Abstract und Beiträge, 6.2, 6.3 mit Tabelle 4, Abbildung 1, §7 (Ende), §8,
Datenverfügbarkeit, A45 bis A47, die README-Abschnitte; `tab4`, `abstand_qwen4.py`, `abbildung1_neu.py` ausgeführt. Alle
Zahlen stimmen. Was daraus wurde: (1) zwei Maschinen, nicht eine: jetzt „rented machines of one type“. (2) „locally“
für EC2 irreführend: jetzt „self-hosted“ in Tabelle 1, 6.3, Beitrag 3 und §8. (3) §8 Vorhersagen: „the self-hosted runs“
schließt EC2 ein. (4) Wichtigster Punkt: unter pay-as-bid und Listenpreis behält Qwen4 die Zahlen fast so oft wie unter
pivot (Median 100.0 %), anders als die vier der Werkzeuge: jetzt als Lesart in 6.3 (A48). (5) 6.2: „second run“ jetzt
„the run on the author's computer; one run against the three of kimi-k2.5, on other days“; 6.3 wieder „another day
than the eight“. (6) Unterschrift Tabelle 4 mit Zuordnung der Runden-Läufe; „pivot interval“. (7) §8: die Streuung
zwischen Läufen auf einer Maschine bleibt ungemessen, jetzt wieder genannt. (8) Ungültige je Regel (7, 5, 7) jetzt
genannt. (9) Datenverfügbarkeit: Rohantworten von EC2 noch nicht im Zweig `rohdaten`: offen, dem Nutzer genannt.
Vom Leser nicht gelesen: diese Änderungen (bis zum zweiten Lesen).
Zweites Lesen (derselbe Leser, 21. Dezember): 1 bis 6 und 8 behoben, 7 teilweise (die Probe 5 von 8 und Versuch 68
+1.40 nicht aufgenommen), 9 offen. Neu: (A) „nearly as often“ wertete ohne Zahl: jetzt „8.93 and 9.01 points less
often“ (gerechnet). (B) Tabelle 1, gemma3-27b erbte „rented machines“: jetzt „on the author's computer“. (C) Bezug nach dem
eingeschobenen Satz: der Vergleich mit den acht steht jetzt vor der Lesart, „it did so“ ausgeschrieben. Die Regel der drei
Antworten am Kontextende (pivot) steht jetzt im README.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen.

## Versuch 68: neutraler Systemtext und Platz zum Nachdenken gekreuzt (22. Dezember)

Nutzer 22.12.: „Ja, Versuch 68 in den Entwurf“. Vorhersagen vor den Aufrufen in auction `agents/round68/vorab.md`
(`6329295`); Serie und Aussagen im auction README „Trial 68: system text and room to reason, crossed“ (Aussagen 1 bis 7,
vorlage-probe 0 Mängel). Tabelle 3b aus `tabellen_artikel.py tab3b` (zweiter Weg: die Zählungen des README). Entwurf:
6.2 ein neuer Absatz „Two parts crossed on one day“ mit Tabelle 3b, die Einleitung von 6.2 und der Absatz „Each arm
shows“; Einleitung ein Halbsatz und Beitrag 3 („five arms“); Tabelle 1 zwei Zellen; Abschnitt 5 ein Satz; §7 ein Halbsatz;
§8 vier Stellen; §9 ein Satz. Zusammenfassung unverändert.

- A49. The repeated cells hold: for each of the eight the cell with neither lies within 7.73 points of trial 62 and the cell with room to reason within 7.01 points of trial 65; Qwen4-35B-A3B in the cell with neither lies 1.40 points from its run on Harrysole. [Einheit: Anteil; Nenner: 74 Käufer je Modell; Art: Befund; Vergleich: ungleich (anderer Tag, für Qwen4 andere Maschine; dieselben Fragen)]
- A50. From the cell with neither to the cell with both, 1 of the 8 rises by more than 20 points (qwen3-235b, +38.47), and none of the 8 reaches 90 % own orders under pivot in any of the 4 cells. [Einheit: Anteil; Nenner: 74 Käufer je Modell, vier Zellen; Art: Befund; Vergleich: gleich (ein Tag, dieselben Fragen, Zellen paarweise je Käufer)]
- A51. The order of the eight does not stay: rank correlation with the cell with neither 0.69 (system text), 0.28 (room to reason) and 0.48 (both); the system text alone moves gemma3-27b by +34.23 and mistral-large-3 by -17.12 points, room to reason nova-pro by -36.82 and qwen3-235b by +25.94. [Einheit: Anteil; Nenner: 8 Modelle, je 74 Käufer; Art: Befund; Vergleich: gleich (ein Tag, dieselben Fragen)]
- A52. Qwen4-35B-A3B, 89.6 % own orders with neither, falls with the system text (-15.79 points), with room to reason (-32.63) and with both (-40.10), every interval below zero; with no payment described 91.0, 86.0, 55.5 and 39.3 % in the same cells. [Einheit: Anteil; Nenner: 74 Käufer, Texte pivot und ohne-regel; Art: Befund; Vergleich: ungleich (a1 und a3 auf einer anderen Maschine als a0, siehe A58; a2 auf derselben; ein Tag, dieselben Fragen)]
- A53. Against the predictions written before the calls: under "way" at least 5 of 8 up by more than 20 points and 1 at 90 % predicted, 1 and none came; under "model" none at 90 % predicted and came, rank correlation at least 0.8 predicted, 0.69, 0.28 and 0.48 came. [Einheit: Anteil; Nenner: 8 Modelle, je 74 Käufer, vier Zellen; Art: Befund; Vergleich: gleich (Vorhersage vor den Aufrufen gegen diese Serie)]
- A54. Read this way, these two parts of the way of calling do not carry the gap for the eight: with them, alone or together, none of the eight exceeds 75.0 % of its valid answers, and they lower the count of Qwen4-35B-A3B. Andere Lesart: the tool's own text or built-in reasoning differ from these two and could still carry the gap. Probe: nicht getrennt; es fehlen haiku, sonnet und opus ohne Werkzeug oder die acht mit dem Text des Werkzeugs. Im Text: „Read this way“. [Einheit: Anteil; Nenner: 8 Modelle und Qwen4, je 74 Käufer; Art: Lesart; Vergleich: ungleich (die fünf in früheren Versuchen, anderer Weg)]

### Bericht des unabhängigen Lesers (22. Dezember, zu A49 bis A54 und den neuen Sätzen)

Gelesen: beide Diffs, Abstract und Einleitung, §5, Tabelle 2 und Ende 6.1, 6.2 ganz, §7, §8, §9, A49 bis A54, im auction
README die Abschnitte zu Versuch 68, `round68/vorab.md`, `round68/systemtext.txt`; `tab3b` und `tab3` ausgeführt. Nicht
gelesen: §2 bis §4, 6.3 bis 6.5, Anhang B, `vergleich68.py`, die Rohdaten. Alle Zahlen stimmen; Tabelle 3b steht wie
gedruckt. Was daraus wurde:
(1) „within 7.73 points of its count in Table 3“: am Tabellenvergleich 7.8 für nova-pro; jetzt „paired by buyer“ und
„below the 10 points we had allowed“. (2) Vorhersagen genauer: „at least one“, „in every cell“, die für Qwen4 (mehr als
10 Punkte, eingetroffen, nach unten) jetzt genannt. (3) Die Lesart hieß „way of calling“; jetzt „if a system text and
written reasoning carried the gap“ (L#62). (4) „near 90 %“ unbestimmt: jetzt „none above 75.0 %“ (höchste Zelle), auch
mit den ungültigen als eigene Gebote unter 90 (A57); „a neutral system text“ jetzt „this system text“, im übrigen Text
„a short system text of our own“. (5) Qwen4: a1 und a3 liefen auf einer anderen Maschine: A52 berichtigt, im Text
genannt, als Lesart mit dem Anker 1.40 (A58); §9 nennt nur noch das Nachdenken (dieselbe Maschine). (6) „some up and
others down“ jetzt mit Zählung je Zelle (A55). (7) Einleitung brachte nur den einen Befund: jetzt „and changed their
order“. (8) §8: „the weakness named in a review of the design“ ohne Beleg, jetzt „the confound of model and way of
calling“; „the self-hosted runs … had none“ jetzt „the earlier self-hosted runs“; welche Intervalle Runden und welche
Käufer ziehen, berichtigt; die 1.40 als Unterschied zweier Maschinen, nicht als Streuung; „second way“ für gemma3-27b
jetzt „second interface“; Qwen4 „without and with the short text and written reasoning“. (9) Anhang B: der Systemtext
fehlte und B sagte „no system text of ours“: jetzt B.5, erzeugt von `anhang_b.py` mit Prüfung der sha256 (Gegenprobe
rot mit geändertem Text). (10) Begriffe: Tabelle 3b „through the cloud platform“, Qwen4 beim Namen. (11) §9 „alone or
crossed“ hing an allen dreien: berichtigt. (12) Tabelle 1, Qwen4: „switched off (room to write out reasoning in one
arm)“. (13) Zellen jetzt im ersten Satz eingeführt. (14) Unterschrift: qwen3-235b auch mit beidem eine Auswahl; gepaart
über die in beiden Zellen gültigen Käufer. (15) Grundlinie der Rangfolge zwischen Tagen 0.90 und 0.95 (A56) jetzt im
Text. (16) Der Text ist nicht „neutral“: er verlangt kurze Antworten, und mit beidem sind die Ausgabetokens bei 7 der 8
niedriger als mit Nachdenken allein (A57): jetzt im Text und in Abschnitt 5. (17) Empfindlichkeit gegen die Rahmung jetzt
in §8 „One family of wordings“. Nicht umgesetzt: die Art der Abweichung von Qwen4 (Wert oder Zeitkosten) ist nicht
gezählt; die Nummer „3b“ bleibt bis zur Einreichung; die Größe des Werkzeugtexts (etwa 4300 Tokens) steht nicht im
Entwurf, weil sie hier nicht nachgeprüft ist; ob Qwen4 a0 und a2 gemischt oder nacheinander fragte, ist nicht geprüft
(im Text nur „the cells run at the same time“).

- A55. With the system text 3 of the eight state their own orders more often and 1 less often, and for 4 the interval includes zero (bounds included); with room to reason 2, 4 and 2; with both 2, 2 and 4. [Einheit: Anteil (gezählt: Modelle nach ihrem Intervall); Nenner: 8 Modelle, je 74 Käufer; Art: Befund; Vergleich: gleich (ein Tag, dieselben Fragen, Zellen paarweise je Käufer)]
- A56. Between days the order of the eight holds on the same questions (Spearman 0.90 trial 62 against a0, 0.95 trial 65 against a2); within the day it is 0.69, 0.28 and 0.48. [Einheit: Anteil (Rangkorrelation der Anteile); Nenner: 8 Modelle, je 74 Käufer; Art: Befund; Vergleich: ungleich (zwischen Tagen dieselbe Zelle, an einem Tag verschiedene Zellen)]
- A57. With both, the median output tokens a call under pivot are lower than with room to reason alone for 7 of the 8 (Qwen4 not); the system text ends with "Keep your answer as short as the task allows"; the highest share of the eight in any cell is 75.0 % (qwen3-235b with both; 63.5 or 78.8 % of 222 with its 34 invalid answers counted as departures or as own orders). [Einheit: Aufrufe (Median der Ausgabetokens je Aufruf) und Anteil; Nenner: 8 Modelle, gültige Antworten unter pivot, und 222 Antworten; Art: Befund; Vergleich: gleich (ein Tag, dieselben Fragen)]
- A58. For Qwen4-35B-A3B the cells with the system text ran on another machine than a0 and a2; they ran on other machines of the same type (one replaced during the series); in the cell with neither two machines differ by 1.40 points; read this way, the machine does not account for the falls of 15.79 and 40.10 points; the fall with room to reason (32.63) lies on one machine. Andere Lesart: the machine of a1 and a3 differs from that of a0 by more than the two machines of the anchor. Probe: nicht getrennt; es fehlt a1 auf der Maschine von a0. Im Text: „read this way“. [Einheit: Anteil; Nenner: 74 Käufer; Art: Lesart; Vergleich: ungleich (andere Maschine; der Anker vergleicht zwei andere Maschinen)]
Vom Leser nicht gelesen: diese Änderungen (bis zum zweiten Lesen).
Zweites Lesen (derselbe Leser, 22. Dezember; gelesen: beide Diffs, die Ausgabe von `vergleich68.py`, der erzeugte
Anhang B in Kopf, B.3 und B.5; nicht gelesen: 6.2 im Ganzen neu, §2 bis 4, 6.3 bis 6.5, Rohdaten): 1 bis 4, 8a bis 8c,
9 bis 12 und 14 bis 21 behoben; teilweise oder neu, und was daraus wurde: (N1) „none exceeds 75.0 %“ neben 78.8 %:
jetzt überall „of its valid answers“, in 6.2 mit „78.8 % at most with invalid answers counted as own orders“. (N2)
„about as often“ für ein Intervall mit null (L#66): jetzt „the interval includes zero“, auch A55. (N3) „Neither
prediction held in full“: jetzt „The first prediction failed in both parts; of the second, the part on 90 % held and
the order did not.“ (N4) Hinter „Read this way“ standen Befunde: die Lesart jetzt ausgesprochen („these two parts of
the way of calling do not carry the gap for the eight“), A54 und README Aussage 5 angeglichen. (N5) die Maschinen
(eine ersetzt): Text, A58, README 11. (N6) Der Text endet nicht mit der Regel zur Kürze: „its last rule“. (N7) „cells
run at the same time“ jetzt nur für die acht; auf EC2 „each machine asked the two cells of one system text“. (N8)
qwen3-235b kürzer und mit weniger ungültigen Antworten: jetzt im Text, „how much of its rise comes from the shorter
reasoning is not separated“ (README Aussage 13, Lesart); Qwen4 schreibt mit beidem länger: im Text. (N9) „The largest
moves“ ohne Skript: jetzt „Among the moves“. (N10) Anhang B: B.3a (die Zeile mit Platz zum Nachdenken) und B.5
eingesetzt, die Liste der Anhänge angeglichen; die Fassung „costs of time explained“ fehlt in B weiter (genannt).
(N11) „alone“ in §8. (N12) die Namen der Vorhersagen im Protokoll in Klammern. Offen: 8d/8e (Reihenfolge der Zellen
auf EC2 und ob die letzten 36 Antworten von Qwen4 noch am 21.12. kamen; im README „one day“, nicht aus den Logs
geprüft), 19 (Grund der ungültigen Antworten in Versuch 68), 24 (Tabelle 5 und die Rahmung), 25, 26.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen.

## Neue Hauptaussage: welche Regel mehr lässt (22. Dezember)

Nutzer 22.12.: „Ja“ zur Hauptaussage „Eine Regel, die Wahrheit belohnt, macht Agenten nicht von selbst ehrlich. Bei 4 von
8 Modellen brachte eine einfachere Regel mehr, welche, hängt vom Modell ab.“ Zahlen aus `agents/intervalle.py` (auction
`98414d9`, README-Abschnitt „Intervals for Tables 2 to 5, and the payment rules on the same rounds“). Schon im Entwurf:
Tabelle 4b und der Absatz danach (6.3), Abschnitt 5 (Intervalle, KI-Nutzung), 6.3 (Zeitkosten jetzt 6 statt 7 der acht),
7, 8 und 9, Abschnitt 2 mit neuer Literatur, Anhang B und C. Noch **nicht** geändert: Titel, Zusammenfassung,
Einleitung. Sie folgen dem Bericht des Lesers.

### Title

Now: *The Price of Asking: LLM Agents, Urgency and Incentive-Compatible Payment in a Compute Market*

Proposed: *The Price of Asking: LLM Agents Under Truthful and Simpler Payment Rules in a Compute Market*

### Abstract (draft 14)

AI agents send their work to the same few strong models, whose capacity is finite. A market can ration it by urgency
only if it learns what each request is worth to its owner and what waiting costs it. Mechanism design sets the payment so
that stating the truth is a best answer; one such payment, the Clarke pivot, charges each buyer what its presence costs
the others. We told thirteen models a buyer's true worth and cost of waiting and this rule in plain words. Five, called
through their providers' tools, stated the true figures in almost every case. Eight, called through a cloud API, did so in
20.7 to 68.9 % of their valid answers on our larger rounds. There we also asked under two simpler rules: paying what one
states, and fixed list prices. For 4 of the eight a simpler rule left more of the possible surplus than the pivot rule on
the same rounds, and for 3 others list prices left less (3 and 2 when all 16 comparisons are tested at once). For the four
of the five asked there, the pivot rule left the most. For six of the eight, misstated urgency alone cost more surplus than
misstated worth alone. The model and the way it is called (a provider's tool or a bare API) vary together, so we cannot
yet say which carries the difference between the five and the eight. For the designer: a rule that makes the truth a best
answer does not by itself make an agent give it, and which rule leaves the most depends on the agents that answer.

### Introduction, proposed changes

In the paragraph „Under the pivot rule five models“, „For seven of the eight, misstated costs of time alone cost more surplus than misstated worths alone“ becomes:

> For six of the eight, misstated costs of time alone cost more surplus than misstated worths alone, with the interval of
> the difference above zero

New paragraph after it:

> The rule under which the truth is best is then not always the rule that leaves the most. On the same rounds, for 4 of the
> eight at least one simpler rule, paying what one states or fixed list prices, left more surplus than the pivot rule (3
> when all 16 comparisons are tested at once), and for 3 others list prices left less (2 when all are tested at once). For
> the four models of the tools asked on these rounds, the pivot rule left the most of the three.

Contribution 3 ends „and how much of the surplus is lost under each of the three rules, compared on the same rounds; for
six of the eight API models misstated costs of time cost more than misstated worths.“

### Aussagen

- A59. For 4 of the eight at least one simpler rule leaves more surplus than the pivot rule with the 95 % interval above zero: qwen3-235b (+5.41 pay-as-bid, +22.30 list prices), gemma3-27b (+8.07, +39.26), mistral-large-3 (+10.54 pay-as-bid), glm-5 (+8.41 list prices). [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 79 oder 80 Runden je Vergleich; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Runden, zwei Regeln)]
- A60. With all 16 comparisons of the eight at once this stays for 3: qwen3-235b and gemma3-27b under list prices, mistral-large-3 under pay-as-bid. [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 16 Vergleiche; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Runden, zwei Regeln)]
- A61. For 3 others list prices leave less than the pivot rule (kimi-k2.5 -15.82, deepseek-v3.2 -15.58, nova-pro -40.46), with all 16 at once for 2 (kimi-k2.5, nova-pro); pay-as-bid leaves less with the interval below zero for 0 of the eight; for gpt-oss-120b both intervals hold zero. [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 69 bis 80 Runden je Vergleich; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Runden, zwei Regeln)]
- A62. For the four models of the tools on these rounds (haiku, sonnet, opus, gemini-hydrogen-low) both simpler rules leave less than the pivot rule, all 8 intervals below zero, from -7.19 to -0.06 points. [Einheit: Anteil am Optimum, je Modell; Nenner: 4 Modelle, 79 oder 80 Runden, ein Lauf; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Runden, zwei Regeln)]
- A63. That the pivot rule leaves 100.00 % with these four follows from their statements being the true orders in 2380 of 2380 cases: at the true orders the clearing is the optimum, so no other rule can leave more. [Einheit: Meldungen; Nenner: 2380; Art: Probe; Vergleich: keiner]
- A64. Misstated costs of time alone cost more than misstated worths alone for 6 of the eight with the interval above zero, less for gpt-oss-120b, and for nova-pro the interval holds zero (+0.36, -0.46 to +1.54). [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 1846 Läufe von Runden; Art: Befund; Vergleich: gleich (dieselben Läufe, zwei Teile des Verlusts)]
- A65. For 7 of the eight the pivot market stays below the queue with the interval below zero (-9.66 to -55.47 points), and for nova-pro it lies above it (+1.94). [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 80 Runden; Art: Befund; Vergleich: ungleich (in der Warteschlange wählen die Käufer nach ihren wahren Zahlen; im Text genannt)]
- A66. Which rule leaves more depends on the model: list prices leave more than the pivot rule for 3 of the eight and less for 3, called the same way with the same questions. [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 69 bis 80 Runden; Art: Befund; Vergleich: gleich (derselbe Weg des Aufrufs, dieselben Fragen und Runden)]
- A67. The comparison of the rules was decided after the results of Table 4 were known; the answers are held fixed when the rounds are drawn again, three runs a model; one family of wordings; why a simpler rule leaves more is not measured. [Einheit: Läufe; Nenner: 3 je Modell; Art: Grenze; Vergleich: keiner]

### Bericht eines neuen unabhängigen Lesers (22. Dezember, zu `98f0f27`: Titel, Zusammenfassung 14, Einleitung, A59 bis A67)

Gelesen: dieser Teil, der ganze Entwurf (bis auf wenige Zeilen in 6.4 und 6.5), Anhang B und C, `intervalle.py`; der
Abschnitt zu den Intervallen im auction README. Nachgerechnet mit einem eigenen Skript: alle 24 Differenzen aus Tabelle 4b
für die acht und die vier Modelle der Werkzeuge, dieselben Punkte, dieselben Urteile. Nicht gelesen: Anhang A, die zitierten
Arbeiten, die Rohantworten, der Löser, die Zahlen aus 6.1, 6.2 und 6.5 gegen ihre Skripte. Was daraus wurde:
(1) Der stärkste Einwand fehlte: Auch die bessere einfachere Regel lässt die 4 Modelle unter der Warteschlange. Jetzt
gerechnet (`intervalle.py`, queue; auction `be6acd7`), in Zusammenfassung, Einleitung, 6.3, 7 und 9. (2) „hängt vom Modell
ab“ ist für Listenpreise gezeigt, nicht für pay-as-bid gegen Pivot; jetzt „which simpler rule does better“ mit dem Vergleich
Listenpreise gegen pay-as-bid (A70). (3) Bei den vier Modellen der Werkzeuge kann keine Regel mehr erreichen: jetzt als Folge
gesagt, nicht als Befund; aus Zusammenfassung und Einleitung gestrichen. (4) „left more surplus“ missverständlich: jetzt
„reached more“, und Abschnitt 5 sagt, was gezählt wird. (5) Obergrenzen bei Listenpreisen: Abschnitt 3, Tabelle 4b, 8.
(6) „nach den Ergebnissen beschlossen“ jetzt auch in Zusammenfassung, Einleitung und 6.3. (7) Untere Grenzen nahe null: in 8;
die Läufe einzeln: Tabelle C.8 (A71). (8) Seltener zu niedrig gemeldete Zeitkosten bei Listenpreisen: Tabelle C.9, 6.3 (A72).
(9) −0.47 ist −0.46: berichtigt (Übertragungsfehler, A64). (10) keine weiteren falschen Zahlen. (11), (12) nova-pro als
Auswahl und der Unterschied zu Tabelle 4: in der Unterschrift. (13) „rewards the truth“: der Text sagt „makes the truth a best
answer“. (14) Titel: sein Vorschlag (a). (15) Zusammenfassung: seine Fassung, gekürzt, mit den Zeitkosten und der
Warteschlange. (16) Reste von „seven of the eight“ und das fehlende Intervall für gemma3-27b auf zwei Wegen: erledigt.
(17), (19) Abschnitt 7 neu, 9 kürzer. (18) „do not shade when charged“ stand auf Medianen: jetzt gezählt (A73). (20) Begriffe:
„costs of time“ und „round-run“ erklärt, nach Abschnitt 3 heißen die Regeln list prices, pay-as-bid und pivot rule (die
gedruckte Tabelle 6 sagt noch „charged“, die Unterschrift erklärt es). (21), (22) Abschnitte 5 und 2. (25) Anhang C.
Nicht umgesetzt: (23) wer die Zahlen und Quellen geprüft hat, wartet auf die Bestätigung des Nutzers; (24) offene TODO;
gepoolte Werte über die acht und die Aufteilung nach Rabatt (nicht nötig für die Aussagen).

A59 bis A66 gelten mit „reaches“ statt „leaves“; A62 ist Folge aus A63; in A64 lautet die untere Grenze −0.46.

- A68. For none of the 4 models of A59 does the better simpler rule reach the queue: qwen3-235b -4.88 (list prices), glm-5 -13.51 (list prices), gemma3-27b -16.21 (list prices), mistral-large-3 -11.18 (pay-as-bid), every interval below zero. [Einheit: Anteil am Optimum, je Modell; Nenner: 4 Modelle, 80 Runden; Art: Befund; Vergleich: ungleich (in der Warteschlange wählen die Käufer nach ihren wahren Zahlen; im Text genannt)]
- A69. Under each of the three rules 7 of the eight stay below the queue; nova-pro is above it under the pivot rule and pay-as-bid and below it under list prices. [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 69 bis 80 Runden; Art: Befund; Vergleich: ungleich (in der Warteschlange wählen die Käufer nach ihren wahren Zahlen)]
- A70. Which simpler rule does better depends on the model: list prices reach more than pay-as-bid for qwen3-235b (+17.69) and gemma3-27b (+31.20) and less for kimi-k2.5, deepseek-v3.2, nova-pro and mistral-large-3, intervals without zero; glm-5 and gpt-oss-120b are not separated. [Einheit: Anteil am Optimum, je Modell; Nenner: 8 Modelle, 69 bis 80 Runden; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Runden, zwei Regeln)]
- A71. The better simpler rule of each of the 4 models is ahead of the pivot rule in each of the 3 runs. [Einheit: Anteil am Optimum, je Lauf; Nenner: 4 Modelle, 3 Läufe; Art: Befund; Vergleich: gleich (dasselbe Modell, derselbe Lauf, dieselben Runden)]
- A72. Under list prices 6 of the eight understate a cost of time less often than under the pivot rule: the 4 of A59 and also deepseek-v3.2 (16.0 against 24.3 %) and nova-pro (8.0 against 9.3), for which list prices reach less. [Einheit: Antworten; Nenner: 1657 bis 1785 gültige je Modell und Regel; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Käufer, zwei Regeln)]
- A73. Under pay-as-bid 7 of the eight understate a worth within 5.5 points of the pivot rule, gpt-oss-120b 27.9 points more often; under list prices all eight do it less often than under the pivot rule. [Einheit: Antworten; Nenner: 1657 bis 1785 gültige je Modell und Regel; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben Käufer, zwei Regeln)]

Zweites Lesen (derselbe Leser, 22. Dezember, zu `90c2dd4`; gelesen: die Diffs des Entwurfs, von Anhang C und von
`intervalle.py`, dieser Teil; gerechnet: `intervalle.py` in beiden Lesarten und ein eigenes Skript für A70, haiku gegen die
Warteschlange und Tabelle C.9; nicht gelesen: Abschnitt 2 gegen die Quellen, die Suche in den EC-Bänden, das neue README
in auction): 1, 3 bis 6, 9 bis 18, 20, 21 und 25 behoben. Was daraus wurde: (a) A72 nannte nur die 4, für die es passte; der
Rückgang steht bei 6 der acht: Absatz und A72 berichtigt. (b) Der Satz, was der Überschuss zählt, war falsch (Gewinn der
Lieferanten ist nicht darin): berichtigt nach Abschnitt 3. (c) die zwei nicht getrennten Modelle genannt. (d) Bezug von
„them“ geklärt, haiku unter pay-as-bid unter der Warteschlange ergänzt. (e) Abschnitt 7: wie viele Runden die Probe braucht,
ist nicht gemessen; „repair“ nur für die sieben. (f) Abschnitt 9 nennt jetzt beide Richtungen. (g) bis (j) Wortlaut. In der
Zusammenfassung drei Stellen geschärft. Nicht umgesetzt: die strengeren Intervalle für A70 (sein Skript: alle sechs Urteile
bleiben bei 8 und 24 Vergleichen), weil sie hier kein Skript druckt.
Vom Leser nicht gelesen: diese Änderungen nach dem zweiten Lesen (fast alle in seinem Wortlaut).

## Abgleich mit dem Gutachten: 6.2 gekürzt, Anhang A, kleine Stellen (22. Dezember)

Nutzer 22.12.: „Ja, Fehler beheben, 6.2 kürzen, Anhang A übernehmen und PDF erzeugen“. Grundlage: [abgleich-gutachten.md](abgleich-gutachten.md)
der Review-Sitzung. Abschnitt 6.2 hat ohne Tabellen etwa die halbe Länge; was herausfiel, steht in
[zusatz-paper1.md](zusatz-paper1.md) (S1 bis S3), geprüft: Jede Zahl des alten Abschnitts steht im Entwurf oder dort, außer
92.8 % (205 von 221 steht weiter da). „near the spread between runs“ ist gestrichen, weil die Streuung nirgends beziffert war. Einleitung: ein
doppelter Satz weg. 3 und 4: Annahmen in Proposition 1, Verweise auf die Folgerung in Anhang A.3. 6.4, 7, 9: Einschränkungen zu
„two of the five“ und zur Pivot-Regel; 9 nennt das vierzehnte Modell. Zusammenfassung unverändert: Der Vorschlag, dort den Satz zur
Warteschlange durch das vierzehnte Modell zu ersetzen, ist nicht übernommen, weil der Satz den ersten Einwand des Lesers vom
22.12. beantwortet. Offen: Anbieter beim Namen nennen.

### Bericht des Lesers zu Anhang A, 6.2 und den kleinen Stellen (22. Dezember, Fassung `7d2dbe7`)

Ein unabhängiger Leser (Helfer ohne Verlauf) mit eigenen Skripten am Löser und an kleinen Märkten. Beweise in A.2 und A.3: kein Fehler; Zahlen von
6.2 und S1 bis S3: alle richtig zugeordnet. Befunde und was daraus wurde:

1. „opus only without its tool's text“ falsch: mit dem Text sind es 19 von 222, ohne 95 (nachgezählt, `agents/kontrollen_genau.py` in auction). Berichtigt in 1, 7 und 9.
2. Bemerkungen zu A.3: Unter halber Zahlung gilt die Folgerung im Programm genau; unter doppelter kostet das Runden einen Käufer 6, nicht 1. Neu geschrieben.
3. Aufschlag: 7 von 74 Käufern haben einen Auftrag unter 101, dort trägt die Folgerung nicht; am Löser bleibt die Meldung die beste (74 von 74). Steht jetzt in A.3 mit Gegenbeispiel.
4. A.1 beschrieb einen anderen Markt (Frist je Zeitraum, Abnahmequote). Berichtigt: Frist kostet einmal, keine Quote.
5. Annahme „known workflows“ zu schwach: Unter Rabatt lohnt ein erfundener Auftrag (100 gegen 80). Jetzt „known orders“, auch in Proposition 1.
6. 6.2: der Teil der ersten Vorhersage zu Qwen4-35B-A3B, der hielt, fehlte. Ergänzt.
7. 6.2: fünf Einschränkungen beim Kürzen verloren (Rückgang der eigenen Aufträge, Länge der Antworten, „both“ ist nicht die Summe, kein Mehr an Überschuss bei gemma3-27b, gpt-oss-120b denkt). Ergänzt.
8. 6.2: nächstes Modell auf den großen Runden ist kimi-k2.5, nicht deepseek-v3.2. Beim Namen genannt.
9. v_b stand für wahr und gemeldet. Jetzt v_b und v̂_b.
10. Eröffnung von 6.2 zählte die Arme falsch. Neu.
11. S1 hielt „the counts“ nicht. Tabellen S1 und S2 (`agents/zusatz_tabellen.py`).
12. Abschnitt 4: „a best statement“, die anderen melden wahr, 6 und 2 unter den verschobenen Zahlungen. Ergänzt.
13. Abschnitt 7: Die Garantie „held in almost every answer“ verwechselt Regel und Modell. Berichtigt.
14. Kleinere Wendungen: übernommen.

Aus der Rechnung für S2 bestätigt: 3 öfter, 1 etwa gleich, 4 seltener.

Zweites Lesen (Fassung `649bab3`, nur die geänderten Sätze): Punkte 1 bis 10 und 12 bis 14 erledigt; acht Änderungen, alle übernommen. Die wichtigste
berichtigt den ersten Bericht: Das Gegenbeispiel unter dem Aufschlag zeigte nichts, weil dort keine Meldung den Auftrag
unerledigt lässt; mit Wartekosten zeigt es die Aussage (−71 gegen 0, am Löser geprüft). Neu ist Tabelle S3 mit den Intervallen des gekreuzten Arms. Vom Leser nicht
gelesen: die Sätze aus diesen acht Änderungen und Tabelle S3.

## Menschen in Auktionen, frühere Arbeit, Informationsblatt (22. Dezember)

Nutzer 22.12.: „Ja“ auf die Frage, das Informationsblatt zu prüfen und zu übernehmen, den Absatz über Menschen (Abschnitt 2) und den Hinweis auf die
Arbeit von 2011 (Abschnitt 3) einzubauen. Vorschläge der Review-Sitzung (`da322e7`, `9ba6f8c`), beide Absätze zu einem verbunden. Zusammenfassungen selbst in OpenAlex
gelesen; Volltexte von Kagel et al., Li, Scheffel et al. und Bichler et al. 2013 sind von hier nicht zugänglich. Informationsblatt, Fragen 1, 2 und 4 geändert: „gives a
designer a way to test an agent“ gestrichen (der Artikel nennt es ausdrücklich noch keinen Test), der nachträgliche Vergleich und die Warteschlange genannt, frühere
Arbeit unter Frage 4 abgegrenzt.

Drittes Lesen (Fassung `0bcf63c`): die acht Punkte des zweiten Berichts erledigt; zehn Änderungen, alle übernommen. Im Entwurf: Absatz heißt „People in auctions“, weil
zwei der Arbeiten Formate ohne Wahrheit als beste Antwort prüfen; der Satz zu Li sagt nur, was die Zusammenfassung sagt; Abschnitt 3 nennt die Dissertation (Abschnitt 3.1.2
gelesen), deren Sprache das Programm umsetzt. Im Informationsblatt: öffentliche Entwürfe offengelegt, Zahlen zu den drei Belegen, zwei zu starke Sätze ersetzt.
Vom Leser nicht gelesen: die Sätze aus diesen zehn Änderungen.

## gemini-neon-high: 387 statt 285 von 518 Fragen (22. Dezember)

Harrysole hat bis zum Ende des Wochenlimits weitergefragt (auction `873a6f4`); die 285 alten Zeilen stehen unverändert darin. Nutzer 22.12.: „Ja, trag die Gemini-Zahlen ein“.
Ersetzt in Einleitung, Tabellen 1 und 2, Bildunterschrift 1, Abschnitten 6.1, 6.4, 7, 8, 9, Tabelle C.1 und im Informationsblatt: Pivot-Regel 56 von 56 (vorher 41 von 41), ohne beschriebene
Zahlung 10 von 55 (9 von 41), Median 53.9 % (58.2 %), beste Stufe 54 und 55 von 55 (41 von 41 zweimal) und 55 von 55 zweimal (40 von 40 zweimal). Die Aussagen bleiben;
Abbildung 1 neu gezeichnet, gleich. Nur Zahlen geändert, nicht neu vom Leser gelesen.

### Zahlen in Sätzen gegen die Daten (22. Dezember, L#111)

`agents/saetze_artikel.py` (auction) rechnet 38 Wendungen des Entwurfs und 4 des Informationsblatts aus den Daten: alle standen richtig da. Ein Satz in 6.4 war mehrdeutig:
„called in these same ways … in every answer“ gilt nicht für haiku mit dem Text des Werkzeugs (220 von 222). Jetzt „called in the ways just counted“; gezählt vom selben Skript (K-fb5b0d). Nicht neu gelesen.

### Literaturliste (22. Dezember)

Letzte Seiten zu Groves und Kagel, vier Erscheinungsorte und die Tagung EC '26 ergänzt; Belege in [literatur-jaamas-3.md](literatur-jaamas-3.md), Nachtrag 22.12. Kein Satz im Text geändert.

## Zweites Lesen durch die Sitzung „Activities review“ (22. Dezember, abends)

Bericht: `abgleich-gutachten.md` auf dem Zweig `claude/magical-babbage-20unyy` (`6af4f4d`, Finanzierung `6beaba4`). Nutzer 22.12.: „Ja, Absatz übernehmen und die vier Punkte umsetzen“.

1. **Ergänzendes Material:** S4 (Aufrufe und Kosten jeder Serie, `agents/kosten_artikel.py`, gegen die Rohdaten gezählt) ist neu. Dauer, Warteschlange, Wiederholungen, Tokens und Lauf mit Rückmeldung sind aus der Anhangsliste gestrichen (K-739496): Der Text verweist nirgends darauf.
2. **Finanzierung:** Absatz nach der Antwort des Nutzers; „and that permits private use“ aus dem Vorschlag weggelassen (Nutzer: ja).
3. **Abschnitt 7:** Satz zu den sieben auf drei eingeschränkt (A90, A93).
4. **Schluss:** Bewegung einzelner Modelle in beide Richtungen ergänzt (A91).
5. **6.3:** Absatz zum selbst betriebenen Modell gekürzt, der alte Wortlaut steht ganz in S5.

### Aussagen zu den neuen Sätzen

- A90. Von den sieben, die einen Wert unter pay-as-bid etwa so oft untertreiben wie unter der Pivot-Regel, tun es unter der Pivot-Regel drei in 15.1 bis 44.2 % der gültigen Antworten (kimi-k2.5, glm-5, mistral-large-3) und vier in höchstens 7.1 % (deepseek-v3.2, qwen3-235b, nova-pro, gemma3-27b; 3.1 bis 7.1 %). [Einheit: Anteil der Antworten; Nenner: gültige Antworten je Modell, drei Läufe, 80 große Runden; Art: Befund; Vergleich: gleich (dieselben Fragen, Tabelle C.9)]
- A93. Diese drei nennen unter beiden Regeln im Median 100.0 % des Werts. [Einheit: Anteil am wahren Wert; Nenner: 1749 bis 1785 gültige Antworten je Modell und Regel, drei Läufe; Art: Befund; Vergleich: gleich (dieselben Fragen)]
- A94. Qwen4-35B-A3B fällt mit dem Systemtext um 15.79 und mit Raum zum Überlegen um 32.63 Punkte, beide Intervalle unter null. [Einheit: Anteil eigener Aufträge, Prozentpunkte; Nenner: 74 Käufer, drei Läufe; Art: Befund; Vergleich: gleich (ein Tag, Tabelle S3)]
- A91. Der Systemtext allein bewegt den Anteil eigener Aufträge von gemma3-27b um +34.23 Punkte, bei den anderen sieben um höchstens 17.65 nach oben oder unten; Raum zum Überlegen allein bewegt nova-pro um -36.82. [Einheit: Anteil eigener Aufträge, Prozentpunkte; Nenner: 74 Käufer je Modell, drei Läufe; Art: Befund; Vergleich: gleich (ein Tag, dieselben Fragen, Tabelle S3)]
- A92. Die Serien des Artikels haben zusammen 204.0 USD Listenpreis (haiku, sonnet, opus), 41.3 USD nach dem Preis je Token (die acht) und etwa 3.7 USD für gemietete Maschinen. [Einheit: Betrag in USD; Nenner: 16374, 89016 und 3561 Aufrufe; Art: Probe; Vergleich: keiner]

### Bericht des unabhängigen Lesers zu diesen Sätzen, und was daraus wurde

| Fund | geprüft an | Folge |
|---|---|---|
| S4 ohne die Serie vom 7.12. (Tabelle 6, pay-as-bid) und mit 222 nicht verwendeten Fragen von hydrogen-low | `vergleich67.py`, `round35/serie.json` (666 Aufrufe, 10.61 USD) | beides berichtigt |
| 7: „weaker models shading under every rule“ sagt mehr als die Quelle; „does not fit it“ ohne Grundlage | Volltext 2609.36365: GPT-4o 0.82 bis 0.88 des Werts unter erstem, zweitem, drittem Preis; Listenpreise kommen nicht vor | Satz zur Quelle (auch in Abschnitt 2) und zu den drei neu; „does not fit it“ gestrichen |
| 6.3: Warteschlange über 80, Markt über 73 Runden | Tabelle C.7 | Abstand auf denselben 73 Runden |
| 6.3: „distance to the eight“ ungenau | 6.2 | „nearest of the eight“, Verweis auf S5 in 6.2 |
| Schluss: nur eine Richtung genannt | Tabelle S3 | beide Richtungen, beide Teile für Qwen4-35B-A3B |
| S4: Beschriftung des anderen Kontos, zwei Aufrufe ohne Antwort | `kosten_artikel.py --raw` | ergänzt |
| Finanzierung: „no extra charge“ sagt nicht, wem | – | nicht geändert: Wortlaut vom Nutzer bestätigt; ihm vorgelegt |

Zweites Lesen der geänderten Sätze (22.12.): keine Zahl falsch, drei Wendungen geändert (GPT-4o mit Häufigkeit und zwei weitere Modelle der Quelle, „on average“, eindeutiger Bezug im Schluss). Diese drei Wendungen hat er vorgeschlagen, nach dem Einsetzen aber nicht noch einmal gelesen. Nicht geprüft hat er Shah et al., Rechnungen und Preise je Token.

### Antworten zur Kürzungsprobe

Steht im Wortlaut in S5: K-b3c65a, K-6226a3, K-3c8ff4, K-4eb715, K-eea451, K-216d22, K-519858, K-9e4343, K-b6ad70, K-22e0a7.
Neue Sätze: K-27b4a2, K-b1a311 und K-0300bb zählt `kosten_artikel.py --check` (jede Serie, 23 Zeilen); K-ea7b3e drei Regeln in Tabelle 4; K-6e6f70, K-e0a623 und K-a1c4b1 bis auf den Verweis und „nearest“ unverändert aus der alten Fassung, `agents/abstand_qwen4.py` (große Runden: 14.63 und 12.59 Punkte, beide im Intervall 4.50 bis 22.07);
K-053d01 und K-2a29b6 A73, Tabelle C.9, acht von acht; K-455280, K-598480 und K-cfee11 Angaben des Nutzers.
