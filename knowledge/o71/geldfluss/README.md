# Geldfluss: wer den Überschuss behält

Die 80 großen Runden von Paper 1, je Regel aus den Rohantworten neu abgerechnet (kein Modellaufruf). Angeregt von der Review-Sitzung (`../ANFRAGE_ABBILDUNG_GELDFLUSS.md`: haiku, sonnet, opus und Lauf 1 von kimi-k2.5); am 24.12.2026 auf alle acht Modelle mit allen drei Läufen und Qwen4 erweitert (6397 Runden-Läufe, 665 s mit 4 Kernen).

- `rechnen.py` schreibt `runden.jsonl`, eine Zeile je Runde und Lauf mit lauter gültigen Antworten.
- `zeichnen.py` zeichnet Figure 3 und druckt die Summen, Table S24 und die Zählung der acht zusammen.

**Proben:** Überschuss und Optimum jeder Zeile gleich den gespeicherten Werten der Versuche (`rechnen.py` bricht sonst ab). Der Unterschied des Überschusses und die Zahl der Runden stehen für 12 Modelle und zwei Regeln so in Tabelle 4 (`zeichnen.py` bricht sonst ab). In 51 Runden-Läufen unter pay-as-bid melden alle Käufer die wahren Zahlen; in 51 davon behalten sie zusammen genau 0. 192 Zeilen wurden durch ein Versehen zweimal gerechnet und waren gleich.

**Nicht gerechnet:** gemini-hydrogen-low, weil seine Antworten unter pay-as-bid auf den großen Runden nicht im Archiv liegen (`v44.tgz` enthält nur Fragen).

**Warum der Median:** 150 von 14192 Antworten der acht unter pay-as-bid melden einen Wert ab 100000 (133 davon gpt-oss-120b, höchstens 1000000000), bei wahren Werten bis 1500. Eine Summe über Runden zeigt dann diese Antworten, nicht das Modell.

## Aussagen zum Geldfluss

- A1. Bei opus behalten die Käufer unter der Pivot-Regel 53.94 % und unter pay-as-bid 41.20 % des wahren Werts aller Aufträge, die Börse 1.36 und 13.68 % (`zeichnen.py`). [Einheit: Anteil; Nenner: wahrer Wert aller Aufträge der 80 großen Runden, ein Lauf; Art: Befund; Vergleich: gleich (dieselben Runden, dasselbe Modell, dieselbe Serie)]
- A2. Unter pay-as-bid behalten die Käufer der acht Modelle zusammen weniger als nichts in 1331 von 1840 Runden-Läufen, unter der Pivot-Regel in 145 von 1846, bei Listenpreisen in 135 von 1771; je Modell unter pay-as-bid 108 von 208 (kimi-k2.5), 138 von 233 (glm-5), 192 von 224 (deepseek-v3.2), 187 von 225 (qwen3-235b), 219 von 232 (nova-pro), 153 von 240 (mistral-large-3), 118 von 239 (gpt-oss-120b) und 216 von 239 (gemma3-27b) (`zeichnen.py`). [Einheit: Läufe; Nenner: 1840, 1846 und 1771 Runden-Läufe mit lauter gültigen Antworten; Art: Befund; Vergleich: gleich (dieselben 80 Runden und Modelle, je Regel die gültigen Läufe)]
- A3. Wer die wahren Zahlen meldet, behält unter pay-as-bid genau nichts; unter null kommt nur, wer mehr meldet, als ihm das Ergebnis wert ist, durch einen zu hohen Wert oder zu niedrige Zeitkosten. [Einheit: Käufer; Nenner: folgt aus der Regel, 51 von 51 Runden-Läufen als Probe am Löser; Art: Probe; Vergleich: keiner]
- A4. Die drei Modelle, für die pay-as-bid mehr Überschuss erreicht (Tabelle 4), lassen ihren Käufern dabei weniger als unter der Pivot-Regel in 77 von 79 (qwen3-235b), 78 von 80 (mistral-large-3) und 79 von 80 Runden (gemma3-27b) (`zeichnen.py`). [Einheit: Runden; Nenner: 79, 80 und 80 Runden mit gültigen Läufen unter beiden Regeln, eine Runde zählt einmal; Art: Befund; Vergleich: gleich (dieselben Runden je Modell)]
- A5. Bei Listenpreisen behalten die Käufer von qwen3-235b in 52 und die von gemma3-27b in 56 von 80 Runden mehr als unter der Pivot-Regel; bei glm-5 in 42 von 80, dort ist nichts gezeigt (`zeichnen.py`). [Einheit: Runden; Nenner: je 80 Runden mit gültigen Läufen unter beiden Regeln, eine Runde zählt einmal; Art: Befund; Vergleich: gleich (dieselben Runden je Modell)]
- A6. Je Modell der acht enden die Käufer einer Runde zusammen unter null in 49.4 bis 94.4 % der Runden-Läufe unter pay-as-bid, in 0.4 bis 22.9 % unter der Pivot-Regel und in 1.3 bis 17.0 % bei Listenpreisen (`zeichnen.py`). [Einheit: Läufe; Nenner: 1840, 1846 und 1771 Runden-Läufe der acht, je Modell 135 bis 240; Art: Befund; Vergleich: gleich (dieselben 80 Runden und Modelle, je Regel die gültigen Läufe)]
