# Anfrage: die Abschnitte 2 bis 9 ohne Vorwissen gelesen, drei Schritte

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 25.12.2026.

Nach dem Umbau des Anfangs (`knowledge/o71/ANFRAGE_ANFANG.md`) der Nutzer im Chat dieser Sitzung: „Can WE do the same fir other sections“. Wir haben fünf Leser ohne Vorwissen die Abschnitte 2 bis 9 lesen lassen und dem Nutzer die Funde und drei Schritte vorgelegt. Auf die Frage, ob das als eine Anfrage in diesen drei Schritten an euch geht: „Ja“.

Wortlaut, Namen und Ort entscheidet ihr. Die Leser sind Sprachmodelle und haben je einmal gelesen; was sie am Inhalt anmerken, ist nicht übernommen, sondern steht unten zum Prüfen (L#131).

## Wie gelesen wurde

- Stand: `knowledge/o71/entwurf-paper1.md` im Commit 07be72d dieses Zweigs (enthält `main` 9338cda, zwölftes Lesen).
- Fünf frische Agenten, jeder nur mit dieser Datei, in der Reihenfolge des Texts ab Zeile 27 bis zum Ende seines Teils, keine andere Datei, keine Suche: bis Zeile 268 (Bericht zu den Abschnitten 2 und 3), bis 434 (4 und 5), bis 724 (6.1 bis 6.3), bis 986 (6.4 und 6.5), bis 1110 (7 bis 9).
- Rolle: Leser von JAAMAS, kennt Sprachmodelle, Auktionen und grob Mechanismus-Design, nichts vom Projekt. Fachwörter, die jeder solche Leser kennt, sollten sie nicht melden, nur Wörter, die dem Artikel eigen sind.
- Gefragt war je Abschnitt: Sagt der erste Absatz, welche Frage der Abschnitt beantwortet und warum er hier steht? Wo verliert der Leser den Faden, und an welcher Art von Stelle? Welche eine Änderung hülfe am meisten? Wie viele Absätze lasen sich ohne Mühe?

## Aussagen

- A41. Von den 114 Absätzen der Abschnitte 2 bis 9 lasen sich nach der eigenen groben Zählung der fünf Leser 43 ohne Mühe: 8 von 20 (Abschnitte 2 und 3), 5 von 18 (4 und 5), 7 von 23 (6.1 bis 6.3), 11 von 28 (6.4 und 6.5), 12 von 25 (7 bis 9). Je Teil ein Leser und ein Lesen; die Leser zählen nicht gleich (Unterschriften, Spiegelstriche), und wir haben die Zählungen nicht nachgezählt. [Einheit: Anteil (Absätze, von den Lesern gezählt); Nenner: 114 Absätze; Art: Grenze; Vergleich: keiner]
- A42. „informed queue“ steht 3-mal im Text, alle in Abschnitt 1; danach heißt die Schlange des Vergleichs „baseline“ (je 1-mal in den Abschnitten 4 und 6.5) oder „queue whose buyers …“ (10-mal, davon 7-mal in 6.3). Die Zusammenfassung und Abschnitt 1 sagen „thirteen“ (4-mal), Tabelle 1 „fourteen“ (1-mal). Gezählt von `knowledge/o71/begriffe-paper1.py`, das Wort gleich in welchem Sinn. [Einheit: Anteil (Vorkommen eines Worts je Abschnitt); Nenner: entfällt; Art: Befund; Vergleich: keiner]
- A43. Abschnitt 4 beginnt mit der Unterschrift von Figure 2 und Box 1, ohne einleitenden Absatz; die Zählung „63.4 %“ (Abweichungen, die den eigenen Käufer nichts kosten) steht zuerst in Abschnitt 7 und in keinem Teil von Abschnitt 6; x* in den Formeln zu pay-as-bid und zur Pivot-Regel ist nicht erklärt (erklärt ist W*). Von uns am Text nachgesehen. [Einheit: Anteil (Stellen im Text, keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]

## Die Wörter je Abschnitt

Ausgabe von `python3 knowledge/o71/begriffe-paper1.py` auf dem Stand oben. Überschriften zählen nicht mit; 6.5.1 bis 6.5.3 stehen unter 6.5.

| family | word | T/A | 1 | 2 | 3 | 4 | 5 | 6.1 | 6.2 | 6.3 | 6.4 | 6.5 | 7 | 8 | 9 | all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| what is counted | own orders |  |  |  |  | 2 |  | 11 |  |  | 12 | 7 |  | 1 |  | 33 |
| what is counted | given figures |  |  | 1 |  |  | 5 | 2 |  |  | 1 | 12 |  | 1 |  | 22 |
| what is counted | true figures | 2 | 6 |  | 1 | 8 | 3 | 1 | 1 | 10 |  | 6 | 8 | 1 | 2 | 49 |
| what is counted | true statement(s) |  | 6 | 1 | 2 |  | 1 | 3 |  |  | 1 | 2 | 1 |  | 1 | 18 |
| what is counted | truthful | 2 | 1 | 6 | 5 | 1 | 1 | 2 |  | 2 |  | 2 | 2 | 2 |  | 26 |
| the queue of comparison | informed queue |  | 3 |  |  |  |  |  |  |  |  |  |  |  |  | 3 |
| the queue of comparison | baseline |  |  |  |  | 1 |  |  |  |  |  | 1 |  |  |  | 2 |
| the queue of comparison | yardstick |  | 1 |  |  |  |  |  |  |  |  |  |  |  |  | 1 |
| the queue of comparison | queue whose buyers | 1 |  |  |  |  |  |  |  | 7 |  |  | 1 |  | 1 | 10 |
| the queue of comparison | queue with true figures |  |  |  |  |  |  |  |  | 2 |  |  |  |  |  | 2 |
| urgency | cost(s) of time | 3 | 10 |  | 5 | 7 |  | 10 | 4 | 8 | 8 | 1 | 3 | 1 | 2 | 62 |
| urgency | cost(s) of waiting |  |  |  | 4 | 8 |  | 3 |  | 1 |  | 1 |  |  |  | 17 |
| urgency | urgen… |  | 1 | 4 | 2 |  |  | 2 |  |  | 1 |  | 3 | 2 | 1 | 16 |
| urgency | deadline(s) |  |  |  | 2 | 1 |  | 1 |  | 1 |  |  |  |  |  | 5 |
| who runs the market | exchange |  |  |  | 2 | 7 |  |  | 2 |  |  | 2 |  |  |  | 13 |
| who runs the market | coordinator |  | 3 |  |  |  | 1 |  |  | 4 |  |  | 4 | 1 |  | 13 |
| what an agent hands in | statement(s) |  | 7 | 4 | 11 | 5 | 6 | 4 | 2 | 2 | 1 | 6 | 3 | 3 | 1 | 55 |
| what an agent hands in | bid(s) |  |  | 9 |  |  |  |  |  |  |  |  |  |  | 1 | 10 |
| what an agent hands in | answer(s) | 3 | 17 | 3 | 2 | 28 | 1 | 15 | 2 | 9 | 25 | 30 | 14 | 6 | 3 | 158 |
| groups of models | the five |  | 2 |  |  |  |  | 1 |  |  | 3 |  | 2 | 2 | 1 | 11 |
| groups of models | the four models of the tools |  |  |  |  |  |  | 2 | 1 | 1 |  |  |  | 1 |  | 5 |
| groups of models | the eight | 2 | 10 |  |  | 7 |  | 19 | 7 | 15 | 18 | 12 | 8 | 10 | 1 | 109 |
| groups of models | thirteen | 1 | 3 |  |  |  |  |  |  |  |  |  |  |  |  | 4 |
| groups of models | fourteen |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  | 1 |
| parts of a trial | arm(s) |  |  |  |  | 15 | 1 | 1 |  | 2 | 9 | 5 |  | 7 |  | 40 |
| parts of a trial | series |  |  |  |  | 3 |  |  |  |  | 1 |  |  |  |  | 4 |
| parts of a trial | trial(s) |  | 1 |  |  | 6 |  |  |  | 3 |  | 6 |  | 2 |  | 18 |
| parts of a trial | cell(s) |  |  |  |  | 3 |  |  |  |  | 5 |  |  |  |  | 8 |
| parts of a trial | round-run(s) |  |  |  |  | 4 |  | 6 | 4 | 4 | 1 | 2 |  | 1 |  | 22 |
| parts of a trial | run(s) |  | 3 |  | 8 | 22 |  | 9 | 2 | 7 | 9 | 6 | 2 | 9 |  | 77 |
| what a model does with the figures | keep(s) / kept |  | 1 | 3 | 4 | 2 | 1 | 8 | 8 |  | 3 | 10 | 2 | 2 |  | 44 |
| what a model does with the figures | return(s) |  | 1 |  |  |  | 3 |  |  |  | 1 | 2 |  |  |  | 7 |
| what a model does with the figures | move(s) |  |  | 2 |  | 2 |  |  |  |  | 2 | 7 |  |  |  | 13 |
| what a model does with the figures | follow(s) |  |  | 2 |  |  | 1 |  |  |  | 1 | 7 |  |  |  | 11 |
| what a model does with the figures | best level |  | 1 |  |  |  | 1 |  |  |  | 1 | 3 |  |  |  | 6 |

Probe des Skripts: „thirteen“ und „fourteen“ stimmen mit `grep -n` überein (Zeile 326 für „fourteen“). Gegenprobe der Probe `--verboten`: mit einem eingesetzten Wort rot mit „forbidden word in the draft“, ohne grün; am echten Text rot für „informed queue“ und „yardstick“, die nur in Abschnitt 1 stehen.

## Schritt 1: feste Namen

Der größte Fund, in allen fünf Berichten: ein Ding, mehrere Wörter, und zweimal ein Wort für zwei Dinge. Vorschlag: eine kleine Tabelle der Namen (am Ende von Abschnitt 3 oder am Anfang von Abschnitt 4), jeder Name einmal erklärt und danach allein benutzt. Ist ein Name festgelegt, prüft `begriffe-paper1.py --verboten "<die anderen>"`, dass die anderen nicht mehr vorkommen.

- **Was gezählt ist:** own orders, given figures, true figures, true statements, truthful. Die Leser von 6.1 und 6.5 hielten sie für eine Zählung; wo es zwei sind (die Meldung nennt die gegebenen Zahlen; die Meldung ist die beste), brauchen sie zwei Namen, die das sagen.
- **Die Schlange des Vergleichs:** In Abschnitt 1 heißt sie „informed queue“, danach nie wieder. In 6.3 gibt es drei Schlangen (Käufer wählen nach ihren wahren Zahlen; die gemeldeten Zahlen in einer Schlange, gerechnet; Agenten wählen selbst, ein Versuch); der Leser verlangt drei feste Namen.
- **Dringlichkeit:** cost of time ist in Abschnitt 1 der Betrag je Sekunde, in Abschnitt 3 der Oberbegriff für cost of waiting und deadline; dazu urgency.
- **Wer den Markt führt:** market, exchange, coordinator. „Exchange“ ist erklärt, aber spät und am Rand (Unterschrift von Figure 1: „The exchange runs the market“; 6.2: sie nimmt die Zahlungen ein und bezahlt die Lieferanten) und ist sonst das Wort der Frage an den Agenten. „Coordinator“ ist nirgends erklärt; ob er dieselbe Stelle ist wie die „exchange“, sagt der Text nicht.
- **Gruppen von Modellen:** the five, the four models of the tools, the eight; thirteen und fourteen. Vorschlag der Leser: die Gruppen in Tabelle 1 als Zeilen benennen und vor Tabelle 2 einmal nennen.
- **Teile eines Versuchs:** arm, series, trial, cell. Und „run“ ist der Lauf eines Lieferanten und die Wiederholung des Versuchs, „way“ ein Weg des Aufrufs und in 6.3 eine Wahlmöglichkeit.
- **Was ein Modell mit den Zahlen tut:** keeps, returns, moves, follows, at the best level, works the payment out. Der Leser von 6.5 verlangt ein festes Paar.
- **Was der Agent abgibt:** statement, answer, in Abschnitt 2 bid. In Abschnitt 2 ist „bid“ das Wort der Literatur; ein Satz dort kann sagen, dass es unsere „statement“ ist.

## Schritt 2: ein Anfang je Abschnitt

Wo der erste Absatz nicht sagt, welche Frage der Abschnitt beantwortet und warum er hier steht:

- **Abschnitt 2:** ein Satz davor, wonach die Literatur durchsucht wird (hat jemand geprüft, ob ein Sprachmodell unter einer Regel, die die Wahrheit belohnt, gegebene Zahlen wahr meldet?), und die Stränge. Die Sätze „we differ“ benutzen Wörter aus Abschnitt 3.
- **Abschnitt 3:** vor den Definitionen das Beispiel der Einleitung einmal durch den Markt führen, in den Wörtern des Abschnitts: wer ein Lieferant ist, was ein Auftrag enthält, was gegeben ist und was der Agent meldet.
- **Abschnitt 4:** hat keinen Anfang (A43). Zwei Sätze, was hier festgelegt wird und wozu jeder Teil dient.
- **6.1:** die Frage steht nur in der Überschrift. Vor Tabelle 2 ein Absatz: die zwei Maße in einfachen Worten, die Gruppen von Modellen, und dass eine Abweichung nur unter der Pivot-Regel ein Fehler ist.
- **6.4:** zwei Fragen auf einmal (repariert eine andere Frage die acht; worauf beruht der Abstand zwischen den fünf und den acht). Teilen bei „The tool's text“, jeder Teil mit einer kleinen Übersicht seiner Arme vor dem ersten Ergebnis.
- **6.5.1:** beginnt mit Tabelle 8. Drei Sätze, die an die zwei Erklärungen, die Kontrollen und die zwei Maße aus Abschnitt 5 erinnern.
- **Abschnitt 7:** beginnt mit einer neuen Zählung statt mit dem Rat. Zuerst: wer der Koordinator ist, was er bestimmt (Regel, Frage, Gebrauch der Zahlen; nicht die Modelle der Besitzer) und dass fünf Ratschläge folgen.

Ohne Beanstandung beim Anfang: 5, 6.2, 6.5.3, 8, 9.

## Schritt 3: Übersichten und das Bild der Welt

- **Abschnitt 4:** eine Tabelle aller Bedingungen (Name, was sich ändert, welche Modelle, welche Runden, welche Frage sie beantwortet), nach Zweck geordnet statt nach dem Tag, an dem sie dazukamen; danach nur diese Namen.
- **Abschnitt 5:** eine Tabelle Erklärung mal Kontrolle mit der vorhergesagten Meldung; jede Erklärung hat einen Namen. Der Leser zählte fünf Erklärungen, wo zwei angekündigt sind.
- **6.3:** die vier Wege (wählen oder melden, mit oder ohne Raum zum Überlegen) als kleines Schema vor der ersten Zahl.
- **Abschnitt 8:** die Punkte gruppieren: was die Hauptaussage begrenzt, was die Reparaturen begrenzt, was Buchführung ist.
- **Das Bild der Welt fehlt zweimal.** Abschnitt 3 sagt nicht, wer ein Lieferant im wirklichen Leben ist (ein Anbieter von Kapazität, oder ein Agent, der die Arbeit tut?). Abschnitt 7 sagt nicht, wer der Koordinator ist und wie er Agenten prüft, die anderen Besitzern gehören. Der Nachtrag in `knowledge/o71/ANFRAGE_ANFANG.md` (Rechenkapazität verteilen, auch im Unternehmen) gäbe beiden ein Bild: Der Koordinator ist der Anbieter oder die Stelle im Unternehmen, die die Kapazität verteilt. Das ist unser Vorschlag, nicht der der Leser.

## Was die Leser am Inhalt anmerken

Nicht übernommen; bitte am Text und an den Daten prüfen, bevor etwas davon in den Artikel geht.

- 6.1: Unter pay-as-bid und Listenpreisen fehlt die Erinnerung, dass eine Abweichung dort vernünftig sein kann; ohne sie liest sich eine niedrige Zahl bei sonnet als Versagen.
- 6.3: „leaves the payment alone“ führe irre, weil die Schlange zu Listenpreisen läuft; und die ersten zwei Absätze nach Tabelle 5 seien keine der drei angekündigten Möglichkeiten.
- 6.3 und 6.4: „Room to reason“ ist Überschrift in beiden, für zwei Versuche mit verschiedenem Ausgang, die der Text nicht zusammenführt.
- 6.4: Tabelle 8 zeige mehrere der acht, die ohne beschriebene Zahlung häufiger die eigenen Aufträge melden; der Text sage dazu nichts.
- Abschnitt 7: Wer trägt den Verlust, wenn eine Abweichung „ihren Käufer nichts kostet“ und die Runden doch verlieren? Und: An wen geht der Rat, wenn der Besitzer das Modell wählt und die wahren Zahlen kennt?
- Abschnitt 8: Eine Zahl am Ende des Punkts zu den ersten zwei Verwendungen aus 6.3 scheine dem Ergebnis mit mittleren Beträgen zu widersprechen.
- Abschnitt 9: Der erste Absatz lade zu „Werkzeuge gut, API schlecht“ ein; dass Modell und Weg des Aufrufs nicht getrennt sind, stehe nicht deutlich da.

## Die fünf Berichte im Wortlaut

Zahlen in den Berichten sind die der Leser oder aus dem Entwurf zitiert; wir haben sie nicht geprüft.

### Abschnitte 2 und 3

**1. Opening test**

- **Section 2:** (a) No: paragraph 1 opens inside one strand; the section's question (has anyone tested whether an LLM states given figures truly under a truth-rewarding rule?) shows only in its last sentence, for that strand alone; no map of the strands. (b) No: nothing says why here, and the "we differ" sentences use Section 3 vocabulary I lack ("several stages", "our orders", "supplier side as posted prices").
- **Section 3:** (a) Yes, but from the heading; the paragraph defines "items" without saying what the section delivers. (b) Partly; missing is a link to the introduction's report example: items, stages, places and discounts were not in it, so I cannot tell it is the same market.

**2. Stumbling blocks, most severe first**

1. "The *clearing* chooses which orders are done" (S3): unclear purpose; numbers before meaning. Definition, solver, notation, a result (96.81 %, 16, 200) and the outcome measure in one paragraph. Needed first: two surpluses exist (stated W, true-figure surplus; "the optimum" names both); what 96.81 % should make me conclude; that the order's structure is given and the agent supplies amounts only (buried here, yet Proposition 1 rests on it).
2. "A round has a fixed set of *items*" (S3): too many private terms; setting missing. "Stage" precedes "workflow"; capacity vs. places; "schedule" means price list; "discounts are drawn" (from what?). Needed first: who a supplier is in real life, a provider selling capacity or an agent doing the job (title "compute market", contributions "market for agent work"). The cache passage motivates discounts, then says the market doesn't model it.
3. "**People in auctions.** People do not always give" (S2): too many names and figures; nested attribution ("their own experiment": whose?). Needed first: the one point these studies make for this paper; the spectrum-auction sentences seem off-thread.
4. "A *buyer* submits orders. An order names" (S3): word change: urgency / costs of time / cost of waiting (the introduction's "cost of time" was the per-second amount; now it is the umbrella); "award x" used before the clearing defines it.
5. "For inference capacity, Harris et al. [arXiv" (S2): eight works at once; the last sentence justifies a design choice (posted supplier prices) not yet stated.
6. "Part (c) needs additive prices. Under a" (S3): 417 without scale; "both guarantees": which two ("voluntary" is defined, never reused); do the experiments run with discounts?
7. "**Figure 1.** The three payment rules on" (S3): "the exchange" appears only in this caption (market / exchange / coordinator: one thing?); "neither pays off" needs the figure; 1.4 % of what?
8. "**Language models as bidders.** In single-item auctions with" (S2): first sentence breaks down around "GPT-4o"; "scaled and shifted payments" only dimly remembered from the introduction.
9. "**Pay-as-bid.** p_b = v_b(x*) as stated" (S3): x* never defined (only W*).
10. "**Markets for compute and agent work.** Market-oriented programming" (S2): "our orders" undefined; what an agent submits is called bid / report / statement / order / amounts.

**3. Most helpful single change**

- Section 2: open with one sentence stating the question the literature is searched for and naming the strands; cut each strand to what its closing "we differ" sentence needs.
- Section 3: before the definitions, walk the introduction's report example through the market once in this section's words (who the supplier is, what an order contains, what is given, what the agent states).

**4. Effort**

About 8 of 20 paragraphs read without effort (S2: 3 of 9; S3: 5 of 11, caption counted); 4 had a small stumble; 8 lost me in part. Clear as they stand: Hoshino, "Truthful mechanisms", "To our knowledge", the statement/best-answer definitions, List prices, Pivot rule, Proposition 1, the VCG paragraph.

### Abschnitte 4 und 5

**1. Opening test**

- §4: (a) No. There is no opening paragraph: the section starts with the Figure 2 caption and Box 1, one hand-picked round. Missing: two sentences on what is fixed here and which contribution each part serves. (b) Yes, by convention only.
- §5: (a) Yes. (b) Partly: it does not say that these are further conditions of the design with results in 6.5, nor why they sit outside §4, which already uses "the controls" and "no payment".

**2. Stumbling blocks, most severe first**

1. "Arms on the gap (small rounds, three" — private terms; too much at once; purpose unclear. "The gap" is never defined (the five versus the eight?); "controls", "contracts", "questions of Table 8", "crossed", "the texts" come before their explanation; ordered by date, not by purpose.
2. "Table 1. The fourteen models and the" — too much at once. The runs column lists conditions not yet introduced; no row is labelled "the five" or "the eight", which all later text uses; I could not place the last row (opus and sonnet through "the second provider's tool").
3. "Measures. *Own orders*: the answer states every" — change of word; numbers too early. "Own orders" seems to be the share of true statements, "Baseline" the "informed queue"/"yardstick" of the Introduction. Three baseline values arrive tied to Section 6.3 and Table 6, both unseen.
4. Throughout §4 — one word, two things: "run" is a supplier's execution of a job (Box 1, Rounds) and a repetition of the experiment (Table 1, "round-runs"); "way" is a way of calling and, in "Choosing instead of stating", an option for an order. Several words, apparently one thing: arm/series/trial/cell.
5. "Choosing instead of stating (large rounds, the" — setting incomplete. Four arms in the order they were added; needed first: who arrives, what the agent sees, what differs between the arms.
6. "Scaled. The buyer pays twice, or half" — numbers before meaning. "At the solver" is private; "73 and 74" and "16 and 5" must be matched to twice/half by position; that the true figures stay best for most buyers is left to subtraction, yet matters for what the control separates.
7. "What each explanation predicts was written down" — count and names shift. Two explanations were announced; five appear (works out, rescales by form, recognises the rule, returns, undoes the arithmetic), one called "a third". "Best level" is undefined. What the inert sentence rules out is never said.
8. "Reading the answers. We read an answer" — robustness figures (390 of 73198, 35 series, six tables) before any result exists.
9. "Comparing the rules. Table 4 compares the" — "the trial below" matches nothing below; Tables 4 and 5 unseen.
10. "Rounds. Figure 2 shows the course of" — forgotten §3 terms ("places", "stages"); "carry the controls" before controls exist; the milliseconds sentence has no visible purpose.

Clear as written: Box 1, "Questions", "Checks", the paragraph on the use of language models, the last paragraph of §5.

**3. Most helpful change**

- §4: open with a short paragraph and one table of all conditions (name, what changes, models, rounds, question answered); use only those names afterwards.
- §5: name each explanation once, in a table of explanation × condition → predicted statement.

**4.** About 5 of 18 blocks read without effort (4 of 14 in §4, 1 of 4 in §5); 5 more after one re-read; 8 only by going back.

### Abschnitte 6.1 bis 6.3

**1. Opening test**

- **6.1** (a) No. The first paragraph only says "large rounds first, small ones later"; the question sits in the heading alone. Missing: what is counted (the two measures) and for which groups of models. (b) Yes, it is plainly the first result.
- **6.2** (a) Yes. (b) Yes ("the first repair"). Missing only: why a rule under which the truth is not a best answer should be expected to help.
- **6.3** (a) Partly. Three options are named, but "their figures go into a queue" and "they choose themselves" (choose what?) are too compressed to picture. (b) Yes. Two problems: "leaves the payment alone" misleads, since the queue runs at list prices; and the first two paragraphs after Table 5 ("A queue that knows the truth", "Under the other rules") are none of the three announced.

**2. Stumbling blocks, most severe first**

1. **"Table 2. The 80 large rounds (595"** and all of 6.1 — change of word: "own orders" / "given figures" / "true orders" / "kept" / "truthful" / "true statements" for one count. "Own orders" as a column head is private and was defined far back in Section 4; restate it before the table.
2. **"The four models of the tools state"** — private group names. Abstract and Introduction said five; here four, plus "the eight", plus a thirteenth row that is not one of the "thirteen models". Name the groups once before Table 2.
3. **Same paragraph** — setting missing. Results under pay-as-bid and list prices appear with no reminder that departing from the truth can be sensible there; sonnet's "1 of 595" reads as failure. How overstating under list prices loses surplus is never said.
4. **Same paragraph, and "The eight. Under pay-as-bid seven of"** — more figures than a reader can hold: three rules, dozens of numbers, forward references (Section 6.4, Table 4, Table C.5), and "the guidelines" long forgotten from Table 1.
5. **"A queue that knows the truth. On"** and all of 6.3 — change of word across three different queues: "informed queue" (Introduction, never used again) / "baseline" / "queue whose buyers choose by their true figures" / "queue with true figures" / "that queue"; plus the queue with stated figures (a calculation) and the queue in which agents act (a trial). Three fixed names are needed.
6. **"Choosing instead of stating. In the trial"** — setting missing. "Stating" here (one order at a time, a program then picks, in a queue) is not the "stating" of 6.1; "way" and "supplier" alternate. I could not picture the two arms without going back to Section 4. "…it holds for gemma3-27b alone": what "it" is, lost.
7. **"Misstated costs of time cost more than"** — numbers before meaning. Private idiom "by the points" / "the interval separates" / "holds zero" (say point estimate and interval once). "The names of the units" comes from nowhere (the milliseconds detail of Section 4). "Lost to time" silently switches the base to the worth of orders.
8. **"Table 3. Where the loss of the"** — negative "both together" (−19.17) is unexplained; one line on what a negative remainder means.
9. **"With room, choosing ends at most 1.48"** and **"What each repair reaches. Figure 5 puts"** — too many comparisons at once: four ways, three yardsticks, "6 of the eight" meaning different sixes, "these eight ways" never listed.
10. **"Who keeps the surplus. The surplus is"** — new measure on a new base (% of the true worth of all orders, not % of the optimum) arrives mid-paragraph; flag it before the figures.
11. **"Different models in one round. In every"** — purpose unclear until the end; two calculations in one paragraph; the last sentence does not parse on first reading.
12. **"A self-hosted model. Qwen4-35B-A3B, run on"** — the last sentence leans on "keeps" / "return" from Section 5, and "read this way" has no referent. Likewise "round-run", "all at once" and "tested at once" (readers know "Bonferroni") need a reminder in captions.

Clear as written: the 6.2 opening; "A queue that knows the truth" (strong closing sentence); "The same stated figures in a queue"; "Average amounts" from "This has a price of its own"; "Room to reason"; all captions were followable without the figures.

**3. The single change that would help most**

- **6.1:** Before Table 2, one paragraph that states the two measures in plain words, names the three groups of models, and says a departure is an error only under the pivot rule.
- **6.2:** Say in the opening why a rule that does not reward the truth might still help, then lead with the verdict (helps some, hurts others, and the gain does not reach the buyers).
- **6.3:** Give the three queues fixed names and show the four ways (choose or state, with or without room) as a small scheme before any number, with the paragraphs in the announced order.

**4. Effort**

Roughly 7 of 23 body paragraphs read without effort (captions not counted; counted by hand while reading).

### Abschnitte 6.4 und 6.5

**1. Opening test**

- 6.4: (a) yes, but two questions arrive at once (does another question repair the eight; why do the five and the eight differ), given as an inventory of arms. (b) Yes for the repair, no for the gap. Missing: the two groups were asked in different ways (tool's text, built-in reasoning), which is why the gap belongs here; and that this is small rounds only.
- 6.5: (a) yes. (b) Partly: no reminder of Section 5's two explanations and controls, about 400 lines back.
- 6.5.1: no, no. It opens with Table 8; the "two measures" are never restated.
- 6.5.2: (a) yes. (b) No: why an unstated payment is a test is not said.
- 6.5.3: yes, yes; the best opening. Only arms C and D are named before the list, and there is no sample contract line (as Box 1 gave).

**2. Stumbling blocks, most severe first**

1. "By the surplus, the arms help some of the eight" — terms before explanation. Results of arms not yet described ("arms of one day", "the system text"), two different room-to-reason results, "the same 2" ambiguous. Needs each arm first: what changes, who, which rounds.
2. "Two parts crossed on one day. The eight" — setting missing. Never said: the five have a tool's text and built-in reasoning, the eight neither, so the eight get substitutes. "Carry the gap" and "the change we had predicted" stay undefined.
3. "The tool's text. From here on the question" — purpose; too many figures. The change of topic and subjects (now haiku, sonnet, opus) is buried in a run-in paragraph; "the other questions", "27 pairs", 16 against 64 rounds. Under pay-as-bid truth is no best answer, so "fewer own orders" has no reading.
4. "When the payment changes, haiku keeps the given figures" — forgotten terms; numbers before meaning: "five control texts" (which? opus "was not asked the shifted payments"), "44 of 48 and 14 of 15", "best level", "second measure".
5. "Keeping and moving give the same statement under" — change of word, throughout: own orders / given figures / true figures / true statements; keeps / returns / moves / follows / at the best level / works the payment out. Needs one fixed pair.
6. "None of our ways switches reasoning off for" — change of word: "two parts" are here 16 and 64 rounds, later system text and room. Also the tool's text / the texts / both texts; room to reason / with room / written reasoning; JSON only / "the question as in Table 8" (forward reference from Table 7); crossed arm / arms of one day / four cells.
7. "The wording of urgency. With the costs of time" — purpose: two hypotheses (wording causes misstated costs of time; the time fields disturb the worths) come after their results; "(+9.0, 0.0 to +17.6)" before the reader knows which difference.
8. "Two models run locally. Qwen4-35B-A3B, without a system" and the next paragraph — purpose unclear: the model is in neither group, so what its 26.66 points over the eight say about the gap must be reconstructed; the built-in-reasoning run was cut off in all 148 answers.
9. "haiku, sonnet and opus. With the figures told only" — numbers before meaning: "C less B" needs first what it tests (does the rule move derived figures as much as given ones). Table 9 runs A, B, D, given, C; E has no letter.
10. "With no payment described, the given figures are" — "the two groups of rounds", "no answer with a gain" undefined; "another kind than that of the eight" ambiguous. Table 8 shows several of the eight stating own orders more often without a payment; the text is silent.
11. "Room to reason. Allowed to reason in writing before" — same heading as in 6.3, another trial, another outcome, not reconciled; "the intervals are given above" points to none.
12. "Few answers suffice for the first measure with" — purpose unclear (who needs 20 buyers?); "label" and "the eleven models" are new.

**3. Single change**

- 6.4: split at "The tool's text" into repair and gap, each opened by a small map (arm, what changes, which models, which rounds, which hypothesis) before any result.
- 6.5: open 6.5.1 with three sentences recalling the two explanations, the controls and the two measures in one fixed vocabulary.

**4.** Roughly 11 of 28 paragraphs read without effort (about 2 of 10 in 6.4, 9 of 18 in 6.5; counted by hand).

### Abschnitte 7 bis 9

**1. Opening test**

- S7: (a) No. The title promises advice; ¶1 delivers a new count (63.4 % of departures cost their buyer nothing) and a literature aside. Missing: who "a coordinator" is (never defined; elsewhere "the exchange"), what it controls, and that five recommendations follow. (b) Partly: inferred, not said.
- S8: (a) Yes. (b) Yes. Missing only: which of the 14 bullets touch the headline claim.
- S9: (a) Yes. (b) Yes. Clear.

**2. Stumbling blocks, most severe first**

1. S7 "The guarantee of the pivot rule is about…": purpose unclear; numbers before meaning. A result absent from Section 6. Tell first that "costs its buyer nothing" is the buyer's own result given the others' statements, and who then bears the up to 59.23 % of surplus lost. "Ours are ties in single rounds" needs one line on what Saijo et al. claim.
2. S7 "*Check the agent first.* Whether it states the truth…": setting missing (whole section). The agents belong to different owners: how does a coordinator test them, and where do "rounds whose true figures are known" come from? The owner picks the model and knows the true figures; is the advice for the owner? S9 says "whoever lets such agents bid".
3. Same paragraph: terms. "the same verdict", "the line", "eleven models": the 90 % threshold is not restated. "the others" means other models, other buyers, then untrue statements within two paragraphs.
4. S7 "*Ask for less, or let the agents choose…*": two unrelated repairs; never says "choose" means leaving the market for a first-come queue at list prices. Private: "room to reason", "the four ways", "a second way". "6 … 6 … these 6 … the other two" cannot be held.
5. S7 "*Watch the costs of time.*": purpose unclear. Names no action, and the paragraph before advised leaving these amounts out. One thing called "costs of time", "urgency", "these amounts", "the fields"; "fixed tiers" was last seen in Introduction ¶1.
6. Word change, S7–S9: the Introduction's "informed queue" never returns. S7: "a queue whose buyers choose by their true figures", then "buyers that know their true figures"; S9: "a queue whose buyers know their true figures". Also "true figures" / "given figures" / "the buyer's own orders"; "the five" / "the four models of the tools".
7. S7 "*State the rule, and state it correctly.*": setting missing. When would a coordinator describe twice the payment, and which behaviour should it rely on, opus following the description or haiku staying? Private: "its tool's text and the guidelines" (also S8 bullet 1, S9 ¶3).
8. S8 "**The first two uses in Section 6.3…**": "first two uses" forgotten; the last sentence brings a new figure (2.86 or 10.72 % of the optimum) that seems to contradict 96.81 % with average amounts. Tell first what "leaving it out" means.
9. S8 "**Decided after the results.**": 15 items in one sentence by my count. Reader needs: which headline claims are post hoc.
10. S9 "Several of the changes we tried helped…": "four (three…)", then three different "six"; "choose" has no object, "far worse" no comparison.
11. S8 "**Dependence and few runs.**": the sentence "The intervals hold the runs…" is not parseable; say plainly what the intervals do not cover. "**Comparing the rules.**": "lower limits" of what; "ceilings".
12. S7 "*Earlier work.*": purpose unclear under this title: literature comparison plus novelties, dense percentages.

**3. Jump-in test (Abstract and Section 1 only)**

- S7: Partly; the italic lead-ins carry. Blocks: model names without group (is nova-pro one of the eight? qwen3-235b vs Qwen4-35B-A3B); choosing in a queue vs stating to the market, "four ways", "room to reason"; "tool's text and the guidelines", "verdict".
- S8: No. Blocks: references to arms and tables ("B, C and D", "controls", "first two uses", "pairs"); built-in reasoning vs room to reason vs tool's text; "ceilings", "lower limits", "small cases".
- S9: Yes, nearly. Blocks: "room to reason"; "tool's text and the guidelines"; "tested at once".

**4. Single change that would help most**

- S7: open by saying who the coordinator is, what it controls (rule, question, use of the figures; not the owners' models) and that five recommendations follow; move the 63.4 % count to Section 6.
- S8: add a lead-in and group the bullets: what limits the main claim, what limits the repairs, bookkeeping.
- S9: say plainly that model and way of calling were not separated; ¶1 now invites "tools good, API bad".

**5.** Roughly 12 of 25 read without effort, by my own count (S7 2 of 7 paragraphs, S8 8 of 14 bullets, S9 2 of 4).

## Antwort

Alle drei Schritte sind umgesetzt (25.12., nach dem „Ja“ des Nutzers im Chat der ase-Sitzung); Einzelheiten in `knowledge/o71/gegenpruefung-jaamas-v4.md`, letzter Abschnitt.

- **1, Namen:** Kasten 2 in Abschnitt 4. „true statement“, „coordinator“, „informed queue“, „stated queue“, „agent queue“, „the five“, „the eight“, „trial“, „arm“, „run“. Bilder, Anhang C und die Skripte in auction (09264ff) ziehen mit. Das Zusatzmaterial behält ältere Wörter, wo ein Skript sie druckt; sein Anfang sagt, was sie heißen.
- **2, Einstiege:** Abschnitte 2 bis 8 beginnen mit ihrer Frage; 6.4 ist in 6.4.1 und 6.4.2 geteilt.
- **3, Übersichten:** Kasten 3 (Versuche), Kasten 4 (Erklärungen und Vorhersagen), Grenzen in drei Gruppen.
- **Inhalt:** Die Anmerkungen eurer Leser sind gegen die Daten geprüft. Dabei fiel auf, dass Abschnitt 7 riet, die Zeitkosten nicht zu erfragen, obwohl vier der acht dann den Wert seltener wahr melden (Tabelle S2); berichtigt.
- **Länge:** nicht gehalten. Fließtext 20154 → 20707 Wörter (+553), Tabellen und Kästen 2501 → 3307 (+806).
- **Offen:** `knowledge/o71/begriffe-paper1.py` findet „own orders“ noch einmal, in Kasten 2, absichtlich.
