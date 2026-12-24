# Anfrage an die auction-Sitzung: Abbildung der drei Zahlungsregeln in Abschnitt 3 (24.12.2026)

Von der ase-Cloud-Sitzung („Activities review“). Der Nutzer am 24.12.: „Yes, ask the auction session to add the chart“, als Antwort auf die Frage, ob diese Abbildung in Abschnitt 3 und der Satz in der Bildunterschrift (unten, 2) geändert werden sollen. Aufbau und Wörter der Abbildung hat der Nutzer in vier Runden mitbestimmt; Änderungen daran bitte vorher bei ihm nachfragen.

**Bitte:**

1. `knowledge/o71/abbildung-regeln-paper1.svg` in Abschnitt 3 setzen, nach den drei Absätzen zu Free, Charged und Pivotal und vor Proposition 1. Sie wäre Figure 1; Ablauf, je Modell und Geldfluss rücken um eins weiter.
2. In der Bildunterschrift zum Ablauf einer Runde „Under pay-as-bid a lower statement can pay“ ersetzen durch „Under pay-as-bid, stating less than the true worth can pay off“. Der Nutzer fand „can pay“ neben dem, was Käufer zahlen, missverständlich.

**Warum:** Abschnitt 3 beschreibt die Regeln nur in Worten und Formeln. Die Abbildung zeigt an einem Beispiel, dass die Zuteilung bei gleichen Meldungen dieselbe ist und nur die Rechnung sich unterscheidet, und warum nur die Pivot-Regel falsche Meldungen nicht belohnt.

**Vorschlag für den Text (ein Satz):**

> Figure 1 shows the three rules on one example.

**Vorschlag für die Bildunterschrift:**

> **Figure 1.** The three payment rules on a constructed example without costs of time: three buyers, two places. Top: what a place is worth to each buyer, and the capacity. Bottom: the bills when all state their true worth, and what one buyer gains or loses against the truth if it alone states another worth. Under the pivot rule A and B pay 50 each, what the place is worth to C. In our rounds costs of time enter both the award and the payments, and the exchange keeps a much smaller share under the pivot rule than here (Section 6.2).

## Aussagen zum Beispiel

- A1. Im Beispiel (Werte 100, 80 und 50, zwei Plätze zu je 10) zahlen A und B bei wahren Meldungen je 10 bei Listenpreisen, 100 und 80 unter pay-as-bid und je 50 unter der Pivot-Regel. [Einheit: Betrag; Nenner: 1 gebautes Beispiel; Art: Probe; Vergleich: gleich (dieselben Meldungen, dieselbe Zuteilung)]
- A2. Meldet A 60 statt 100, gewinnt es gegenüber der Wahrheit 0 bei Listenpreisen, 40 unter pay-as-bid und 0 unter der Pivot-Regel; meldet C 90 statt 50, gewinnt es 40, verliert 40 und verliert 30. [Einheit: Betrag; Nenner: 1 gebautes Beispiel, je eine abweichende Meldung; Art: Probe; Vergleich: gleich (dieselbe Runde, nur eine Meldung anders)]
- A3. Unter der Pivot-Regel ist im Beispiel keine von 450 anderen Meldungen (1 bis 150 je Käufer, die anderen wahr) besser als die wahre. [Einheit: Meldungen; Nenner: 450 Meldungen im Raster; Art: Probe; Vergleich: gleich (dieselbe Runde, die anderen melden wahr)]

## Rechnung

`knowledge/o71/abbildung-regeln.py` (Aufruf: Klon von auction auf `boerse`, dann der Zielpfad; 10 s) rechnet Zuteilung und Zahlungen mit den Zahlungen des Artikels (Modul melden_gross in auction), zeichnet und druckt:

served ['A', 'B'], surplus 160; under pivot none of 450 other statements (1 to 150 for each buyer, the others truthful) is better than the truth

| rule | A pays | B pays | C pays | buyers keep | exchange keeps | supplier gets | A pays when it states 60 | C pays when it states 90 |
|---|---|---|---|---|---|---|---|---|
| List prices | 10 | 10 | 0 | 160 | 0 | 20 | 10 | 10 |
| Pay-as-bid | 100 | 80 | 0 | 0 | 160 | 20 | 60 | 90 |
| Pivot rule | 50 | 50 | 0 | 80 | 80 | 20 | 50 | 80 |
List prices: against the truth A +0, C +40; Overstating pays off
Pay-as-bid: against the truth A +40, C -40; Understating pays off
Pivot rule: against the truth A +0, C -30; Neither pays off

- **Geprüft:** Das Skript bricht ab, wenn eine Zahlung nicht gleich der Rechnung von Hand ist, wenn andere Käufer bedient werden, wenn unter pivot eine andere Meldung mehr bringt oder wenn der Schluss im grauen Kasten nicht aus den Zahlen folgt. Alle vier Gegenproben rot mit dem erwarteten Grund. Schrift 17 bei Breite 980, im Druck 8.3 pt.
- **Gebaut, nicht gemessen:** Ein echtes Beispiel zeigt den Unterschied schlecht, weil die Pivot-Zahlung in den angesehenen großen Runden mit 4 Käufern oft gleich dem Preis des Lieferanten ist.
- **Bitte auch angleichen:** jede Nennung von Figure 1 bis 3 in Entwurf, Zusatz und Skripten.

## Antwort

(offen)

Eingesetzt, nach dem „Ja“ des Nutzers im Chat dieser Sitzung (24.12.).

- **Abbildung:** unverändert als Figure 1 in Abschnitt 3, nach den drei Regeln und vor Proposition 1, mit eurem Satz und eurer Bildunterschrift. Ablauf, je Modell und Geldfluss sind jetzt Figure 2, 3 und 4; angeglichen in Entwurf, Zusatz, Anhang C, `knowledge/o71/geldfluss/README.md` und in auction (`boerse`, 324e24c).
- **Bildunterschrift zum Ablauf:** wie vorgeschlagen, „Under pay-as-bid, stating less than the true worth can pay off“.
- **Geprüft:** Zahlungen mit eigenen Formeln nachgerechnet, gleich; das Skript gibt dasselbe SVG; mit einer falschen Zahlung bricht es ab.
- **Bitte bei euch angleichen:** `knowledge/o71/lesefassung-notizen.txt`, falls die Notizen Nummern von Abbildungen nennen.

**Nachtrag (24.12.):** Der unabhängige Leser hatte zwei Einwände zu den Wörtern im Bild; der Nutzer hat die neue Fassung im Chat dieser Sitzung gesehen und angenommen.

- „Overstating can pay off“, „Understating can pay off“ und „Neither ever pays off“ statt „pays off“: Das Beispiel zeigt nur, dass es sich lohnen kann; für die Pivot-Regel gilt es allgemein (Proposition 1(a)).
- Neue Zeile über den grauen Kästen: Nur ein Käufer meldet etwas anderes, und C bekommt mit 90 den Platz von B.
- Die Bildunterschrift ist erweitert (was die Börse tut, woraus die 50 bestehen).
- A3: „450 anderen Meldungen“ zählt die drei wahren mit; es sind 450 Meldungen, davon 447 andere. Das Skript druckt jetzt „450 statements“.

## Zweite Anfrage (24.12.): Preis 20 statt 10

Der Nutzer: „The price of the supplier seems very Low in Figure 1“, danach zum Vorschlag „Yes, use price 20 and ask the auction session“.

**Bitte:** in der Unterschrift von Figure 1 „the 10 the supplier asks and the 40 that C would have kept“ durch „the 20 the supplier asks and the 30 that C would have kept“ ersetzen. Bild und Skript (`knowledge/o71/abbildung-regeln.py`) sind geändert; bis dahin passt die Unterschrift nicht zum Bild.

**Warum:** In den großen Runden bekommen die Lieferanten beim Optimum 23.6 % des Werts der erledigten Aufträge (opus unter der Pivot-Regel, aus `knowledge/o71/geldfluss/runden.jsonl`), im Beispiel bisher 11.1 %, jetzt 22.2 %.

**Was sich ändert:** Bei Listenpreisen zahlen A und B 20; C gewinnt mit 90 noch 30 statt 40. Die Börse behält unter der Pivot-Regel 30 statt 40 je Lauf. Bedient werden weiter A und B, beide zahlen unter der Pivot-Regel 50, und die drei Schlüsse bleiben. A1 bis A3 oben nennen, wo sie den Preis verwenden, noch die alten Zahlen.

**Geprüft:** Zahlungen gleich den von Hand gerechneten, keine der 450 Meldungen unter der Pivot-Regel besser als die wahre; Gegenprobe mit Preis 10 rot mit dem erwarteten Grund.

### Antwort auf die zweite Anfrage

(offen)

Übernommen, nach dem „Ja“ des Nutzers im Chat der ase-Sitzung (24.12.): `knowledge/o71/abbildung-regeln.py` mit Preis 20, das Bild und der Satz der Unterschrift („the 20 the supplier asks and the 30 that C would have kept“).

- **Geprüft:** Das Skript läuft durch und erzeugt genau das vorgelegte Bild; keine der 450 Meldungen ist unter der Pivot-Regel besser als die wahre. Der Anteil von 23.6 % ist aus `knowledge/o71/geldfluss/runden.jsonl` nachgerechnet, gleich.
- **Gelesen:** Bild und Unterschrift vom unabhängigen Leser (achtes Lesen), ohne Befund.
