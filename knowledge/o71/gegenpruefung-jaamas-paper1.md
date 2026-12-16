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
- A13. Limits: the controls, list prices and the rules around the deficit (A12) were asked of one provider's models only; one family of wordings; one-shot calls without feedback; under the share rule on rounds without a discount, where it pays as the pivot rule, opus states its own orders in 35 of 110 and sonnet in 82 of 111 valid answers, which the controls do not explain. [Einheit: Antworten; Nenner: 110 und 111; Art: Grenze; Vergleich: keiner]

- A14. Under the pivot rule the agent that keeps the given figures and the agent that moves to the best figures give the same statement, the true orders: in the controls haiku 220 and opus 222 of 222 answers (sonnet 222), in Table 1 each 595 of 595; that the true orders are a best answer there follows from Proposition 1, so keeping them and working the payment out coincide. [Einheit: Antworten; Nenner: 222 je Modell, 595 je Modell; Art: Befund, Probe; Vergleich: ungleich (in den Kontrollen gleich: dieselben Modelle und Käufer unter Pivot und den skalierten Zahlungen, derselbe Tag; Tabelle 1: andere Runden, 80 große, ein Aufruf, ein anderer Tag, nicht mit den Kontrollen verglichen; das Modell des zweiten Anbieters ist nur in Tabelle 1 und wird keinem der beiden Verhalten zugeordnet)]

- A15. Under list prices sonnet and opus depart from the given figures in 508 and 547 of 595 cases, haiku in 51; taken alone (the other buyers stating their own orders) most departures change nothing for the buyer (443, 487 and 47), and the rest gain in 37, 43 and 4 cases and lose in 28, 17 and 0, in sum −4526 (sonnet), +725 (opus) and +724 (haiku) units of worth. [Einheit: Antworten; Nenner: 595 je Modell; Art: Befund; Vergleich: gleich (dieselben 80 Runden und 595 Käufer je Modell, ein Lauf)]
- A16. That the top tiers depart under list prices reflects strategic capacity (they see that the statement moves the allocation without moving the price), not less honesty. Andere Lesart: they raise or lower statements by a general rule of thumb without checking what it brings the buyer. Probe: nicht getrennt, also for opus; the pattern fits both (more stated for orders worth being served, less for the others, A3), and taken alone most departures change nothing for the buyer and sonnet's lose in sum (A15); under the scaled payments opus moves to the best figures (A5), but whether by working the payment out or by a general rescaling is not separated (A7), and that is another rule. Im Text: „fits the reading that“. [Einheit: Antworten; Nenner: 595 je Modell; Art: Lesart; Vergleich: gleich (dieselben Modelle; A5 und A7 stammen aus anderen Runden, einem anderen Tag und einer anderen Regel und werden nur als Hinweis genannt)]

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
