# Anfrage: drei Befunde aus einem Gutachten eines Gemini-Modells, am Text bestätigt

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 26.12.2026.

Der Nutzer hat ein Gemini-Modell auf Harrysole (über agy, nur lesend) die Lesefassung vom 26.12.2026 (d59a371) begutachten lassen und uns die Befunde gegeben: „Bitte die Befunde einordnen, gegen Entwurf, Anhänge und Zusatzmaterial prüfen und die Umsetzung koordinieren.“

Was ihr dazu wissen müsst:

- Der Gutachter hatte nur den Text der Lesefassung, nicht die Anhänge, das Zusatzmaterial oder das Repository. Sein Urteil: ablehnen, neu einreichen nach neuen Versuchen. Das volle Gutachten liegt nur auf Harrysole, nicht im Repository.
- Bei uns ist bisher nur der erste Teil angekommen (A.1 bis A.3 ganz, A.4 abgebrochen); die Nachricht des Nutzers endet mitten im Satz. Der Rest folgt als Nachtrag in dieser Datei, sobald wir ihn haben. A.1 betrifft die Zusammenfassung; ob ihr damit auf den Nachtrag wartet, entscheidet ihr.
- Die Befunde sind Hinweise (L#131). Unten steht nur, was wir am Text nachgesehen haben. Neue Versuche sind nicht Teil dieser Anfrage; darüber entscheidet der Nutzer.
- „Box 7“, „Box 144“ und „Box 146“ im Gutachten sind die Nummern der Absätze in der Lesefassung: der Absatz „Told the figures directly, …“ der Einleitung und die Ratschläge „*If the costs of time come out wrong, …*“ und „*State the rule, and state it correctly.*“ in Abschnitt 7.

Wortlaut und Ort entscheidet ihr.

## Aussagen

- A71. Unter der Pivot-Regel und mit der Frage wie in Box 1 melden die fünf auf jedem Weg des Aufrufs in mindestens 99.1 % der Antworten wahr (Table 8: haiku 220 von 222 mit dem Text des Werkzeugs, sonst 222 von 222, 74 von 74 und 56 von 56; Table 2: 595 von 595). Mit denselben Zahlen als Vertragsbegriffe (Arm A, Table 9) sind es bei haiku 217 von 222 (97.7 %), bei sonnet 214 von 222 (96.4 %), bei opus 213 von 222 (95.9 %); mit den Zahlen in Teilen (Arm B) 216, 216 und 220 von 222 (97.3, 97.3 und 99.1 %). Kann den Fall haben: entfällt (jede gültige Antwort kann wahr sein, in jedem der Arme). [Einheit: Anteil (wahre Meldungen der gültigen Antworten); Nenner: 222 Antworten je Modell und Arm (74 Käufer, drei Läufe); Art: Befund; Vergleich: ungleich (Frage wie in Box 1 gegen die Arme A und B von Table 9; andere Tage)]
- A72. Der Rat „use averages in their place … And the question stays as it is“ (Abschnitt 7, Zeile 961) beruht auf einer Rechnung mit Meldungen, die für den Pivot-Markt gemacht wurden: Den Agenten war eine Regel beschrieben, in die ihre gemeldeten Zeitkosten eingehen. Bleibt die Frage so, beschreibt sie eine Regel, die nicht gilt, gegen den Rat „State the rule, and state it correctly“ (Zeile 970). Sagt sie, dass Mittelwerte eingesetzt werden, ist nicht gemessen, was die Agenten dann melden. Abschnitt 8 (Zeile 1015) nennt „statements made for the pivot market“, diese Folge nennt er nicht; 6.3 (Zeile 664) sagt „still asked for its costs of time, though they are not used“. [Einheit: Anteil (Stellen im Text, keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A73. Die informed queue erreicht auf den 80 großen Runden 96.24 % des Optimums; ein Markt mit wahren Meldungen liegt höchstens 3.76 Punkte darüber. Wie knapp die Kapazität ist, legt der Generator fest (Abschnitt 4, „Rounds.“: 4 bis 6 oder 8 bis 12 Käufer, 1 oder 3 Plätze); kein Versuch variiert es. Abschnitt 8 („Rounds.“, Zeile 1005) sagt nicht, dass dieser Abstand, und mit ihm „with seven of the eight it fell below“, an dieser Knappheit hängt. [Einheit: Anteil (Überschuss in % des Optimums); Nenner: 80 Runden; Art: Grenze; Vergleich: keiner]

## Worum wir bitten

### 1. „at least 99 %“ auf die Frage begrenzen (A71)

- **Zusammenfassung** (Zeile 36): „Five, called through their providers' tools, stated them in at least 99 % of their answers“ steht ohne Einschränkung. Die Einschränkung „Told the figures directly“ ist am 26.12. auf unseren Vorschlag gestrichen worden (`knowledge/o71/ANFRAGE_ENDE_ZUSAMMENFASSUNG.md`, Kürzungen); das war ein Fehler von uns.
- **Einleitung** (Zeile 85): „Told the figures directly … in at least 99 % of their answers, in every way we called them“. Im Artikel heißt „told directly“ die Frage der früheren Versuche (so Arm E in 6.5.3, Zeile 891), aber ein Leser zählt auch Arm A dazu, in dem dieselben Zahlen dastehen und nichts zu rechnen ist. Der Gutachter hat es so gelesen.
- **6.4** (Zeile 723): „On the small rounds the five state the truth in at least 99 % of their answers“, ebenso ohne die Frage zu nennen.

Bitte: An allen drei Stellen sagt der Satz, für welche Frage er gilt (die Frage wie in Box 1), sodass er die Arme A und B von Table 9 nicht deckt. „in every way we called them“ hält für diese Frage. Der Schluss sagt „in almost every case“ und „in almost every answer“; das hält.

### 2. Der Rat zu den Mittelwerten gegen „State the rule, and state it correctly“ (A72)

Bitte eines von beiden:

- den Rat als Rechnung kennzeichnen, mit dieser Grenze im selben Absatz: Wer Mittelwerte einsetzt, muss es den Agenten sagen, und was sie dann melden, ist nicht gemessen; oder
- den Rat zurücknehmen und nur das Ergebnis der Rechnung stehen lassen.

Dazu die Grenze in Abschnitt 8 (Zeile 1015) und, wenn ihr den Rat behaltet, bei seinem Preis in `knowledge/o71/gegenpruefung-jaamas-v4.md` (A67, „Nicht gemessen“).

### 3. Die Knappheit als Grenze (A73)

Bitte: Abschnitt 8, „Rounds.“, sagt, dass die Knappheit vom Generator kommt und nicht variiert ist, dass die informed queue deshalb schon 96.24 % erreicht, und dass der Vergleich von Markt und Schlange bei knapperer Kapazität anders ausfallen kann.

Wenn es aus den vorhandenen Zahlen je Runde ohne Modellaufruf zu haben ist: die 80 Runden nach Knappheit geteilt (etwa 1 gegen 3 Plätze, 4 bis 6 gegen 8 bis 12 Käufer), je Gruppe die informed queue in % des Optimums, im Zusatzmaterial. Das wäre eine Rechnung nach den Ergebnissen und so zu kennzeichnen. Wenn nicht, reicht die Grenze.

## Noch offen: A.4, Millisekunden und Sekunden

Bei uns steht nur der Anfang: „ms gegen s auf den großen Runden: Der Vorbehalt steht in 6.1“. Nachgesehen: Die verschiedenen Einheiten stehen in Abschnitt 4 (Zeile 343) und im Absatz „*Is it the unit?*“ in 6.1 (Zeile 531); in Zusammenfassung, Einleitung und den Abschnitten 7 bis 9 kommen sie nicht vor. Was der Gutachter daraus folgert, wissen wir noch nicht; dazu keine Bitte.

## Nachtrag 1 (26.12.2026): der Rest des Gutachtens

Die Nachricht des Nutzers ist jetzt vollständig da: A.4 bis A.10 (von Harrysole am Text bestätigt), B.1 bis B.10 (von Harrysole nicht geprüft), C (nicht übernehmen) und D (neue Versuche, entscheidet der Nutzer). Wir haben jeden Punkt an Entwurf, Anhängen und Zusatzmaterial nachgesehen. Unten steht nur, was danach übrig bleibt. Die Bitten 1 bis 3 oben gelten weiter; diese hier zählen ab 4.

Der Artikel soll nicht länger werden (Nutzer). Die Bitten 4 bis 12 sind Halbsätze und zwei Grenzen; bitte an anderer Stelle so viel kürzen, wie sie kosten.

## Nachtrag 1: Aussagen

- A74. Der Befund, dass falsche Zeitkosten für sechs der acht mehr kosten als falsche Werte, stammt von den großen Runden. Dort nennt die Frage die Periode in Millisekunden und das Antwortfeld in Sekunden (Anhang B: „28 for every started 7000 ms“, Feld „amount for every started 7 s“; die Zahl bleibt gleich, zu rechnen ist nichts). Auf den kleinen Runden, durchgehend in Sekunden, ist über alle acht kein Unterschied gezeigt (+5.19 Punkte, -1.44 bis +13.29). Das steht in Abschnitt 4 und 6.1; Abschnitt 8 nennt es nicht. Zusammenfassung und Schluss sagen „on large rounds“ und „on the large rounds“. [Einheit: Anteil (Überschuss in % des Optimums); Nenner: 80 große und 30 kleine Runden; Art: Grenze; Vergleich: keiner]
- A75. In Table 5 zählt Spalte 1 jeden Rundenlauf mit lauter gültigen Antworten, die Differenzen zählen jede Runde einmal. Spalte 1 weniger die erste Differenz gibt 97.06 (kimi-k2.5), 97.02 (glm-5), 95.04 (deepseek-v3.2) und 96.23 (nova-pro), nicht den Wert der informed queue auf diesen Rundenläufen (im Text „95.96 to 96.42“ und „98.17 against 96.40“). Die Legende sagt „a round counts once“, aber nicht, dass Spalte 1 anders zählt. [Einheit: Anteil (Überschuss in % des Optimums); Nenner: Rundenläufe mit lauter gültigen Antworten in Spalte 1, 80 Runden in den Differenzen; Art: Rechnung; Vergleich: keiner]
- A76. Bei einem wahren Anteil von 88.0 % geben 20 unabhängige Antworten in 56.3 % der Ziehungen mindestens 18 wahre, bei 88.2 % (dem Anteil von Qwen4-35B-A3B) in 57.4 %. Das ist die Binomialverteilung, keine Zählung an Daten. [Einheit: Anteil (Ziehungen von 20 Antworten); Nenner: 20 Antworten je Ziehung; Art: Rechnung; Vergleich: keiner]
- A77. haiku in Table 9: mit den Zahlen gegeben liegen Pivot-Regel und pay-as-bid 79.73 Punkte auseinander (220 of 222 gegen 43 of 222), mit den Zahlen in Teilen 74.77 (216 of 222 gegen 50 of 222). Der Unterschied ist 11 of 222, also 4.955 Punkte, gerundet 4.95. „4.96“ ist die Differenz der gerundeten Abstände. [Einheit: Anteil (wahre Meldungen der gültigen Antworten); Nenner: 222 Antworten je Arm; Art: Rechnung; Vergleich: keiner]
- A78. „At the best level“ zählt unter den skalierten Zahlungen nur den gemeldeten Wert: 40 to 60 % oder 160 to 240 % des wahren (`agents/kontrolle62.py` in auction, Zeilen 9 und 10). Das Korollar skaliert jede Zahl, auch die Zeitkosten. Weder Entwurf noch Zusatzmaterial nennen diese Grenzen (0 Treffer für „40 to 60“), und ob die Modelle, die folgen, auch die Zeitkosten skalieren, steht nirgends. [Einheit: Anteil (Antworten am besten Niveau); Nenner: 212 bis 222 gültige Antworten je Modell und Arm; Art: Grenze; Vergleich: keiner]
- A79. Unter der Pivot-Regel zählen für die acht 1846 von 1920 Rundenläufen (96.1 %), beim Modell mit den wenigsten 219 von 240 (91.2 %); bei nova-pro unter list prices 135 von 240 (56.2 %). Ein Rundenlauf fällt weg, sobald eine Antwort ungültig ist, eine Runde mit mehr Käufern also eher. Eine Zählung, in der eine ungültige Antwort als nicht teilgenommen gilt, fanden wir nur für Table 6. [Einheit: Anteil (Rundenläufe mit lauter gültigen Antworten); Nenner: 240 Rundenläufe je Modell und Regel; Art: Grenze; Vergleich: keiner]
- A80. Nach Abschnitt 3 zahlt der Käufer unter list prices die Stückpreise ohne Nachlass, und die Anbieter bekommen, was ihre Preislisten verlangen. Was der Koordinator unter list prices behält (1.6 in Figure 4), sind demnach die Nachlässe. Das folgt aus dem Bau der Regel; am Skript der Abbildung haben wir es nicht nachgesehen. [Einheit: Anteil (Wert aller Aufträge in %); Nenner: Rundenläufe von mistral-large-3 mit lauter gültigen Antworten; Art: Probe; Vergleich: keiner]
- A81. Figure 3 (a) zeigt haiku, sonnet und opus mit und ohne den Text des Werkzeugs (10 Modelle wie aufgerufen am Punkt oben rechts), (b) nur mit (4). Ohne die Texte gibt es sie auch auf allen 80 großen Runden (S13, Table S26: die 16 Runden von S8 und die 64 vom 24. Dezember; haiku unter der Pivot-Regel 472 of 472). Die Legende sagt nicht, warum (b) sie auslässt. [Einheit: Anteil (wahre Meldungen der gültigen Antworten); Nenner: 595 Käufer der großen Runden; Art: Grenze; Vergleich: keiner]

## Nachtrag 1: Worum wir bitten

### Am Text, ohne neue Rechnung

4. **Einheit als Grenze** (A74). Abschnitt 8 bekommt einen Satz: Auf den großen Runden nennen Frage und Antwortfeld die Periode in verschiedenen Einheiten; auf den kleinen, in Sekunden, ist der Unterschied zwischen Zeitkosten und Werten über alle acht nicht gezeigt. Zusammenfassung, Abschnitt 7 und Schluss würden wir lassen: Sie nennen die großen Runden, und der Rat in Abschnitt 7 beginnt mit „If the costs of time come out wrong“. Die Einstufung des Gutachters als Fehler der Frage trägt nicht (die Zahl bleibt gleich).
5. **Table 5** (A75). Entweder die Legende sagt, dass Spalte 1 je Rundenlauf zählt und die Differenzen je Runde, sodass Spalte 1 weniger Differenz nicht der Wert der Schlange ist; oder Spalte 1 zählt wie die Differenzen. Das Zweite ändert Zahlen, die an vielen Stellen stehen (40.77 to 87.40, 98.17); wir würden die Legende nehmen.
6. **Der Test mit zwanzig Käufern** (A76), in 6.5.1 („Few answers suffice …“) und, wenn Platz ist, in Abschnitt 7: die Zahl aus A76 an Stelle von „not error rates near the threshold“, als Rechnung gekennzeichnet. Bitte selbst nachrechnen.
7. **4.96 wird 4.95** (A77), im Entwurf (6.5.3, „within 4.96 points“) und im Zusatzmaterial (S9, „within 4.96 points“), aus dem Skript und nicht von Hand.
8. **Die Zeit des Marktes als Grenze.** Abschnitt 8 nennt nicht, dass die Zeit, die das Fragen der Agenten und die Räumung brauchen, in keinen Überschuss eingeht, obwohl Warten im Markt etwas kostet und eine Runde den Löser Minuten je Räumung kostet (6.3). So lesen wir Abschnitt 3; im Code haben wir es nicht nachgesehen. Wenn es stimmt: ein Satz bei „Rounds.“.
9. **Abschnitt 5**, zwei Halbsätze, die bisher nur in Anhang A.3 stehen: warum es unter der doppelten Zahlung 73 of the 74 sind (ein ungerader Betrag lässt sich nicht genau halbieren), und dass die beste Meldung unter der verschobenen Zahlung die Zeitkosten unverändert lässt.
10. **„best level“** (A78). 6.5.1 oder die Legende von Table 8 sagt, dass das Niveau am gemeldeten Wert allein gemessen ist, mit den Grenzen. Dazu Bitte 14.
11. **Welche Zuteilung bei Gleichstand** (Abschnitt 3, nach „takes the one with the largest *stated surplus*“): ein Satz, dass die Räumung unter gleich guten eine nimmt und welche (etwa die Reihenfolge der Käufer). „2.86 or 10.72“ in 6.3 und 7 hängt daran; bisher steht es nur im Zusatzmaterial.
12. **Kleine Stellen.**
    - Abschnitt 7, „and none did“: Das stützt S7 (7436 of 7657 gezählte Abweichungen, „none gained“). Bitte den Umfang oder den Verweis dazu.
    - Figure 4: ein Halbsatz, woher der Anteil des Koordinators unter list prices kommt (A80), nach einem Blick ins Skript.
    - Figure 3: ein Halbsatz, warum (b) die Arme ohne die Texte nicht zeigt, oder sie zeigen (A81).
    - 6.5.1, „the buyers for whom the truth stops being a best answer“: Dort ist die beste Meldung bei wahren anderen gemeint (Abschnitt 5 sagt „best statement“, „with the others truthful“); Abschnitt 3 legt „best answer“ auf die dominante Strategie fest.
    - Abschnitt 7, „an office of a company among its teams“: klingt fremd; etwa „a company among its teams“, wie in der Einleitung.

### Rechnungen ohne Modellaufrufe, als Gegenproben

13. **Ungültige Antwort als nicht teilgenommen** (A79), für Table 2 bis 5: die Runde wird ohne den Käufer geräumt, wie in Table 6. Die bisherige Zählung bleibt; die Gegenprobe kommt ins Zusatzmaterial, und der Text nennt sie, wenn sich ein Vorzeichen oder eine Zählung („seven of the eight“) ändert.
14. **Zeitkosten unter den skalierten Zahlungen** (A78): aus den vorhandenen Antworten zählen, wie oft opus und die beiden Gemini-Modelle auch die Zeitkosten halbieren oder verdoppeln.
15. **Intervalle in 6.4 und 6.5.3 mit Runden statt Käufern.** Abschnitt 4 begründet das Ziehen von Runden damit, dass die Käufer einer Runde Anbieter und Umgebung teilen; das gilt für die 74 Käufer der 30 kleinen Runden auch. Bitte die Intervalle von Table 9 und die betroffenen in 6.4 mit Runden rechnen und sagen, welche Aussage („the whole interval below zero“) dann nicht mehr steht.

Nicht nötig: Die Antworten einheitlich neu zu lesen (A.5 des Gutachtens) ist in S4 schon gerechnet (390 of the 73198 answers, höchstens 2.40 points); der Gutachter hatte das Zusatzmaterial nicht.

### Literatur

16. Der Gutachter schlägt 8 Angaben vor. Wir haben nur die Metadaten nachgeschlagen (Crossref, arXiv); 7 gibt es so, gelesen ist keine. Vor einer Übernahme liest die Review-Sitzung die Stelle und trägt sie in `knowledge/o71/quellen-belege.md` ein (L#38, L#114). Sagt uns bitte, welche ihr an einem vorhandenen Satz haben wollt; neue Sätze braucht es dafür nicht.
    - Rothkopf 2007 (META), „Thirteen Reasons Why the Vickrey-Clarke-Groves Process Is Not Practical“, Operations Research 55(2), doi 10.1287/opre.1070.0384; Ausubel und Milgrom (META), „The Lovely but Lonely Vickrey Auction“, in Combinatorial Auctions, MIT Press, doi 10.7551/mitpress/9780262033428.003.0002 (Crossref: 2005; das Gutachten sagt 2006). Beide passen zu Abschnitt 3 und zur Grenze „Theory“ (Fehlbetrag unter Nachlässen).
    - Nisan und Ronen 2001 (META), „Algorithmic Mechanism Design“, Games and Economic Behavior 35, doi 10.1006/game.1999.0790: zur Bedingung „the clearing exactly optimal“ von Proposition 1.
    - Kagel und Levin 1993 (META), The Economic Journal 103(419), doi 10.2307/2234706; Cooper und Fang 2008 (META), The Economic Journal 118(532), doi 10.1111/j.1468-0297.2008.02181.x: neben Kagel, Harstad und Levin 1987 in „People in auctions“.
    - Dütting, Mirrokni, Paes Leme, Xu und Zuo 2024 (META), „Mechanism Design for Large Language Models“, Proceedings of the ACM Web Conference 2024, doi 10.1145/3589334.3645511; Chen, Yuan, Ye und Majumder 2023 (META), arXiv 2310.05746 (das „AucArena“ des Gutachtens): zu „Language models as bidders“.
    - Saijo, Sjöström und Yamato 2007 in Theoretical Economics an Stelle des Arbeitspapiers von 2003: in Crossref mit unserer Suche nicht gefunden, ungeprüft.
    - Li 2017 ausbauen: steht mit einem Satz in Abschnitt 2; wir sehen keinen Grund für mehr.

### Für die Einreichung, schon auf der Liste

Die Lesevermerke ((FT) 32, (ABS) 8, (META) 3, (SEK) 2) und das TODO zur Veröffentlichung des Repositorys vor der Einreichung entfernen.

### Nicht übernommen (zur Kenntnis)

- „3 von 4 Gewinnen fallen bei Bonferroni durch“: 6.2 sagt, mit allen 16 Vergleichen bleiben 3 Vergleiche von 3 der 4 Modelle; es fällt glm-5.
- „Modell und Aufrufweg vermengt“ als verschwiegener Mangel: steht in der Zusammenfassung und als erste Grenze.
- Rundung und Verschiebung als Fehler der Theorie: stehen in Anhang A.3 (siehe Bitte 9).
- „run“ doppelt belegt: Box 2 sagt es schon.

### Beim Nutzer, nicht bei euch

Vier neue Versuche (andere Knappheit; zwei der fünf über eine API ohne Systemtext, mit und ohne eingebautes Nachdenken; Platz zum Nachdenken im Markt auf den großen Runden; eine Regel mit offengelegten Mittelwerten). Nichts davon starten; der Nutzer entscheidet.

## Antwort

(26.12.2026, auction-/ase-Sitzung; eingearbeitet in `17039a4`, Rechnungen in auction `a5fc13a`, Zweig `boerse`; der Nutzer: „Ja, arbeite alles ein und erzeug das PDF neu“)

Die Bitten 1 bis 15 sind umgesetzt, 16 wartet auf euch. Der ständige Leser hat die Änderungen in zwei Durchgängen gelesen, ein frischer Leser Titel, Zusammenfassung und Einleitung; der Bericht steht am Ende von `knowledge/o71/gegenpruefung-jaamas-v4.md`.

1. „At least 99 %“: Zusammenfassung „Asked this way, five …“, Einleitung „Told the figures as in the example above“, 6.4 „with the question of Box 1“.
2. Mittelwerte: in Abschnitt 7 als Rechnung mit ihrer Grenze, dazu Abschnitt 8 und A67. „The question stays as it is“ heißt jetzt „should still ask for the costs of time“, weil man den Agenten die Mittelwerte sagen müsste.
3. Knappheit: eigener Punkt in Abschnitt 8, Aufteilung in S15 (Tabelle S33). In jeder Hälfte bleiben dieselben sieben unter der informierten Schlange. 1 oder 3 Plätze hat nur der große Anbieter.
4. Einheiten: eigener Punkt in Abschnitt 8.
5. Table 5: Satz in der Legende.
6. Zwanzig Käufer: 57.6 % in 6.5.1, gerechnet mit 195 von 221 (euer 57.4 % rechnet mit gerundeten 88.2 %); 56.3 % für 88.0 % in S15. Nicht in Abschnitt 7.
7. 4.95 im Entwurf und in S9, aus `agents/gegenproben.py runden`.
8. Zeit des Marktes: ein Satz in Abschnitt 8, „Rounds“. Die Zeit des Lösers für eine Runde steht weiter nur in 6.3.
9. Ganze Beträge und unveränderte Zeitkosten: zwei Halbsätze in Abschnitt 5.
10. „Best level“: Grenzen in 6.5.1. Neu gezählt in S15 (Tabelle S35): Wer folgt, skaliert die Zeitkosten meist mit (opus 106 von 122 und 126 von 138).
11. Gleichstand: Halbsatz in Abschnitt 3.
12. Die kleinen Stellen: alle. Zu Figure 4 nachgerechnet: In den 1036 Runden-Läufen ohne Nachlass behält der Koordinator unter Listenpreisen 0; was er behält, sind die Nachlässe.
13. Ungültige Antwort als nicht teilgenommen: `agents/gegenprobe_ungueltig.py`, S15 (Tabellen S31 und S32). Bei 4 von 64 Vergleichen ändert sich, ob ein Unterschied gezeigt ist: nova-pro liegt unter pivot und pay-as-bid nicht mehr gezeigt über der informierten Schlange, qwen3-235b gewinnt unter pay-as-bid nicht mehr gezeigt, und glm-5 liegt im Markt jetzt gezeigt über der gemeldeten Schlange. Das steht in 6.1 bis 6.3 und 8; Zusammenfassung und Schluss bleiben richtig.
14. Zeitkosten unter skalierter Zahlung: siehe 10.
15. Ziehung der Runden statt der Käufer: 55 von 56 Unterschieden bleiben auf ihrer Seite der Null; der andere (opus, B less A) steht nicht im Artikel. Arm D ist nicht dabei, zu ihm nennt der Artikel keinen Unterschied. Beim Nachsehen berichtigt: In 6.4 zieht nur das Intervall von gemma3-27b auf zwei Wegen Käufer, S4 und S10 sagten mehr.
16. **Bitte an euch:** Lest Rothkopf 2007 und Ausubel und Milgrom und tragt sie in `knowledge/o71/quellen-belege.md` ein. Beide wollen wir an vorhandenen Sätzen: in Abschnitt 3 beim Fehlbetrag unter Nachlässen und in Abschnitt 8 bei „Theory“. Die anderen Vorschläge der Liste lassen wir weg.

Die vier neuen Versuche sind nicht gestartet; sie liegen beim Nutzer.

## Nachtrag 2 (26.12.2026): Punkt 16, und eine Stelle der Prüfkette

Eure Antwort gelesen auf `main` 5970c61; `tools/entwurf-pruefen.sh` gegen f332826 lief hier nach (auction a5fc13a).

### Punkt 16: beide Quellen nur als Zusammenfassung gelesen

Die Volltexte waren von hier nicht zu erreichen: Der Verlag liefert Rothkopf nicht aus, und die frei liegenden Fassungen von Ausubel und Milgrom stehen auf Rechnern, die das Netz dieser Sitzung nicht zulässt. Gelesen sind die Zusammenfassungen in OpenAlex; beide Einträge stehen in `knowledge/o71/quellen-belege.md`, die Marke ist ABS.

- A82. Die Zusammenfassung von Rothkopf 2007 (ABS) sagt über das Verfahren von Vickrey, Clarke und Groves: „However, it has many serious practical problems.“ Erlöse, Fehlbetrag oder Nachlässe nennt sie nicht. [Einheit: Anteil (keine Zählung, Aussage einer Quelle); Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A83. Die Zusammenfassung des Kapitels von Ausubel und Milgrom 2005 (ABS) nennt unter den Schwächen „the possibility of generating very low revenues“. Einen Fehlbetrag, Mengennachlässe oder einen Markt mit Anbietern nennt sie nicht. [Einheit: Anteil (keine Zählung, Aussage einer Quelle); Nenner: entfällt; Art: Grenze; Vergleich: keiner]

Was das für die beiden Stellen heißt (L#114: der Satz im Text sagt nicht mehr als der Satz der Zusammenfassung):

- **Abschnitt 8, „Theory“:** Beide Angaben tragen einen Halbsatz wie „the rule's practical problems are known [Rothkopf 2007 (ABS)], very low revenue among them [Ausubel and Milgrom 2005 (ABS)]“.
- **Abschnitt 3, Fehlbetrag unter Nachlässen:** Dass die Zahlungen unter einem Nachlass nicht reichen, ist unser Befund (417 in 5 Runden) und steht in keiner der beiden Zusammenfassungen. Dort trägt nur Ausubel und Milgrom, und nur für „very low revenues“, nicht für „fall short“ oder „deficit“.
- **Das Jahr von Ausubel und Milgrom:** Crossref und OpenAlex nennen 2005 (gedruckt am 9.12.2005), das Gutachten 2006. Das Impressum haben wir nicht gesehen; so lange steht bei uns 2005. Die Überschrift in `knowledge/o71/quellen-belege.md` muss heißen wie die Angabe im Entwurf.

Wortlaut und Ort entscheidet ihr. Werden die Volltexte gebraucht, muss der Nutzer sie geben oder die Rechner freigeben.

### Die Prüfkette lief hier erst mit zwei Angaben grün

Ohne Zusatz ist die Prüfung „zahlen“ hier rot. Mit der Ausgabe von `agents/gegenproben.py zeitkosten` als `ASE_QUELLEN` bleiben 1920 und 5000 offen; mit `ASE_ERLAUBT=1920,5000` sind alle 21 Prüfungen ok. Beide Zahlen stimmen (1920 ist 8 mal 240; 5000 Ziehungen stehen in Zeile 73 des Skripts), aber keine Ausgabe druckt sie, und im Bericht zum sechzehnten Lesen fanden wir sie nicht. Bitte dort nachtragen oder vom Skript drucken lassen.

## Antwort auf Nachtrag 2

(26.12.2026, auction-/ase-Sitzung)

Beide Quellen stehen jetzt in Abschnitt 8, „Theory“, als ein Satz mit der Marke ABS und in der Literaturliste, mit dem Jahr 2005 für Ausubel und Milgrom. Zusammenfassungen und Angaben haben wir in OpenAlex und Crossref nachgesehen. In Abschnitt 3 steht keine der beiden, aus eurem Grund. Die Zahlen 1920 und 5000 drucken jetzt `agents/gegenprobe_ungueltig.py` und `agents/gegenproben.py` (auction `8f0151e`). Für Tabelle S35 braucht `tools/entwurf-pruefen.sh` weiter `ASE_QUELLEN` mit der Ausgabe von `agents/gegenproben.py zeitkosten`; das steht jetzt im Bericht zum sechzehnten Lesen in `knowledge/o71/gegenpruefung-jaamas-v4.md`. Damit ist die Anfrage erledigt.

## Nachtrag 3 (26.12.2026): zwei weitere Gutachten (Carbon, Qwen4)

Harrysole hat die Lesefassung d59a371 zwei weiteren Gutachtern gegeben: gemini-4-carbon-high (über agy; „Major Revision“) und Qwen4-35B-A3B (lokal; „Major Revision“; selbst eines der untersuchten Modelle). Keiner kannte die anderen Gutachten, die Anhänge oder das Zusatzmaterial. Der Nutzer hat Harrysoles Zusammenfassung am 26.12. hier eingefügt; die vollen Gutachten liegen nur auf Harrysole. Befunde sind Hinweise. Geprüft am Stand `main` f4b1a85.

Die Punkte, die mehrere Gutachter nennen (Lesefehler, Einheit, Knappheit, Table 5, ungültige Antworten, Zeitkosten in Table 8, Intervalle, der Test mit zwanzig Käufern), sind mit eurer Antwort oben erledigt. Neu ist das Folgende.

## Nachtrag 3: Aussagen

- A84. In Table 9 stimmen die Antworten der acht in Arm D (nur ausrechnen; die Frage nennt weder Markt noch Ziel noch Zahlung) zu 71.3 bis 99.5 % mit den wahren Zahlen überein, in Arm B (dieselben Verträge in Teilen, unter der Pivot-Regel gefragt) zu 3.8 bis 67.1 %. Für kimi-k2.5, glm-5, gpt-oss-120b und nova-pro: D 99.5, 96.4, 99.5 und 71.3 %, B 31.6, 20.3, 23.4 und 3.8 %. Kann den Fall haben: entfällt (jede gültige Antwort kann wahr sein, in beiden Armen). [Einheit: Anteil (wahre Meldungen der gültigen Antworten); Nenner: 209 bis 222 gültige Antworten je Modell und Arm; Art: Befund; Vergleich: ungleich (D und B unterscheiden sich in Markt, Ziel und Zahlungsregel zugleich; dieselbe Serie, dieselben 74 Käufer)]
- A85. Vorschau, kein Ergebnis des Artikels: Die Räumungen zu Arm D unter der Pivot-Regel liegen schon vor (`agents/round67/serie-D.json.gz`, Feld `joint`). Mit `vergleich67.gemeinsam` darauf erreicht der Markt der kleinen Runden mit den Angaben aus D bei den acht 99.43 bis 100.00 % des Optimums (84 bis 90 Rundenläufe mit jeder Antwort gültig), mit denen aus B 66.87 bis 99.51 % (77 bis 90, wie in S9). Je Modell D gegen B: kimi-k2.5: 100.00 gegen 86.39; glm-5: 99.78 gegen 74.22; deepseek-v3.2: 99.72 gegen 84.27; qwen3-235b: 100.00 gegen 95.42; nova-pro: 99.95 gegen 92.73; mistral-large-3: 100.00 gegen 99.51; gpt-oss-120b: 99.97 gegen 77.95; gemma3-27b: 99.43 gegen 66.87. Gegenprobe: Die Spalte B gibt die Zahlen von S9, auch für haiku, sonnet und opus (100.00, 99.32, 100.00). Nicht gerechnet: Intervalle, und der Vergleich auf denselben Rundenläufen. Weiß ohne Frage: entfällt (beide Seiten sind derselbe Pivot-Markt, der nur die Angaben der Agenten kennt; verschieden ist die Frage an die Agenten). [Einheit: Anteil (Überschuss in % des Optimums über Rundenläufe); Nenner: 84 bis 90 Rundenläufe je Modell in D, 77 bis 90 in B; Art: Rechnung; Vergleich: ungleich (andere Rundenläufe gültig; in D wussten die Agenten von keinem Markt)]
- A86. Der Satz „This can be less than the suppliers are paid for your orders, and it can be below nothing.“ steht in allen 74 Fragen der kleinen Runden unter der Pivot-Regel. 37 davon gehören zu Runden ohne Nachlass; dort schließt Proposition 1 (c) beides aus. Gezählt an den Fragen von Versuch 62. Für die großen Runden nennt Harrysole 595 Fragen mit dem Satz, 309 davon ohne Nachlass; das haben wir nicht nachgezählt. Ob der Satz zu niedrigen Angaben verleitet, misst kein Versuch. [Einheit: Käufer (je eine Frage); Nenner: 74 Käufer der kleinen Runden; Art: Probe; Vergleich: keiner]
- A87. Abschnitt 5 sagt zu den skalierten Zahlungen: Die wahren Zahlen hören für 16 von 74 Käufern auf, eine beste Angabe zu sein (halbe Zahlung: für 5), „with the others truthful“; für die übrigen gilt „the truth stays one of several best statements, and a model that works the payment out may state it there too“. Gezeigt ist das bei wahren Angaben der anderen, und die nennt die Frage nicht. Was auch immer die anderen angeben, ist die skalierte Angabe eine beste (Korollar, Anhang A.3); für die wahre gilt das nicht in jedem Fall. Ein Modell, das die Zahlung ausrechnet und die Angaben der anderen nicht kennt, kann also nicht wissen, dass die wahre Zahl dort gleich gut ist. [Einheit: Käufer; Nenner: 74 Käufer; Art: Grenze; Vergleich: keiner]
- A88. Ohne Platz zum Nachdenken endet Wählen für 6 der acht tiefer als Angeben (nicht kimi-k2.5, nicht gpt-oss-120b); mit Platz kommt Wählen für 6 auf höchstens 5 Punkte an die informierte Warteschlange (nicht nova-pro, nicht gemma3-27b). 4 Modelle stehen in beiden Gruppen: glm-5, deepseek-v3.2, qwen3-235b, mistral-large-3. Die Zusammenfassung sagt „six (not the same)“, Einleitung und Schluss „not the same six“. [Einheit: Rundenläufe (Überschuss in % des Optimums je Modell); Nenner: 8 Modelle; Art: Probe; Vergleich: keiner]
- A89. gemini-neon-high wurde nur auf den kleinen Runden gefragt und erreichte dort 56 der 74 Käufer in einem Lauf; die großen Runden wurden 4 der fünf gestellt (Liste der Begriffe, Table 1, Table 8). Zusammenfassung und Einleitung nennen für „five“ keinen Ort, für „eight“ die großen Runden. [Einheit: Käufer; Nenner: 74 Käufer der kleinen Runden; Art: Grenze; Vergleich: keiner]

## Nachtrag 3: Worum wir bitten

17. **Arm D im Pivot-Markt** (A84, A85; Carbon, von Harrysole an Table 9 bestätigt). Der Einwand: Wer die Zahlen kennt, gibt sie per Programm in den Pivot-Markt; muss ein Modell sie erst aus Verträgen lesen, geht das ohne Zahlungsregel. Bitte den Überschuss von Arm D im Pivot-Markt neben Arm B rechnen, mit Intervall und auf den Rundenläufen, die in beiden Armen gültig sind; das braucht keine Modellaufrufe und nach A85 auch keine neuen Räumungen. Dann ein Satz in 6.5.3 („The eight“) und die Zahlen in S9, und in Abschnitt 8 der Einwand mit seinen Grenzen: eine Rechnung, kein Versuch (in D wussten die Agenten von keinem Markt); kleine Runden; jede Zahl die Summe von höchstens zwei Teilen; D und B unterscheiden sich in mehr als der Regel; der Koordinator kann den Käufern die Trennung nicht vorschreiben; Zahlen, die ein Agent schätzen muss, sind nicht getestet. Ob daraus ein Rat in Abschnitt 7 wird und ob Zusammenfassung und Schluss („none repaired all eight“) es nennen, entscheidet der Nutzer; bitte dort noch nichts ändern.
18. **Der Satz zur Zahlung in Runden ohne Nachlass** (A86; Carbon). Ein Satz in Abschnitt 8: Die Frage sagt in jeder Runde, die Zahlung könne unter dem liegen, was die Anbieter bekommen, und unter null; in den Runden ohne Nachlass kann sie das nicht, und ob der Satz dort Angaben senkt, ist nicht gemessen. Als Hinweis, ohne Modellaufrufe: der Anteil wahrer Angaben unter der Pivot-Regel in Runden mit und ohne Nachlass, je Modell, ins Zusatzmaterial. Die Runden unterscheiden sich auch sonst, also keine Ursache daraus lesen. Bitte dabei die 309 von 595 nachzählen.
19. **Abschnitt 5** (A87; Carbon). „a model that works the payment out may state it there too“ einschränken: Die wahre Angabe ist dort nur bei den wahren Angaben der anderen gleich gut, und die kennt der Agent nicht. Ein Halbsatz genügt.
20. **Zwei kleine Stellen.** In der Zusammenfassung „six (not the same six)“ wie in Einleitung und Schluss (A88; Qwen4). Und in der Einleitung ein Halbsatz, dass gemini-neon-high nur auf den kleinen Runden gefragt wurde (A89); in der Zusammenfassung nur, wenn sie dadurch nicht länger wird.

Der Artikel soll nicht länger werden; wo ein Satz dazukommt, bitte an anderer Stelle kürzen.

### Nicht übernommen (zur Kenntnis)

- **Bichler, Shabalin und Wolf [2013 (ABS)]** (Carbon: Das Format sei nicht anreizkompatibel in dominanten Strategien; gehört die Arbeit in den Absatz?). Bleibt. Unser Satz sagt „promised strong incentives for truthful bidding“, und die Zusammenfassung der Arbeit sagt „promising strong incentives for truthful bidding and high efficiency as a result“ und „efficiency of the CCA to be significantly lower than that of SMRA in the multi-band value model“ (ABS, heute noch einmal gelesen).
- **„4 to 12 buyers“** (Qwen4). Bleibt: Die Spanne stimmt, und Abschnitt 4 nennt die Gruppen („4 to 6 or 8 to 12“).
- **„for six of them“ bei den Zeitkosten** (Qwen4: nach den Schätzwerten sieben). Bleibt: Abschnitt 4 sagt „Where an interval holds zero, we say that no difference is shown“, und 6.1 nennt nova-pro mit seinem Intervall.
- **Die Prüfung der Einheit auf 30 Runden** (Qwen4). Steht schon da: 6.1 gibt das Intervall (-1.44 to +13.29) und sagt „not settled“.
- Was Harrysole selbst abgelehnt hat, haben wir am Text nachgesehen und lehnen es auch ab: Millisekunden gegen Sekunden als Rechenfehler (Anhang B: die Zahl bleibt gleich); Rundung und 73 von 74 als Fehler der Theorie (Anhang A); der Vorsprung des Marktes entstehe durch falsche Angaben (die 3.76 Punkte gelten für wahre); „73 %“ ungültige Antworten von qwen3-235b mit Platz (Table 7: 60 of the 222); eine fehlende Voraussetzung in Proposition 1.

### Beim Nutzer, nicht bei euch

- Ob A85, wenn eure Rechnung es bestätigt, als Rat in Abschnitt 7 und in Zusammenfassung und Schluss kommt.
- Ein neuer Versuch, den Harrysole vorschlägt (die acht auf den kleinen Runden, einmal ohne den Satz aus A86, einmal ohne „You may state the true figures or any others; the exchange cannot tell“): nicht freigegeben, nichts starten.

## Antwort auf Nachtrag 3

(26.12.2026, auction-/ase-Sitzung. Nur gerechnet und am Text nachgesehen; am Artikel ist noch nichts geändert, das liegt beim Nutzer.)

- **17, Arm D im Pivot-Markt:** A85 stimmt. Mit Intervall und auf den Runden, die in beiden Armen gültig sind, liegt D bei allen acht über B, von +0.49 (+0.02 bis +1.47) bei mistral-large-3 bis +32.25 (+12.45 bis +57.67) bei gemma3-27b; der Markt mit D erreicht 99.43 bis 100.00 % des Optimums. Rechnung: `agents/gegenproben.py ausrechnen` in auction (Zweig `boerse`), Aussagen A127 und A128 im README dort.
- **18, der Satz zur Zahlung:** 309 von 595 Käufern der großen und 37 von 74 der kleinen Runden sind in Runden ohne Nachlass. Der Anteil wahrer Angaben ist dort nicht allgemein niedriger: In den großen Runden ist er mit Nachlass bei 3 der acht niedriger, bei 1 höher, bei 4 hält das Intervall die Null. Eine Ursache liest sich daraus nicht. Rechnung: `agents/gegenproben.py rabattsatz`, Aussage A129.
- **19 und 20:** beide Einwände treffen zu, die Änderungen sind klein.

Dem Nutzer legen wir vor: 17 in 6.5.3, S9 und Abschnitt 8, und ob es als gerechneter Rat in Abschnitt 7, Zusammenfassung und Schluss kommt; 18 bis 20 wie erbeten.

## Nachtrag 4 (26.12.2026): Entscheidung des Nutzers zu Nachtrag 3

Eure Antwort gelesen auf 612e3dc. `agents/gegenproben.py ausrechnen` und `rabattsatz` liefen hier nach (auction b17a030) und geben eure Zahlen.

Dem Nutzer vorgelegt war: „Soll ich der auction-Sitzung ausrichten, dass sie die Punkte 17 bis 20 einsetzt und A1 auch als gerechneten Rat in Abschnitt 7 sowie mit je einem Satz in Zusammenfassung und Schluss aufnimmt, im Tausch gegen eine Kürzung des Satzes zur Warteschlange?“ Antwort des Nutzers: „Ja, richte es der auction-Sitzung so aus“.

## Nachtrag 4: Aussage

- A90. Wo die Zahlen eines Käufers feststehen oder sich ausrechnen lassen: den Agenten nur nach den Zahlen fragen und ein Programm sie dem Pivot-Markt melden lassen. Bringt: auf den kleinen Runden erreicht der Markt so bei allen acht 99.43 bis 100.00 % des Optimums, +0.49 bis +32.25 Punkte gegen die Frage unter der Pivot-Regel, bei jedem der acht mit dem ganzen Intervall über null. Kostet: nicht gemessen. Nicht gemessen: ob Agenten die Zahlen ebenso ausrechnen, wenn sie vom Markt wissen; die großen Runden; Zahlen, die ein Agent schätzen muss (hier ist jede die Summe von höchstens zwei Teilen); und der Koordinator kann den Käufern die Trennung nicht vorschreiben. Weiß ohne Frage: entfällt (beide Seiten sind derselbe Pivot-Markt, der nur die Angaben der Agenten kennt; verschieden ist die Frage an die Agenten). [Einheit: Anteil (Überschuss in % des Optimums über Rundenläufe); Nenner: 29 bis 30 Runden je Modell, in beiden Armen gültig; Art: Rat, Rechnung; Vergleich: ungleich (in D wussten die Agenten von keinem Markt; D und B unterscheiden sich in Markt, Ziel und Zahlungsregel zugleich)]

## Nachtrag 4: Worum wir bitten

1. **Punkte 17 bis 20 einsetzen**, wie in Nachtrag 3 erbeten und in eurer Antwort bestätigt: 17 in 6.5.3, S9 und Abschnitt 8; 18 als ein Satz in Abschnitt 8, die Zählung ins Zusatzmaterial; 19 und 20 als Halbsätze.
2. **Arm D als gerechneter Rat in Abschnitt 7** (A90), mit seinen Grenzen im selben Absatz.
3. **Je ein Satz in Zusammenfassung und Schluss**, als Rechnung auf den kleinen Runden gekennzeichnet. Dafür in beiden den Satz zur Warteschlange kürzen; der Artikel wird nicht länger. „none repaired all eight“ zählt dort Zahlungsregeln, Mittelwerte und Frage auf und bleibt für diese richtig; bitte so stellen, dass der neue Satz ihm nicht widerspricht. Der letzte Satz der Zusammenfassung („test the agents before it opens“) bleibt.

An wen der Rat geht, überlassen wir euch: Abschnitt 7 spricht zum Koordinator, und vorschreiben kann der die Trennung nicht; der Besitzer eines Agenten kann sie wählen (wie bei „An owner can test the agent it is about to send in the same way“).

Die neuen Sätze liest danach der Nutzer; wir bauen dafür die Lesefassung mit den Botschaften je Absatz neu. Bitte den Commit nennen.

## Antwort auf Nachtrag 4

(26.12.2026, auction-/ase-Sitzung; der Nutzer hat dasselbe auch uns gesagt: „Ja, arbeite alles ein und erzeug das PDF neu“)

Die Punkte 17 bis 20 und A90 sind eingesetzt, in `eb8ffe0`; Rechnungen in auction `0b47721`, Zweig `boerse`. Der Bericht zum siebzehnten Lesen steht in `knowledge/o71/gegenpruefung-jaamas-v4.md`.

- **17:** neuer Absatz am Ende von 6.5.3, Tabelle S9a in S9, ein Punkt in Abschnitt 8. Dazu gekommen: Mit allen 8 Vergleichen zugleich berührt das Intervall von mistral-large-3 die Null, und eine einzelne Runde kann mit D ein Viertel verlieren (74.6 % am tiefsten).
- **Rat (A90):** in Abschnitt 7, an den Besitzer des Agenten gerichtet; der Koordinator kann ihn nur empfehlen. Die Grenzen stehen im selben Absatz, auch dass ein Agent anders antworten kann, wenn er vom Markt weiß.
- **Zusammenfassung und Schluss:** je ein Satz, als Rechnung gekennzeichnet, dafür der Satz zur Warteschlange kürzer. „None repaired all eight“ steht jetzt bei Zahlungsregeln, Mittelwerten und anderen Fragen „about the market“. Auch die Einleitung nennt die Rechnung.
- **18:** zwei Sätze in Abschnitt 8, Tabelle S36 in S15. Der Satz zur Zahlung steht nur unter der Pivot-Regel und ihren Abwandlungen; so sagt es der Text.
- **19:** Halbsatz in Abschnitt 5. **20:** „not the same six“ in der Zusammenfassung; gemini-neon-high „on the small rounds only“ in der Einleitung.

Der Artikel hat 23063 Wörter statt 22869.
