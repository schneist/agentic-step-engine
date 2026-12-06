---
type: question
title: "Forschungsfrage"
status: draft
updated: 2026-12-06
topic: O#71
---

# Forschungsfrage

Zugeschnitten am 2026-12-06 nach dem Review von außen (`GEMINI_REVIEW_O71_20261206.md`) und mit Zustimmung des Nutzers: ein Kern, alles andere in den Anhang.

**Wie viel kostet es, knappe Kapazität eines großen Modells nach Ankunft statt nach Zeitwert zu vergeben, und wie viel davon holt schon ein ausgehängtes Prioritätsmenü, wie viel erst eine Auktion?**

## Rahmen

- **Knapp** ist der Platz am großen Modell bei einem Preis, der den Markt nicht räumt (Limits, Warteschlange).
- **Privat** ist der Zeitwert eines Auftrags: was eine Stunde Warten den Auftraggeber kostet, weiß nur er. Die Spieler sind die Auftraggeber, nicht die Modelle. Das ist die spieltheoretische Frage: Wer meldet seinen Zeitwert wahr, und unter welcher Zahlungsregel?
- **Verglichen** werden vier Vergaben desselben Platzes: Listenpreis mit Warteschlange (heute), Prioritätsmenü mit festen Klassen (was Anbieter verkaufen), Auktion mit Verzögerungszahlung (Glossar), und als Maßstab die beste Reihenfolge bei bekannten Zeitwerten.

## Was das Papier behaupten kann

1. **Größe des Verlusts.** Der Verlust jeder Reihenfolge gegenüber der besten ist die Summe über die falsch stehenden Paare (Satz 1 in [Theorie](theorie.md)); er verschwindet ohne Knappheit, ohne Unterschied im Zeitwert und im Verhältnis zur Rechnung mit steigendem Rechenpreis. Mit Stufen und mehreren Modellen dieselbe Richtung: Warteschlange 11,3 % teurer bei Preisen mal 1, 0,3 % bei mal 5 (Versuch 17).
2. **Anreize.** Zahlt jeder Auftrag die Verzögerung, die er den späteren zufügt, ist die wahre Meldung dominant (Satz 2; 47 280 Falschmeldungen nachgerechnet, keine lohnt sich).
3. **Das Menü als fairer Gegner.** Ein fest ausgehängtes Menü aus drei Klassen nimmt der Warteschlange 77,0 bis 88,1 % ihres Verlusts; für die Auktion bleiben 12 bis 23 %, am meisten bei wenigen Aufträgen (Versuch 26, Zeitwerte angenommen).
4. **Warum nicht einfach das Gebot zahlen.** Preise je Stufe haben bei viel Warten keinen gefundenen Ruhepunkt, die Zahlungen schwanken zwischen 0,2248 und 0,7589 USD; bei wenig Warten zahlen beide Regeln dasselbe (Versuch 25). Ein Gegenbeispiel, kein Gleichgewichtsergebnis.

## Was dafür noch fehlt

- **Dauern und Erfolg aus Aufgaben von außen** (Terminal-Bench 2.0 oder vergleichbar), Auswahl und Auswertung vorab festgelegt, mindestens zwei Anbieter und ein offenes Modell. Die eigenen Aufgaben trennen die Modelle nicht (Versuche 20, 21). Kostet Geld; Kosten werden vor dem Start genannt. Ohne eigene Läufe gibt es die veröffentlichten Läufe von METR (24 008 Läufe, 228 Aufgaben, Beginn, Ende, Token; siehe [Auswahl der Workflows](workflow-auswahl.md)).
- **Unsichere Dauer.** Gerechnet in Versuch 27 (Annahmen zur Streuung): Abrechnung nach der gehaltenen Dauer hält die wahre Meldung von Zeitwert und erwarteter Dauer; bei engen Zeitwerten zählt das Wissen um die Dauer mehr als die Meldung des Zeitwerts. Offen: Unterbrechen, Risikoscheu, echte Dauern.
- **Neuheit.** Enger als gedacht. Satz 1, die Verzögerungszahlung und das Prioritätsmenü sind Lehrbuchstoff (Smith 1956, Dolan 1978, Mendelson und Whang 1990; Angaben aus Verzeichnissen, Texte nicht gelesen). Seit Herbst 2026 gibt es zudem „Inference Auctions“ (arXiv 2609.40070: Auktion um Priorität mit wahren Geboten für LLM-Anfragen) und Elmachtoub u. a. (arXiv 2610.33334: private Warteempfindlichkeit, zufällige Dauer, kalibriert an Coding-Agenten); gelesen sind die Zusammenfassungen, siehe [Literatur](literatur.md). Was bleibt, soweit bisher zu sehen: Aufträge aus mehreren Stufen an verschiedenen Modellen (Versuch 25), Abrechnung nach gehaltener Dauer (Versuch 27), Bezahlung bei Abnahme. Die Behauptungen 1 bis 3 oben sind damit Einordnung, kein Beitrag.
- **Ankünfte über die Zeit** mit Zeitwert als privater Größe (Versuch 23 rechnet mit bekannten Zeitwerten und hat die Schwächen, die das Review nennt).

## In den Anhang oder ein zweites Papier

- **Stufen statt ganzer Aufträge** (frühere Leitfrage): Der Schnitt lohnt nur, wenn die kleinen Modelle am schweren Teil scheitern und der Schnitt wenig kostet (Satz 3, Versuch 22: 8,3 bis 16,3 % ohne Schnittkosten, Schwelle 15 bis 30 % Zusatzarbeit). An den eigenen Aufgaben besteht jedes Modell allein (Versuch 20).
- **Harness gegen Modell und eigenes Modell** (Versuch 24, [Harness gegen Modell](harness-gegen-modell.md)).
- **Angebotsseite**: Bieter sind Modellkonfigurationen mit Kosten bis zur Abnahme (Versuche 1 bis 16). Sie liefern die Zahlen für Dauer und Kosten, sind aber kein Markt: hinter allen steht derselbe Listenpreis.

Die frühere These (Treiber ist Knappheit bei einem Preis, der den Markt nicht räumt; drei begrenzende Größen Knappheit, Zeitwert im Verhältnis zum Rechenpreis, Vorteil der Mischung gegenüber den Schnittkosten) bleibt richtig; die ersten beiden Größen sind jetzt der Kern, die dritte steht im Anhang.

Siehe [Theorie](theorie.md), [Mechanismen](mechanismen.md), [Versuche](versuche.md), [Auswahl der Workflows](workflow-auswahl.md), [Grenzen](grenzen.md).
