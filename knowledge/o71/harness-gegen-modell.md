---
type: finding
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

Versuch 20, 2026-12-06 (auction e2df173, ohne ase; 90 Läufe, 5,92 USD nach Tarif, Probe davor 0,63 USD): dieselben Aufgaben, Zieltexte und Prüfungen mit der eigenen Agentenschleife der Modelle (`agents/eigen.sh`: Modell-CLI im Arbeitsverzeichnis, Lesen, Ändern, Schreiben, Suchen und `./run-tests.sh` als einziger Befehl). Daneben der Stufenfluss bis zur Abnahme aus Versuch 15, beide Stufen vom selben Bieter. Zahlen aus `agents/round20/eigen.json`.

| Aufgabe, Modell | abgenommen | eigene Schleife: USD, s | Stufenfluss: USD, s | Kosten mal | Zeit mal |
|---|---|---|---|---|---|
| mahnung, haiku | 10/10 | 0,0062; 24,8 | 0,0378; 292,9 | 0,16 | 0,08 |
| mahnung, sonnet | 10/10 | 0,0534; 19,7 | 0,1500; 114,2 | 0,36 | 0,17 |
| mahnung, opus | 10/10 | 0,1398; 33,1 | 0,1626; 60,0 | 0,86 | 0,55 |
| lager, haiku | 10/10 | 0,0064; 25,7 | 0,0119; 93,1 | 0,54 | 0,28 |
| lager, sonnet | 10/10 | 0,0618; 21,0 | 0,1254; 98,4 | 0,49 | 0,21 |
| lager, opus | 10/10 | 0,1476; 32,9 | 0,1158; 42,8 | 1,27 | 0,77 |
| gruss, haiku | 10/10 | 0,0047; 18,5 | 0,0088; 70,9 | 0,53 | 0,26 |
| gruss, sonnet | 10/10 | 0,0470; 16,3 | 0,0821; 58,5 | 0,57 | 0,28 |
| gruss, opus | 10/10 | 0,1255; 26,5 | 0,0916; 33,7 | 1,37 | 0,79 |

- Alle drei Modelle erledigen den ganzen Auftrag jedes Mal, in etwa derselben Zeit. haiku kostet dabei 1/23 bis 1/27 von opus. An diesen Aufgaben bleibt nichts zu vergeben.
- Für den Artikel: Die Auktion von Stufen braucht Arbeit, an der das kleine Modell scheitert oder das große knapp ist. Mit der eigenen Schleife verschiebt sich diese Grenze nach oben; die drei Aufgaben liegen jetzt darunter. Das Los wäre dann der ganze Auftrag, und der Wettbewerb liefe zwischen Modellen und Anbietern, nicht zwischen Stufen.
- Die CLI schreibt den Cache für eine Stunde (doppelter Eingabepreis) und meldet deshalb 7,05 statt 5,92 USD; siehe [Model Serving](model-serving.md).

Grenzen: Schnitt in Stufen und Harness (Agentenschritt von ase gegen CLI mit eigenen Werkzeugen und Systemprompt) ändern sich zugleich; was der Schnitt allein kostet, sagt die Tabelle nicht. Die Stufenflüsse liefen an einem anderen Tag mit 10 bis 20 Versuchen je Stufe. Drei kleine Aufgaben mit Testskript, eine Modellfamilie, 30 Läufe nebeneinander.

Probe 21, 2026-12-06 (auction 2e25a11; 21 Einzelläufe, 1,43 USD nach Tarif): drei größere Aufgaben mit echten Tests und einer Abnahme, die das Modell nicht sieht. haiku wird in 14 von 15 Läufen abgenommen (`oeffnung` 4/5, `lagerbuch` 5/5 trotz sechs Fehlern, die kein sichtbarer Test zeigt, `zuordnung` 5/5), sonnet und opus in je 3 von 3. Von Hand geschriebene Aufgaben dieser Größe sind nicht die Arbeit, an der das kleine Modell scheitert.

Offen: Aufgaben aus einer anerkannten Quelle mit Schwierigkeitsstufen, siehe [Auswahl der Workflows](workflow-auswahl.md); derselbe Harness mit und ohne Schnitt.
