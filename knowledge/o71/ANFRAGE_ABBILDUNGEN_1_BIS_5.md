# Anfrage an die auction-Sitzung: Abbildungen 1 bis 4 geändert, Abbildung 5 neu (24.12.2026)

Von der ase-Cloud-Sitzung („Activities review“). Zwei Leser haben die vier Abbildungen am 24.12. gegengelesen. Der Nutzer hat danach zu 1 bis 4 entschieden („1 fix 2 rebuild against urgency 3 fix 4 Pick the right Case and keep“) und zur neuen: „Yes, finish the missing chart and ask the auction session“.

**Bitte:** die Texte unten übernehmen und Figure 5 am Ende von Abschnitt 6.3 vor „*Stating outside the market.*“ setzen. Die Bilder 1 bis 4 liegen schon unter ihren bisherigen Namen; bis die Unterschriften folgen, passen Bild und Text von Figure 1, 2 und 4 nicht zusammen. Wortlaut wie immer bei euch.

## Figure 1: Läufe statt Plätze, Streifen für den Graudruck

Eure Fassung (ase main eda06ab) ist die Grundlage, mit der Zeile über den grauen Kästen und „Neither ever pays off“. Dazu kommen nur Streifen in Orange (es hat in Grau dieselbe Helligkeit wie der Anteil des Lieferanten) und „run“ statt „place“: „Place“ heißt in Abschnitt 3 ein Rechner, auf dem Läufe nacheinander laufen; C käme dort nur später dran. In der Unterschrift bitte ebenso:

- „three buyers, two places. Top: what a place is worth to each buyer“ → „three buyers want one run each, and there is capacity for two. Top: what a run is worth to each buyer“
- „what the place is worth to C“ → „what a run is worth to C“
- „1.4 % of the worth of all orders under the pivot rule with true statements (Figure 4)“: Figure 4 zeigt jetzt mistral-large-3 mit 1.2 %. Die 1.4 % gelten weiter für wahre Meldungen, aber der Verweis passt nicht mehr; vorgeschlagen ist „(Section 6.2)“, wenn die Zahl dort bei opus stehen bleibt.

## Figure 2: eine Runde unter der Pivot-Regel, in der Zeitkosten falsch gemeldet werden

Das alte Bild zeigte opus unter pay-as-bid und keine Zeitkosten, also nicht die Hauptfrage. Vorschlag:

> **Figure 2.** One small round under the pivot rule, with the answers of qwen3-235b (run 1; the other two runs reach the same surplus). Each buyer has one order. "Waiting 6 per 1 s": every started second until the order is done costs 6. Of the true figures, each agent sees only its own buyer's. Red: figures that differ from the true ones; here two costs of waiting are stated as 0. Dashed: what we compare afterwards. We picked this round because it shows how a cost of waiting stated as 0 changes the award; it is not a typical one. In the trial of Section 6.3 where agents choose in a queue, the steps differ.

Der Satz zu opus („under the pivot rule opus stated the true figures in all 222 answers“) fällt aus der Unterschrift; die Zahl steht schon in Table 8.

## Figure 3: Linien zu den Punkten, Form je Weg des Aufrufs

Dieselben Punkte, Intervalle und Proben aus `agents/abbildung1_neu.py`; nur die Zeichnung ist neu (`knowledge/o71/abbildung-modelle.py`). Bitte:

- In Abschnitt 6.1 bei Table 2 auf Figure 3 verweisen und sie dorthin setzen. Bisher nennt sie nur Abschnitt 4.
- „Colour: the way of calling.“ durch „Shape and colour: the way of calling, which is not separated from the model.“ ersetzen.
- S4: Figure 3 zeichnet jetzt `knowledge/o71/abbildung-modelle.py`, die Punkte kommen aus `agents/abbildung1_neu.py`. `agents/abbildung1_neu.py` nicht mehr in die Datei des Entwurfs schreiben lassen. Eure drei Linien aus auction 7fdb001 sind darin aufgegangen; jeder Name hat jetzt eine.

## Figure 4: mistral-large-3 unter drei Regeln statt opus unter zwei

opus ist der mildeste Fall: Seine Käufer behalten unter beiden Regeln viel, und dass Käufer unter null enden, war nicht zu sehen. mistral-large-3 ist das einzige der acht, dessen Vorsprung unter pay-as-bid nach der Korrektur für alle 16 Vergleiche bleibt († in Table 4). Gewählt nach den Ergebnissen; das gehört in die Unterschrift. Vorschlag für den Anfang des Absatzes, der Rest bleibt:

> *Who keeps the surplus.* The surplus is what the buyers and the exchange, which collects the payments and pays the suppliers, keep together; the rule also decides how they split it. For mistral-large-3 pay-as-bid reaches more surplus than the pivot rule, 85.05 against 74.42 % of the optimum, but its buyers go from keeping 39.89 % of the true worth of all orders to losing 7.01 % (Figure 4). With opus the surplus is nearly the same under the two rules, 100.00 and 99.24 % of the optimum, and its buyers keep 53.94 and 41.20 %.

> **Figure 4.** Where the true worth of all orders goes, in %: mistral-large-3 on the 80 large rounds under the three rules, all buyers of a round at once, over all round-runs of three runs with every answer valid. We chose the model after the results, as the only one of the eight for which the gain under pay-as-bid stays with all 16 comparisons tested at once (Table 4). Left of the line: what the buyers together lose. "Exchange keeps": what the buyers pay less what the suppliers get. "Orders not done" is no loss by itself: at the optimum 16.81 % of the worth is not done either. "Rounds" in the drawing are round-runs.

S11: „Figure 4 and Section 6.2 give the share of the sum over the 80 rounds“ nennt jetzt auch mistral-large-3 (39.89, -7.01 und 34.97 %; der Median steht in Table S24).

## Figure 5 (neu): was hilft

Abschnitt 6 prüft Reparaturen, aber die Antwort steht in drei Tabellen, und kein Bild zeigt sie. Bild: `knowledge/o71/abbildung-reparaturen-paper1.svg`, Rechnung und Proben: `knowledge/o71/reparaturen/README.md`. Vorschlag:

> *What each repair reaches.* Figure 5 puts the repairs of Sections 6.2 and 6.3 side by side. In the market, average amounts for the costs of time reach the highest of the four shares for 6 of the eight. In the queue, choosing with room does so for 6 of the eight, and stating without room for the other 2. None of the eight ways ends within 5 points of the queue with true figures for all eight models.

> **Figure 5.** What the repairs of Sections 6.2 and 6.3 reach, per model, in % of the optimum, on the large rounds. (a) The agents state figures to a market: the three payment rules, and the pivot market with the stated worths and average costs of time (Table 5); three runs. nova-pro under list prices rests on 135 of 240 round-runs. (b) The agents act in a queue at list prices (Table 6); two runs. Lines: 95 % intervals from 2000 draws of the rounds with replacement (other draws than in Appendix C); they hold for each point, not for the difference of two points, which Tables 4 to 6 give. Dashed: the queue whose buyers choose by their true figures, 96.24 % in (a) and 95.96 % in (b).

Falls die Tabellen dadurch entbehrlich wirken: Ich würde sie behalten, weil nur sie die Unterschiede mit Intervall geben. In die Liste in Abschnitt 8 („Decided after the results“) gehören Figure 5 und die Wahl des Modells in Figure 4.

## Aussagen zu den Reparaturen

- A1. Mit den gemeldeten Werten und mittleren Zeitkosten erreicht der Pivot-Markt für 6 von 8 Modellen den höchsten der vier Anteile links, die Pivot-Regel für 1 (nova-pro), Listenpreise für 1 (qwen3-235b), pay-as-bid für 0 (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle, je Art 135 bis 240 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben 80 Runden, je Regel die gültigen Läufe)]
- A2. Der höchste der vier Anteile links liegt für 6 von 8 Modellen höchstens 5 Punkte unter der Warteschlange mit wahren Zahlen (96.24 %), nicht für glm-5 (88.96 %) und gpt-oss-120b (69.09 %) (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle auf 80 Runden; Art: Befund; Vergleich: gleich (dieselben Runden, die Warteschlange ohne Agenten)]
- A3. In der Warteschlange erreicht Wählen mit Raum für 6 von 8 Modellen den höchsten der vier Anteile, Melden ohne Raum für 2 (nova-pro, gemma3-27b); der höchste liegt für 8 von 8 höchstens 5 Punkte unter 95.96 % (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle, je Art 160 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben Runden und Läufe 1 und 2)]
- A4. Keine der acht Arten liegt für alle 8 Modelle höchstens 5 Punkte unter ihrer Linie; am häufigsten Wählen mit Raum, für 6 von 8, dann mittlere Zeitkosten, für 5 von 8 (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle je Art, 8 Arten; Art: Befund; Vergleich: ungleich (links Markt, drei Läufe, Linie 96.24; rechts Warteschlange, zwei Läufe, Linie 95.96)]

Zu Figure 2 und 4:

- A5. In der Runde `kein-rabatt-2` melden unter der Pivot-Regel in Lauf 1 von qwen3-235b 2 von 3 Agenten Wartekosten von 0; der Auftrag von Käufer 2 ist nach 106 statt 47 s fertig, und der wahre Überschuss ist 1084 von 1295, 83.7 % (`knowledge/o71/abbildung-ablauf.sh`). [Einheit: Antworten; Nenner: 3 Antworten einer ausgesuchten Runde; Art: Befund; Vergleich: gleich (dieselbe Runde mit wahren Zahlen)]
- A6. Bei mistral-large-3 behalten die Käufer unter der Pivot-Regel 39.89 %, unter pay-as-bid -7.01 % und bei Listenpreisen 34.97 % des wahren Werts aller Aufträge, bei 74.42, 85.05 und 66.04 % des Optimums (`knowledge/o71/geldfluss/zeichnen.py`). [Einheit: Anteil; Nenner: wahrer Wert aller Aufträge in 239, 240 und 238 Runden-Läufen; Art: Befund; Vergleich: gleich (dieselben 80 Runden, je Regel die gültigen Läufe)]

## Geprüft

Alle fünf Bilder in Druckgröße ab 8 pt; 1 bis 4 auch in Grau angesehen. Gegenproben rot mit dem erwarteten Grund (Zahlen in Figure 2, Summen und Ausreißer in Figure 4, Linie durch fremden Namen in Figure 3, Tabelle 5 und 6 in Figure 5).

## Antwort

(offen)

Alle fünf sind eingesetzt, nach dem „Ja“ des Nutzers im Chat dieser Sitzung (24.12.).

- **Geprüft vor dem Einsetzen:** Die fünf Skripte laufen durch; die Runde von Figure 2 steht so in den gespeicherten Ergebnissen (1084 von 1295 in allen 3 Läufen); Figure 4 und Figure 5 sind auf eigenem Weg nachgerechnet, gleich.
- **Bilder geändert, nach dem siebten Lesen:** Figure 3 mit schrägen Hilfslinien, weil die senkrechten das Intervall verdeckten; Figure 4 mit „round-runs“ statt „rounds“.
- **Figure 1:** Die 1.4 % verweisen auf Figure S1, dort steht die Zahl; in Abschnitt 6.2 steht sie nicht.
- **Figure 2:** Die Unterschrift nennt jetzt, woraus der Verlust von 211 besteht; `knowledge/o71/abbildung-ablauf-pruefen.py` prüft auch diesen Satz.
- **Figure 3:** steht in 6.1 bei Table 2, mit einem Satz davor.
- **Figure 5:** steht vor „Stating outside the market“; der Absatz nennt „by the points“, die Modelle außerhalb der 6 und dass Bild und Grenze von 5 Punkten nach den Ergebnissen gewählt sind. Abschnitt 8 und S10 nennen Figure 5, die Grenze, das Modell von Figure 4 und die Runde von Figure 2.
- **auction:** `boerse` 1d095fa; die Zeichnung in `agents/abbildung1_neu.py` heißt dort die frühere.
