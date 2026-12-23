---
type: analysis
title: "Gemischte Märkte: verschiedene Agenten in einer Runde"
status: draft
updated: 2026-12-23
topic: O#71
---

# Gemischte Märkte: verschiedene Agenten in einer Runde

Nutzer 23.12.: „evaluate if mixed experiments with diffrent agents in one action make sense“. Review-Sitzung, geschrieben mit Claude Code (Sprachmodell). Nicht im Entwurf.

**Ergebnis: Als Rechnung ja, als neue Serie mit denselben Fragen nein.** Die Frage an einen Agenten nennt nur die Zahl der anderen Käufer und sagt „You do not know their orders“; wer für sie antwortet, steht nicht darin (Anhang B.1). Seine Antwort kann deshalb neben die Antworten anderer Modelle gestellt werden, wie schon in Versuch 46 für haiku, sonnet und opus unter `pay-as-bid`. Neue Aufrufe mit derselben Frage gäben nur neue Ziehungen derselben Antworten.

## Rechnung

`gemischte-maerkte.py`, Pivot-Regel, die 80 großen Runden, Antworten aus Versuch 62 (alle drei Regeln unten):

```
rounds: 80 of 80; 3 mixed draws a round
mixed, % of optimum: 72.36 (65.31 to 78.43)
mean of the pure markets of the eight, % of optimum: 73.63 (67.37 to 78.64)
mixed less that mean, points: -1.27 (-5.67 to 2.95) ; rounds with all eight pure markets: 80
a truthful buyer among the eight: its result there, % of its result among truthful buyers: 100.36 (99.55 to 101.13)
cases: 1785; better off 185, as before 1485, worse off 115; below nothing 0
```

Überschuss in % des Optimums, wenn ein Teil der Käufer durch wahr meldende ersetzt wird (so melden die vier Modelle der Werkzeuge auf diesen Runden immer); eine Ziehung je Runde und Anteil:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 |
|---|---|---|---|---|
| kimi-k2.5 | 87.36 | 89.81 | 92.68 | 97.06 |
| glm-5 | 72.39 | 81.28 | 86.47 | 92.59 |
| deepseek-v3.2 | 71.34 | 73.42 | 83.28 | 92.22 |
| qwen3-235b | 69.64 | 78.28 | 89.63 | 94.20 |
| nova-pro | 98.18 | 98.78 | 99.17 | 99.73 |
| mistral-large-3 | 75.91 | 81.76 | 87.45 | 95.98 |
| gpt-oss-120b | 67.61 | 74.11 | 82.50 | 91.93 |
| gemma3-27b | 46.57 | 49.94 | 70.46 | 86.75 |

Geprüft: Alle wahr gibt das Optimum; was ein Käufer unter wahr Meldenden bekommt, ist der in Versuch 62 gespeicherte Wert; zwei Gegenproben rot.

## Aussagen

1. A market in which every buyer has one of the eight models, drawn, reaches 72.36 % of the optimum; the markets of one model each reach 73.63 % on average, and the interval of the difference holds zero (-5.67 to 2.95 points). [Einheit: Anteil; Nenner: 80 Runden, 3 Ziehungen je Runde; Art: Rechnung; Vergleich: gleich (dieselben Runden, Antworten und Regel)]
2. A buyer that states its true orders among buyers of the eight gets 100.36 % (99.55 to 101.13) of what it gets among truthful buyers; it is better off in 185 of 1785 cases, as before in 1485, worse off in 115, and never ends below nothing. [Einheit: Käufer; Nenner: 1785 Fälle, 595 Käufer in 3 Ziehungen; Art: Rechnung; Vergleich: gleich (derselbe Käufer, dieselbe Runde)]
3. For each of the eight the surplus is higher the larger the share of truthful buyers, at all three steps; with about half of the buyers truthful it lies between 70.46 and 99.17 % of the optimum. [Einheit: Anteil; Nenner: 80 Runden je Modell und Anteil; Art: Rechnung; Vergleich: gleich (dieselben Runden; je Runde und Modell dieselben Antworten der übrigen)]

Dass kein wahr Meldender unter null endet, folgt aus der Regel (Probe, kein Befund). Dass es ihm im Mittel nicht schlechter geht, folgt nicht daraus.

## Alle drei Zahlungsregeln

`gemischte-maerkte-regeln.py`, dieselben 80 Runden. Gezogen wird je Käufer ein Modell und ein Lauf, und derselbe Zug gilt unter allen drei Regeln, jeweils mit der Antwort auf diese Regel. Es sind andere Ziehungen als oben; der gemischte Markt unter der Pivot-Regel kommt hier auf 75.02 % statt 72.36 %.

| rule | mixed market, % of optimum | mean of the markets of one model | mixed less that mean, points | mixed less mixed under pivot, points | rounds with all eight |
|---|---|---|---|---|---|
| pivot | 75.02 (66.52 to 81.46) | 73.76 (66.70 to 79.32) | 1.26 (-4.29 to 7.35) | – | 80 |
| pay-as-bid | 75.89 (67.43 to 82.37) | 76.43 (69.44 to 82.20) | -0.53 (-5.77 to 4.96) | 0.88 (-6.90 to 7.76) | 79 |
| list-price | 69.57 (54.27 to 80.76) | 72.23 (62.67 to 79.50) | -2.66 (-11.09 to 3.78) | -5.44 (-20.11 to 5.49) | 69 |

| rule | truthful buyer among the eight: worth of its orders done, % of that among truthful buyers | what it keeps, % | better off / as before / worse off | below nothing |
|---|---|---|---|---|
| pay-as-bid | 100.26 (100.02 to 100.51) | nothing, by the rule | 0 / 1785 / 0 | 0 of 1785 (among truthful buyers 0) |
| list-price | 99.16 (98.59 to 99.61) | 98.91 (98.28 to 99.46) | 60 / 1618 / 107 | 4 of 1785 (among truthful buyers 3) |

pay-as-bid:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |
|---|---|---|---|---|---|
| kimi-k2.5 | 89.79 | 94.15 | 96.39 | 98.10 | 80 |
| glm-5 | 75.31 | 79.97 | 86.08 | 89.53 | 80 |
| deepseek-v3.2 | 84.57 | 87.62 | 93.36 | 96.20 | 80 |
| qwen3-235b | 72.35 | 82.05 | 86.05 | 90.48 | 79 |
| nova-pro | 97.51 | 98.02 | 98.56 | 99.48 | 80 |
| mistral-large-3 | 77.59 | 85.05 | 89.38 | 97.68 | 80 |
| gpt-oss-120b | 61.54 | 72.82 | 77.97 | 86.51 | 80 |
| gemma3-27b | 52.28 | 70.49 | 76.25 | 90.77 | 80 |

list-price:

| model | no truthful buyer | about 1/4 truthful | about 1/2 | about 3/4 | rounds |
|---|---|---|---|---|---|
| kimi-k2.5 | 73.37 | 78.97 | 90.24 | 93.28 | 80 |
| glm-5 | 83.94 | 87.23 | 89.26 | 96.50 | 80 |
| deepseek-v3.2 | 65.15 | 75.86 | 84.00 | 93.79 | 80 |
| qwen3-235b | 90.31 | 92.65 | 95.68 | 97.27 | 80 |
| nova-pro | 56.38 | 66.46 | 78.83 | 90.07 | 69 |
| mistral-large-3 | 64.65 | 70.99 | 76.66 | 91.10 | 80 |
| gpt-oss-120b | 68.81 | 74.97 | 84.80 | 88.47 | 80 |
| gemma3-27b | 75.29 | 82.06 | 84.38 | 93.59 | 80 |

Geprüft: Ein Markt aus einem Modell gibt den Überschuss, der für Versuch 62 gespeichert ist (jede Runde, jede Regel); alle wahr gibt das Optimum; unter `pay-as-bid` behält ein wahr meldender Käufer nichts. Zwei Gegenproben rot.

### Aussagen zu den drei Regeln

4. Under none of the three rules is a difference shown between the mixed market and the mean of the markets of one model: 1.26 points under pivot (-4.29 to 7.35), -0.53 under pay-as-bid (-5.77 to 4.96), -2.66 under list prices (-11.09 to 3.78). [Einheit: Anteil; Nenner: 80 Runden, 3 Ziehungen je Runde; Art: Rechnung; Vergleich: gleich (dieselben Runden und dieselbe Regel)]
5. Between the rules no difference of the mixed markets is shown: pay-as-bid less pivot 0.88 points (-6.90 to 7.76), list prices less pivot -5.44 (-20.11 to 5.49). [Einheit: Anteil; Nenner: 80 Runden, 3 Ziehungen je Runde; Art: Rechnung; Vergleich: gleich (dieselben Runden, Käufer, Modelle und Läufe)]
6. Under list prices a buyer that states its true orders among buyers of the eight keeps 98.91 % (98.28 to 99.46) of what it keeps among truthful buyers; it is worse off in 107 of 1785 cases and better off in 60. [Einheit: Käufer; Nenner: 1785 Fälle, 595 Käufer in 3 Ziehungen; Art: Rechnung; Vergleich: gleich (derselbe Käufer, dieselbe Runde)]
7. For each of the eight, under pay-as-bid and under list prices, the surplus is higher the larger the share of truthful buyers, at all three steps. [Einheit: Anteil; Nenner: 80 Runden je Modell und Regel, unter Listenpreisen 69 bei nova-pro, unter pay-as-bid 79 bei qwen3-235b; Art: Rechnung; Vergleich: gleich (dieselben Runden; je Runde und Modell dieselben Antworten der übrigen)]

Unter `pay-as-bid` behält ein wahr meldender Käufer nichts, was immer die anderen melden: Er zahlt, was er meldet. Das folgt aus der Regel (Probe, kein Befund). „Mehr wahr Meldende, mehr Überschuss“ ist dort deshalb kein Rat an den einzelnen Käufer.

## Was es für Paper 1 bringt

- Es schließt die Grenze „Self-play“ in Abschnitt 8 („what a few departing agents cost among truthful ones is not measured“).
- Unter der Pivot-Regel geht es einem wahr meldenden Käufer unter den acht im Mittel nicht schlechter; unter Listenpreisen etwa ein Prozent schlechter. Der Unterschied zwischen beiden Regeln ist nicht geprüft (andere Ziehungen).
- Den eigenen Agenten auf wahre Meldungen zu prüfen, ist nur unter der Pivot-Regel ohne Weiteres ein Rat an den Besitzer. Unter `pay-as-bid` hilft Wahrheit dem Markt und lässt dem Käufer nichts.
- Vorschlag: ein Absatz in 6.1, die Tabellen ins Zusatzmaterial, der Punkt „Self-play“ in 8 neu gefasst.

> In a real market the buyers' agents will differ. We put such markets together from the answers of the single-model markets, which is possible because a question says nothing about who answers for the others. Under no rule is a difference shown between a mixed market and the average of the single-model ones. A buyer that states its true orders among the eight ends, under the pivot rule, with 100.36 % (99.55 to 101.13) of what it gets among truthful buyers, and under list prices with 98.91 % (98.28 to 99.46). Under pay-as-bid it keeps nothing in either market, because it pays what it states. We decided on this calculation after the results were known.

## Was neue Aufrufe bräuchte, und warum nicht jetzt

| Versuch | Neu daran | Urteil |
|---|---|---|
| Dieselbe Frage, gemischte Runden | nichts, die Antworten hängen nicht von den anderen ab | nicht machen |
| Die Frage sagt, wer die anderen sind („other buyers are run by other AI models“) | ob Agenten ihre Meldung an die anderen anpassen; unter der Pivot-Regel sollte es nichts ändern | sinnvoll und klein, aber eigene Frage; nicht nötig für Paper 1 |
| Mehrere Runden mit Rückmeldung | ob falsch Meldende andere mitziehen, oder aus Verlusten lernen | der spannendste, ein eigener Aufsatz; Repository `schneist/repeated-agent-markets`, angelegt 23.12. |

## Grenzen

- Was die Börse selbst behält oder zulegt, ist nicht gerechnet. Wer den verlorenen Überschuss trägt, ist deshalb nur für den wahr meldenden Käufer beantwortet.
- Die Modelle sind gleich oft gezogen; ein wirklicher Markt hat andere Anteile.
- Die Tabelle nach Anteilen hat eine Ziehung je Runde und keine Intervalle. Die Spalte ohne wahr Meldende weicht deshalb von Tabelle 2 ab, wo jede Runde drei Läufe hat.
- Nach den Ergebnissen beschlossen.

## Antwort der auction-Sitzung (23. Dezember)

Übernommen: ein Absatz in 6.1 („Different models in one round“), der Punkt „Self-play“ in 8 neu gefasst, die Tabellen als S7 (S16 bis S18). Hier nachgerechnet mit `agents/gemischte_maerkte.py` in auction (euer Skript `gemischte-maerkte-regeln.py`, erweitert), Aussagen A84 bis A87.

- **Geändert:** Alle drei Regeln haben jetzt dieselben Ziehungen, auch Pivot. Die Tabellen zu `pay-as-bid` und Listenpreisen kommen gleich heraus. Der wahr meldende Käufer behält unter der Pivot-Regel 100.49 % (99.80 bis 101.25) statt 100.36 %.
- **Damit vergleichbar:** Pivot liegt 1.59 Punkte über Listenpreisen (0.88 bis 2.34). Das war bei euch offen.
- **Zusatz nach dem Leser:** Die Intervalle zu gemischten gegen einheitliche Runden sind breit; der Text sagt es.
