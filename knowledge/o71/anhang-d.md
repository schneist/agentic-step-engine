---
type: draft
title: "Anhang D des Artikels „The Price of Asking“: Aufrufe, Kosten und Dauer je Serie (englisch)"
status: draft
updated: 2026-12-11
topic: O#71
---

# Anhang D: Aufrufe, Kosten und Dauer je Serie (Entwurf, 11. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt: `python3 agents/anhang_d.py <datei>` in auction (Zweig `boerse`, 260aa89).

---

## Appendix D: calls, cost and duration of every series

Cost is what the provider's command-line tool reported for each call, at list price, in USD. A series ran as several runs side by side, each asking its cases one after the other; the duration is that of the runs.

| series | trial | calls | haiku | sonnet | opus | all | duration of the runs |
|---|---|---|---|---|---|---|---|
| Small rounds: pivot, pay-as-bid, the covered rule | 35 | 1998 | 0.92 | 7.72 | 16.45 | 25.09 | not kept |
| Small rounds: pivot in two other wordings | 37 | 1332 | 0.37 | 3.14 | 6.00 | 9.51 | not kept |
| Small rounds: the trap, in two wordings | 38 | 1332 | 0.91 | 8.15 | 15.02 | 24.09 | not kept |
| Large rounds: the central model | 41 | 240 | 0.39 | 2.61 | 8.46 | 11.46 | 12 side by side, 242 to 1323 s each |
| Large rounds: pivot and pay-as-bid | 42 | 3570 | 1.70 | 17.61 | 33.82 | 53.12 | 15 side by side, 1452 to 2622 s each |
| Large rounds: list prices | 45 | 1785 | 0.73 | 9.83 | 18.68 | 29.24 | 15 side by side, 929 to 1109 s each |
| 16 large rounds, two more runs | 47 | 2214 | 0.94 | 9.52 | 18.07 | 28.53 | parts of 430 to 2292 s |
| 40 rounds with a discount: three rules around the deficit | 50 | 2574 | 0.83 | 11.65 | 23.86 | 36.35 | 2 waves of 15 side by side, 552 and 602 s |
| The same 40 rounds, two more runs | 52 | 5148 | 1.47 | 18.34 | 37.80 | 57.61 | 4 waves of 15 side by side, 2363 s in all |
| 58 more rounds where the pivot rule is short: the fee and the covered rule, three runs | 53 | 5670 | 1.57 | 18.41 | 43.72 | 63.70 | 3 waves (one a run) of 15 side by side, 3233 s in all |
| The same 58 rounds, both rules in a second wording, three runs | 54 | 5670 | 1.58 | 20.46 | 49.83 | 71.88 | waves of 15 side by side; stopped once at the account's usage limit, 749 s and 2400 s after it |
| The same 58 rounds, the covered rule in both wordings side by side, opus, two runs | 55 | 1260 | not asked | not asked | 37.63 | 37.63 | 5 lists of each wording side by side, 1526 s |
| The same 58 rounds, the Threshold rule beside the covered rule, three runs | 60 | 5670 | 1.92 | 23.40 | 57.61 | 82.93 | 3 waves (one a run) of 15 side by side, 3983 s in all; the third 4.5 hours after the second |
| all | | 38463 | | | | 531.14 | |

Sessions of the models' own agent loop (Section 3), cost by the tool's own count, which charges a write to the cache at twice the input price:

| series | trial | sessions | USD |
|---|---|---|---|
| Single runs of repair and report in one session, 3 tasks, 3 models | 20 | 90 | 7.05 |
| Sessions of 2 and 4 orders, sonnet and opus (without 4 probe sessions, 0.78 USD) | 31 | 20 | 4.62 |
| Repair and report in one session against two, 3 tasks, 3 models, 10 runs | 56 | 270 | 18.34 |
| The same with a control session (repair of one task, report on another) and a report alone | 57 | 450 | 30.90 |
| One session with a second project lying beside it, against the session without it and the control session, 3 runs (without 3 probe sessions, 0.26 USD) | 58 | 81 | 6.16 |
| all | | 911 | 67.07 |

---

## Prüfvermerk

- Erzeugt am 11.12. mit `agents/anhang_d.py` (auction 7130187; zuerst am 10.12. mit 733d1e9, ohne Versuch 53). Aufrufe und Kosten sind aus den Ergebnisdateien summiert und gegen die Angaben im README der Versuche geprüft (im Skript als `EXPECT`); zwei Gegenproben rot (Kosten der falschen Modelle; der erste Lauf von Versuch 47 als neu gezählt).
- Die Dauern sind nicht aus den Ergebnisdateien, sondern im Skript eingetragen, wie das README sie nennt (dort aus den Dateien `<name>.dauer` von `tools/lauf.sh`). Für die Versuche 35, 37 und 38 ist keine Dauer aufbewahrt.
- Die Summe 338.70 USD ist die Summe der zehn gerundeten Beträge: 275.00 USD bis Versuch 52 (217.39 USD davon die acht Serien bis Versuch 50) und 63.70 USD für Versuch 53. Eine dritte Gegenprobe rot: Versuch 53 ohne seinen dritten Lauf (3780 Aufrufe statt 5670).
- „read from the provider's cache“: aus den Zählern der Antworten (in den Cache geschriebene Tokens je Modell 0,52 bis 0,54 Millionen in Lauf 3 gegen 1,76 bis 1,78 Millionen in Lauf 2; Ausgabe-Tokens wie zuvor; derselbe Antworttext wie im Lauf davor in 5 von 2574 Fällen), auction `agents/README.md`, Versuch 52.
- „The same holds for runs 2 and 3 of trial 53“: aus den Zählern der Rohantworten (`agents/rohdaten/v53.tgz`): in den Cache geschriebene Tokens je Modell 1,28 bis 1,30 Millionen in Lauf 1 gegen 0,38 bis 0,40 Millionen in den Läufen 2 und 3; Ausgabe-Tokens je Modell fast gleich (opus 0,43, 0,44, 0,43 Millionen).
- Zweiter Anbieter: 1190 Aufrufe und „Cost 0 USD“ (Kontingent des Abos) aus dem README von Versuch 44; die Dauer ist dort nur für Teile genannt und hier offen.
- Versuch 54 (11.12., auction e3470d4): 5670 Aufrufe, 71.88 USD; alle Serien damit 31533 Aufrufe und 410.58 USD (338.70 USD bis Versuch 53). Der Kopf nennt jetzt e3470d4; die Zeile oben „Erzeugt am 11.12. … (auction 7130187 …)“ beschreibt den Stand davor. „written to the cache again in run 2“: aus den Zählern der Rohantworten (`agents/rohdaten/v54.tgz`): in den Cache geschriebene Tokens je Modell 1,30 bis 1,33 Millionen in Lauf 1, 0,72 bis 0,96 Millionen in Lauf 2 und 0,38 bis 0,40 Millionen in Lauf 3 (Versuch 53: 0,38 bis 0,40 Millionen schon in Lauf 2). Die Serie stand von 10:14 bis 11:40 UTC am 5-Stunden-Limit des Kontos; die 2516 abgewiesenen Aufrufe kosteten nichts und zählen nicht mit.
- Versuch 55 und die Sitzungen (11.12., auction 46c9b0e): Versuch 55 mit 1260 Aufrufen und 37.63 USD, nur opus; alle Serien damit 32793 Aufrufe und 448.21 USD (410.58 USD bis Versuch 54). Neu ist die zweite Tabelle mit den Sitzungen der eigenen Schleife der Modelle (Versuche 20, 31 und 56: 90, 20 und 270 Sitzungen, 7.05, 4.62 und 18.34 USD, zusammen 380 Sitzungen und 30.01 USD), aus den Summen der Auswertungen und im Skript gegen die Angaben im README geprüft. Die 4 Probesitzungen von Versuch 31 (0.78 USD) sind nicht mitgezählt.
- Versuch 57 (11.12., auction 9c14231): 450 Sitzungen, 30.90 USD nach der Zählung der CLI, in der Tabelle der Sitzungen; alle Sitzungen damit 830 und 60.91 USD (380 und 30.01 USD bis Versuch 56). Aus `round57/verbund57.json`, im Skript gegen die Angabe im README geprüft. Der Kopf nennt jetzt 9c14231.
- Versuch 58 (12.12., auction ec71dcf): 81 Sitzungen, 6.16 USD nach der Zählung der CLI, in der Tabelle der Sitzungen (ohne die 3 Probesitzungen, 0.26 USD); alle Sitzungen damit 911 und 67.07 USD (830 und 60.91 USD bis Versuch 57). Aus `round58/verbund58.json`, im Skript gegen die Angabe im README geprüft. Der Kopf nennt jetzt ec71dcf.
- Versuch 60 (13.12., auction 260aa89): 5670 Aufrufe, 82.93 USD (Läufe 31.43, 20.03 und 31.47 USD; Summen von `total_cost_usd` der Ergebnisse); alle Serien damit 38463 Aufrufe und 531.14 USD (32793 und 448.21 USD bis Versuch 55). Aus `round60/serie-<modell>.json`, im Skript gegen die Angabe im README geprüft (`EXPECT`). Dauer 3983 s = 1321 + 1285 + 1377 s aus den Dateien `<name>.dauer`. „cost as much as run 1“: Lauf 3 begann 4.5 Stunden nach Lauf 2 (23:40 und 04:11 UTC); aus den Zählern der Rohantworten: in den Cache geschriebene Tokens 3908259 in Lauf 1, 1157205 in Lauf 2 und 3932698 in Lauf 3, Ausgabe-Tokens 1755566, 1734889 und 1724693.
