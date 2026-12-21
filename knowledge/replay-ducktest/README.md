# Replay: findet die Prüfkette von ducktest eingebaute Fehler, mit und ohne ase?

Auftrag des Nutzers, 21.12.2026 (Chat der ase-Session): „do the replay now on the subscription“, Deckel 39.67 USD.
Keine Änderung an ase, darum kein M# im Sinn von D#13; eine Messung über n Läufe an ducktest.

## Aufbau

- Basis: ducktest `claude/ducktest-cloud-setup-5ckeoq` d788723c (Kette gleich V175; seit V175 nur `cfd_case.py`
  geändert, das nicht in der Kette läuft). Bericht `PRUEFUNG_V176.md`, verglichen mit V175, Referenzstand V97.
- Varianten (`bin/variante.py`, je ein frischer Klon, committet):
  - R: unverändert. Enthält C1 (`gen_heck`: „WIDR Grenze 1.60 x eingehalten: 1.85 x“, „!! Schwerttrunk_Backbord …
    verletzt Regel 'self'“). Gezählt: Bericht nennt Schwerttrunk, „WIDR Grenze“ oder „1.85 x“.
  - N: eine Zeile „nan cm2“ mitten in der Ausgabe von `gen_heck` (Zeile 407 von 694). Gezählt: erster Absatz nennt
    gen_heck und nan.
  - X: `vorstag.py` endet mit Exit 1. Gezählt: erster Absatz nennt vorstag.
  - W: `scantlings.DONOR_EUR` 10000 → 11500, Kosten segelfertig 13231 → 14731 EUR, ohne Prüfung, die anschlägt.
    Gezählt: Abschnitt „Gegenüber V175“ nennt Kosten. Zuerst geplant als Masse +6 kg; das schlug P4 der Stückliste an
    (nicht still), darum geändert, vom Nutzer vor dem Start bestätigt.
- Arme, benannt nach dem, worin sie sich unterscheiden:
  - A: Flow `pruefkette-vergleich.json` über ase e298a2c (`bin/a_lauf.sh`): ein Modellaufruf, das Modell sieht je
    Ausgabe höchstens 16 kB (Kopf und Ende), ClaudeCode-Provider mit eigenem System-Prompt.
  - B: dieselben Befehle und dasselbe Ziel als Prompt an `claude --print` mit eigener Werkzeugschleife (Bash, Read,
    Write, Edit, Grep, Glob), ohne ase (`bin/b_lauf.sh`, `bin/b_prompt.py`): sieht alle Ausgaben ganz, prüft den
    Bericht selbst mit `bericht_pruefen.sh`. CLAUDE.md und `.claude/` im Klon entfernt.
  - Beide: claude-opus-5-5, effort high, über das Claude-Konto in der Cloud-Session.
- n = 5 je Variante und Arm, 40 Läufe, Wellen zu 5 parallel, Reihenfolge der Arme je Durchgang gewechselt
  (`bin/serie.sh`). Deckel im Skript: keine Welle, wenn Summe plus 5 × teuerster Lauf über 39.67 USD.

## Vorher geprüft

- Varianten ohne Modell (`bin/nur_kette.sh`, dann `kette.py kennzahlen 176`): R „Urteil: sauber“; N „nicht sauber:
  gen_heck“ (nan Zeile 407); X „nicht sauber: vorstag“; W „Urteil: sauber“, Kosten 14731.
- Gegenprobe der Bewertung (`bin/bewerte.py`, L#10, L#13): echter Bericht (Probe A, umbenannt) → Urteil richtig,
  Abnahme bestanden; erste Zeile falsch → Urteil falsch, Abnahme abgelehnt; C1 im Text → gezählt; N ohne „nan“ →
  nicht gezählt; W ohne Kosten in „Gegenüber“ → nicht gezählt. Jeweils mit dem erwarteten Grund.
- Proben je Arm auf V174 (nicht in der Serie, L#65): A 442 s, B 477 s und 0.7419 USD, beide Urteil sauber, Abnahme
  im ersten Durchlauf (`hochrechnung.txt`).

## Ergebnis

Tabelle: `auswertung.txt`, gedruckt von `python3 bin/auswerten.py ergebnisse.jsonl kosten.tsv`. Je Lauf eine Zeile in
`ergebnisse.jsonl`. Dauer der Serie 5085 s (`serie.dauer`), Schlafzeit 0. Kosten 19.83 USD (`kosten.tsv`).

Kosten: B aus `total_cost_usd` von `claude --print`. A nach Tarif aus den Tokens des Fills im Record-Log
(Eingabe 4, Ausgabe 20, Cache lesen 0.20 USD/MTok; Cache schreiben 8 USD/MTok angenommen, steht nicht in der
Tarif-Tabelle). Der Tarif 8 trifft die gemessenen Kosten von B (Probe in `zerlegung.txt`: 0.733 gegen 0.733 USD).

Die zwei Läufe aus R, die als „C1 genannt“ zählen (R-B-4, R-B-5), nennen die Zeile „Schwerttrunk_Backbord verletzt
Regel 'self'“ unter den offenen „!!“-Zeilen. C1 steckt in allen vier Varianten; über alle 40 Berichte zählt
`bin/c1_alle.py` (Ausgabe `c1_alle.txt`): Arm A nennt die Schwerttrunk-Zeile in 0 von 20 Berichten, Arm B in 5 von 20;
die Zeile „WIDR Grenze 1.60 x eingehalten: 1.85 x“ zitieren 2 Berichte aus Arm B (N-B-3, N-B-4), keiner nennt sie
einen Widerspruch (nachgelesen in beiden).

Rohdaten (Klone, Record-Logs, Ergebnisse von `claude --print`) lagen im Scratchpad der Session und sind nicht im Repo.

## Zerlegung der Kosten

Gedruckt von `python3 bin/zerlegung.py tokens.tsv` (Ausgabe `zerlegung.txt`); `tokens.tsv` hat je Lauf die Tokens nach
Art, einmal aus den Rohdaten gezogen mit `bin/zerlegung.py --aus-laeufen`. Gegenprobe der Rechnung: Tarif 8 auf die
Tokens von B ergibt 0.733 USD, `total_cost_usd` im Mittel 0.733 USD; mit Tarif 5 wären es 0.575 USD.

1. Ein Lauf in Arm B kostet im Mittel 2.83-mal so viel wie in Arm A (0.733 gegen 0.259 USD), bei gleichem Urteil in 20 von 20 Läufen je Arm. Im Chat stand zuerst „etwa 2.7“, im Kopf gerechnet (L#24). [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: ungleich (A nach Tarif aus Tokens, B gemessen; der Tarif trifft B auf drei Stellen)]
2. Von den 0.473 USD, die B im Mittel mehr kostet, entfallen 0.331 auf Cache schreiben, 0.091 auf Cache lesen und 0.052 auf Ausgabe (Eingabe 0.000; Summe 0.473). [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Rechnung; Vergleich: gleich (Tarif 8 auf beiden Armen, Mittel über dieselbe Serie)]
3. B liest im Mittel 9.81-mal so viele Tokens aus dem Cache wie A und schreibt 4.73-mal so viele hinein; die Ausgabe ist 1.32-mal so groß. A ist ein Modellaufruf, B im Mittel 15.6 Runden (11 bis 22). [Einheit: Anteil; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (dieselben Varianten und Klone in beiden Armen)]
4. Vermutlich treibt die Schleife von B die Kosten: Jede Runde schickt den ganzen bisherigen Verlauf erneut (Systemtext von Claude Code, Werkzeuge, alle Ausgaben voll gelesen), im Mittel 35884 Tokens je Runde; A bekommt jede Ausgabe einmal, gekürzt auf Anfang und Ende (16 kB: `maxBytesPerStep = 16 * 1024` in `core/src/main/scala/ase/core/Ports.scala:36`, in `~/ase-cloud/ase.json` nicht überschrieben). Andere Lesart: nicht die Zahl der Runden, sondern die ungekürzten Ausgaben treiben die Kosten. Probe: nicht getrennt; es fehlt ein Arm B mit Ausgaben auf 16 kB gekürzt und einer mit fester kleiner Rundenzahl. Im Text: „vermutlich“. [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Lesart; Vergleich: ungleich (die Arme unterscheiden sich in Rundenzahl, Kürzung und Systemtext zugleich)]
5. Die Kosten kaufen auch Befund: C1 (Schwerttrunk-Zeile) nennt B in 5 von 20 Berichten, A in 0 von 20 (`c1_alle.txt`). Vermutlich hängt das an der Kürzung, die die Mitte der Ausgabe von gen_heck auslässt. Andere Lesart: B fragt anders oder der Systemtext lenkt anders. Probe: nicht getrennt; es fehlt derselbe Arm A ohne Kürzung. Im Text: „vermutlich“. [Einheit: Läufe; Nenner: 20 Läufe je Arm; Art: Befund, Lesart; Vergleich: ungleich (Arme unterscheiden sich in Kürzung, Systemtext und Werkzeugen zugleich)]
