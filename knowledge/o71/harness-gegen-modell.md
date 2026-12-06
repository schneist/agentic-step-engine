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

## In Geld (Versuch 24, gerechnet)

Frage des Nutzers (2026-12-06): Lässt sich ein Harness, den man selbst in der Hand hat, gegen ein gutes großes Modell vom Anbieter in Geld bewerten, auch mit selbst betriebenem Modell? Drei Posten:

1. **Laufende Kosten je Auftrag:** Schnittkosten gegen Mischgewinn, Versuch 22.
2. **Wert der Wahl** (Versuch 24, `agents/round24/wahl.json`): Summe aus Zahlungen und Warten für drei Aufträge, Anbieterpreise mal 1.

| Quote haiku, sonnet am schweren Teil | Zeit teuer: nur großes Modell, Auswahl, Harness | Zeit billig: nur großes Modell, Auswahl, Harness |
|---|---|---|
| 1; 1 | 0,9182; 0,3787; 0,3787 | 0,4250; 0,0263; 0,0263 |
| 0,5; 0,75 | 0,9182; 0,5816; 0,5772 | 0,4250; 0,0526; 0,0515 |
| 0,1; 0,55 | 0,9182; 0,8403; 0,8127 | 0,4250; 0,2631; 0,2357 |
| nie; nie | 0,9182; 0,9182; 0,8823 | 0,4250; 0,4250; 0,3778 |

   - Das meiste Geld liegt in der Auswahl, nicht im Harness. Der Harness bringt darüber 0 bis 3,9 % (Zeit teuer) oder 0 bis 11,1 % (Zeit billig).
   - Rationiert der Anbieter das große Modell, zahlt der Käufer ohne Alternative 16,8 % mehr; fehlt es, steht er still. Kann nur das große Modell den schweren Teil, ersetzt es nichts.
   - Selbst betriebenes Modell (Llama3-70B auf 8 H100, 18,32 USD je Stunde, Latenzfunktion aus arXiv 2609.40098): 54 bis 81 Sekunden je Auftrag, 0,017 bis 0,026 USD bei voller Auslastung. Es kostet so viel wie haiku bei Anbieterpreisen mal 3,9 (voll ausgelastet), mal 15,6 (ein Viertel), mal 78 (ein Zwanzigstel). Bei billiger Zeit deckelt es die Rechnung auf 0,0952 USD; bei Preisen mal 10 kostet die Auswahl 0,1820 und „nur großes Modell“ 4,1411. Es versichert gegen den Preis, nicht gegen Langsamkeit und nicht gegen Aufgaben, die es nicht kann.
3. **Bau und Pflege des Harness:** keine Zahl; ginge als Schwelle ein.

Annahmen: Das eigene Modell besteht so oft wie haiku (unwahrscheinlich für ein Llama3-70B); Latenzfunktion für Kontexte bis 8192 Token angepasst, benutzt bei 13 000 bis 17 000; Personal und Betrieb nicht gezählt.

Dazu aus der Literatur (nur Zusammenfassung gelesen): Zeng u. a., Freehand (arXiv 2612.02442, Dezember 2026). Ein Harness, der dem Modell nur Shell, eigenes Gedächtnis und einen Zähler gibt, schlägt Codex, Claude Code und Gemini CLI in 11 von 11 Fällen um 5,1 Punkte bei 49 % weniger Kosten; mit schwächeren Modellen gewinnen die Harnesses der Anbieter wieder. Für uns heißt das: Es gibt drei Stufen (eigener Stufen-Harness, Harness des Anbieters, minimaler Harness); unsere „eigene Schleife“ in Versuch 20 ist der Harness des Anbieters, und ein Teil ihrer Kosten (13 000 bis 23 000 Token Kontext je Schritt) ist Harness, nicht Modell. Vorgaben helfen schwachen Modellen und bremsen starke: Der Nutzen eines Harness hängt an der Lücke zwischen kleinem und großem Modell.

Offen: Aufgaben aus einer anerkannten Quelle mit Schwierigkeitsstufen, siehe [Auswahl der Workflows](workflow-auswahl.md); derselbe Harness mit und ohne Schnitt.
