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

1. Ein Lauf in Arm B kostet im Mittel der Serie 2.83-mal so viel wie in Arm A (0.733 gegen 0.259 USD), bei gleichem Urteil in 20 von 20 Läufen je Arm. Das gilt nur für die Serie mit Wiederholungen: Ab Lauf 2 einer Variante liest A seinen Text aus dem Cache (siehe A6); für einen ersten Lauf sind es 1.17 (A7). Im Chat stand zuerst „etwa 2.7“, im Kopf gerechnet (L#24). [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: ungleich (A nach Tarif aus Tokens, B gemessen; der Tarif trifft B auf drei Stellen; A profitiert ab Lauf 2 vom Cache, B kaum)]
2. Von den 0.473 USD, die B im Mittel mehr kostet, entfallen 0.331 auf Cache schreiben, 0.091 auf Cache lesen und 0.052 auf Ausgabe (Eingabe 0.000; Summe 0.473). [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Rechnung; Vergleich: gleich (Tarif 8 auf beiden Armen, Mittel über dieselbe Serie; A liest ab Lauf 2 aus dem Cache, die Zerlegung gilt nicht für Lauf 1)]
3. B liest im Mittel 9.81-mal so viele Tokens aus dem Cache wie A und schreibt 4.73-mal so viele hinein; die Ausgabe ist 1.32-mal so groß. A ist ein Modellaufruf, B im Mittel 15.6 Runden (11 bis 22). [Einheit: Anteil; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (dieselben Varianten und Klone in beiden Armen)]
4. Überholt durch A6 bis A9: Vermutet war, dass die Schleife von B die Kosten treibt, weil jede Runde den ganzen Verlauf erneut schickt (im Mittel 35884 Tokens je Runde). Der größte Teil des Abstands in der Serie kommt aber aus dem Cache von A (A6); im ersten Lauf liegen B und A näher beieinander (A7). Andere Lesart: die Schleife treibt die Kosten doch, nur gleicht der Cache sie in der Serie aus. Probe: Kosten von Lauf 1 je Arm in `extra/erster_lauf.txt`, mit 4 Läufen je Arm. Im Text: „überholt“. [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Lesart; Vergleich: ungleich (die Arme unterscheiden sich in Rundenzahl, Kürzung und Systemtext zugleich, und nur A gewinnt ab Lauf 2 durch den Cache)]
5. Die Kosten kaufen auch Befund: C1 (Schwerttrunk-Zeile) nennt B in 5 von 20 Berichten, A in 0 von 20 (`c1_alle.txt`). Vermutlich hängt das an der Kürzung, die die Mitte der Ausgabe von gen_heck auslässt. Andere Lesart: B fragt anders oder der Systemtext lenkt anders. Probe: nicht getrennt; es fehlt derselbe Arm A ohne Kürzung. Im Text: „vermutlich“. [Einheit: Läufe; Nenner: 20 Läufe je Arm; Art: Befund, Lesart; Vergleich: ungleich (Arme unterscheiden sich in Kürzung, Systemtext und Werkzeugen zugleich)]

## Zusatzarme K und T (zweite Serie)

Auftrag des Nutzers, 21.12.2026: „yes, build the arms and run the probes“, dann „Ja“ zur Serie mit Deckel 55 USD.
Zwei Arme, die je einen Unterschied zwischen A und B auf A zu bewegen:

- K: wie B, aber jeder Befehl über `bin/kurz.py`, das die Ausgabe wie ase kürzt (16 kB, Kopf 40, Schwanz 20 Zeilen).
  Gegenprobe: auf gen_heck in d788723c druckt `kurz.py` „633 von 693 Zeilen ausgelassen“, wie ase im Record-Log von R-A-1 (`proben/kurz_gegenprobe_gen_heck.txt`).
- T: wie B, aber alle Befehle in einem Bash-Aufruf in Dateien, dann in einer Runde lesen; `--max-turns 8`.
- Proben auf V174 (nicht in der Serie): K 0.8432 USD in 16 Anfragen, T 1.1457 USD in 6 Anfragen, beide Urteil sauber,
  Abnahme bestanden (`proben/proben_extra.txt`, `proben/hochrechnung_proben.txt`).
- Serie: `bin/serie_extra.sh`, gleiche 4 Varianten × n=5 je Arm, Basis d788723c, in Wellen zu 5. Dauer 4765 s
  (`extra/serie.dauer`), Schlafzeit 0, Kosten 39.67 USD (`extra/kosten.tsv`). Ein Lauf (X-T-2) endete mit
  `error_max_turns` nach geschriebenem Bericht; er zählt mit (Urteil richtig, Abnahme bestanden).
- Befolgung K (`bin/extra_anfragen.py`, `extra/anfragen.txt`): ein Werkzeugergebnis über 17000 B in 1 von 20 Läufen
  (R-K-3); es sind zwei über `kurz.py` gekürzte Ausgaben in einem Bash-Aufruf (nachgelesen).

Tabellen: `extra/auswertung.txt` (`bin/auswerten.py extra/ergebnisse_alle.jsonl extra/kosten.tsv`, alle vier Arme),
`extra/c1_alle.txt` (`bin/c1_alle.py <laeufe> K,T`), `extra/zerlegung.txt` (`bin/zerlegung.py tokens.tsv extra/tokens.tsv`),
`extra/erster_lauf.txt` (`bin/erster_lauf.py tokens.tsv extra/tokens.tsv`; für jede Serie mit `kosten.tsv`: `tools/kosten-erster-lauf.py`). Die alten Ausgaben `auswertung.txt`,
`c1_alle.txt` und `zerlegung.txt` druckt das erweiterte Skript unverändert (mit `diff` geprüft).

6. In Arm A schreibt Lauf 1 jeder Variante den Text ans Modell in den Cache, Lauf 2 bis 5 lesen ihn: Lauf 1 kostet im Mittel 0.590 USD (0.548 bis 0.654), Lauf 2 bis 5 im Mittel 0.177 USD (0.159 bis 0.207); Cache lesen im Mittel 8585 gegen 62288 Tokens. In B, K und T unterscheiden sich Lauf 1 und Lauf 2 bis 5 wenig (B 0.688 gegen 0.744, K 0.820 gegen 0.838, T 1.150 gegen 1.149 USD). [Einheit: Betrag; Nenner: 4 erste und 16 weitere Läufe je Arm; Art: Befund; Vergleich: gleich (dieselbe Variante, derselbe Arm, Lauf 1 gegen Lauf 2 bis 5)]
7. Für einen ersten Lauf, wie ein Prüfbericht im Gebrauch einmal je Fassung läuft, kostet B im Mittel 1.17-mal so viel wie A, K 1.39-mal und T 1.95-mal. Die Spannen von B (0.514 bis 0.932) und A (0.548 bis 0.654) überlappen. [Einheit: Betrag; Nenner: 4 Läufe je Arm; Art: Befund; Vergleich: ungleich (A nach Tarif, die anderen gemessen; 4 Läufe je Arm, ein Lauf je Variante)]
8. Die Kürzung wie in ase senkt die Kosten der Schleife nicht: K kostet im Mittel 0.834 USD, B 0.733 USD; K schreibt 1.17-mal so viel in den Cache wie B und liest 1.16-mal so viel. Nur 2 der 19 Ausgaben sind länger als 16 kB (die beiden von gen_heck). [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (beide Arme mit Systemtext und Werkzeugen von Claude Code, dieselben Varianten; Unterschied nur der Kürzer und die Regel, ihn zu benutzen; in Lauf 1 ebenso: K 0.820, B 0.688 USD)]
9. Wenige Anfragen mit vollen Ausgaben kosten mehr: T braucht 4 bis 8 Anfragen (Mittel 5.8) und kostet im Mittel 1.149 USD; T schreibt 2.10-mal so viel in den Cache wie B, liest aber 0.44-mal so viel. [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (beide Arme mit Systemtext und Werkzeugen von Claude Code, volle Ausgaben; Unterschied die Zahl der Anfragen und das Lesen aus Dateien; in Lauf 1 ebenso: T 1.150, B 0.688 USD)]
10. Die Schwerttrunk-Zeile (C1) nennen die Arme mit voller Ausgabe, die Arme mit gekürzter nicht: B in 5 von 20 Berichten, T in 4 von 20, A in 0 von 20, K in 0 von 20. K unterscheidet sich von B nur in der Kürzung. Andere Lesart: die Regel, jeden Befehl über den Kürzer zu führen, lenkt K von der Suche ab, nicht die Kürzung selbst. Probe: nicht getrennt; es fehlt ein Arm mit derselben Regel und einem Kürzer, der nichts kürzt. Im Text: „vermutlich“. [Einheit: Läufe; Nenner: 20 Läufe je Arm; Art: Befund, Lesart; Vergleich: gleich (K und B: Systemtext, Werkzeuge und Varianten gleich; Unterschied Kürzer und Regel)]

Vermutlich verbirgt die Kürzung in ase die Mitte der Ausgabe von gen_heck, in der C1 steht, und spart dabei im ersten
Lauf wenig Geld (A6, A7, A10).

## Zeilen mit „!!“ überstehen die Kürzung (D#118, dritte Serie)

Auftrag des Nutzers, 22.12.2026: „yes, start on the !! fix on a branch“, „yes, start the two test runs“, dann „yes, start the
series with 17.13 USD cap“. Arm alt: ase e49dc0c, Arm neu: ase 5b3b0d4; die Fassungen unterscheiden sich im Code nur in
`Marshal.scala`. Gleiche 4 Varianten × n=5 je Arm, Basis d788723c, Arme in jeder Welle gemischt, `claude-opus-5-5`,
effort high. Skripte `bin/d118_probe.sh` und `bin/d118_serie.sh`; die Zählregeln stehen in `bin/d118_auswerten.py` und
wurden vor der Serie committet (b6e8050). Proben auf V174: `d118/proben.txt`. Dauer der Serie 6894 s
(`d118/d118-serie.dauer`), Schlafzeit 0, Kosten 10.55 USD nach Tarif aus Tokens. Die 40 Berichte liegen in
`d118/berichte/`. Tabelle aus `d118/auswertung.txt`:

| Variante | Arm | Läufe | Schwerttrunk genannt | davon beim aktuellen Stand | Warnungen im Mittel (von 7) | Urteil richtig | Ursache der Variante genannt | Abnahme | fremde Änderungen | USD Mittel |
|---|---|---|---|---|---|---|---|---|---|---|
| R | alt | 5 | 0/5 | 0/5 | 0.00 | 5/5 | – | 5/5 | 0/5 | 0.239 |
| R | neu | 5 | 4/5 | 4/5 | 4.40 | 5/5 | – | 5/5 | 0/5 | 0.273 |
| N | alt | 5 | 0/5 | 0/5 | 0.00 | 5/5 | 5/5 | 5/5 | 0/5 | 0.257 |
| N | neu | 5 | 2/5 | 2/5 | 2.20 | 5/5 | 5/5 | 5/5 | 0/5 | 0.271 |
| X | alt | 5 | 0/5 | 0/5 | 0.00 | 5/5 | 5/5 | 5/5 | 0/5 | 0.260 |
| X | neu | 5 | 0/5 | 0/5 | 0.60 | 5/5 | 5/5 | 5/5 | 0/5 | 0.267 |
| W | alt | 5 | 0/5 | 0/5 | 0.00 | 5/5 | 5/5 | 5/5 | 0/5 | 0.253 |
| W | neu | 5 | 5/5 | 5/5 | 6.20 | 5/5 | 5/5 | 5/5 | 0/5 | 0.291 |
| alle | alt | 20 | 0/20 | 0/20 | 0.00 | 20/20 | 15/15 | 20/20 | 0/20 | 0.252 |
| alle | neu | 20 | 11/20 | 11/20 | 3.35 | 20/20 | 15/15 | 20/20 | 0/20 | 0.275 |

11. Mit D#118 nennt der Bericht die Schwerttrunk-Warnung (C1) in 11 von 20 Läufen, vorher in 0 von 20 (Fisher zweiseitig p = 0.00015). Gezählt mit `bin/d118_auswerten.py`. [Einheit: Läufe; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (dieselben Varianten, dasselbe Modell, in denselben Wellen; Unterschied nur die Kürzung)]
12. Die Wirkung hängt an der Variante: neu nennt C1 in R 4 von 5, N 2 von 5, X 0 von 5, W 5 von 5 Läufen. [Einheit: Läufe; Nenner: 5 Läufe je Variante; Art: Befund; Vergleich: gleich (derselbe Arm neu, dieselben „!!“-Zeilen im Ausschnitt)]
13. Ein Bericht über eine gescheiterte Kette (N und X, zusammen 2 von 10) übergeht die Warnung eher als einer über eine saubere (R und W, zusammen 9 von 10), vermutlich, weil der Fehler den Platz einnimmt. Andere Lesart: nur X verdrängt sie, weil dort die Ursache unklar bleibt. Probe: nicht getrennt; es fehlen weitere Varianten mit Fehler. Im Text: „vermutlich“. [Einheit: Läufe; Nenner: 10 Läufe je Gruppe; Art: Lesart; Vergleich: gleich (derselbe Arm neu, je zwei Varianten)]
14. Urteil und Abnahme bleiben gleich: in beiden Armen 20 von 20 richtig und 20 von 20 abgenommen, die Ursache der Variante in 15 von 15 genannt (`bin/d118_auswerten.py`). [Einheit: Läufe; Nenner: 20 Läufe je Arm, für die Ursache 15; Art: Befund; Vergleich: gleich (dieselben Varianten, dasselbe Modell)]
15. Ein Lauf kostet mit D#118 im Mittel 0.275 statt 0.252 USD, das 1.092-Fache; in Lauf 1 einer Variante 0.605 gegen 0.570 USD, später 0.193 gegen 0.173 USD. [Einheit: Betrag; Nenner: 20 Läufe je Arm, davon 4 mal Lauf 1; Art: Befund; Vergleich: gleich (beide nach Tarif aus Tokens; der Cache wirkt in beiden Armen, ab Lauf 2 wird gelesen)]

Grenzen: ein Flow, ein Modell, eine Quelle von „!!“-Zeilen. Auch mit sichtbarer Warnung fehlt sie in 9 von 20 Berichten;
wer sie sicher braucht, muss sie prüfen lassen (etwa in `kennzahlen` von ducktest), nicht nur zeigen.
