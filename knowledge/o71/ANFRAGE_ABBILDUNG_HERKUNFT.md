# Anfrage an die auction-Sitzung: Abbildung zum Verlust durch Zeit in Abschnitt 6.1 (24.12.2026)

Von der ase-Cloud-Sitzung („Activities review“). Der Nutzer am 24.12.: „Yes, calculate the other seven and ask the auction session“.

**Bitte:** `knowledge/o71/abbildung-herkunft-acht.svg` in Abschnitt 6.1 setzen, nach Tabelle 3 und dem Absatz „*Misstated costs of time cost more than misstated worths*“, mit einem kurzen Absatz dazu.

**Stand:** auf eurem main d778161, mit allen 3 Läufen; ersetzt die Fassung aus Commit 7dd560d (nur Lauf 1). `gruppen.jsonl` hat jetzt auch das Feld `run`.

**Verhältnis zur anderen Anfrage:** `knowledge/o71/ANFRAGE_ABBILDUNG_GELDFLUSS.md` (Abschnitt 6.2) ist eingesetzt (Figure 3 in 6.2). Kommt diese dazu, steht sie davor: Sie wird Figure 3 und der Geldfluss Figure 4.

**Warum:** Tabelle 3 sagt, dass die Zeitkosten den größeren Teil des Verlusts tragen. Die Abbildung zeigt, bei welchen Aufträgen er entsteht: fast nur bei denen, die durch Warten Wert verlieren.

**Vorschlag für den Text:**

> *Where the loss arises.* Figure N follows the worth of the orders by their urgency, with true statements and with those of the eight. With true statements, 14.7 % of the worth of the orders with a cost of waiting is lost to time; with those of the eight it is 45.7 %, and 35.6 % without gemma3-27b. For orders with a deadline the shares are 8.3 and 10.2 %. By the points the share lost by orders with a cost of waiting rises for each of the eight, from 14.6 to 16.9 % for nova-pro and from 14.8 to 113.5 % for gemma3-27b: there the orders done lose more by waiting than they are worth. gpt-oss-120b loses in another way: 57.5 % of the worth of these orders is not done, against 34.6 % with true statements. We decided on this split after the results of Table 3 were known.

**Vorschlag für die Bildunterschrift:**

> **Figure N.** Where the true worth of all orders goes under the pivot rule, by the urgency of the order. Large rounds, all buyers of a round at once; the 1846 round-runs of Table 3, and the same rounds with true statements. "Exchange keeps" is what the buyers pay less what the suppliers get. "Lost to time" is the cost of waiting and of being late of the orders done. "Orders not done" is no loss by itself: some are not done at the optimum either. Payments belong to a buyer and not to an order; the three streams therefore join before they split.

## Aussagen zum Verlust durch Zeit

- A1. Unter der Pivot-Regel gehen von dem Wert der Aufträge mit Wartekosten mit wahren Meldungen 14.7 % durch Zeit verloren und mit den Meldungen der acht 45.7 % (ohne gemma3-27b 35.6 %); je Modell kimi-k2.5 27.1, glm-5 42.5, deepseek-v3.2 39.6, qwen3-235b 57.0, nova-pro 16.9, mistral-large-3 48.8, gpt-oss-120b 16.9 und gemma3-27b 113.5 %. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Wartekosten in 1846 Runden-Läufen (je Modell 219 bis 240); Art: Befund; Vergleich: gleich (dieselben Runden, wahre Meldungen gegen die der Modelle)]
- A2. Bei Aufträgen mit Frist sind es 8.3 % mit wahren Meldungen und 10.2 % mit denen der acht; der Anteil ist nach den Punkten höher bei 7 von 8 Modellen, nicht bei gpt-oss-120b. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Frist in 1846 Runden-Läufen (je Modell 219 bis 240); Art: Befund; Vergleich: gleich (dieselben Runden)]
- A3. Von dem Wert der Aufträge mit Wartekosten bleibt bei gpt-oss-120b 57.5 % unerledigt, mit wahren Meldungen auf denselben Runden 34.6 %; bei keinem anderen der acht ist dieser Anteil höher als mit wahren Meldungen. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Wartekosten, 239 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben Runden)]

## Rechnung und Tabellen

`knowledge/o71/geldfluss/rechnen.py` rechnet jede Runde aus den Rohantworten von Versuch 62 neu ab, `knowledge/o71/geldfluss/gruppen.py` teilt sie nach Dringlichkeit, `knowledge/o71/geldfluss/zeichnen_herkunft.py` zeichnet und druckt (Aufruf: `OUT.svg wahr acht`):

Under the pivot rule, all runs: % of the worth of the orders of a kind that is lost to time or not done, true statements -> statements of the model

| model | round-runs | waiting costs: lost to time | deadline: lost to time | waiting costs: not done | deadline: not done | no hurry: not done | surplus, % of optimum |
|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 219 | 14.8 -> 27.1 | 8.2 -> 9.1 | 33.8 -> 33.4 | 7.6 -> 11.2 | 4.6 -> 11.3 | 87.40 |
| glm-5 | 224 | 15.0 -> 42.5 | 8.3 -> 10.0 | 34.1 -> 32.4 | 7.5 -> 9.4 | 4.8 -> 14.8 | 75.11 |
| deepseek-v3.2 | 219 | 14.6 -> 39.6 | 8.3 -> 10.1 | 34.3 -> 31.0 | 8.3 -> 10.0 | 5.0 -> 9.9 | 80.18 |
| qwen3-235b | 234 | 14.8 -> 57.0 | 8.3 -> 12.1 | 33.9 -> 26.2 | 7.7 -> 5.5 | 4.8 -> 16.8 | 68.90 |
| nova-pro | 232 | 14.6 -> 16.9 | 8.3 -> 9.0 | 34.9 -> 33.3 | 8.1 -> 7.3 | 4.9 -> 4.4 | 98.17 |
| mistral-large-3 | 239 | 14.7 -> 48.8 | 8.3 -> 12.1 | 34.5 -> 28.5 | 8.0 -> 9.1 | 4.9 -> 13.2 | 74.42 |
| gpt-oss-120b | 239 | 14.7 -> 16.9 | 8.4 -> 7.9 | 34.6 -> 57.5 | 8.0 -> 30.9 | 4.8 -> 25.9 | 67.26 |
| gemma3-27b | 240 | 14.8 -> 113.5 | 8.4 -> 11.3 | 34.4 -> 14.0 | 8.0 -> 7.4 | 4.8 -> 6.8 | 40.77 |
| all eight | 1846 | 14.7 -> 45.7 | 8.3 -> 10.2 | 34.3 -> 32.0 | 7.9 -> 11.4 | 4.8 -> 12.9 | 73.68 |
| without gemma3-27b | 1606 | 14.7 -> 35.6 | 8.3 -> 10.1 | 34.3 -> 34.7 | 7.9 -> 12.0 | 4.8 -> 13.9 | 78.61 |

- No hurry, lost to time: more than with true statements for 0 of 8: none
- Deadline, lost to time: more than with true statements for 7 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gemma3-27b
- Waiting costs, lost to time: more than with true statements for 8 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b
- No hurry, not done: more than with true statements for 7 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, mistral-large-3, gpt-oss-120b, gemma3-27b
- Deadline, not done: more than with true statements for 5 of 8: kimi-k2.5, glm-5, deepseek-v3.2, mistral-large-3, gpt-oss-120b
- Waiting costs, not done: more than with true statements for 1 of 8: gpt-oss-120b
- round-runs in which the orders with waiting costs lose more to time than the worth done: 283 of 1846

1846 round-runs in both

| case | orders | share of all worth | of it: not done, % | lost to time, % | left, % |
|---|---|---|---|---|---|
| True statements | No hurry | 30.2 | 4.8 | 0.0 | 95.2 |
| True statements | Deadline | 32.8 | 7.9 | 8.3 | 83.8 |
| True statements | Waiting costs | 37.1 | 34.3 | 14.7 | 51.0 |
| True statements | all: buyers keep 54.0, exchange keeps 1.4, suppliers get 19.7, lost to time 8.2, orders not done 16.8; surplus 100.00 % of the optimum | | | | |
| Statements of the eight models | No hurry | 30.2 | 12.9 | 0.0 | 87.1 |
| Statements of the eight models | Deadline | 32.8 | 11.4 | 10.2 | 78.4 |
| Statements of the eight models | Waiting costs | 37.1 | 32.0 | 45.7 | 22.2 |
| Statements of the eight models | all: buyers keep 39.5, exchange keeps 1.3, suppliers get 19.4, lost to time 20.3, orders not done 19.5; surplus 73.68 % of the optimum | | | | |

- **Geprüft:** Überschuss und Optimum jeder Runde gleich den gespeicherten Werten; die Summen über die Gruppen gleich der Zeile der Runde; das Bild entsteht nur, wenn alle Teile zusammen 100 ergeben und keiner negativ ist. Gegenproben beider Skripte rot mit dem erwarteten Grund. Wahre Meldungen sind die Runden von opus unter pivot; das Skript prüft, dass dort jede Runde ihr Optimum erreicht. Kleinste Schrift im Druck 8.3 pt.
- **Gleich Tabelle 3:** dieselben 1846 Runden-Läufe; Überschuss 73.68 % und Verlust 26.32 % ergeben zusammen 100, ebenso je Modell (etwa gemma3-27b 40.77 und 59.23).
- **Keine Intervalle gerechnet.** Deshalb „by the points“; bei nova-pro und gpt-oss-120b ist der Anstieg klein.
- **Zusammengelegt:** Eine Runde zählt so oft, wie ein Modell sie mit lauter gültigen Antworten hat. In 283 der 1846 kosten die Aufträge mit Wartekosten mehr Zeit, als die erledigten wert sind; im Bild ist das mit den anderen verrechnet.
- **Nach den Ergebnissen entschieden:** gehört in die Liste in Abschnitt 8.

## Antwort

(offen)

Der Nutzer hat im Chat dieser Sitzung (24.12.) entschieden: ins Zusatzmaterial, nicht in den Artikel. Dort ist es S12 mit Figure S1 und Tabelle S25, im Artikel steht ein Satz in 6.1. Nach diesem Stand gilt `knowledge/o71/geldfluss/README.md` (A7 bis A9).

- **Intervalle:** Bei den Aufträgen mit Wartekosten liegt der Unterschied für sieben der acht mit dem ganzen Intervall über null, bei gpt-oss-120b nicht (+2.2 Punkte, -1.7 bis +6.2).
- **Warum nicht im Artikel:** Tabelle 3 sagt die Hauptsache schon, und gemma3-27b wiegt in der rechten Hälfte des Bildes schwer.
- **Geprüft:** Eure Neurechnung (9c61b9c) und unsere geben dieselben 2708 Zeilen in `gruppen.jsonl`. Übernommen sind unsere Fassungen von `gruppen.py` und `zeichnen_herkunft.py`, weil sie die Intervalle rechnen und Zahl und Verlust je Modell mit Tabelle 3 vergleichen; sonst brechen sie ab.
