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

`gemischte-maerkte.py`, Pivot-Regel, die 80 großen Runden, Antworten aus Versuch 62:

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

## Was es für Paper 1 bringt

- Es schließt die Grenze „Self-play“ in Abschnitt 8 („what a few departing agents cost among truthful ones is not measured“).
- Es sagt einem Leser, wen die Fehler treffen: im Mittel nicht den, dessen Agent wahr meldet. Zusammen mit [kosten-eigener-fehler-gemeinsam.py](kosten-eigener-fehler-gemeinsam.py): Auch wenn die anderen falsch melden, bringt eine eigene falsche Meldung nie etwas. Also lohnt es sich für jeden, den eigenen Agenten zu prüfen.
- Vorschlag: ein Absatz in 6.1, die Tabelle ins Zusatzmaterial, der Punkt „Self-play“ in 8 neu gefasst.

## Was neue Aufrufe bräuchte, und warum nicht jetzt

| Versuch | Neu daran | Urteil |
|---|---|---|
| Dieselbe Frage, gemischte Runden | nichts, die Antworten hängen nicht von den anderen ab | nicht machen |
| Die Frage sagt, wer die anderen sind („other buyers are run by other AI models“) | ob Agenten ihre Meldung an die anderen anpassen; unter der Pivot-Regel sollte es nichts ändern | sinnvoll und klein, aber eigene Frage; nicht nötig für Paper 1 |
| Mehrere Runden mit Rückmeldung | ob falsch Meldende andere mitziehen, oder aus Verlusten lernen | der spannendste, ein eigener Aufsatz |

## Grenzen

- Nur die Pivot-Regel. Unter `pay-as-bid` und Listenpreisen kann ein wahr meldender Käufer anders dastehen.
- Die Modelle sind gleich oft gezogen; ein wirklicher Markt hat andere Anteile.
- Die Tabelle nach Anteilen hat eine Ziehung je Runde und keine Intervalle. Die Spalte ohne wahr Meldende weicht deshalb von Tabelle 2 ab, wo jede Runde drei Läufe hat.
- Nach den Ergebnissen beschlossen.
