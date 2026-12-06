---
type: question
title: "Forschungsfrage"
status: draft
updated: 2026-12-06
topic: O#71
---

# Forschungsfrage

**In welchem Bereich schlägt die Auktion von Stufen eines Agenten-Workflows den Listenpreis und die Vergabe ganzer Aufträge?**

These (umgestellt am 2026-12-06 mit Zustimmung des Nutzers): Treiber ist nicht, dass KI teurer wird, sondern Knappheit bei einem Preis, der den Markt nicht räumt. Die ursprüngliche Stoßrichtung des Nutzers (wahre Kosten verrechnet, also teurer, also Auktion) ordnet sich so ein:

1. **Preis unter den Kosten, Kapazität knapp.** Der Anbieter rationiert über Limits und Warteschlange. Hier ist der Vorteil der Auktion am größten (Versuch 17: Warteschlange im Mittel 11,3 % teurer; Versuch 18: 8,0 bis 13,5 %).
2. **Kostendeckender Preis, gleichmäßige Nachfrage.** Der Preis rationiert selbst. Einzeln ankommende Aufträge brauchen keine Auktion (Versuch 23: 0,0 bis 0,1 %); bei Preisen mal 5 verschwindet der Vorteil (Versuch 17: 0,3 %).
3. **Kostendeckender Preis, Nachfrage in Schüben.** Der richtige Aufschlag hängt von der Last ab (mal 1 bis mal 3), ein fester Preis ist für die meisten Lagen falsch; in Gruppen bleibt der Listenpreis auch beim besten Aufschlag 2,2 bis 5,5 % teurer (Versuch 23).

Drei Größen begrenzen den Bereich:

- **Knappheit** des großen Modells bei dem Preis, der gilt. Unter Dauerlast gehört ein Preis für den belegten Platz dazu, auch in der Auktion (Mindestpreis, Versuch 23).
- **Zeitwert im Verhältnis zum Rechenpreis.** Im Modell zählt nur das Verhältnis: Preise mal 5 ist dasselbe wie Warten zu einem Fünftel.
- **Vorteil der Mischung gegenüber den Schnittkosten.** Stufen lohnen nur, wenn die kleinen Modelle am schweren Teil scheitern und der Schnitt wenig kostet (Versuch 22: Schwelle 15 bis 30 % Zusatzarbeit; gemessenes Cache-Schreiben 38 bis 41 %). Bestehen alle Modelle den ganzen Auftrag, ist der Auftrag das Los (Versuch 20), und es bleibt eine gewöhnliche Beschaffungsauktion, die es in der Literatur schon gibt.

Was unabhängig von der Fähigkeit der Modelle für Stufen spricht (Argument, nicht gemessen): Wer bei Abnahme bezahlt wird, kann nicht selbst abnehmen; ein Modell mit eigener Schleife fragt zur Laufzeit selbst nach dem knappen großen Modell; die Grenze dessen, was ein Modell allein kann, wandert.

Weiter gilt:

- Eine VCG-Auktion ist auch kombinatorisch effizient; was bei Nichtlinearität scheitert, sind Einzelauktionen, Stückpreise und Warteschlangen (Einordnung, Literatur dazu noch nicht belegt).
- Die Nichtlinearität hat zwei Quellen: die Workflows (Nachfrage, Versuch 4) und das Serving (Angebot: Cache, Batching, Last; siehe [Model Serving](model-serving.md)).
- „Für die Spieler“ gilt in der Summe, nicht für jeden einzelnen Auftrag (Versuch 17).

Wert der Wahl (Nutzer 2026-12-06, Versuch 24): In Geld liegt das meiste in der Auswahl unter Modellen, nicht im Harness; ein selbst betriebenes Modell ist eine Versicherung gegen den Preis, deren Prämie die Auslastung der Maschine ist. Siehe [Harness gegen Modell](harness-gegen-modell.md).

Siehe [Mechanismen](mechanismen.md), [Versuche](versuche.md), [Harness gegen Modell](harness-gegen-modell.md), [Auswahl der Workflows](workflow-auswahl.md), [Grenzen](grenzen.md).
