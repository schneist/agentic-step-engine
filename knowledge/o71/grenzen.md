---
type: limitations
title: "Grenzen und offene Punkte"
status: draft
updated: 2026-12-06
topic: O#71
---

# Grenzen und offene Punkte

- Kleine Stichproben: 10 bis 20 Läufe je Zelle, drei kleine Aufgaben.
- Kein echter Markt: hinter allen Bietern derselbe Listenpreis; eigennützige Gebote sind gerechnet (vollständige Information, eine Runde), nicht beobachtet.
- Zeitwerte (wartende Maschinen) und Kostenfaktoren sind angenommen.
- Bei viel Warten haben eigennützige Gebote je Stufe keinen gefundenen Ruhepunkt (Versuch 25: 150 Züge, reine Preise); dass keiner existiert, ist nicht gezeigt.
- Dauern sind Mittelwerte; die Streuung echter Läufe ist in Versuch 18 nicht gerechnet. Alle Aufträge starten gleichzeitig.
- „Bis zur Abnahme“ wurde mit einem einzigen gescheiterten Versuch von 37 ausgeführt.
- Cache über Stufen hinweg, Batching und Last sind nicht gemessen.
- In ase selbst ist nichts gebaut; alles lebt in Skripten unter `agents/` in auction. O#71 und Issue #31 bleiben offen.
- Versuch 20: Die drei Aufgaben sind für die eigene Agentenschleife der Modelle zu klein; alle Modelle bestehen jedes Mal. Die Befunde der Versuche 1 bis 18 gelten für Stufenflüsse in ase an diesen Aufgaben, nicht für Aufträge, die ein Modell allein erledigt.
- Versuch 22 steht auf Annahmen (Quoten, Schnittkosten, unabhängige Versuche); Versuch 23 vergleicht mit einer Auktion, die bei jedem Ereignis neu gehalten wird, nicht mit dem besten Zeitplan über alle Ankünfte.
- Fehler gefunden und berichtigt (2026-12-06): Versuch 18 rechnete mit vertauschter Stufenreihenfolge. Rechnungen, die Stufen in der Zeit ordnen, brauchen eine Probe gegen einen von Hand nachvollzogenen Fall.

Siehe [Forschungsfrage](frage.md), [Harness gegen Modell](harness-gegen-modell.md).
