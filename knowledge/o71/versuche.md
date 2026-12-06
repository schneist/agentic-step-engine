---
type: experiment-log
title: "Versuche 1 bis 30 und ihre Befunde"
status: draft
updated: 2026-12-06
topic: O#71
---

# Versuche 1 bis 30 und ihre Befunde

Aufgaben: Reparatur eines roten Builds und Abnahmebericht, drei Aufgaben (`gruss`, `lager`, `mahnung`); Bieter: haiku, sonnet, opus über ase; Preise nach Anthropic-Listenpreis (geprüft 2026-12-05). Details je Versuch: `agents/README.md` in auction.

| Versuch | Art | Befund |
|---|---|---|
| 1, 2 | gemessen | Gebote aus Messreihen (Tokens mal Tarif), Zuschlag wird ausführbare Stufenfolge, ohne Änderung an der Engine. |
| 3 | gerechnet | Zeitwert am Zuschlag ablesbar (5 bis 19 USD/h zwischen benachbarten Zuschlägen); gemischte Belegung entsteht aus der Optimierung. |
| 4, 6 | gerechnet | Knappe Kapazität: Wert einer opus-Einheit 0,031, 0,386, 0,031 USD; kein einheitlicher Stückpreis (Komplementarität im Flow). |
| 5 | gebaut | Frist und Mindestquote in der Gebotssprache. |
| 7 | gerechnet | Gezählt wird das Schlechtere aus Angabe und Messung; Verdrängungszahlung an den Auktionator. |
| 8 | gemessen | Drei Aufgaben; haiku repariert `mahnung` nur 9 von 20 Mal. |
| 9 | gerechnet | Zeitwert aus wartenden Maschinen (0,47 USD/h je Maschine). |
| 10 | gemessen | Eine Runde ausgeführt und abgerechnet; harte Mindestquote kippt bei Nachmessung (21 von 24 unter 0,9). |
| 11, 12 | gerechnet, gebaut | Regel „bis zur Abnahme“: bezahlt je abgenommener Stufe, Bieter wiederholt auf eigene Kosten; `repeat` im Löser. |
| 13 | gemessen | 18 Aufträge bis zur Abnahme, alle abgenommen, Käufer zahlt genau den Zuschlag; nur 1 von 37 Versuchen scheiterte. |
| 14 | gerechnet | Zum Gebot bezahlt trägt der Bieter die Streuung (opus −0,061 USD in einer von drei Runden); Zahlung nach Ersparnis kostet den Käufer bei zwei Bietern das 2,5- bis 5,6-Fache. |
| 15 | gemessen | sonnet als dritter Bieter: so teuer wie opus (0,88- bis 1,18-fach), 1,3- bis 2,4-mal so langsam; gewinnt nur bei knappem opus, senkt aber die Ersparnis-Zahlung an opus von 0,1891 auf 0,0553 USD. |
| 16 | gerechnet | Eigennützige Gebote, zum Gebot bezahlt, landen bei reichlicher Kapazität bei der Zahlung nach Ersparnis (0,3107 gegen 0,3160 USD; zu Kosten 0,0585). Gleiche Belegung. |
| 17 | gerechnet | Listenpreis mit Warteschlange kostet bei knappem opus im Mittel 11,3 % mehr als die Auktion (höchstens 25,5 %); bei Preisen mal 5 noch 0,3 %. Einzeln 97 Aufträge besser, 103 schlechter von 270. |
| 18 | gerechnet | Zeit ist Kapazität (ein opus füllt 2,8 Stufen); ganzer Flow gebucht 13,5 % über der Auktion (höchstens 25,6 %), Stufe für Stufe 8,0 % (höchstens 14,6 %); spät kaufen schlägt früh buchen in 27 von 45 Fällen. Am 2026-12-06 berichtigt (Stufenreihenfolge), davor 9,4 % und 6,8 %. |
| 19 | gemessen (Probe) | Der ganze Auftrag als ein Agentenschritt in ase: 0 von 9 abgenommen; Ursache ist die Engine (Bericht entsteht vor dem Testergebnis), keine Serie. |
| 20 | gemessen | Eigene Agentenschleife der Modelle ohne ase: 90 von 90 abgenommen, auch haiku; bei haiku und sonnet das 0,16- bis 0,57-Fache der Kosten des Stufenflusses, bei opus 0,86 bis 1,37. An diesen Aufgaben bleibt nichts zu vergeben. |
| 21 | gemessen (Probe) | Drei größere Aufgaben mit verdeckter Abnahme (`oeffnung`, `lagerbuch`, `zuordnung`): haiku 14 von 15 abgenommen, sonnet und opus je 3 von 3. Auch sie trennen die Modelle nicht; keine Serie. |
| 22 | gerechnet, mit Annahmen | Ein Schnitt in Stufen bringt nichts, solange jedes Modell den ganzen Auftrag besteht. Scheitern die kleinen am schweren Teil, bringt er 8,3 bis 16,3 %, wenn er nichts kostet, und fast nichts ab 25 % Zusatzarbeit. Schwelle, wenn nur opus den schweren Teil kann: 15 bis 30 % Zusatzarbeit. |
| 23 | gerechnet | Ankünfte über die Zeit: Einzeln ankommende Aufträge brauchen keine Auktion (Listenpreis mit richtigem Aufschlag 0,0 bis 0,1 % teurer); in Gruppen bleibt der Listenpreis 2,2 bis 5,5 % teurer. Unter Dauerlast braucht auch die Auktion einen Mindestpreis (mal 3 senkt die Gesamtkosten um 7,4 %). |
| 24 | gerechnet, mit Annahmen | Wert der Wahl: Die Auswahl unter den Modellen des Anbieters kostet 6 bis 41 % dessen, was „alles an das große Modell“ kostet, ohne Harness. Der Harness bringt darüber 0 bis 11 %. Ein selbst betriebenes Modell kostet bei voller Auslastung so viel wie haiku bei Preisen mal 3,9 und deckelt die Rechnung, ist aber dreimal so langsam. |
| 25 | gerechnet | Gleichgewicht von pay-as-bid, alle Preise eines Bieters zugleich: mit 1 und 10 wartenden Maschinen Ruhe nach 2 Zügen bei 0,3153 und 0,3163 USD (Ersparnisregel 0,3160 und 0,3183); mit 30 wartenden Maschinen in 150 Zügen keine Ruhe, Zahlungen beim Abbruch 0,2248 bis 0,7589 USD. Gegenbeispiel, kein Gleichgewichtsergebnis. |
| 26 | gerechnet, mit Annahmen | Prioritätsmenü: zwei Klassen 52,9 bis 74,8 %, drei 77,0 bis 88,1 %, vier 84,6 bis 93,6 % des Verlusts der Warteschlange. |
| 27 | gerechnet, mit Annahmen | Unsichere Dauer: Bei weit gestreuten Zeitwerten trägt die Meldung des Zeitwerts auch bei Streuung 1 noch 83,2 bis 86,1 % des Wegs zum Hellseher, bei engen nur 49,7 bis 50,5 %. Abrechnung nach gehaltener Dauer: 0 von 43 050 Falschmeldungen lohnen; nach gemeldeter Dauer 11 158. |
| 28 | gerechnet, zufällige kleine Runden (auction Zweig `boerse`, `75bfd23`) | Drei Zahlungsregeln an denselben Räumungen der Börse, je 150 Runden ohne, mit kleinem und mit großem Mengenrabatt. Zahlung nach Verdrängung: keine Angabe des Rasters bringt einem Auftraggeber Gewinn; ohne Rabatt nie ein Fehlbetrag, mit Rabatt in 28 von 57 und 42 von 84 Runden, in denen er griff. Alle zahlen ihr Gebot: kein Fehlbetrag, aber 272 bis 294 von rund 364 Auftraggebern gewinnen durch eine andere Angabe, die besten Angaben nehmen zusammen 83,1 bis 86,8 % des Überschusses. Fehlbetrag anteilig gedeckt: Börse endet bei null; bei großem Rabatt haben 99 von 362 Auftraggebern eine Angabe mit Gewinn, zusammen 1,3 % des Überschusses, die Zuteilung verliert dabei 12 von 232 647. Grenzen: je ein Abweichler, nur das Raster, Gebote der Anbieter fest. |
| 29 | gerechnet; Abnahme und Tokens aus veröffentlichten Läufen von METR, alles andere angenommen (auction Zweig `boerse`, `41fdc06`) | Erste Anwendung der Börse: zwei Modelle als Anbieter (Claude Opus 4.6, Claude 3.7 Sonnet), vier Größenklassen von Aufgaben, 4 Auftraggeber mit je 3 Aufträgen, je 100 Runden in 18 Einstellungen. Gegen Kauf der Reihe nach zum Listenpreis bringt die Börse nichts, wenn Plätze für alle da sind und kein Rabatt gilt (Überschuss auf den Cent gleich), und bis 12,4 % mehr Überschuss bei knappen Plätzen und 30 % Mengenrabatt. Zahlung nach Verdrängung: ohne Rabatt bleiben der Börse 0 bis 8,3 % der Zahlungen an die Anbieter; mit Rabatt fehlt in 11 bis 76 von 100 Runden Geld, über alle Runden bis 15,7 %; anteilige Deckung bringt jede Runde auf mindestens null. Angenommen: Preis je Token, Dauer proportional zu Tokens, Wert und Zeitwert der Aufträge, Plätze, Rabatte. Die Probe „Räumung mindestens so gut wie Kauf der Reihe nach“ fand einen Fehler der Räumung (L#33). |
| 30 | gerechnet; Daten und Annahmen wie Versuch 29 (auction Zweig `boerse`, Skript `anwendung_plaetze.py`) | Die Anwendung mit Plätzen statt Stückzahl: Das große Modell hat 1, 3 oder 12 Plätze, die Räumung legt die Reihenfolge fest (Börse Schritt 6). Gegen Listenpreis mit Warteschlange bringt die Reihenfolge allein wenig (0,4 bis 2,8 % mehr Überschuss ohne Rabatt); der größere Teil kommt mit 30 % Mengenrabatt (bis 10,7 %, auch bei einem Platz für jeden). Zahlung nach Verdrängung: ohne Rabatt bleiben der Börse 0 bis 8,9 %, mit Rabatt fehlt in 5 bis 38 von 50 Runden Geld; anteilige Deckung bringt jede Runde auf mindestens null. Probe: Mit 12 Plätzen dieselben Überschüsse wie Versuch 29 mit 12 Stück. Grenzen: eine Stufe je Workflow, alle Aufträge zu Beginn bekannt. |

Kosten der Messungen in dieser Reihe nach Tarif: Versuch 13 0,70 USD, Versuch 15 3,57 USD plus 0,38 USD Probe, Probe zu Versuch 19 0,68 USD, Versuch 20 5,92 USD plus 0,63 USD Probe (nach Zählung der CLI 7,05 und 0,78 USD, weil sie den Cache für eine Stunde schreibt), Probe zu Versuch 21 1,43 USD.
