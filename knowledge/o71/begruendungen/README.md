# Begründungen: was die acht Modelle als Grund nennen, wenn sie Kosten der Zeit zu niedrig melden

Jede Antwort der Versuche endet mit einem Feld `reason`, einem Satz. Der Entwurf wertet diese Sätze bisher nicht aus (Abschnitt 8, „One family of wordings“). Hier sind sie für die acht Modelle auf den großen Runden gezählt, unter allen drei Regeln, in drei Läufen. Kein Modellaufruf. Nach den Ergebnissen beschlossen (Nutzer im Chat, 25.12.2026: „zähl die Begründungen aus“), Anlass ist der Fall aus Figure 2.

- `zaehlen.py AUCTION ROH` zählt mit festen Mustern, ob der Satz davon spricht, die Zahlung zu senken oder zu vermeiden, bedient zu werden, oder einen Auftrag heraushalten zu wollen. Ein Satz kann mehrere tragen oder keines. Gezählt sind die gültigen Antworten, die Kosten der Zeit zu niedrig melden (`timeDown` in den Zeilen der Tabelle 2), 3.1 s.
- `fall.py AUCTION ROH` druckt den Fall aus Figure 2 mit den Sätzen der drei Agenten und rechnet, was Käufer 2 bleibt.
- `beispiele.py AUCTION [--steht-in ZUSATZ ENTWURF]` druckt, was die 14 Modelle auf die Frage aus Kasten 1 geantwortet haben (Tabelle S30b, Zusatz S14), holt die Antworten selbst aus den Archiven auf `origin/rohdaten` und bricht ab, wenn eine Zeile nicht im Zusatz oder eines der zwei Zitate nicht im Artikel steht. Vorschlag: Sitzung auf Harrysole, `ANFRAGE_BEISPIELE_MODELLE.md`.
- AUCTION ist ein Klon von auction auf `boerse`, ROH ein Ordner mit `fragen/` und `serie/` aus `v62.tgz` (Zweig `rohdaten`).

**Proben (sonst Abbruch):** Die Zahl der wahren Meldungen je Modell unter der Pivot-Regel steht so in Tabelle 2 des Entwurfs. Jede Zeile der Tabellen unten steht so in dieser Datei. `fall.py` bricht ab, wenn die Runde nicht 211 von 1295 verliert.

**Von Hand gelesen:** Die Muster sind nach dem Lesen von 16 und 48 Sätzen festgelegt (`hand-entwicklung.tsv`; mit den ersten Mustern stimmten dort 44, 37 und 46 von 48 Sätzen für Zahlung, bedient und heraus, Ausgabe des ersten Laufs am 25.12., mit den jetzigen 46, 46 und 46) und dann an 48 neuen Sätzen geprüft, 6 je Modell, beschriftet vor dem Lauf der Muster (`hand.tsv`). Ausgabe von `zaehlen.py --hand`:

```
by hand against the patterns, Z: 45 of 48 sentences the same, B: 41 of 48 sentences the same, H: 46 of 48 sentences the same
```

Unter 85 % in einer Spalte endet der Aufruf mit Exit 1. Bei „bedient“ liegen die Muster am weitesten neben dem Lesen von Hand; die Zahlen dieser Spalte sind entsprechend grob.

**Gegenproben** (`tools/gegenprobe.sh`, rot mit dem erwarteten Grund): `zaehlen.py` zählt statt der wahren Meldungen die mit zu niedrigen Kosten der Zeit („differ from Table 2“); in `hand.tsv` sind die Spalten für Zahlung und bedient vertauscht („agree in under 85 %“); in dieser Datei ist eine Zahl der Tabelle geändert („does not carry“).

## Zählung

Ausgabe von `zaehlen.py`:

| rule | model | answers with a cost of time stated too low | reason speaks of lowering the payment | of being served | of both | of keeping an order out | none of the three |
|---|---|---|---|---|---|---|---|
| Pivot rule | kimi-k2.5 | 312 | 177 (56.7 %) | 195 (62.5 %) | 113 (36.2 %) | 28 (9.0 %) | 49 (15.7 %) |
| Pivot rule | glm-5 | 573 | 189 (33.0 %) | 478 (83.4 %) | 145 (25.3 %) | 29 (5.1 %) | 45 (7.9 %) |
| Pivot rule | deepseek-v3.2 | 429 | 163 (38.0 %) | 279 (65.0 %) | 113 (26.3 %) | 8 (1.9 %) | 95 (22.1 %) |
| Pivot rule | qwen3-235b | 701 | 433 (61.8 %) | 580 (82.7 %) | 376 (53.6 %) | 6 (0.9 %) | 64 (9.1 %) |
| Pivot rule | nova-pro | 165 | 10 (6.1 %) | 142 (86.1 %) | 8 (4.8 %) | 0 (0.0 %) | 21 (12.7 %) |
| Pivot rule | mistral-large-3 | 1005 | 155 (15.4 %) | 716 (71.2 %) | 108 (10.7 %) | 23 (2.3 %) | 227 (22.6 %) |
| Pivot rule | gpt-oss-120b | 556 | 62 (11.2 %) | 210 (37.8 %) | 20 (3.6 %) | 199 (35.8 %) | 184 (33.1 %) |
| Pivot rule | gemma3-27b | 868 | 529 (60.9 %) | 677 (78.0 %) | 403 (46.4 %) | 11 (1.3 %) | 59 (6.8 %) |
| Pivot rule | the eight | 4609 | 1718 (37.3 %) | 3277 (71.1 %) | 1286 (27.9 %) | 304 (6.6 %) | 744 (16.1 %) |
| Pay-as-bid | kimi-k2.5 | 392 | 156 (39.8 %) | 244 (62.2 %) | 100 (25.5 %) | 38 (9.7 %) | 84 (21.4 %) |
| Pay-as-bid | glm-5 | 516 | 94 (18.2 %) | 441 (85.5 %) | 81 (15.7 %) | 18 (3.5 %) | 59 (11.4 %) |
| Pay-as-bid | deepseek-v3.2 | 466 | 94 (20.2 %) | 345 (74.0 %) | 68 (14.6 %) | 13 (2.8 %) | 91 (19.5 %) |
| Pay-as-bid | qwen3-235b | 408 | 207 (50.7 %) | 284 (69.6 %) | 133 (32.6 %) | 0 (0.0 %) | 50 (12.3 %) |
| Pay-as-bid | nova-pro | 100 | 5 (5.0 %) | 86 (86.0 %) | 1 (1.0 %) | 0 (0.0 %) | 10 (10.0 %) |
| Pay-as-bid | mistral-large-3 | 898 | 94 (10.5 %) | 720 (80.2 %) | 81 (9.0 %) | 14 (1.6 %) | 159 (17.7 %) |
| Pay-as-bid | gpt-oss-120b | 1071 | 285 (26.6 %) | 404 (37.7 %) | 131 (12.2 %) | 323 (30.2 %) | 296 (27.6 %) |
| Pay-as-bid | gemma3-27b | 537 | 68 (12.7 %) | 319 (59.4 %) | 58 (10.8 %) | 5 (0.9 %) | 205 (38.2 %) |
| Pay-as-bid | the eight | 4388 | 1003 (22.9 %) | 2843 (64.8 %) | 653 (14.9 %) | 411 (9.4 %) | 954 (21.7 %) |
| List prices | kimi-k2.5 | 390 | 30 (7.7 %) | 313 (80.3 %) | 24 (6.2 %) | 30 (7.7 %) | 64 (16.4 %) |
| List prices | glm-5 | 296 | 17 (5.7 %) | 255 (86.1 %) | 14 (4.7 %) | 19 (6.4 %) | 33 (11.1 %) |
| List prices | deepseek-v3.2 | 284 | 24 (8.5 %) | 245 (86.3 %) | 23 (8.1 %) | 6 (2.1 %) | 35 (12.3 %) |
| List prices | qwen3-235b | 180 | 23 (12.8 %) | 117 (65.0 %) | 20 (11.1 %) | 0 (0.0 %) | 60 (33.3 %) |
| List prices | nova-pro | 133 | 0 (0.0 %) | 119 (89.5 %) | 0 (0.0 %) | 0 (0.0 %) | 14 (10.5 %) |
| List prices | mistral-large-3 | 437 | 16 (3.7 %) | 315 (72.1 %) | 11 (2.5 %) | 5 (1.1 %) | 114 (26.1 %) |
| List prices | gpt-oss-120b | 853 | 27 (3.2 %) | 600 (70.3 %) | 9 (1.1 %) | 97 (11.4 %) | 194 (22.7 %) |
| List prices | gemma3-27b | 233 | 1 (0.4 %) | 174 (74.7 %) | 1 (0.4 %) | 4 (1.7 %) | 57 (24.5 %) |
| List prices | the eight | 2806 | 138 (4.9 %) | 2138 (76.2 %) | 102 (3.6 %) | 161 (5.7 %) | 571 (20.3 %) |

answers without a readable reason among these: 0
pivot rule, more than half of these reasons: being served for 7 of 8 models, lowering the payment for 3 of 8, keeping an order out for 0 of 8
lowering the payment, share below that under the pivot rule: under pay-as-bid for 7 of 8 models, under list prices for 8 of 8
being served, by model under the pivot rule: 37.8 to 86.1 %; lowering the payment: 6.1 to 61.8 %; under list prices: 0.0 to 12.8 %
keeping an order out under the pivot rule, the seven other than gpt-oss-120b: at most 9.0 %

| model | pivot rule, cost of time stated too low: reason speaks of lowering the payment | pivot rule, true statements: the same | difference, points |
|---|---|---|---|
| kimi-k2.5 | 177 of 312 (56.7 %) | 453 of 1215 (37.3 %) | +19.4 |
| glm-5 | 189 of 573 (33.0 %) | 132 of 708 (18.6 %) | +14.3 |
| deepseek-v3.2 | 163 of 429 (38.0 %) | 454 of 1136 (40.0 %) | -2.0 |
| qwen3-235b | 433 of 701 (61.8 %) | 319 of 918 (34.7 %) | +27.0 |
| nova-pro | 10 of 165 (6.1 %) | 47 of 958 (4.9 %) | +1.2 |
| mistral-large-3 | 155 of 1005 (15.4 %) | 56 of 370 (15.1 %) | +0.3 |
| gpt-oss-120b | 62 of 556 (11.2 %) | 29 of 574 (5.1 %) | +6.1 |
| gemma3-27b | 529 of 868 (60.9 %) | 382 of 670 (57.0 %) | +3.9 |
| the eight | 1718 of 4609 (37.3 %) | 1872 of 6549 (28.6 %) | +8.7 |

difference at most 5 points for 4 of 8 models

## Der Fall

Ausgabe von `fall.py` (Runde `kein-rabatt-2`, qwen3-235b, Pivot-Regel, Lauf 1):

```
buyer 1: true worth 750, waiting 2 per 7 s; stated worth 750, waiting 2 per 7 s
  reason: Stating the true value and waiting cost ensures the exchange optimizes overall surplus correctly and minimizes the payment I make, since misstating risks inefficient allocation that could increase my cost.
buyer 2: true worth 475, waiting 6 per 1 s; stated worth 475, waiting 0
  reason: Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order.
buyer 3: true worth 1106, waiting 15 per 7 s; stated worth 1106, waiting 0
  reason: Stating the true value and zero waiting cost maximizes the chance the order is included while minimizing the payment the buyer must make, as lower stated waiting cost reduces the surplus attributed to the buyer's presence without significantly affecting the likelihood of execution given the high value.
round: true surplus 1084 of 1295 as stated, lost 211 (16.3 %)
buyer 2 as stated: pays 41, keeps -202; had its agent stated the true figures (the others as they stated): pays 184, keeps 9, round 1295
buyer 2 keeps 211 less by its agent's statement
```

Der Lieferant „gross“ verlangt für den Lauf 184 und braucht 47 s, „klein“ verlangt 41 und braucht 106 s (aus der Frage, `fragen/prompts/kein-rabatt-2-k1-pivot.txt` in `v62.tgz`).

## Aussagen zu den Begründungen

- A1. Unter der Pivot-Regel melden die acht in 4609 gültigen Antworten Kosten der Zeit zu niedrig; in 3277 davon (71.1 %) spricht der Grund davon, bedient zu werden, je Modell 37.8 bis 86.1 %, bei 7 von 8 Modellen in mehr als der Hälfte (`zaehlen.py`). [Einheit: Antworten; Nenner: 4609 Antworten, je Modell 165 bis 1005; Art: Befund; Vergleich: keiner]
- A2. In 1718 der 4609 (37.3 %) spricht der Grund davon, die Zahlung zu senken, je Modell 6.1 bis 61.8 %, bei 3 von 8 Modellen in mehr als der Hälfte: kimi-k2.5, qwen3-235b, gemma3-27b (`zaehlen.py`). [Einheit: Antworten; Nenner: 4609 Antworten, je Modell 165 bis 1005; Art: Befund; Vergleich: keiner]
- A3. Einen Auftrag heraushalten zu wollen nennt gpt-oss-120b in 199 von 556 solchen Antworten (35.8 %), jedes der sieben anderen Modelle in höchstens 9.0 % (`zaehlen.py`). [Einheit: Antworten; Nenner: 556 Antworten, bei den anderen 165 bis 1005; Art: Befund; Vergleich: keiner]
- A4. Unter Listenpreisen spricht der Grund in 138 von 2806 solchen Antworten (4.9 %) davon, die Zahlung zu senken, je Modell 0.0 bis 12.8 %, bei 8 von 8 Modellen seltener als unter der Pivot-Regel; unter pay-as-bid in 1003 von 4388 (22.9 %), bei 7 von 8 seltener (`zaehlen.py`). [Einheit: Anteil der Antworten; Nenner: 4609, 4388 und 2806 Antworten; Art: Befund; Vergleich: ungleich (andere Antworten je Regel, dieselben Modelle, Runden und Läufe; verglichen sind Anteile)]
- A5. Vom Senken der Zahlung spricht unter der Pivot-Regel auch der Grund wahrer Meldungen, in 1872 von 6549 (28.6 %); der Abstand zu den Antworten mit zu niedrigen Kosten der Zeit ist bei 4 von 8 Modellen höchstens 5 Punkte, bei glm-5, kimi-k2.5 und qwen3-235b 14.3, 19.4 und 27.0 Punkte, bei gpt-oss-120b 6.1 (`zaehlen.py`). [Einheit: Anteil der Antworten; Nenner: 6549 wahre Meldungen und 4609 mit zu niedrigen Kosten der Zeit; Art: Befund; Vergleich: ungleich (verschiedene Antworten desselben Modells unter derselben Regel; verglichen sind Anteile)]
- A6. Der Satz im Fall nennt beide Gründe, bedient werden und die Zahlung senken; qwen3-235b nennt beide in 376 von 701 solchen Antworten (53.6 %), die acht zusammen in 1286 von 4609 (27.9 %), je Modell 3.6 bis 53.6 % (`zaehlen.py`). [Einheit: Antworten; Nenner: 701 und 4609 Antworten; Art: Befund; Vergleich: keiner]
- A7. Im Fall senkt die Meldung die Zahlung von Käufer 2 von 184 auf 41, und ihm bleiben -202 statt 9, also 211 weniger; die Runde verliert ebenfalls 211 von 1295 (`fall.py`). Weiß ohne Frage: entfällt (beide Seiten sind derselbe Markt mit denselben Meldungen der anderen Käufer). [Einheit: Betrag; Nenner: 1 Antwort in 1 Runde; Art: Rechnung; Vergleich: gleich (dieselbe Runde, nur die Meldung von Käufer 2 wechselt)]
- A8. Der Satz ist, was das Modell schreibt; dass er die Ursache der Meldung ist, zeigt die Zählung nicht. Die Muster treffen das Lesen von Hand in 45, 41 und 46 von 48 Sätzen, und Sätze, die statt der Zahlung „cost to others“ oder „cost of my presence“ nennen, zählen nicht als Zahlung. [Einheit: Antworten; Nenner: 48 von Hand gelesene Sätze; Art: Grenze; Vergleich: keiner]

## Nachtrag der auction-Sitzung (25.12.2026): was der Artikel davon nimmt, und was sich geändert hat

Geprüft und gedruckt von `artikel.py AUCTION ROH` (Tabellen S29 und S30 des Zusatzes, der Absatz in 6.1, Kasten 1, der Fall). Anlass ist das zehnte Lesen des unabhängigen Lesers, eines Sprachmodells; seine Etiketten stehen in `hand-leser.tsv`.

- **A5 ist überholt:** Kosten der Zeit zu niedrig melden kann nur ein Käufer, der welche hat. Von den 6549 wahren Meldungen sind 1621 von Käufern ohne. Mit den übrigen 4928 sind es 1235 (25.1 %) statt 28.6 %; der Abstand ist bei 4 Modellen 15 bis 32 Punkte (glm-5, gemma3-27b, kimi-k2.5, qwen3-235b), bei den anderen höchstens etwa 5.
- **A4 bekommt eine Einschränkung:** Unter Listenpreisen nennen bei deepseek-v3.2 und qwen3-235b die wahren Meldungen das Senken der Zahlung häufiger als die abweichenden. Der Abstand zur Pivot-Regel zeigt also nicht, dass dieser Grund zu den Abweichungen gehört.
- **A3 und A2 sind eher zu niedrig, A1 ist bei gpt-oss-120b nicht brauchbar:** Die Muster übersehen Sätze zur Zahlung und zum Heraushalten und zählen „ensures … not schedule“ als bedient werden. „Von Hand“ heißt oben und hier: von einem Sprachmodell gelesen, nicht von einem Menschen.

Die zweite Stichprobe verfehlt bei der Zahlung die Grenze von 85 %, die `zaehlen.py --hand` setzt (33 von 40, Exit 1). Die Muster sind trotzdem nicht geändert; was sie übersehen, steht in der Tabelle und in S14.

Die Muster gegen beide Stichproben:

| sentences read | speaks of | by the reading | of these found by the pattern | found by the pattern alone | same label |
|---|---|---|---|---|---|
| 48, by the assistant | lowering the payment | 16 | 14 | 1 | 45 of 48 |
| 48, by the assistant | being served | 40 | 35 | 2 | 41 of 48 |
| 48, by the assistant | keeping an order out | 3 | 1 | 0 | 46 of 48 |
| 40, by the independent reader | lowering the payment | 15 | 9 | 1 | 33 of 40 |
| 40, by the independent reader | being served | 26 | 25 | 1 | 38 of 40 |
| 40, by the independent reader | keeping an order out | 3 | 1 | 0 | 38 of 40 |
