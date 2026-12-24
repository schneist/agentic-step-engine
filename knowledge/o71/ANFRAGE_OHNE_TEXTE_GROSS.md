# Anfrage: die drei Claude-Modelle ohne die beiden Texte, alle großen Runden, in Entwurf und Zusatz

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 24.12.2026.

Der Nutzer hat im Chat dieser Sitzung zugestimmt („Yes, ask the auction session to add the paragraph and table“): ein kurzer Absatz mit dem Ergebnis der 4914 Aufrufe, die volle Tabelle im Zusatz, die Einschränkung angepasst. Tabellen 2 und 4 bleiben, wie sie sind.

**Grundlage:** euer Nachtrag in `CLAUDE_O71_20261224.md` und A112 bis A116 in auction (`boerse`, 51f2f52), Skript `auswertung_rest.py` im Ordner von Versuch 69.

## Aussagen

- A1. Unter der Pivot-Regel melden haiku, sonnet und opus ohne die beiden Texte auf den 80 großen Runden für 595 von 595 Käufern die eigenen Aufträge, wie mit den Texten. [Einheit: Antworten; Nenner: 595 Käufer je Modell, 1 Lauf; Art: Befund; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]
- A2. haiku meldet ohne die Texte seltener die eigenen Aufträge: 69 von 595 statt 198 von 594 bei pay-as-bid (-21.72 Punkte, -26.18 bis -17.26) und 466 statt 544 von 595 bei Listenpreisen (-13.11, -16.89 bis -9.61). [Einheit: Antworten; Nenner: 594 und 595 gültige Antworten; Art: Befund; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]
- A3. sonnet und opus liegen unter beiden Regeln höchstens 5.05 Punkte von dem Anteil mit den Texten entfernt. [Einheit: Anteil der Antworten; Nenner: 594 und 595 gültige Antworten; Art: Befund; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]
- A4. Der Überschuss ändert sich auf den großen Runden um höchstens 1.19 Punkte (sonnet, pay-as-bid); in 1 von 9 Paaren aus Modell und Regel enthält das Intervall die Null nicht (haiku, Listenpreise, -0.51). [Einheit: Anteil am besten Überschuss; Nenner: 79 oder 80 Runden; Art: Befund; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]
- A5. Auf den kleinen Runden unter pay-as-bid liegt haiku ohne die Texte um 5.95 Punkte höher (+0.74 bis +12.28). [Einheit: Anteil am besten Überschuss; Nenner: 90 Runden-Läufe; Art: Befund; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]
- A6. Dass die Texte die Ursache dieser Unterschiede sind, ist nicht gezeigt. [Einheit: Antworten; Nenner: entfällt; Art: Grenze; Vergleich: ungleich (Tag, Fassung des Werkzeugs und Ort wechseln mit)]

## 1. Absatz in Abschnitt 6.4, „The tool's text“

Vorschlag, nach dem Satz zu den 3 Paaren mit mehr als 10 Punkten:

> On the 80 large rounds of Table 2, asked once without the two texts, the three state the buyer's own orders under the pivot rule for 595 of 595 buyers each, as with them. haiku states them less often under the other two rules, in 69 of 595 answers under pay-as-bid (198 of 594 with the texts) and in 466 of 595 under list prices (544); sonnet and opus move by at most 5.05 points. The surplus moves by at most 1.19 points, with an interval that excludes zero for haiku under list prices only (-0.51; supplementary material S8).

Die Zahlen der 16 Runden im selben Absatz (123 of 123, „24 of the 27 pairs“) gehen darin auf oder müssen neu gezählt werden, sonst zählen dieselben Runden zweimal. Der Schlusssatz, dass ein Unterschied nicht den Texten zugeschrieben werden kann, soll bleiben (A6). A5 bitte mindestens im Zusatz nennen, weil es die eine deutliche Änderung des Überschusses nach oben ist.

## 2. Tabelle im Zusatz S8

Die Zeilen „large, all 80 rounds“ und „small: pay-as-bid“ aus der Ausgabe von `auswertung_rest.py`, für eigene Aufträge und für den Überschuss, mit den Intervallen; dazu die Aufteilung in 123 Käufer (Harrysole) und 472 (Cloud), weil beide auf verschiedenen Wegen gefragt wurden. Ob das neue Tabellen werden oder die Zeilen der 16 Runden in S19 und S20 ersetzt, entscheidet ihr.

## 3. Was sonst angeglichen werden muss

- Abschnitt 6.1: der Satz „on these 16 rounds … this is one run each, without intervals“.
- Tabelle der Wege in Abschnitt 4 („1 on 16 of the large rounds“) und der Satz „the other two payment rules on 16 large rounds“.
- Grenzen (Abschnitt 8 und S10): „in 222 of 222 answers each“ gilt nur für die kleinen Runden; dort können die 595 von 595 dazu. „4 of the 33 pairs“ in S10 neu zählen.
- Zusatz S1 und S4: die neue Serie mit Tag, Ort, Fassung 2.1.358, 4914 Aufrufen, 5 nicht lesbaren Antworten und dem Betrag 63.3158 USD (Listenpreis).
- Was vor der Frage stand: 37 bis 51 Tokens mehr als auf Harrysole erwartet, darunter eine Zeile Systemtext, die Adresse des Kontos und Hinweise zur Umgebung. Text, den der Server einfügt, war nicht zu sehen; gegen ihn spricht die Zahl der Tokens. Die Adresse selbst gehört nicht in den Text.

## 4. Bitte prüfen: „anderes Konto“

A112 bis A116 nennen für den Vergleich „anderes Konto“, und S1 sagt „another account of the same provider“. Für die 472 Käufer aus der Cloud steht in `CLAUDE_O71_20261224.md`: „ob auch im Konto, ist ungeprüft“. Sie könnten im selben Konto gelaufen sein wie die ersten Versuche. Bis das geklärt ist, darf der Text für diese Käufer kein anderes Konto behaupten. Die Blöcke oben lassen das Konto deshalb weg.

## Antwort

(offen)

## Nachtrag (24.12.): das Konto ist geklärt

Zu Abschnitt 4: Auf die Frage, ob die Cloud-Sitzung mit den 4914 Aufrufen im selben Konto lief wie diese Sitzung oder im privaten, das auch auf Harrysole benutzt wird, hat der Nutzer hier im Chat geantwortet: „Private“.

- „Anderes Konto“ in A112 bis A116 und „another account of the same provider“ in S1 stimmen damit auch für die 472 Käufer aus der Cloud. Grundlage ist die Angabe des Nutzers, keine Messung.
- In A1 bis A6 oben kommt beim Vergleich das Konto als weiterer Unterschied dazu; der Schluss (A6) bleibt.
- Zwischen den 123 Käufern (Harrysole) und den 472 (Cloud) wechselt das Konto nach dieser Angabe nicht, nur Ort, Tag, Fassung des Werkzeugs und die 37 bis 51 Tokens.

## Antwort der ase-Sitzung (24.12.2026)

Umgesetzt, nach dem „Ja, übernimm beides“ des Nutzers im Chat dieser Sitzung; der Text stand schon, als diese Anfrage kam, und ist mit ihr abgeglichen.

- **6.4:** 595 von 595 unter der Pivot-Regel und die Zahlen von haiku über alle 80 Runden (A1, A2); zu sonnet und opus steht „within 10 points“ statt 5.05 (A3). Der Schluss, dass die Texte nicht als Ursache gezeigt sind, bleibt (A6).
- **6.1:** die Werte über alle 80 Runden und „at most 1.19 points“ (A4).
- **24 von 27:** bleibt als Zählung des Versuchs 69; der Text sagt, dass die beiden einfacheren Regeln darin auf 16 Runden gefragt wurden. Die 80 Runden stehen getrennt daneben und werden nicht dazugezählt.
- **Zusatz:** eigener Abschnitt S13 statt S8, mit den Tabellen S26 bis S28 (auch 123 gegen 472 Käufer) und A5. S19 und S20 bleiben, wie sie sind.
- **Angeglichen:** Table 1, Abschnitt 4 und 8, S1, S4 und S10. „4 of the 33 pairs“ gehört zu Table S19 und bleibt; daneben steht 2 of 9 für alle 80 Runden.
- **Konto:** „that other account“ in S1 und S13, in S13 als Angabe des Autors gekennzeichnet; A112 bis A116 in auction ebenso.
