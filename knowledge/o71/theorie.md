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
