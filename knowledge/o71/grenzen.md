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
- Bei knapper Kapazität ist der Ruhepunkt eigennütziger Gebote kein gezeigtes Gleichgewicht (Versuch 16).
- Dauern sind Mittelwerte; die Streuung echter Läufe ist in Versuch 18 nicht gerechnet. Alle Aufträge starten gleichzeitig.
- „Bis zur Abnahme“ wurde mit einem einzigen gescheiterten Versuch von 37 ausgeführt.
- Cache über Stufen hinweg, Batching und Last sind nicht gemessen.
- In ase selbst ist nichts gebaut; alles lebt in Skripten unter `agents/` in auction. O#71 und Issue #31 bleiben offen.
- Versuch 20: Die drei Aufgaben sind für die eigene Agentenschleife der Modelle zu klein; alle Modelle bestehen jedes Mal. Die Befunde der Versuche 1 bis 18 gelten für Stufenflüsse in ase an diesen Aufgaben, nicht für Aufträge, die ein Modell allein erledigt.

Siehe [Forschungsfrage](frage.md), [Harness gegen Modell](harness-gegen-modell.md).
