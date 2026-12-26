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

## Antwort

(offen)
