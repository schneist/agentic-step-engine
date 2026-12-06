---
type: open-question
title: "Harness gegen ein Modell, das den Ablauf selbst macht"
status: draft
updated: 2026-12-06
topic: O#71
---

# Harness gegen ein Modell, das den Ablauf selbst macht

Frage (Nutzer 2026-12-06): Ein Harness zerlegt die Arbeit in Stufen, die einzeln vergeben werden können. Ein großes Modell, das den Ablauf selbst beherrscht, braucht keine Stufen; dann gibt es außer dem ganzen Auftrag nichts zu versteigern. Die Auktion lohnt nur, solange Zerlegen mehr bringt, als es kostet.

- Für das Harness: billige Modelle übernehmen einzelne Stufen, jede Stufe wird geprüft und nur bei Abnahme bezahlt, knappe Kapazität lässt sich stufenweise einplanen.
- Für das eine Modell: kein Kontext wird zweimal aufgebaut (Cache-Schreiben, siehe [Model Serving](model-serving.md)).

Probelauf 2026-12-06 (auction bd12b25, ase cc508da; 9 Läufe, 0,68 USD): ein Flow mit einem einzigen Agentenschritt je Aufgabe (`ganz.flow.json`). 0 von 9 durch die Prüfung. opus und sonnet reparieren und berichten, nennen im Bericht aber nur den Exit-Code statt der Testzeile, weil der Bericht im selben Teilterm geschrieben wird wie der Testlauf. haiku schreibt keinen Bericht oder ändert nichts. Ursache ist die Engine: Datenabhängigkeiten sind in ase Agentenschritte. Der Lauf misst „ase mit grobem Harness“, nicht ein Modell mit eigener Agentenschleife. Die Serie wurde nicht gestartet.

Offen: Vergleich mit der eigenen Agentenschleife der Modelle (Modell-CLI direkt im Arbeitsverzeichnis); braucht die Zustimmung des Nutzers.
