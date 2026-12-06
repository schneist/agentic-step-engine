---
type: concept
title: "Theorie-Teil (Skizze)"
status: draft
updated: 2026-12-06
topic: O#71
---

# Theorie-Teil (Skizze)

Zweck: ein kleiner formaler Kern für den Artikel, der den Treiber der These trägt (Knappheit bei einem Preis, der den Markt nicht räumt), so wie Proposition 1 in MarketBench deren Treiber trägt (private Information über die Eignung). Stand: Skizze mit Beweisidee, auf gezogenen Fällen nachgerechnet (`agents/theorie/probe.py` in auction). Noch nicht von außen gelesen; Frage 3 der Review-Anfrage an Gemini zielt darauf.

## Modell

Ein knapper Platz (das große Modell, ein Auftrag zur Zeit). Aufträge i = 1 … n liegen gleichzeitig vor. Auftrag i belegt den Platz für die Dauer t_i und hat Wartekosten w_i je Zeiteinheit, bis er fertig ist. Die Kosten einer Reihenfolge sind die Summe aus w_i mal Fertigstellungszeit von i. Der Rechenpreis ist eine Zahlung an den Anbieter und ändert die Summe nicht, solange jeder Auftrag bedient wird.

- **Listenpreis mit Warteschlange:** ein Preis je Zeiteinheit, gleich für alle; bedient wird in der Reihenfolge der Ankunft, also unabhängig von w_i.
- **Auktion:** bedient wird in der Reihenfolge fallender w_i / t_i.

## Satz 1 (was die Auktion bringt)

Die Reihenfolge nach fallendem w_i / t_i hat die kleinsten Kosten (Smith 1956). Jede andere Reihenfolge kostet mehr, und zwar genau die Summe von w_j t_i − w_i t_j über alle Paare, in denen i vor j bedient wird, obwohl w_i / t_i < w_j / t_j.

Beweisidee: Zwei Nachbarn tauschen ändert nur ihre beiden Fertigstellungszeiten, die Kosten um w_j t_i − w_i t_j; jede Reihenfolge lässt sich durch solche Tausche in die nach w/t überführen, und jedes falsch stehende Paar wird dabei genau einmal getauscht.

Folgerungen:

1. **Zufällige Schlange.** Bei zufälliger Reihenfolge ist der erwartete Mehraufwand die Hälfte der Summe von |w_i t_j − w_j t_i| über alle Paare.
2. **Kein Vorteil ohne Unterschied.** Haben alle Aufträge dasselbe w_i / t_i, kostet jede Reihenfolge gleich; die Auktion bringt nichts.
3. **Kein Vorteil ohne Knappheit.** Gibt es so viele Plätze wie Aufträge, wartet keiner; die Auktion bringt nichts.
4. **Preis gegen Zeit.** Der Mehraufwand hängt nur von w und t ab, nicht vom Rechenpreis. Sein Anteil an der Rechnung sinkt, wenn der Rechenpreis steigt und der Zeitwert bleibt.

Das sind die drei begrenzenden Größen der These in einfachster Form: Knappheit (3), Unterschied im Zeitwert (2), Verhältnis von Zeitwert zu Rechenpreis (4). Versuche 17 und 18 zeigen dieselbe Richtung mit Stufen und mehreren Modellen (Versuch 17: Warteschlange 11,3 % teurer bei Preisen mal 1, 0,3 % bei mal 5; Versuch 18: 8,0 bis 13,5 %).

## Satz 2 (Anreize)

Bedient man nach den gemeldeten w_i / t_i und zahlt jeder Auftrag i die Verzögerung, die er den späteren zufügt (t_i mal die Summe der gemeldeten w_j aller Aufträge nach ihm), dann kann kein Auftrag durch eine falsche Meldung seiner Wartekosten besser dastehen, gleich was die anderen melden. Die Dauer t_i gilt als bekannt.

Beweisidee: Das ist die Zahlung nach Vickrey, Clarke und Groves für diese Zuteilung: Wartekosten plus Zahlung von i sind die Gesamtkosten aller in der gewählten Reihenfolge minus ein Betrag, der nicht von der Meldung von i abhängt; die gewählte Reihenfolge minimiert die Gesamtkosten gerade bei wahrer Meldung.

Folgerung: Ein einzelner Listenpreis je Zeiteinheit kann diese Reihenfolge nicht herstellen, weil er für alle Plätze in der Schlange gleich ist. Nötig wäre ein Preis je Platz, und der richtige hängt davon ab, wer gerade ansteht. Das ist der Befund von Versuch 23 (bester Aufschlag mal 1 bis mal 3 je nach Last) in einfachster Form.

## Folgerung zum Prioritätsmenü (Versuch 26)

Ein Menü aus K Prioritätsklassen, geschnitten nach w_i / t_i, verliert gegenüber der besten Reihenfolge nur die falsch stehenden Paare innerhalb einer Klasse (Satz 1, auf jede Klasse angewandt). Mit so vielen Klassen wie Aufträgen ist es die beste Reihenfolge, mit einer die Warteschlange. Gerechnet (`agents/menue.py` in auction, Zeiten aus Versuch 20, Zeitwerte angenommen): Ein fest ausgehängtes Menü nimmt der Warteschlange mit zwei Klassen 52,9 bis 74,8 % ihres Verlusts, mit drei 77,0 bis 88,1 %, mit vier 84,6 bis 93,6 %. Der Beitrag einer Auktion über einem Menü aus drei Klassen sind die übrigen 12 bis 23 %, und er ist am größten, wenn wenige Aufträge da sind, weil feste Grenzen nicht zu jeder Last passen. Das ist der ehrliche Gegner: nicht die Warteschlange, sondern das Menü. Dass ein Auftrag die Klasse seines Verhältnisses wählt, ist angenommen; die Preise dazu sind nicht gerechnet.

## Satz 3 (wann Stufen statt ganzer Aufträge)

Steht schon in Versuch 22: Der Schnitt eines Auftrags in Stufen lohnt, wenn (1 + Schnitt) · (h + (1 − h) · r) < 1, mit h dem Anteil der Arbeit, den nur das große Modell kann, r dem Preisverhältnis kleines zu großem Modell und Schnitt der Zusatzarbeit durch den Schnitt.

## Nachgerechnet

`python3 agents/theorie/probe.py OUT` (auction): 300 gezogene Fälle mit 2 bis 6 Aufträgen, exakt gerechnet (Brüche). Die Formel von Satz 1 gegen direkt gerechnete Kosten aller Reihenfolgen, die Folgerung 1 gegen das Mittel über alle Reihenfolgen, Satz 2 an 47 280 falschen Meldungen: keine Abweichung. Gegenproben: Zahlung mit t_j statt t_i (4387 lohnende Falschmeldungen), Faktor ein Drittel statt ein Halb (300 von 300 Fällen), Reihenfolge nach w statt w/t (202 von 300): jede wird rot.

## Was die Skizze nicht deckt

- **Pay-as-bid.** Die Versuche zahlen das Gebot, nicht die Verzögerung. Für pay-as-bid gilt Satz 2 nicht; was dort im Gleichgewicht geboten wird, ist offen.
- **Stufen.** Mit Stufen in fester Folge und mehreren Modellen ist die beste Reihenfolge nicht mehr die nach w/t; die Versuche suchen den Zeitplan. Ob Satz 1 als Schranke übertragbar ist, ist offen.
- **Unsicherer Erfolg, unbekannte Dauer.** Ein Lauf kann scheitern, die Dauer ist vorab nicht bekannt (MarketBench: Modelle schätzen beides schlecht).
- **Ankünfte über die Zeit.** Die Sätze gelten für Aufträge, die gleichzeitig vorliegen.
- **Der Anbieter als Spieler.** Der Preis ist gegeben, nicht gewählt.

Quellen: Smith (1956) für die Reihenfolge nach w/t. Dass die Zahlung der Verzögerung für Warteschlangen und Reihenfolgeprobleme in der Literatur steht (aus dem Gedächtnis: Dolan 1978; Suijs 1996; Mitra 2002), ist ungeprüft und vor dem Artikel zu belegen. Neu wäre hier nicht der Satz, sondern seine Anwendung auf den Vergleich mit dem Listenpreis für Modellaufrufe.

Siehe [Forschungsfrage](frage.md), [Versuche](versuche.md), [Mechanismen](mechanismen.md), [Grenzen](grenzen.md).

## Gegenbeispiel: Preise je Stufe ohne Ruhepunkt (Versuch 25)

Zahlt der Käufer das Gebot und bieten die Anbieter einen Preis je Stufe, während das Warten eines Auftrags über beide Stufen zählt, dann hängt der Wert einer Stufe davon ab, wer die andere bekommt. Gerechnet auf den vier Runden von Versuch 16 (`agents/gleichgewicht.py` in auction, vollständige Information, beste Antworten mit allen Preisen zugleich): Mit 1 und 10 wartenden Maschinen gibt es ein Gleichgewicht, es zahlt bis auf die Schrittweite, was die Ersparnisregel zahlt (0,3153 gegen 0,3160 und 0,3163 gegen 0,3183 USD). Mit 30 wartenden Maschinen kommen die Züge in 150 Zügen in keiner Reihenfolge zur Ruhe, die Zahlungen beim Abbruch reichen von 0,2248 bis 0,7589 USD. Dass kein Gleichgewicht existiert, ist damit nicht gezeigt; gemischte Gebote sind nicht untersucht. Die Ersparnisse liegen in allen vier Runden im Kern. Das stützt Satz 2 von der anderen Seite: Eine Zahlungsregel, bei der die wahre Meldung dominant ist, braucht keinen Ruhepunkt des Bietens.

## Unsichere Dauer (Versuch 27)

Ist nur die erwartete Dauer m_i bekannt, wird nach fallendem w_i / m_i bedient (Rothkopf 1966, nicht gelesen). Zwei Befunde der Rechnung (`agents/dauer.py` in auction, Form und Größe der Streuung angenommen):

1. **Was das Nichtwissen kostet.** Bei weit gestreuten Zeitwerten trägt die Meldung des Zeitwerts auch bei einer Streuung der Dauer von 1 noch 83,2 bis 86,1 % des Wegs von der Warteschlange zur Reihenfolge eines Hellsehers. Bei eng beieinander liegenden Zeitwerten ist es ab einer Streuung von 1 nur noch die Hälfte (49,7 bis 50,5 %); dort liegt der Gewinn im Lernen der Dauer, etwa durch Unterbrechen. Unterbrechen ist nicht gerechnet.
2. **Abrechnung nach dem Lauf.** Meldet ein Auftrag Zeitwert und erwartete Dauer und zahlt er seine gehaltene Dauer mal den gemeldeten Zeitwert aller nach ihm Bedienten, lohnt in 300 Fällen keine von 43 050 Falschmeldungen (in Erwartung, risikoneutral). Zahlt er nach der gemeldeten Dauer, lohnen 11 158, in 296 von 300 Fällen: Er meldet sich kurz. Beweisidee wie bei Satz 2: Erwartetes Warten plus erwartete Zahlung sind die erwarteten Gesamtkosten der gewählten Reihenfolge minus ein Betrag, der nicht von der eigenen Meldung abhängt. Ob das in der Literatur so steht, ist offen (siehe [Literatur](literatur.md), Angel u. a. 2016 vorher lesen).
