---
type: question
title: "Forschungsfrage"
status: draft
updated: 2026-12-06
topic: O#71
---

# Forschungsfrage

Agenten-Workflows kaufen mehrere Stufen nacheinander, möglicherweise bei verschiedenen Modellanbietern. Dadurch wird die Nachfrage nach knapper Rechenzeit komplementär und zeitabhängig. **Welche Verfahren teilen dann effizient zu, und wie viel verliert man mit Listenpreis und Reihenfolge der Ankunft?**

Stoßrichtung des Nutzers (2026-12-06): Werden die wahren Kosten verrechnet, wird KI teurer; ist Rechenzeit knapp, ist eine Auktion insgesamt und für die Spieler effizienter. Stand der Belege:

- Eine VCG-Auktion ist auch kombinatorisch effizient; was bei Nichtlinearität scheitert, sind Einzelauktionen, Stückpreise und Warteschlangen (Einordnung, Literatur dazu noch nicht belegt).
- Die Nichtlinearität hat zwei Quellen: die Workflows (Nachfrage, Versuch 4) und das Serving (Angebot: Cache, Batching, Last; siehe [Model Serving](model-serving.md)).
- Gegen die Stoßrichtung: Teurere Preise verkleinern den Vorteil der Auktion, weil der Preis selbst rationiert (Versuche 17, 18). Die Auktion lohnt bei knapper Kapazität und niedrigem Preis.
- „Für die Spieler“ gilt in der Summe, nicht für jeden einzelnen Auftrag (Versuch 17).

Siehe [Mechanismen](mechanismen.md), [Versuche](versuche.md), [Grenzen](grenzen.md).
