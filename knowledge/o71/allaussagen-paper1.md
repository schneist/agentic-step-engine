# Sätze mit only, never, no, none, every, all oder always im Entwurf (L#117)

Zu jedem solchen Satz in `entwurf-paper1.md`, den kein Bericht (`gegenpruefung-jaamas*.md`) schon nennt: das Skript mit der Zählung, die Quelle, oder warum er keine braucht. `tools/entwurf-pdf.sh` macht kein PDF, solange ein Satz ohne Antwort ist (`tools/kuerzungsprobe.py --ganz`). Ändert sich ein Satz, ändert sich seine Kennung, und er wird neu angesehen.

Durchgang vom 23. Dezember. Die Zahlen der Sätze liefen mit `tools/zahlenprobe.py` gegen die Ausgaben von `tabellen_artikel.py`, `intervalle.py`, `kontrollen_genau.py`, `abstand_qwen4.py`, `vergleich64.py`, `vergleich65.py`, `vergleich67.py`, `vergleich_gemma.py`, `tabelle62.py`, `round69/auswertung69.py`, `round72/auswertung72.py`, Zusatz und Anhang C; was dort fehlte, steht in `agents/README.md` von auction.

Falsch oder zu weit waren sieben Aussagen, alle berichtigt:

1. „every clearing is rechecked without the solver“ (Abschnitt 4) und „the award is checked by a routine that does not call the solver“ (Abschnitt 3): Die Prüfung lief nur in den Tests, in Anhang C und in Versuch 51. Am 23.12. nachgeholt für 23587 gemeinsame Märkte (`nachpruefung.py`, keine Abweichung); der Text nennt die Zahl und S4, welche nicht dabei sind.
2. „every check that should detect a fault was run once with the fault built in“ (Abschnitt 4): nicht gezählt; der Text sagt nur noch, dass wir die Prüfungen so getestet haben.
3. „the arms on the eight ran on the small rounds only“ (Einleitung): Seit den Versuchen 70 bis 72 liefen Arme mit den acht auch auf den großen Runden; der Satz meint jetzt die Arme, von denen der Absatz handelt.
4. „In every round all buyers are played by the same model“ und „Every round is played by copies of one model“ (Abschnitte 4 und 6): nicht in den zusammengesetzten Runden von Abschnitt 6.1.
5. „the comparisons between arms of the eight ran on different days, except …“ (Abschnitt 8): Bei den acht liefen auch die drei Regeln, die Texte von Abschnitt 5, der Arm ohne Zeitkosten und der Versuch von Abschnitt 6.3 je an einem Tag (Zeiten der Antworten). Die erste Berichtigung ließ „the eight“ weg und war für haiku, sonnet und opus falsch; gefunden vom Leser.
6. „The true figures appear nowhere in the question“ (Abschnitt 6.5.3, dreimal): 2 der 180 Zahlen sind 1 und lassen sich nicht teilen, 8 weitere stehen zufällig als andere Zahl in der Frage (`round67/zahlen_in_frage.py`).
7. „Predictions were written before the calls for all arms but those named in Section 8“ (Abschnitte 4 und 8): Vorhersagen stehen im Protokoll erst ab Versuch 61 (16.12.). Die Versuche 35, 42, 44, 45 und 47 hatten keine; der Text nennt sie jetzt. Gefunden vom Leser am 23.12., nachgesehen in `agents/README.md` von auction (kein „predict“ vor Versuch 61 außer in zwei Rechnungen).

## Zählung aus einem Skript (Pfade in auction, `agents/`)

- nachdenken_acht.py: 0 von 10461 je Modell, gpt-oss-120b 10459 von 10459: K-70c0c6 („seven of the eight report no reasoning, …“).
- README „Three computations without model calls“, Tabelle der verschobenen Zahlungen: gemini-hydrogen-low 72 und 73 von 74, gemini-neon-high 55 von 55 zweimal an der besten Meldung: K-9467c3 („Rescaling by the form of the sentence …“).
- README „Trial 44“ und Tabelle 2: 2380 von 2380, wie K-4e47bb: K-47991e („The four models of the tools state …“).
- tabellen_artikel.py tab2, saetze_artikel.py: fünf Modelle unter der Pivot-Regel 220 bis 222 von 222, 74 von 74, 56 von 56, 37 von 37 (kleine Runden): K-a86540 („Five, called through their providers' tools, almost …“); K-b33aff („Under the pivot rule five models, called …“); K-a23e9b („Under the pivot rule the five models …“); K-51297d („The five models of the tools gave …“); K-d477d0 („Five models called through their providers' tools …“).
- kontrolle61.py, round69/auswertung69.py: haiku 197 bis 222 von 222 je Zahlung, Median überall 100.0; „keeps“ meint den Median: K-b512b9 („One of them keeps the given figures …“).
- tabellen_artikel.py tab4: 20.7 bis 68.9 % der gültigen Antworten: K-bc9390 („Eight further models, called through a cloud …“).
- intervalle.py, Tabelle 4 und die Zeile mit 16 Vergleichen zugleich: K-46bc51 („In a comparison we added after these …“); K-ce54fb („With all 16 comparisons tested at once …“); K-cd7c42 („for kimi-k2.5 and nova-pro also with all …“).
- kontrollen_genau.py, zweite Tabelle: 95 von 222 und 45 von 55 unter dem Wert; die drei anderen 0 bis 8 von 222 und 3 von 74: K-ca8416 („Leaving the rule unstated is not safe: …“); K-67157d („three kept the given figures in almost …“).
- S1 bis S3, vergleich64.py, vergleich65.py, round68/vergleich68.py: höchstens 75.0 % in jeder Zelle: K-f5de12 („four arms show that the tool's system …“); K-34cabb („None of the eight exceeds 75.0 % …“); K-0fdffd („one rose so (qwen3-235b) and none reached …“); K-630751 („The opposite prediction, if the models carried …“); K-118dbc („only its first part held (S3). …“).
- tabellen_artikel.py tab4: Rundenläufe je Zelle; Nenner in der Beschriftung: K-fd41de („Own orders of the valid answers under …“); K-266d59 („its surplus is over 73, 75 and …“).
- README „Trial 44“: 2380 von 2380; saetze_artikel.py: K-4e47bb („The four models of the tools state …“).
- saetze_artikel.py, Abschnitt 6.1: K-996465 („Under pay-as-bid all four understate (mean stated …“).
- README „Trial 47“: 1107 von 1107; wiederholung.py: K-b522b0 („Repeating 16 of the rounds three times …“); K-0b1f87 („Of the large rounds, 16 were asked …“); K-ae6a80 („for the surplus with all buyers at …“).
- tabelle62.py: 574 von 1784 und die Mediane: K-700d28 („gpt-oss-120b does so 27.9 points more often …“).
- tabelle62.py: 40.77 bis 98.17 %; Vergleich mit pay-as-bid in intervalle.py: K-0c7cc9 („With all buyers stating at once the …“).
- zerlegung_verlust.py, Ausgabe in der README „Trial 62: where the loss … comes from“: 1846 Rundenläufe, 22.50 und 7.38 %: K-898661 („Where the loss of the eight under …“); K-bac458 („Each round-run is cleared again with only …“); K-05d6c9 („With only the costs of time as …“); K-5512e7 („with only the worths, 7.38 %. …“).
- zeitfelder.py: 0.2 bis 67.4 % und 2.4 bis 58.8 %: K-d9f76c („Under the pivot rule the eight state …“).
- abbildung1_neu.py: Punkte und ihre Zahl aus Tabelle 9 und 2: K-d423c1 („Per model as called: the share of …“); K-2fee35 („The dot at the upper right stands …“).
- tabelle_warteschlangen.py und intervalle.py: Abstände mit Intervall: K-6888e2 („For none of the 4 models with …“); K-0ec203 („For seven of the eight, changing the …“).
- zeitfelder.py (Versuche 62 und 64), README „Trial 64“, „Against the predictions“: K-e2d528 („With the costs of time explained, only …“).
- vergleich65.py: eigene Aufträge und Verlust je Modell: K-e3974d („Allowed to reason in writing before the …“); K-80f8e2 („The surplus lost falls for six of …“).
- tabellen_artikel.py tab3b und tab2: 195 von 221, 205 von 221, 185 von 220: K-719867 („Qwen4-35B-A3B, run locally in a quantised version …“); K-7dd792 („It also keeps them with no payment …“).
- abstand_qwen4.py und vergleich_gemma.py; als Lesart gekennzeichnet („read this way“): K-78edd5 („read this way, the way of calling …“).
- round68/vergleich68.py: 15.79, 32.63 und 40.10 Punkte mit Intervall: K-085e33 („Against the cell with neither, Qwen4-35B-A3B falls …“).
- kontrolle61.py, saetze_artikel.py: 207 bis 222, 44 von 48, 14 von 15; 222, 221, 222: K-bef00b („When the payment changes, haiku keeps the …“); K-fb7b33 („The inert sentence moves none of the …“).
- README „Trial 62 … three runs“, Zerlegung der 74 Käufer: 48.0 % und 20.2 % von 10 000 Ziehungen: K-2341c6 („gpt-oss-120b's median under twice the payment is …“).
- tabellen_artikel.py tab2, saetze_artikel.py: opus 127 von 222, gemini-neon-high 10 von 55, keine Antwort mit Gewinn: K-738f0a („With no payment described, the given figures …“); K-c959c2 („both state less than the worth (opus …“); K-38bb18 („In the second tool, at the low …“).
- vergleich67.py: je Modell und Arm, mit Intervall: K-ada721 („every interval of the difference holds zero. …“); K-bbc01f („Asked only to work the figures out …“); K-7eb13a („Telling every figure in two parts (B …“); K-263f98 („kimi-k2.5 gives the true figures in 218 …“); K-288633 („Pay-as-bid against the pivot rule with the …“); K-8dfee0 („A, which renames the same numbers as …“); K-820bd8 („That a fall from A to B …“); K-99bccb („The third prediction, that the gap between …“); K-0de19c („With all buyers of a round stating …“).
- round67/vergleich67h.py: Intervalle je Konto: K-976258 („C less B is -79.73, -95.95 and …“).
- zweiter_loeser.py, README „Trial 51“: 80 von 80; aufgezählt wird in tests/test_exchange.py und tests/test_places.py: K-c6e30e („a second solver of another code base …“).
- README „Trial 62 … three runs“: 105 von 105 solchen Rundenläufen am Optimum; folgt daraus, dass die Lösung optimal ist: K-85a41c („In the round-runs in which every buyer …“).
- README „Probe on EC2“: gleicher Text in 0 von 8: K-166406 („the same program, settings and seed gave …“).
- nachpruefung.py: 23587 gemeinsame Märkte, keine Abweichung: K-bdd8a1 („23587 clearings in which all buyers of …“).
- vergleich67.py: Arme B und D von haiku, sonnet und opus: K-28999d („With the figures told only in parts …“).
- round67/zahlen_in_frage.py: 180 Zahlen, 2 gleich 1, 8 weitere stehen zufällig woanders: K-488847 („None is told as the figure it …“); K-08df4a („- B, in parts, pivot rule: every …“).
- vergleich67.py: haiku, sonnet und opus im Arm B; Lesart gekennzeichnet („Read this way“): K-20b1fd („Read this way, the objection that the …“).
- vergleich67.py, Arm B gegen A: K-f0ba93 („With the true figures not given, only …“).
- tabellen_artikel.py, intervalle.py, tabelle_warteschlangen.py, zerlegung_verlust.py, round72/auswertung72.py drucken die Tabellen 2 bis 9; Tabelle 1 beschreibt nur: K-79f796 („Every count of a table comes from …“).

## Folgt aus dem Bau der Regeln oder steht im Beweis (Anhang A)

- Definition oder Satz in Abschnitt 3 und Anhang A: K-abede9 („A rule makes the truth a best …“); K-f7d470 („it is voluntary (ex-post individual rationality) if …“); K-f08483 („With the suppliers' schedules fixed, the buyers' …“); K-d2ac7f („(b) no buyer pays more than its …“); K-addc4c („(c) if all supplier prices are additive …“); K-55208a („Of the three rules, truth is always …“); K-94538b („Clearing and settling as if there were …“); K-018621 („What the buyers pay only moves it …“); K-960e3b („a departure can only tie or lose. …“); K-bd11da („A best statement is every worth less, …“).
- Die vier stehen unter der Pivot-Regel am Optimum (Tabelle 2), höher geht nicht: K-2e7d55 („The first four models are at the …“).
- Was jede Erklärung vorhersagt, nicht was gemessen ist: K-6f69af („A model that only rescales by the …“); K-a52f8e („A model that recognises the rule, or …“); K-150faa („A third explanation was named only afterwards: …“).

## Aufbau, Wortlaut der Fragen, Grenzen

- Beschreibung des Markts; Generator `regeln.random_round` und `planer.draw_gross`: K-3a39cf („An order names a workflow (repair then …“); K-300c69 („An order is done whole or not …“); K-aaf1a1 („All buyers of a round state at …“); K-e21445 („a buyer that states no urgency is …“); K-e13f2d („All rounds come from one generator: two …“); K-903bba („Thirty small rounds (two or three buyers, …“); K-a6734e („two suppliers with fixed schedules, one clearing …“); K-742956 („every reported quantity is recomputed in exact …“).
- Beschreibung der Auswertung; so im Skript der Tabelle: K-92abbb („All at once: every buyer of a …“); K-6313c3 („It uses the rounds that have a …“); K-07bcb8 („For the eight, all three rules were …“); K-d89737 („Because each of the eight has two …“); K-d8eb27 („A model that writes a formula or …“); K-a126d3 („We noticed this only after the results …“); K-47f065 („"rounds": those with a round-run with every …“); K-0a1f06 („Own orders of the valid answers under …“); K-adf260 („the second provider's models one run, gemini-neon-high …“); K-2b0d04 („no interval of this difference is drawn. …“); K-83c5fb („it is no stable label for such …“).
- Beschreibung der Fragen; Wortlaut in Anhang B, gebaut von `melden.py` und `round67`: K-584105 („- No payment described. …“); K-dd5e9d („In every other arm the agent was …“); K-095e7c („Only three parts of the question change: …“); K-48d458 („the buyer owes the client a penalty …“); K-0ac4f2 („- D, work them out: the contracts …“); K-6dcf9e („- E, given, pay-as-bid: the question of …“); K-308640 („it names no model, says nothing on …“); K-d9a850 („In B, C and D it works …“); K-729f67 („The contracts state every amount, though, and …“); K-8dfdf2 („no arm removes that sentence, and the …“); K-1bbd17 („One day: the eight through the cloud …“).
- Reichweite der Arme; Zahl der Runden aus den `spec.json`: K-e5eb9c („the eight got these arms on the …“); K-c467bd („None of our ways switches reasoning off …“); K-109a0a („Each arm shows, in one direction only, …“); K-9914a1 („three runs give a rough standard deviation …“); K-5e79eb („with one run they contain none. …“).
- Einschränkung, die eine Aussage zurücknimmt, keine Behauptung: K-ea0326 („We did not ask people, and our …“); K-3758f2 („figures an agent has to estimate from …“); K-d50442 („we name no cause. …“); K-3f4065 („an arm with the question of B …“); K-08b048 („What a follow-up step gains from the …“).
- geändert am 23.12. (L#117): Ausnahme genannt: K-a8f41c („All buyers of a round are played …“); K-d99b90 („Every round here is played by copies …“).
- README von auction: „predict“ vor den Aufrufen ab „Trial 61“ (16.12.), davor keine für die Versuche 35, 42, 44, 45 und 47; berichtigt am 23.12. nach dem Leser: K-909a80 („From 16 December on, predictions were written …“); K-bae53c („The first trials of the models of …“); K-71c041 („the trials before that day had none. …“); K-89dc13 („From 16 December on, the predictions of …“).
- README „Trial 67“: alle Arme am 20.12. gefragt: K-dba9b3 („Five arms on the 30 small rounds …“).
- Zeiten der Antworten (Versuch 62: 16.12. 15:02 bis 16:50; 63 A am selben Tag, 64 und 65 am 18.12.), README für 42 (8.12.) und 45 (9.12.): K-b2966b („the controls only on the small rounds; …“).

## Quelle, Begriff oder Angabe der Person

- Quelle mit Marke; Beleg in `quellen-belege.md` oder Volltext (FT): K-e73ba4 („In experiments on formats of spectrum auctions, …“); K-f8c826 („not every dominant strategy is one of …“); K-21c251 („A pivot charge alone, without a score, …“); K-fe2868 („With strategic agents on both sides no …“).
- Die genannten Arbeiten (2001 bis 2019) lassen Programme oder Menschen bieten; gelesen wie die Marken angeben: K-07207c („In none of them does a language …“).
- Suche mit ihrem Umfang im Satz selbst; `literatur-jaamas*.md`: K-cef58a („To our knowledge, from a search of …“).
- Einführung oder Titelgedanke, keine Zählung: K-6bd853 („Agents built on language models increasingly act …“); K-225999 („Asking pays only if the agents answer …“); K-850ead („People do not always give the best …“).
- vom Nutzer bestätigt oder Regel der Zeitschrift: K-f6128c („No language model is an author; …“); K-f2e278 („The author has no competing interests to …“).
