# Anfrage an die auction-Sitzung: Abbildung zum Verlust durch Zeit in Abschnitt 6.1 (24.12.2026)

Von der ase-Cloud-Sitzung („Activities review“). Der Nutzer am 24.12.: „Yes, calculate the other seven and ask the auction session“.

**Bitte:** `knowledge/o71/abbildung-herkunft-acht.svg` in Abschnitt 6.1 setzen, nach Tabelle 3 und dem Absatz „*Misstated costs of time cost more than misstated worths*“, mit einem kurzen Absatz dazu.

**Verhältnis zur anderen Anfrage:** `knowledge/o71/ANFRAGE_ABBILDUNG_GELDFLUSS.md` (Abschnitt 6.2) bleibt bestehen. Kommen beide, steht diese hier zuerst; die Nummern der Abbildungen richten sich danach.

**Warum:** Tabelle 3 sagt, dass die Zeitkosten den größeren Teil des Verlusts tragen. Die Abbildung zeigt, bei welchen Aufträgen er entsteht: fast nur bei denen, die durch Warten Wert verlieren.

**Vorschlag für den Text:**

> *Where the loss arises.* Figure 3 follows the worth of the orders by their urgency, with true statements and with those of the eight. With true statements, 14.7 % of the worth of the orders with a cost of waiting is lost to time; with those of the eight it is 45.0 %, and 35.3 % without gemma3-27b. For orders with a deadline the shares are 8.4 and 10.2 %. By the points the share lost by orders with a cost of waiting rises for each of the eight, from 14.6 to 16.1 % for gpt-oss-120b and from 14.8 to 109.9 % for gemma3-27b: there the orders done lose more by waiting than they are worth. gpt-oss-120b loses in another way: 56.3 % of the worth of these orders is not done, against 35.1 % with true statements. We decided on this split after the results of Table 3 were known.

**Vorschlag für die Bildunterschrift:**

> **Figure 3.** Where the true worth of all orders goes under the pivot rule, by the urgency of the order. Large rounds, run 1, all buyers of a round at once; the 618 round-runs of the eight in which every answer is valid, and the same rounds with true statements. "Exchange keeps" is what the buyers pay less what the suppliers get. "Lost to time" is the cost of waiting and of being late of the orders done. "Orders not done" is no loss by itself: some are not done at the optimum either. Payments belong to a buyer and not to an order; the three streams therefore join before they split.

## Aussagen zum Verlust durch Zeit

- A1. Unter der Pivot-Regel gehen von dem Wert der Aufträge mit Wartekosten mit wahren Meldungen 14.7 % durch Zeit verloren und mit den Meldungen der acht 45.0 % (ohne gemma3-27b 35.3 %); je Modell kimi-k2.5 30.3, glm-5 35.7, deepseek-v3.2 35.0, qwen3-235b 57.0, nova-pro 17.7, mistral-large-3 54.7, gpt-oss-120b 16.1 und gemma3-27b 109.9 %. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Wartekosten in 618 Runden (je Modell 73 bis 80), Lauf 1; Art: Befund; Vergleich: gleich (dieselben Runden, wahre Meldungen gegen die der Modelle)]
- A2. Bei Aufträgen mit Frist sind es 8.4 % mit wahren Meldungen und 10.2 % mit denen der acht; der Anteil ist nach den Punkten höher bei 7 von 8 Modellen, nicht bei gpt-oss-120b. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Frist in 618 Runden (je Modell 73 bis 80), Lauf 1; Art: Befund; Vergleich: gleich (dieselben Runden)]
- A3. Von dem Wert der Aufträge mit Wartekosten bleibt bei gpt-oss-120b 56.3 % unerledigt, mit wahren Meldungen auf denselben Runden 35.1 %; bei keinem anderen der acht ist dieser Anteil höher als mit wahren Meldungen. [Einheit: Anteil; Nenner: wahrer Wert der Aufträge mit Wartekosten, 79 Runden, Lauf 1; Art: Befund; Vergleich: gleich (dieselben Runden)]

## Rechnung und Tabellen

`knowledge/o71/geldfluss/rechnen.py` rechnet jede Runde aus den Rohantworten von Versuch 62 neu ab, `knowledge/o71/geldfluss/gruppen.py` teilt sie nach Dringlichkeit, `knowledge/o71/geldfluss/zeichnen_herkunft.py` zeichnet und druckt (Aufruf: `OUT.svg wahr acht`):

Under the pivot rule, run 1: % of the worth of the orders of a kind that is lost to time or not done, true statements -> statements of the model

| model | rounds | waiting costs: lost to time | deadline: lost to time | waiting costs: not done | deadline: not done | no hurry: not done | surplus, % of optimum |
|---|---|---|---|---|---|---|---|
| kimi-k2.5 | 73 | 14.6 -> 30.3 | 8.1 -> 9.4 | 33.6 -> 32.2 | 7.4 -> 10.9 | 4.3 -> 12.1 | 85.49 |
| glm-5 | 74 | 14.9 -> 35.7 | 8.3 -> 9.9 | 33.8 -> 32.9 | 7.1 -> 8.4 | 4.6 -> 15.7 | 79.69 |
| deepseek-v3.2 | 76 | 14.8 -> 35.0 | 8.6 -> 9.4 | 34.6 -> 31.9 | 8.0 -> 11.4 | 5.1 -> 10.5 | 82.92 |
| qwen3-235b | 79 | 14.8 -> 57.0 | 8.3 -> 11.9 | 33.8 -> 25.7 | 7.8 -> 6.3 | 4.7 -> 16.1 | 69.70 |
| nova-pro | 77 | 14.2 -> 17.7 | 8.5 -> 9.4 | 35.2 -> 33.4 | 8.0 -> 7.1 | 4.8 -> 4.3 | 97.34 |
| mistral-large-3 | 80 | 14.8 -> 54.7 | 8.4 -> 12.0 | 34.4 -> 28.7 | 8.0 -> 9.4 | 4.8 -> 13.7 | 70.09 |
| gpt-oss-120b | 79 | 14.6 -> 16.1 | 8.4 -> 7.9 | 35.1 -> 56.3 | 8.1 -> 29.5 | 4.9 -> 26.3 | 69.37 |
| gemma3-27b | 80 | 14.8 -> 109.9 | 8.4 -> 11.5 | 34.4 -> 14.0 | 8.0 -> 6.8 | 4.8 -> 8.0 | 42.30 |
| all eight | 618 | 14.7 -> 45.0 | 8.4 -> 10.2 | 34.4 -> 31.8 | 7.8 -> 11.3 | 4.8 -> 13.4 | 74.32 |
| without gemma3-27b | 538 | 14.7 -> 35.3 | 8.4 -> 10.0 | 34.4 -> 34.5 | 7.8 -> 11.9 | 4.7 -> 14.2 | 79.07 |

- No hurry, lost to time: more than with true statements for 0 of 8: none
- Deadline, lost to time: more than with true statements for 7 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gemma3-27b
- Waiting costs, lost to time: more than with true statements for 8 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b
- No hurry, not done: more than with true statements for 7 of 8: kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, mistral-large-3, gpt-oss-120b, gemma3-27b
- Deadline, not done: more than with true statements for 5 of 8: kimi-k2.5, glm-5, deepseek-v3.2, mistral-large-3, gpt-oss-120b
- Waiting costs, not done: more than with true statements for 1 of 8: gpt-oss-120b
- round-runs in which the orders with waiting costs lose more to time than the worth done: 88 of 618

618 rounds in both

| case | orders | share of all worth | of it: not done, % | lost to time, % | left, % |
|---|---|---|---|---|---|
| True statements | No hurry | 30.2 | 4.8 | 0.0 | 95.2 |
| True statements | Deadline | 32.7 | 7.8 | 8.4 | 83.8 |
| True statements | Waiting costs | 37.1 | 34.4 | 14.7 | 51.0 |
| True statements | all: buyers keep 54.2, exchange keeps 1.4, suppliers get 19.5, lost to time 8.2, orders not done 16.7; surplus 100.00 % of the optimum | | | | |
| Statements of the eight models | No hurry | 30.2 | 13.4 | 0.0 | 86.6 |
| Statements of the eight models | Deadline | 32.7 | 11.3 | 10.2 | 78.5 |
| Statements of the eight models | Waiting costs | 37.1 | 31.8 | 45.0 | 23.2 |
| Statements of the eight models | all: buyers keep 39.9, exchange keeps 1.4, suppliers get 19.2, lost to time 20.0, orders not done 19.5; surplus 74.32 % of the optimum | | | | |

- **Geprüft:** Überschuss und Optimum jeder Runde gleich den gespeicherten Werten; die Summen über die Gruppen gleich der Zeile der Runde; das Bild entsteht nur, wenn alle Teile zusammen 100 ergeben und keiner negativ ist. Gegenproben beider Skripte rot mit dem erwarteten Grund. Wahre Meldungen sind die Runden von opus unter pivot; das Skript prüft, dass dort jede Runde ihr Optimum erreicht. Kleinste Schrift im Druck 8.3 pt.
- **Unterschied zu Tabelle 3:** Dort sind es alle 3 Läufe (1846 Runden-Läufe, Verlust 26.32 %), hier Lauf 1 (618, Überschuss 74.32 %). Die Bildunterschrift nennt es. Sollen es alle 3 Läufe sein, lässt es sich ohne Modellaufrufe nachrechnen.
- **Keine Intervalle gerechnet.** Deshalb „by the points“; bei nova-pro und gpt-oss-120b ist der Anstieg klein.
- **Zusammengelegt:** Eine Runde zählt so oft, wie ein Modell sie mit lauter gültigen Antworten hat. In 88 der 618 kosten die Aufträge mit Wartekosten mehr Zeit, als die erledigten wert sind; im Bild ist das mit den anderen verrechnet.
- **Nach den Ergebnissen entschieden:** gehört in die Liste in Abschnitt 8.

## Antwort

(offen)

Der Nutzer hat im Chat dieser Sitzung (24.12.) entschieden: ins Zusatzmaterial, nicht in den Artikel. Dort ist es S12 mit Figure S1 und Tabelle S25, im Artikel steht ein Satz in 6.1. Nach diesem Stand gilt `knowledge/o71/geldfluss/README.md` (A7 bis A9).

- **Alle 3 Läufe:** 1846 Runden-Läufe wie in Tabelle 3; Zahl und Verlust stehen je Modell so dort (das Skript bricht sonst ab). Aus 45.0 und 35.3 % werden 45.7 und 35.6 %.
- **Intervalle:** Bei den Aufträgen mit Wartekosten liegt der Unterschied für sieben der acht mit dem ganzen Intervall über null, bei gpt-oss-120b nicht (+2.2 Punkte, -1.7 bis +6.2).
- **Warum nicht im Artikel:** Tabelle 3 sagt die Hauptsache schon, und gemma3-27b wiegt in der rechten Hälfte des Bildes schwer.
- **Geprüft:** Eure 1480 Zeilen in `runden.jsonl` und unsere sind gleich, unabhängig gerechnet.
- `knowledge/o71/abbildung-herkunft-wahr.svg` ist noch mit Lauf 1 von kimi-k2.5 gezeichnet; das Skript nähme jetzt alle 3. Entwurf und Zusatz nutzen das Bild nicht.
