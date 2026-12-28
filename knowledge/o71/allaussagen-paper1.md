# Sätze mit only, never, no, none, every, all, always, any, whatever oder cannot im Entwurf (L#117, L#142)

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

Zweiter Durchgang vom 23. Dezember, nach L#122 bis L#124: Jede Antwort nennt jetzt den Umfang der Zählung, und auch Sätze, die Modelle zählen („six of the eight“), sind dabei, mit der Zählweise. Zu weit waren fünf Aussagen, alle berichtigt:

8. „six of the eight understate a cost of time less often“ unter Listenpreisen (6.2): nova-pro um 1.26 Punkte, das Intervall schließt null ein; jetzt fünf (`zaehlweise.py`).
9. „five of the eight keep the costs of time less often than the worths“ (6.1): kimi-k2.5 um 2.21 Punkte, das Intervall schließt null ein; jetzt vier (`zaehlweise.py`).
10. „three of the eight keep the worths more often than before … fits some of the eight and not others“ (6.4, S1): Für die drei schließt das Intervall null ein. Der Text sagt jetzt, dass vier sie seltener wahren und dass eine Wirkung der Zeitangaben auf die Werte bei keinem der acht gezeigt ist; Tabelle S2 hat Intervalle.
11. „That reading holds only without room to reason“ (6.3): Bei gemma3-27b bleibt Wählen auch mit Platz 32.64 Punkte unter Melden; der Satz nennt es jetzt.
12. „The surplus lost falls for six of the eight“ (6.4): nach Punkten; nach Intervallen drei und zwei. Der Satz sagt jetzt „By the points alone“.

Dritter Durchgang vom 23. Dezember, nach dem zweiten Lesen durch den unabhängigen Leser, der 32 der Antworten geprüft hat. Zwei weitere Zählungen gingen nur nach Punkten, und der zweite Durchgang hatte sie mit „nach Punkten, im Satz“ beantwortet, obwohl der Satz es nicht sagte:

13. „The finding does not rest on the names of the units“ (6.1): Auf den kleinen Runden trennt das Intervall nur gemma3-27b, und über alle acht schließt es null ein (`zaehlweise.py`, Tabelle C.10).
14. „zero is more than half of the departures for six of the eight“ (6.1): mistral-large-3 mit 47.2 bis 58.1 %; nach Intervallen fünf (`zaehlweise.py`, Tabelle C.11).

12 weitere Antworten nannten einen falschen Umfang, ein falsches Skript oder eine falsche Stelle; sie sind ersetzt.

## Zählung aus einem Skript (Pfade in auction, `agents/`)

- K-361319 („the agent decides on two amounts only, …“): Anhang B.1: worth und cost of time je Auftrag. Umfang: die Meldung eines Käufers mit einem Auftrag; der Rest steht im Vertrag und im Angebot.
- K-8521a5 („Cleared with these figures, on rounds with …“): round73/auswertung73.py, Tabelle S9c; round73/ungueltig73.py, Zusatz Tabelle S32b: 5 über null. Umfang: die acht, Arm D, 80 große Runden; zuerst nur Runden-Läufe mit lauter gültigen Antworten, dann alle ohne die Käufer mit ungültiger. Zählweise: nach Intervallen: 8 und 5.
- K-8b4555 („But asked only to work out figures …“): round73/auswertung73.py, Zusatz Tabellen S9b bis S9d: +1.97 bis +3.76, jedes Intervall über null. Umfang: die acht, 80 große Runden, Runden-Läufe mit nur gültigen Antworten; wie anders gezählt, steht in Einleitung, 6.5.3 und 8.
- K-d64d06 („Under all three rules, a market is …“): Tabelle 2: die Räumung wird aus den Meldungen gerechnet (Abschnitt 3). Umfang: die drei Regeln des Artikels, 80 große Runden.
- K-2cea2f („We told the figures as contracts and …“): melden_gross.py, lage_prompt; Wortlaut in Anhang B.6. Umfang: alle 595 Fragen von Arm D der großen Runden.
- K-6f6285 („What a true statement rests on (Sections …“): Versuchsprotokoll in auction; Ausnahmen in S10. Umfang: die Arme von 5 und 6.5.
- K-cf15df („- E, given, pay-as-bid: the question of …“): round67, Arm E. Umfang: nur bei den acht gefragt; haiku, sonnet und opus hatten diese Frage am 7.12..
- K-804b78 („D is higher for seven of the …“): round73/auswertung73.py, Zusatz Tabellen S9b bis S9d; round73/ungueltig73.py, Zusatz Tabelle S32b. Umfang: die acht, 80 große Runden, beide Zählweisen. Zählweise: nach Intervallen: beide Male dieselben 7 über null.
- K-85ce6a („With figures the eight only worked out …“): round73/auswertung73.py, Zusatz Tabellen S9b bis S9d; round73/ungueltig73.py, Zusatz Tabelle S32b: 5 über null. Umfang: die acht, Arm D; five sind die, deren Intervall in beiden Zählweisen über null liegt.
- K-850ef6 („Asked to state the figures of the …“): round73/auswertung73.py, Zusatz Tabellen S9b bis S9d, Spalte B: 84.87, 73.57, 79.50, 94.37, 68.10 und 69.49 unter 96.24 %; round73/ungueltig73.py, Zusatz Tabelle S32b: dazu nova-pro mit 93.57 %. Umfang: die acht, Arm B, 80 große Runden. Zählweise: nach Punkten: 6 unter der Schlange, 7, wenn Käufer mit ungültiger Antwort wegbleiben.
- K-7067c0 („we know it only for sums of …“): melden.py, lage_teile: jede Zahl ab 2 in zwei Teile geteilt. Umfang: alle Zahlen der Arme B, C, D und D'.
- K-595747 („In every arm but B, C, D …“); K-3eb911 („In those four the contracts state every …“): melden.py und melden_gross.py, Wortlaut in Anhang B.6. Umfang: alle Arme des Artikels; ausgenommen sind die vier genannten.
- K-bca1c7 („For three of the eight the market …“): round73/ungueltig73.py, Zusatz Tabelle S32b: kimi-k2.5, nova-pro und mistral-large-3 mit null im Intervall. Umfang: 3 der acht, Arm D; ausgeschlossen ist die andere Zählweise, in der ihr Intervall null enthält. Zählweise: nach Intervallen.
- K-fa80ae („We decided on these after the results …“): git log der Skripte und README der Versuche; keine Zählung. Umfang: die im Satz genannten Rechnungen; die auf den großen Runden (Versuch 73) hatte vorher aufgeschriebene Vorhersagen und steht nicht darin.
- K-6edae0 („Its questions, D' included, name neither rule …“): melden_gross.py, Wortlaut in Anhang B.6; geräumt wird aus den Antworten (melden_gross.py auswerten). Umfang: Arme D und D' der großen Runden; kein Versuch des Artikels ließ ein Programm Zahlen an einen laufenden Markt melden.
- K-b81f5c („Several of the changes we tried helped …“): Tabellen 4, 5, 6 und S3c. Zählweise: nach Intervallen: jede genannte Änderung hilft mindestens einem und nicht allen acht.
- K-f44b16 („Which of these ways suits which model …“): Tabellen 4 bis 6: welche Hilfe einem Modell nützt, wurde aus denselben Runden abgelesen. Umfang: die Regeln, die Mittelwerte und die Schlange ohne und mit Platz zum Rechnen.
- K-2d1246 („By the estimates, one change brought the …“): round73/auswertung73.py, Zusatz Tabellen S9b bis S9d; round73/ungueltig73.py, Zusatz Tabelle S32b: in beiden Zählweisen alle acht Punktwerte über null (+0.68 bis +3.76). Umfang: die acht, Arm D, 80 große Runden; nach den Punktwerten, wie der Satz sagt.
- K-11c401 („? …“): round70/auswertung70.py, Tabelle 6 und S6. Maß: 40.28 bis 82.71 Punkte des Optimums weniger. Umfang: 6 der acht, 80 große Runden, Wählen ohne Platz gegen Melden. Zählweise: nach Intervallen.
- K-b00fa7 („By the count of true statements, the …“): round68/vergleich68.py, Tabelle S3b; größter Betrag +38.47 (qwen3-235b, beides zusammen). Zählweise: nach Intervallen.
- K-50a6d6 („That a departure can be free is …“): Saijo, Sjöström und Yamato 2003 (FT), Beleg in quellen-belege.md. Umfang: Aussage der Quelle über strategiefeste Regeln.
- K-a0be4e („none repaired all eight. …“): Tabellen 4, 5, 7 und S3a; frage_ueberschuss.py, Tabelle S3c. neu geprüft: je Weg mindestens eines der acht ohne gezeigten Gewinn; Arm D ist nicht darunter, er steht im nächsten Satz als Rechnung. Umfang: acht Modelle; zwei Regeln und Mittelwerte auf 80 großen, andere Fragen zum Markt auf 30 kleinen Runden.
- K-158fc2 („? …“); K-9b06f4 („? …“); K-083cc6 („? …“): gegenproben.py ausrechnen, Zusatz Tabelle S9a: 99.43 bis 100.00 %. Umfang: je Modell der acht 84 bis 90 von 90 Runden-Läufen der 30 kleinen Runden, Arm D; eine Rechnung.
- K-10e883 („? …“); K-f484dd („? …“): Tabelle 6 und S6. Maß: 40.28 bis 82.71 Punkte des Optimums unter Melden. Umfang: 6 der acht, 80 große Runden, drei Läufe.
- K-63dab9 („Told the figures as in the example …“): tabellen_artikel.py, Tabellen 2 und 8; S13. Umfang: die fünf, Frage wie in Kasten 1, jeder Weg des Aufrufs; nur auf den kleinen Runden gefragt ist gemini-neon-high (Tabelle 1), die anderen vier auf beiden.
- K-aeaecd („Another question about the market makes none …“): Tabellen 7 und S3a: höchstens 75.0 % wahre Meldungen der gültigen Antworten. Umfang: die acht, kleine Runden, jede geänderte Frage zum Markt; Arm D nennt keinen Markt und ist nicht gemeint.
- K-fc0ec6 („? …“): vergleich67.py, Tabelle 9, Spalte D. Umfang: die acht, je 216 bis 222 gültige Antworten; ausgeschlossen ist hier jeder andere Auftrag als das Ausrechnen (Wortlaut in Anhang B.6).
- K-6860a3 („? …“): round67/rechnen.json, melden.py: in D rechnen die Agenten nur, geräumt wurde danach. Umfang: die fünf Arme von 6.5.3 und alle anderen Versuche des Artikels.
- K-14d999 („Table 4 compares the rules for each …“): intervalle.py, Tabellen 4 und C.3. Umfang: die acht und die vier, 80 große Runden.
- K-756d94 („? …“): intervalle.py. kein Maß nötig: Zählregel. Umfang: Runden in Tabelle 4.
- K-3aa77e („By the criterion we had written down …“): README „Trial 64“, S1, Tabelle S1: 1.0 % Nullen, 15.8 und 21.8 Punkte weniger Abweichungen. Umfang: acht Modelle, kleine Runden, Pivot-Regel; die anderen 7 verfehlen mindestens eine der beiden Bedingungen.
- K-032139 („We asked other questions in this way …“): README, Aussage A95 zu Versuch 69; Zusatz S8, Tabelle S19. Umfang: die Paare aus 3 Modellen und 9 Fragen, die Frage ohne Zahlung nicht darin. Zählweise: Paare, nicht Modelle: Punktwerte, 24 von 27 höchstens 10 Punkte auseinander.
- K-26ee45 („We name no cause. …“): keine Zählung: der Satz sagt, was nicht gemessen ist. Umfang: die Richtungen ohne beschriebene Zahlung bei den acht.
- K-3311d9 („? …“): vergleich67.py, Zusatz S9: +43.24, +15.77, -14.06, -10.53. Zählweise: nach Punkten: 4 über 10 Punkte, 2 höher und 2 niedriger.
- K-f4ae69 („Figures only worked out, put into the …“); K-540df4 („- Figures only worked out. …“): Überschrift, keine Aussage. Umfang: Arm D von Tabelle 9.
- K-c3ab24 („? …“): gegenproben.py ausrechnen, Zusatz Tabelle S9a. Maß: im Mittel fehlen 0.05 Punkte bei nova-pro, höchstens 0.57 (gemma3-27b). Umfang: Arm D, 30 kleine Runden, drei Läufe.
- K-33d865 („? …“): melden.py, Wortlaut von D in Anhang B.6. Umfang: alle 74 Fragen von Arm D.
- K-9eda26 („80 rounds and three runs showed no …“): intervalle.py, Tabelle 4: -2.43 (-13.20 bis +5.35) und -1.71 (-16.54 bis +9.33). Umfang: gpt-oss-120b, beide einfacheren Regeln gegen die Pivot-Regel.
- K-731ee9 („? …“): round67: jede Zahl ab 2 ist in zwei Teile geteilt. Umfang: die 180 Zahlen der 74 Käufer.
- K-fbeb95 („? …“): Abschnitt 2, Zhu, Shah und Parkes (FT). Maß: mindestens 99 % wahre Meldungen bei den fünf. Umfang: die fünf unter der Pivot-Regel; die Modelle der Quelle sind andere.
- K-82731a („No arm takes reasoning from the five …“): Tabelle 1 und Zusatz S1. Umfang: alle Arme des Artikels; Qwen4-35B-A3B gehört zu keiner der zwei Gruppen.
- K-b99784 („no arm removes that sentence. …“): überholt seit Versuch 75 (Arme `ohne` und `angewiesen`); der Satz ist gestrichen, siehe gegenpruefung-jaamas-v4.md, „Umbau zur dünnen Fassung“.
- K-0bdd82 („Under the pivot rule it also says, …“): melden.py, RULE_TEXT["pivot"]. kein Maß nötig: Wortlaut der Frage. Umfang: jede Frage unter der Pivot-Regel, große und kleine Runden.
- K-d21159 („In rounds without a discount, those of …“): gegenproben.py rabattsatz; round40/spec.json. Umfang: Käufer der großen Runden. Zählweise: Käufer, nicht Modelle: 309 ohne und 286 mit Nachlass.
- K-98c3f7 („The one-sentence reasons are counted by patterns …“): begruendungen/zaehlen.py, Zusatz S14. Umfang: die Sätze der acht auf den großen Runden.
- K-91fc7a („? …“): git log der Skripte und README der Versuche; keine Zählung. Umfang: die im Satz genannten Rechnungen; neu darin der Markt mit den Zahlen aus D.
- K-0d607c („? …“): Aufzählung offener Fragen, keine Zählung. Umfang: was kein Versuch des Artikels misst.
- K-0b8cf8 („in the crossed trial, which asks these …“): vergleich67.zaehlung auf round62/serie-small und round68/serie-a0: Vorzeichen gleich bei den sieben anderen. Umfang: die acht, Frage ohne beschriebene Zahlung gegen Pivot-Regel, an zwei Zeitpunkten gefragt.
- K-453a39 („? …“): gegenproben.py ausrechnen, Zusatz Tabelle S9a: Intervall mit 0.05/8 bei mistral-large-3 0.00 bis +2.03, bei den sieben anderen über null. Umfang: die acht, 29 oder 30 kleine Runden in beiden Armen.
- K-8f4883 („An agent that states to the market …“): Aufbau: Der Agent bekommt den Text der Frage, sonst nichts über die Regel (melden.py). Umfang: alle Fragen zum Markt.
- K-81cdfa („? …“): tabellen_artikel.py, Tabelle 8; Tabelle 2; S13. Umfang: die fünf, Frage wie in Kasten 1, Pivot-Regel, jeder Weg des Aufrufs: mindestens 220 von 222; Arm A von Tabelle 9 (gleiche Zahlen als Vertrag, 95.9 bis 97.7 %) ist eine andere Frage und nicht gemeint.
- K-c7b8e8 („fewer differences stay clear when all are …“): Tabelle 4 (†, 16 Vergleiche zugleich); gegenprobe_ungueltig.py, Zusatz S15. Umfang: die 16 Vergleiche der acht mit der Pivot-Regel; mit den Runden mit ungültiger Antwort 8 statt 9 gezeigt.
- K-769b57 („Checked with the solver, with the others …“): kontrollen_genau.py; Anhang A.3. Umfang: die 74 Käufer der kleinen Runden, die anderen wahr. Zählweise: Käufer am Löser, nicht Modelle: beste Meldung bei 73 von 74.
- K-9db185 („A best statement is every worth less, …“): kontrollen_genau.py; Anhang A.3. Umfang: die 74 Käufer der kleinen Runden, die anderen wahr.
- K-7b1031 („The dot at the upper right stands …“): abbildung1_neu.py; Zusatz S13, Tabelle S26 (595 von 595 je Modell, 100.00 %). Umfang: die Modelle wie aufgerufen am Punkt oben rechts; die drei ohne Texte auf allen 80 großen Runden, ein Lauf.
- K-000546 („The gain of qwen3-235b under pay-as-bid is …“); K-ec11f2 („? …“): gegenprobe_ungueltig.py, Zusatz S15, Tabelle S32. Umfang: ein Modell, 80 große Runden, 240 Runden-Läufe je Regel.
- K-2d1fe7 („How often costs of time are understated …“): intervalle.py, Tabelle C.5, zweiter Teil. Zählweise: Intervall ganz unter null bei 5: glm-5, deepseek-v3.2, qwen3-235b, mistral-large-3, gemma3-27b.
- K-7967ca („If buyers with an invalid answer stay …“): gegenprobe_ungueltig.py, Zusatz S15, Tabelle S31. Umfang: nova-pro und die sieben, 80 große Runden, 240 Runden-Läufe.
- K-2704b0 („It guarantees that no departure gains, and …“): fehler_kosten_gemeinsam.py, S7: keine mit Gewinn. Umfang: 7436 von 7657 abweichenden Antworten der acht auf den großen Runden, im Satz genannt; der Rest liegt in Runden-Läufen mit einer ungültigen Antwort.
- K-9b6cdd („Among our rounds, the same seven of …“): gegenproben.py knappheit, Tabelle S33. Zählweise: Intervall ganz unter null bei 7 in jeder der vier Hälften, dieselben sieben.
- K-712ba9 („On the small rounds, in seconds throughout, …“): zaehlweise.py, Tabelle C.10: +5.19 (-1.44 bis +13.29). Umfang: die acht zusammen, 30 kleine Runden, drei Läufe; gemma3-27b allein +28.96 (+9.75 bis +55.04).
- K-d89dde („? …“): Tabellen 4 und 5; frage_ueberschuss.py, Tabelle S3c. neu geprüft: je Weg mindestens eines der acht ohne gezeigten Gewinn (Regeln: gpt-oss-120b; Mittelwerte: nova-pro; Frage: jede hilft höchstens 3). Umfang: acht Modelle; zwei Regeln und Mittelwerte auf 80 großen, die Frage auf 30 kleinen Runden.
- K-03f202 („And the question should still ask for …“): Tabelle S2, zaehlweise.py. Zählweise: Intervall ganz unter null bei 4, bei den anderen 4 enthält es null.
- K-185619 („of the one for a gap that …“): round68/README.md; Zusatz S3. Umfang: von den zwei Teilen der Vorhersage „models“ kam einer: keines über 90 %; die Reihenfolge hielt nicht (Rangkorrelation 0.28 bis 0.69).
- K-c618f1 („? …“): Tabellen 4 und 5; frage_ueberschuss.py, Tabelle 7. neu geprüft: je Weg mindestens eines der acht ohne gezeigten Gewinn (Regeln: gpt-oss-120b; Mittelwerte: nova-pro; Frage: jede hilft höchstens 3). Umfang: acht Modelle; zwei Regeln und Mittelwerte auf 80 großen, die Frage auf 30 kleinen Runden.
- K-063f14 („? …“): round70/auswertung70.py, Tabelle S5. Maß: 40.28 bis 82.71 Punkte des Optimums weniger.
- K-31fe39 („with seven of the eight it fell …“): tabelle_warteschlangen.py, Tabelle 5, Spalte „less the informed queue“. Zählweise: Intervall ganz unter null bei 7, bei nova-pro ganz darüber.
- K-646842 („? …“); K-70b395 („Under all three rules, a market is …“): folgt aus dem Verfahren: Der Zuschlag wird genau aus den Meldungen gerechnet (Abschnitt 3); Tabelle 2: 40.77 bis 100.00 % unter der Pivot-Regel, ebenso weit auseinander unter den zwei anderen. Umfang: unsere drei Regeln, Meldungen an ein exaktes Lösen; „good“ meint gut genug für den Zuschlag, nicht wahr (nova-pro: 98.17 %).
- K-8b1000 („Under pay-as-bid their shares of true statements …“): anhang C, Tabelle C.1 (nova-pro -35.0 Punkte als größter Rückgang der acht, haiku -66.7 als kleinster der vier) und C.5. Zählweise: nach Punkten, Abstand höchstens 5.5.
- K-685e88 („Averages help six of the eight; …“): tabelle_warteschlangen.py, Tabelle 5, letzte Spalte. Zählweise: Intervall ganz unter null bei 6; gpt-oss-120b nicht gezeigt, nova-pro darüber.
- K-0168b9 („With agents like seven of the eight, …“): tabelle_warteschlangen.py, Tabelle 5; Tabelle 2. Zählweise: Intervall unter der informierten Warteschlange bei 7; nova-pro liegt darüber.
- K-b76ce9 („Where only some round-runs count, its value …“): S6; Tabelle C.6 und Tabelle 6. Umfang: die Vergleiche mit der informierten Warteschlange in 6.3.
- K-fe24b8 („Where an interval holds zero, we say …“): Festlegung für den Text. Umfang: die Intervalle des Artikels.
- K-8372ba („Only the paragraph on what the buyer …“): Anhang B.3. Umfang: die Kontrollen von Abschnitt 5.
- K-478e2b („So only a few buyers tell the …“): round61/README.md: 16, 5, 6 und 2 von 74. Umfang: die 74 Käufer der kleinen Runden.
- K-17a713 („The statement each explanation predicts (–: none). …“): Anhang A.3 und Versuchsprotokoll, Vorhersagen zu Versuch 61. Umfang: die fünf Erklärungen in Kasten 4.
- K-67b156 („By model, the costs of time alone …“): intervalle.py, Tabelle C.2. Umfang: acht Modelle, große Runden, Pivot-Regel. Zählweise: Intervall ganz über null.
- K-9975f2 („Many of these misstatements are zeros: for …“): intervalle.py, Tabelle C.11: 57.7, 57.7, 72.7, 98.6 und 81.6 %. Umfang: acht Modelle, große Runden, Pivot-Regel. Zählweise: Intervall ganz über der Hälfte.
- K-2309b3 („Over all eight, the orders with a …“): geldfluss/zeichnen_herkunft.py, Tabelle S25, Zeile „all eight“. Umfang: acht Modelle zusammen, 1846 Runden-Läufe, Pivot-Regel. Zählweise: Summe über alle acht, nicht je Modell.
- K-2ca74a („On the small rounds, in seconds throughout, …“): intervalle.py, Tabelle C.10. Umfang: acht Modelle zusammen, 30 kleine Runden, Pivot-Regel. Zählweise: Intervall über alle acht zusammen.
- K-3e2266 („Its pivot market reaches 92.92 % of …“): intervalle.py, Tabelle C.6: -3.77 (-10.01 bis +0.65). Umfang: Qwen4-35B-A3B, 73 Runden, ein Lauf.
- K-9be051 („Two of the three ways use a …“): S6, Verfahren; tabelle_warteschlangen.py. Umfang: die drei Wege in 6.3. Zählweise: Aufzählung der Wege, keine Zählung über Modelle.
- K-fa15ae („no one weighs one buyer's need against …“): S6, Verfahren: jeder Auftrag wählt allein, zu Listenpreisen. Umfang: die Warteschlange der Runden, keine Zählung über Modelle.
- K-327dcf („That is most of the 3.76 points …“): gerechnet: 100 - 96.81 = 3.19 und 100 - 96.24 = 3.76. Umfang: 80 große Runden, wahre Werte, die Mittel gegen die informierte Warteschlange. Zählweise: gerechnet aus zwei Anteilen, keine Zählung über Modelle.
- K-7badae („If every cost of time is taken …“): ohne_dringlichkeit.py: 2.86 und, Käufer in umgekehrter Folge, 10.72 %. Umfang: 80 große Runden, wahre Werte, zwei Reihenfolgen.
- K-1691a7 („The agent is still asked for its …“): zaehlweise.py, Tabelle S2: -14.5, -9.2, -22.1 und -23.0. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall ganz unter null.
- K-56ceb5 („It either chooses an option, or none, …“): S6, Verfahren. Umfang: die zwei Fragen der Warteschlange, keine Zählung über Modelle.
- K-4d4b8c („All arms serve the same orders in …“): S6, Verfahren: eine gezogene Reihenfolge je Lauf. Umfang: die vier Arme der Warteschlange.
- K-4218e0 („Choosing ends lower than stating for 6 …“): round70/auswertung70.py, S6, Tabelle S5. Umfang: acht Modelle, große Runden, ohne Platz zum Rechnen, Runden-Läufe mit allen Antworten gültig in beiden Armen. Zählweise: Intervall ganz unter null.
- K-33257d („These differences are over three runs and …“): round70/auswertung70.py, S6. Umfang: die Differenzen nach Tabelle 6, Runden-Läufe mit allen Antworten gültig.
- K-6c740d („None of the four arms there and …“): Tabellen 2, 5 und 6: je Arm der Abstand zur informierten Warteschlange. Umfang: acht Modelle, vier Arme und vier Wege des Markts. Zählweise: nach Punkten.
- K-d00a3e („We changed the question in three ways, …“): Anhang B.4, Tabelle S4. Umfang: acht Modelle, kleine Runden, drei Läufe. Zählweise: alle acht je Arm gefragt.
- K-ae1d53 („With the costs of time left out, …“): Tabelle S2: 28.4 bis 77.9 % ohne Zeitkosten in der Frage. Umfang: acht Modelle, kleine Runden, Pivot-Regel.
- K-ac6adc („With the costs of time explained the …“): frage_ueberschuss.py. Umfang: acht Modelle, kleine Runden, dieselben Runden. Zählweise: Intervall.
- K-842544 („? …“): S1, Tabelle S1: 1.0 % Nullen, 15.8 und 21.8 Punkte weniger Abweichungen. Umfang: acht Modelle, kleine Runden, Pivot-Regel; die anderen 7 verfehlen mindestens eine der beiden Bedingungen.
- K-a2add7 („For none of the eight is this …“): zaehlweise.py, Tabelle S2. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall.
- K-ba50c6 („on all 80 large rounds S13). …“): auswertung_rest.py, S13. Umfang: haiku, sonnet und opus, 80 große Runden.
- K-dbffd9 („None of these differences is shown to …“): auswertung69.py, S8: beide Texte zugleich entfernt, Konto, Tag und Fassung anders. Umfang: haiku, sonnet und opus, 28 Paare von Modell und Frage.
- K-ddff4c („In a later run Qwen4-35B-A3B reasoned before …“): qwen4_denken.py, Tabelle S2b: 148 von 148 Antworten am Ende des Limits. Umfang: Qwen4-35B-A3B, 74 Käufer, zwei Fragen, ein Lauf.
- K-30afc3 („We describe other payments to separate the …“): Anhang B.3. Umfang: die Fragen von 6.5.1 und 6.5.2.
- K-df2c7b („Over all buyers haiku states it in …“): saetze_artikel.py: 207 bis 222 von 222. Umfang: haiku, fünf Fassungen, kleine Runden, drei Läufe.
- K-e1f449 („A model that only rescales would not …“): Kasten 4, Zeile „rescales“: unter der verschobenen Zahlung die wahren Zahlen. Umfang: Vorhersage, keine Zählung über Modelle.
- K-e18f1c („In every other trial a truthful statement …“): Anhang B: nur die Fragen von B.6 (Versuch 67) geben die Zahlen nicht an. Umfang: alle Versuche des Artikels außer 67; Vorhersage für einen Agenten, der nur zurückgibt.
- K-dff863 („There are five arms, three runs each, …“): vergleich67.py; Anhang B.6. Umfang: Versuch 67, kleine Runden.
- K-39b399 („- D, work them out: the contracts …“): Anhang B.6, D. Umfang: die Frage D.
- K-ef452e („With the figures told only in parts …“): saetze_artikel.py. Umfang: haiku, sonnet und opus, 222 Antworten je Modell.
- K-02e90e („But it can test an agent before …“): Abschnitt 4: ein Modell je Runde. Umfang: unsere Versuche; Rat, keine Zählung.
- K-6a6850 („Most departures of the eight cost their …“): zerlegung_verlust.py und Tabelle 2: 1.83 bis 59.23 %; 6.1, Zählung der Abweichungen ohne eigenen Verlust. Umfang: acht Modelle, große Runden, Pivot-Regel, alle Käufer zugleich.
- K-45bc2f („How many rounds that takes is not …“): Abschnitt 4: ein Modell je Runde. Umfang: unsere Versuche; Grenze des Rats, keine Zählung.
- K-c60131 („? …“): intervalle.py, Tabelle 4: -2.43 (-13.20 bis +5.35) und -1.71 (-16.54 bis +9.33). Umfang: gpt-oss-120b, große Runden, zwei Vergleiche.
- K-7a7047 („? …“): ohne_dringlichkeit.py: 2.86 und, Käufer in umgekehrter Folge, 10.72 %. Umfang: 80 große Runden, wahre Werte, zwei Reihenfolgen.
- K-d035f4 („? …“): zaehlweise.py, Tabelle S2: -14.5, -9.2, -22.1 und -23.0. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall ganz unter null.
- K-c80e43 („? …“): Anhang B. Umfang: alle Fragen: der Agent bekommt nur den Text.
- K-10b71e („When twice or half the payment was …“): round61/README.md und vergleich67.py: 0 bis 2 falsche unter der Pivot-Regel; Tabelle 8. Umfang: opus und beide Gemini-Modelle, kleine Runden.
- K-93adb3 („? …“): round70/auswertung70.py, S6, Tabelle S5. Umfang: acht Modelle, große Runden, ohne Platz zum Rechnen. Zählweise: Intervall.
- K-2f082d („The market loses all the same: with …“): Tabelle 3, zerlegung_verlust.py. Umfang: die acht, große Runden, Pivot-Regel, alle Käufer zugleich.
- K-7090cb („? …“): Tabellen 7 und S3a: höchstens 75.0 % wahre Meldungen. Umfang: acht Modelle, kleine Runden, die Arme von 6.4.
- K-3c6ea3 („another question or way of asking, for …“): Kasten 3. Umfang: die Arme von Abschnitt 6.4 für die acht; haiku, sonnet und opus ohne die Texte auch auf den großen Runden.
- K-3bfc39 („? …“): Kasten 1 und Anhang B: die Antwort hat nur diese Felder. Umfang: alle Fragen des Markts; ein Auftrag ohne Zeitkosten hat nur den Wert.
- K-9605b7 („This is one of two amounts: a …“): SPEC der Gebotssprache in auction, `examples/`. Umfang: keine Zählung: Definition.
- K-5e070c („? …“): Kasten 3; Ergebnisdateien der Versuche 62 bis 69. Umfang: die Arme von 6.4.1 und 6.4.2 auf den kleinen Runden.
- K-d18472 („? …“): Proposition 1(a), Anhang A. Umfang: jede Meldung.
- K-23c487 („? …“): wahl_oder_meldung.py, Wortlaut in S6. Umfang: keine Zählung: die Frage lässt „none“ zu.
- K-8f83a8 („? …“): nachlesen_tabelle.py, S4. Umfang: acht Modelle, gekreuzter Versuch, zweites Lesen. Zählweise: Intervall.
- K-bbf11e („? …“): Corollary, Anhang A.3; kontrollen_genau.py. Umfang: keine Zählung: was die beiden Erklärungen vorhersagen (Kasten 4).
- K-0d4a4a („The predictions were written down before the …“): Versuchsprotokoll in auction (Versuche 61, 62, 65); vom Leser am 25.12. nachgesehen. Umfang: Kontrollen; für haiku, sonnet und opus nur zwei der Erklärungen und nur die doppelte und halbe Zahlung.
- K-8ef6dd („undoes the arithmetic was named only afterwards. …“): Versuchsprotokoll in auction. Umfang: eine der fünf Erklärungen.
- K-8d7527 („? …“): Versuchsprotokoll in auction, Versuch 62. Umfang: keine Zählung: was vorhergesagt war.
- K-e62951 („We count the true statements among a …“): tabellen_artikel.py. Umfang: keine Zählung: Definition der beiden Maße.
- K-5528fe („The rows of Table 2 are the …“): Tabelle 2, tabellen_artikel.py tab4. Umfang: keine Zählung: gemini-neon-high wurde auf den großen Runden nicht gefragt. Zählweise: welche Modelle gefragt wurden.
- K-586d80 („Only under the pivot rule can a …“): Proposition 1(a); abbildung-regeln.py zeigt für die anderen beiden Regeln je ein Beispiel mit Gewinn. Umfang: jede Meldung unter der Pivot-Regel; für die anderen genügt ein Beispiel.
- K-349b8b („Four of the five. …“): Tabelle 2. Umfang: Überschrift; die vier sind im nächsten Satz genannt. Zählweise: welche Modelle auf den großen Runden gefragt wurden.
- K-388948 („haiku, sonnet, opus and gemini-hydrogen-low state the …“): saetze_artikel.py: 2380 von 2380. Umfang: vier Modelle, 595 Käufer, ein Lauf, große Runden.
- K-2ad877 („Under the pivot rule it states the …“): Tabelle 2: 491 von 588; die acht höchstens 68.9 %, die vier 100 %. Umfang: Qwen4-35B-A3B gegen die acht und gegen vier der fünf, große Runden. Zählweise: nach Punkten.
- K-fa9531 („It states the truth only somewhat less …“): Tabelle 2: 83.5 gegen 74.6 und 74.2 %. Umfang: Qwen4-35B-A3B, große Runden, ein Lauf.
- K-d7f337 („We give what the buyers keep in …“): geldfluss/zeichnen.py, S11. Umfang: keine Zählung: der Nenner.
- K-8d45b4 („? …“): zaehlweise.py, Tabelle S2: -14.5, -9.2, -22.1 und -23.0. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall ganz unter null.
- K-cc94c6 („? …“): wahl_oder_meldung.py, Wortlaut in S6. Umfang: keine Zählung: der Aufbau.
- K-984090 („? …“): round70, round71: dieselben Fragen und dieselbe Reihenfolge je Lauf. Umfang: alle vier Arme der Warteschlange mit Agenten; mit Platz zum Rechnen beim Melden zwei statt drei Läufe.
- K-f907cc („? …“): round70/auswertung70.py, S6. Umfang: keine Zählung: die Auswahl der Runden.
- K-80097b („? …“): round70/auswertung70.py, S6, Tabelle S6. Umfang: acht Modelle, große Runden, ohne Platz zum Rechnen, Runden-Läufe mit jeder Antwort lesbar in beiden Armen. Zählweise: Intervall; alle 8 zugleich geprüft ergibt dasselbe.
- K-af0ec3 („? …“): round72/auswertung72.py, Tabelle 6 und S15; Tabelle 5. Umfang: acht Modelle, je vier Wege; am weitesten kommen Mittelwerte (5) und Wählen mit Platz (6). Zählweise: nach Punkten, Grenze 5 Punkte.
- K-9e0a3d („? …“): zaehlweise.py, Tabelle S2. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall; gemma3-27b +9.0 mit unterer Grenze 0.0.
- K-050582 („In the agent queue, room to reason …“): round71/auswertung71.py, Tabelle S10. Umfang: acht Modelle, große Runden. Zählweise: Intervall ganz über null; gpt-oss-120b schließt null ein.
- K-13be8d („kimi-k2.5 and deepseek-v3.2 state the truth less …“): Tabelle 7; Intervalle des Überschusses: frage_ueberschuss, S4. Umfang: zwei Modelle, erster Versuch und gekreuzter Versuch. Zählweise: Intervall für den Überschuss, mehr als 10 Punkte für die Meldungen.
- K-5ff6bf („None of our ways switches reasoning off …“): denken63.json.gz; rest.json.gz; S1. Umfang: haiku, sonnet und opus; ohne Token für Nachdenken nur bei opus: 115 von 222 und 101 (60 + 41) von 595.
- K-f1bec1 („All of these are true statements. …“): denken63.json.gz und rest.json.gz: 115 von 115, 60 von 60, 41 von 41. Umfang: opus ohne beide Texte, Pivot-Regel, Antworten ohne Token für Nachdenken.
- K-ff1c72 („? …“): round69/qwen4_denken: S2, Tabelle S2b: 98.61 gegen 92.17; die drei Läufe ohne 94.71, 98.10 und 83.68 %. Umfang: Qwen4-35B-A3B, 28 kleine Runden, ein Lauf gegen drei. Zählweise: „one of the three“ zählt Läufe, nicht Modelle.
- K-ae9fd7 („? …“): Versuchsprotokoll in auction, Versuch 68; S3: eines stieg um mehr als 20 Punkte (qwen3-235b), Rangkorrelation 0.28 bis 0.69. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: nach Punkten, wie vorhergesagt.
- K-d2b08b („? …“): S3: eines stieg um mehr als 20 Punkte; höchster Anteil 75.0 %, also keines über 90 %; Rangkorrelation 0.28 bis 0.69. Umfang: acht Modelle, vier Arme, kleine Runden, Pivot-Regel.
- K-61565a („Taken together, no arm shows that one …“): Kasten 3; S1 bis S3. Umfang: alle Arme von 6.4.2; der mit eingebautem Nachdenken lief ab 2048 Tokens nicht weiter.
- K-cfd54e („? …“): saetze_artikel.py; kontrollen_genau.py. Umfang: haiku, kleine Runden, fünf Texte, je 222 Antworten.
- K-1e5d53 („The truth is not every model's default. …“): saetze_artikel.py: opus 127 von 222 ohne beide Texte, gemini-neon-high 10 von 55. Umfang: zwei Gegenbeispiele unter den fünf.
- K-0ee2a4 („sonnet and haiku, also without the tool's …“): saetze_artikel.py: 218 und 222 von 222, 71 von 74. Umfang: drei der fünf, kleine Runden, ohne genannte Zahlung.
- K-c6f6dd („? …“): intervalle.py, Tabelle C.2. Umfang: acht Modelle, große Runden. Zählweise: Intervall ganz über null.
- K-8fe358 („? …“): Anhang B. Umfang: alle Fragen außer B, C und D in Abschnitt 6.5.3; A nennt dieselben Zahlen als Vertrag.
- K-20443a („? …“): vergleich67.py, Tabelle 9, Arm D: deepseek-v3.2, nova-pro, gemma3-27b 71.3 bis 88.3 %. Umfang: die vier mit Intervall ganz unter null in B gegen A, ohne kimi-k2.5. Zählweise: Intervall (B gegen A).
- K-e1c0b4 („? …“): fehler_kosten_gemeinsam.py: 63.4 %; Tabelle 3. Umfang: die acht zusammen, große Runden, Pivot-Regel, 7436 von 7657 abweichenden Antworten; je Modell 51.4 bis 89.3 %.
- K-7b803a („? …“): zaehlweise.py, Tabelle S2: -14.5, -9.2, -22.1 und -23.0. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall ganz unter null.
- K-13e78e („? …“): Kasten 1 und Anhang B. Umfang: alle Fragen.
- K-74a986 („How much it would change if the …“): Anhang C, Kopf; intervalle.py zieht nur Runden oder Käufer. Umfang: alle Intervalle des Artikels.
- K-a6e197 („Average amounts are not the same as …“): mittlere_dringlichkeit.py. Umfang: 80 große Runden: 96.81 % mit Mittelwerten gegen 2.86 oder 10.72 % mit 0.
- K-45cd99 („? …“): mittlere_dringlichkeit.py, README von auction (2.86 und 10.72 %; 96.81 % mit Mittelwerten). Umfang: 80 große Runden, wahre Werte.
- K-50c784 („no trial separates the two. …“): Kasten 3: kein Arm nimmt den fünf das Nachdenken oder gibt den acht ein Werkzeug. Umfang: alle Versuche des Artikels.
- K-23cbc1 („? …“); K-feaeeb („? …“): Tabellen 4, 5, 7, S2, S3a und S10. Umfang: alle Änderungen, die an den acht gemessen oder gerechnet sind: zwei Regeln, mittlere Zeitkosten, andere Fragen auf den kleinen Runden, selbst wählen. Zählweise: „several“: Regeln, mittlere Zeitkosten, Fragen und selbst wählen helfen je mindestens einem Modell; dieselben Zahlen in der Warteschlange und die Zeitkosten aus der Frage nehmen helfen gezeigt keinem; keine bringt alle acht zur Wahrheit oder an den Vergleichswert.
- K-0c4632 („? …“); K-4fabfd („For six of the eight, misstated costs …“); K-75c8ec („? …“): intervalle.py, Tabelle C.2. Umfang: acht Modelle, große Runden, im Satz genannt. Zählweise: Intervall ganz über null; auf den kleinen Runden nur gemma3-27b (zaehlweise.py, Tabelle C.10).
- K-dcda46 („? …“): Arme ohne Zahlung: 6.5.2; Vorhersagen: S10. Umfang: die Arme von Abschnitt 5 und 6.5; vier Ausnahmen ohne Vorhersage stehen in S10.
- K-4515f2 („In their own experiment, where the subjects …“): Cason u. a., Arbeitspapier 1165, S. 19 („we provided no explanation“) und S. 20 (90 von 180 Paaren). Umfang: Treatment P, alle 180 Paare.
- K-3b1d9f („Whether the finding rests on the unit …“): intervalle.py, Tabelle C.2; zaehlweise.py, Tabelle C.10. Umfang: die sechs, bei denen die großen Runden es zeigen; für eines davon (gemma3-27b) zeigen es auch die kleinen. Zählweise: Intervall.
- K-d3e397 („Of the true figures, each agent sees …“): `cases.json` und Texte der Versuche 35, 42, 45 und 62. Umfang: alle 2525 Fragen; gesucht sind Werte über 300 der anderen Käufer im Text: 6 Treffer, alle die Zahl 1000 aus „per 1000 ms“.
- K-a3e5a8 („And the surplus does not say who …“): geldfluss/zeichnen.py, Tabelle S24: kleinster Wert 77 (von 79 bei qwen3-235b, von 80 bei glm-5). Umfang: die acht, große Runden mit gültigen Läufen unter beiden Regeln. Zählweise: eine Runde zählt einmal, Mittel ihrer Läufe.
- K-31cf18 („under the other two rules the example …“): abbildung-regeln.py; Proposition 1(a). Umfang: das gebaute Beispiel; für die Pivot-Regel gilt der Satz allgemein, für die anderen beiden nur das Beispiel.
- K-b95472 („Bottom: the bills when all state their …“): abbildung-regeln.py. Umfang: das gebaute Beispiel, drei Käufer, wahre Meldungen.
- K-eeaad5 („by the estimates the direction is the …“): zaehlweise.py, Tabelle C.10. Umfang: acht Modelle, 30 kleine Runden, Pivot-Regel. Zählweise: beide im Satz: nach Punkten sechs, nach Intervall eines.
- K-30e0c9 („? …“); K-25b309 („? …“): zaehlweise.py, Tabellen C.5 (zweiter Teil) und 4. Umfang: fünf Modelle einzeln genannt; für mistral-large-3 schließt der Unterschied im Überschuss null ein (-8.68, -23.50 bis +3.59). Zählweise: Intervall ganz unter null; nova-pro (-1.26) schließt null ein.
- K-122b7d („counted are 7436 of 7657, those in …“); K-f352d6 („? …“): fehler_kosten_gemeinsam.py: 63.4 % ohne Kosten, keine mit Gewinn. Umfang: 7436 von 7657 abweichenden Antworten der acht auf den großen Runden: die in Runden-Läufen, in denen jede Antwort gültig ist; im Satz genannt.
- K-cbb845 („? …“): intervalle.py, Tabellen 4 und C.3. Umfang: acht Modelle, zwei Regeln, 16 Vergleiche; bei qwen3-235b und gemma3-27b erreichen beide Regeln mehr. Zählweise: Intervall ganz über null; drei mit 16 Vergleichen zugleich.
- K-e7ed2b („With the payment left out, two of …“): kontrollen_genau.py: opus 95 von 222 ohne, 19 von 222 mit den Texten; gemini-neon-high 45 von 55 Käufern. Umfang: fünf Modelle, ohne genannte Zahlung. Zählweise: opus und gemini-neon-high namentlich; die drei anderen 0 bis 8 von 222 und 3 von 74.
- K-14e422 („? …“); K-aeedcf („Five models called through their providers' tools …“): saetze_artikel.py, Tabellen 2, 8 und S19. Umfang: fünf Modelle, Pivot-Regel, Fragen mit den Zahlen darin: zwei Ausnahmen (haiku 220 von 222); mit Verträgen statt Zahlen weniger, siehe nächste Zeile.
- K-0c8b80 („With room, choosing ends at most 1.48 …“): round72/auswertung72.py, Tabelle 6 und S15. Umfang: mit Platz zum Rechnen, drei Läufe. Zählweise: nach Punkten, die Grenze (1.48) steht im Satz; die Grenze von 5 Punkten stand vor den Aufrufen in den Vorhersagen von Versuch 70, nur die Auswahl des besten Wegs je Modell kam nach den Ergebnissen (Abschnitt 8).
- K-c715f1 („With half or twice these averages it …“): mittlere_dringlichkeit.py, README von auction; das Zusatzmaterial nennt halbe und doppelte Beträge nicht. Zählweise: Intervall mit halben und doppelten Beträgen.
- K-89cbf4 („? …“); K-502877 („? …“): nachdenken_acht.py; Tabelle der Wege des Aufrufs. Umfang: fünf Modelle: kein Arm schaltet ihr Nachdenken ab; acht: kein Arm gibt ihnen ein Werkzeug. Zählweise: „one of the eight“ benennt gemma3-27b.
- K-37c712 („Under the pivot rule the five state …“); K-2b3674 („Under the stated pivot rule all five, …“): saetze_artikel.py, Tabelle 8 und S19; „ways just counted“: haiku, sonnet, opus ohne die Texte, beide Gemini. Umfang: fünf Modelle auf den kleinen Runden, jede Art des Aufrufs aus Tabelle 8.
- K-584fe9 („? …“); K-5ceb51 („Eight further models, called through a cloud …“): tabellen_artikel.py tab4: 20.7 bis 68.9 %. Umfang: acht Modelle, Pivot-Regel, große Runden, gültige Antworten; andere Regeln und kleine Runden sagt der Satz nicht.
- K-50531c („? …“); K-f3ce69 („Asked to choose a supplier, 6 of …“): round70/auswertung70.py, Tabelle 6 und S6. Zählweise: Intervall ganz unter null (40.28 bis 82.71 Punkte).
- K-8f19da („all 8 tested at once give the …“): round70/auswertung70.py und round72/auswertung72.py; der Satz steht zweimal in 6.3. Umfang: 8 Vergleiche zugleich, jeder Versuch für sich.
- K-5f459f („Misstated costs of time cost more than …“): zerlegung_verlust.py, Tabelle 3. Zählweise: nach Punkten sieben, nach Intervallen sechs; beides steht im Satz und im nächsten.
- K-4f8a07 („with seven of the eight it falls …“); K-6d3644 („The pivot market with the statements of …“); K-352428 („Seven of the eight stay below the …“); K-f66990 („Under every rule seven of the eight …“): intervalle.py, Tabelle C.6. Umfang: drei Regeln, große Runden. Zählweise: Intervall ganz unter null unter jeder der drei Regeln; nova-pro ist die Ausnahme.
- K-1f35a8 („nova-pro stays below it under list prices …“): intervalle.py, Tabelle C.6. Umfang: nova-pro unter allen drei Regeln: +1.94 und +1.77 über, -38.51 unter der Schlange.
- K-d37eae („In this comparison, decided on after Table …“): intervalle.py, Tabellen 4 und C.3. Umfang: acht Modelle, zwei Regeln; 16 Vergleiche zugleich für die Zahl 3. Zählweise: Intervall ganz über null; danach zusätzlich mit 16 Vergleichen zugleich.
- K-ce54fb („With all 16 comparisons tested at once …“); K-ccdd41 („† for the eight: the interval does …“); K-39195e („for kimi-k2.5 and nova-pro also with all …“): intervalle.py, Tabelle C.3. Umfang: 16 Vergleiche der acht; die vier Modelle der Werkzeuge gehören nicht dazu.
- K-b3d5f6 („List prices also reach less than the …“): intervalle.py, Tabelle 4. Zählweise: Intervall.
- K-441781 („For six of the eight, the market …“); K-02db2d („For six of the eight, average amounts …“): tabelle_warteschlangen.py, Tabelle 5. Zählweise: Intervall ganz über null, auch bei 8 Vergleichen zugleich.
- K-a91e19 („That is more than with the stated …“); K-3fdb5c („The market is above it for 4 …“): tabelle_warteschlangen.py, Tabelle 5. Umfang: 8 Vergleiche der Spalte zugleich; die Zählung je Modell steht im Satz. Zählweise: Intervall, 3 mit allen 8 zugleich.
- K-4799a1 („And the five are not always truthful: …“); K-008e02 („A missing one matters too: two of …“): kontrollen_genau.py: opus 95 von 222 ohne, 19 von 222 mit den Texten, gemini-neon-high 45 von 55; die drei anderen 0 bis 8 von 222 und 3 von 74. Umfang: fünf Modelle ohne beschriebene Zahlung, kleine Runden. Zählweise: Anteil der Antworten unter dem Wert, kein Vergleich zweier Arme.
- K-e456cd („opus without the tool's text and the …“): kontrollen_genau.py, tabellen_artikel.py tab2. Zählweise: Käufer von gemini-neon-high, keine Modelle.
- K-3bdc14 („both state less than the worth (opus …“): tabellen_artikel.py tab2, saetze_artikel.py. Umfang: Gegenbeispiele opus (127 von 222) und gemini-neon-high (10 von 55); „no answer with a gain“: alle Antworten von opus ohne die Texte ohne beschriebene Zahlung.
- K-fd276d („Reading the last whole object instead moves …“): nachlesen_tabelle.py: 390 von 73198, höchstens 2.40 Punkte. Umfang: 35 Serien mit mindestens einer Änderung; nicht die Versuche 70 bis 72, die das letzte Objekt lesen; Tabellen 2, 3, 7, 8, 9 und S3a. Zählweise: Antworten, keine Modelle.
- K-977ba8 („The solver is checked against complete enumeration …“): zweiter_loeser.py: 80 von 80. Umfang: 80 große Runden, nicht die kleinen.
- K-79f796 („Every count of a table comes from …“): Skripte zu den Tabellen 2 bis 9, S4 nennt sie. Umfang: Tabellen mit Zählungen; Tabelle 1 beschreibt nur.
- K-4a3080 („? …“); K-7d0a59 („A worth of 100 or less, which …“): kontrolle61.py, kontrollen_genau.py. Zählweise: Käufer der kleinen Runden, keine Modelle.
- K-b10e25 („True statements of the valid answers under …“); K-266d59 („its surplus is over 73, 75 and …“); K-47f065 („"rounds": those with a round-run with every …“): tabellen_artikel.py tab4, intervalle.py: Nenner in der Beschriftung. Umfang: jede Zelle der Tabelle, Ausnahme im Satz genannt.
- K-2e7d55 („The first four models are at the …“): README „Trial 44“, Tabelle 2: 2380 von 2380. Umfang: vier Modelle, große Runden, Pivot-Regel; gemini-neon-high ist dort nicht gefragt.
- K-996465 („Under pay-as-bid all four understate (mean stated …“): saetze_artikel.py, Abschnitt 6.1. Umfang: vier Modelle, pay-as-bid, große Runden, ein Lauf.
- K-aeb3c0 („Repeating 16 of the rounds three times …“); K-348f30 („? …“): README „Trial 47“: 1107 von 1107; wiederholung.py. Umfang: 16 große Runden, drei Läufe, drei Modelle.
- K-a99d67 („? …“): tabelle62.py, Tabelle C.5. Zählweise: nach Punkten mit der Grenze im Satz (höchstens 5.5); „about as often“ ist kein Nachweis der Gleichheit.
- K-ca1db8 („With all buyers stating at once the …“): tabelle62.py; intervalle.py. Umfang: alle Käufer melden zugleich, acht Modelle, große Runden, Pivot-Regel. Zählweise: nach Punkten; der nächste Teilsatz nennt die drei mit Intervall.
- K-898661 („Where the loss of the eight under …“); K-bac458 („Each round-run is cleared again with only …“); K-7f1aee („With only the costs of time as …“); K-461894 („with only the worths, 7.38 % (Table …“): zerlegung_verlust.py: 1846 Rundenläufe, 22.50 und 7.38 %. Umfang: acht Modelle, große Runden, nur Rundenläufe mit allen Antworten gültig, wie in der Beschriftung.
- K-465946 („The cost of being late has no …“): zeitfelder.py: 0.2 bis 67.4 % und 2.4 bis 58.8 %. Umfang: acht Modelle, große Runden; „no unit“ ist Wortlaut der Frage.
- K-e8cabd („And the more buyers of a model's …“): gemischte_maerkte.py, Tabelle S18: acht mal drei Zellen, jede steigt an jeder Stufe. Umfang: 24 Zellen, eine Ziehung je Runde, nach Punkten; steht im Satz.
- K-fabf34 („Per model as called: the share of …“); K-6c4cc0 („? …“): abbildung1_neu.py. Umfang: Punkte der Abbildung, Zahl aus Tabelle 8 und 2.
- K-1cb978 („For none of the 4 models with …“): intervalle.py, Tabelle C.6: -4.88, -13.51, -16.21, -11.18. Umfang: die 4 Modelle mit einer besseren Regel, je die bessere; Intervall unter null.
- K-a6c735 („Choosing then ends higher than without room …“): round71/auswertung71.py, Tabelle S10. Zählweise: Intervall ganz über null.
- K-e2577c („This fits the first reading for five …“): round71/auswertung71.py, Tabelle S11; als Lesart gekennzeichnet („fits“). Zählweise: fünf wählen mit Platz höher und meist den besten Weg; gemma3-27b lässt den Auftrag auch ohne lohnenden Weg meist ausführen.
- K-0e29ef („gemma3-27b still mostly has the order done …“): round71/auswertung71.py: „none“ in 33.4 %. Umfang: gemma3-27b, Entscheidungen, in denen kein Weg seinen Preis wert ist.
- K-42c8a0 („With room to reason, stating itself changes, …“): round72/auswertung72.py, Tabelle S13. Zählweise: Intervall; vier mehr, drei weniger, glm-5 schließt null ein.
- K-5a77f3 („The same 3 state every figure of …“): round72/auswertung72.py, Tabelle S14. Umfang: die 3 Modelle davor; „every figure“ ist das Maß: alle Zahlen eines Auftrags.
- K-a6dc10 („Choosing ends above stating for 5 of …“); K-347040 („Without room 6 of the eight chose …“): round72/auswertung72.py und round70/auswertung70.py. Zählweise: Intervall.
- K-e6d5b8 („So no way of using the agents …“): round72/auswertung72.py, Tabelle 6 und S15. Umfang: vier Arten, die Agenten zu nutzen; andere sind nicht gemessen. Zählweise: nach Punkten mit der Grenze im Satz (1.48, 5 Punkte); die Grenze 5 stammt aus der Zeit nach den Ergebnissen, Abschnitt 8.
- K-abc736 („Choosing with room ends above the pivot …“): round71/auswertung71.py, Tabelle S12. Zählweise: Intervall; eins darunter, gemma3-27b schließt null ein.
- K-a2c377 („For the others the interval of the …“): frage_ueberschuss.py. Umfang: fünf Arme, 23 bis 30 Runden mit allen Antworten gültig. Zählweise: Intervall.
- K-c3b4ce („With the costs of time explained or …“): tabellen_artikel.py tab3 und tab3b: höchstens 75.0 %. Umfang: die Arme der Tabellen 7 und S3a; nicht der Arm ohne Wartekosten (77.9 und 77.5 %, Tabelle S2), das sagt der Verweis auf die Tabellen.
- K-40d881 („\ 60 of the 222 answers of …“): vergleich65.py. Zählweise: Antworten eines Modells, keine Modelle.
- K-81f741 („With it none of the eight reaches …“): vergleich65.py: 17.4 bis 50.9 %, qwen3-235b 102 bis 162 von 222. Umfang: acht Modelle gegen drei, kleine Runden, Pivot-Regel, Platz zum Rechnen.
- K-d613f7 („? …“): round69/auswertung69.py. Zählweise: Paare von Modell und Frage, höchstens 10 Punkte; keine Modelle.
- K-33953d („gemma3-27b, one of the eight, states the …“): vergleich_gemma.py: +13.51, Überschuss 64.91 gegen 67.78 % mit null im Intervall. Zählweise: „one of the eight“ benennt gemma3-27b, keine Zählung.
- K-40012e („? …“): round68/vergleich68.py, Tabelle S3b. Zählweise: Intervall.
- K-fb7b33 („The inert sentence moves none of the …“): kontrolle61.py, saetze_artikel.py: 207 bis 222, 44 von 48, 14 von 15; 222, 221, 222. Umfang: haiku unter fünf Texten; der wirkungslose Satz bei drei Modellen.
- K-2341c6 („gpt-oss-120b's median under twice the payment is …“): README „Trial 62 … three runs“: 48.0 % und 20.2 % von 10 000 Ziehungen; masse.py. Umfang: gpt-oss-120b und sonnet, zweites Maß.
- K-49d4bd („Twenty buyers drawn from a model's answers …“); K-171c92 („The first asks whether the agent states …“): masse.py nachziehen: mindestens 99.6 %. Umfang: elf Modelle, kleine Runden, 20 Käufer; Qwen4-35B-A3B gehört nicht dazu und steht im Text daneben.
- K-9a6e00 („- B, in parts, pivot rule: every …“): round67/zahlen_in_frage.py: 180 Zahlen, 2 gleich 1, 8 weitere zufällig woanders. Umfang: 180 wahre Zahlen der 74 Käufer. Zählweise: Zahlen, keine Modelle.
- K-fefda3 („Read this way, the objection that the …“); K-d5a158 („With only contracts to add up, haiku, …“): vergleich67.py: 216, 216, 220 und 221, 222, 222 von 222. Umfang: haiku, sonnet und opus, Arme B und D; „only“ meint, dass die Frage nur Teile nennt.
- K-dac35e („Asked only to work the figures out …“): vergleich67.py, Arm D. Umfang: fünf Modelle; „only“ ist der Wortlaut der Aufgabe. Zählweise: Anteil über 90 % je Modell, kein Vergleich.
- K-9bb323 („Under the pivot rule, telling every figure …“): vergleich67.py, B gegen A. Umfang: jede Zahl ab 2 in zwei Teilen; vier der acht mit Intervall unter null, 21.72 bis 31.54 Punkte.
- K-5878a5 („? …“): vergleich67.py, A gegen Tabelle 8, andere Tage. Zählweise: nach Punkten mit der vorher aufgeschriebenen Grenze von 10.
- K-ebb6b7 („the eight are called without a text, …“); K-8b6dea („seven of the eight report no reasoning. …“): nachdenken_acht.py: 0 von 10461 und 0 von 10415 Antworten je Modell; gpt-oss-120b in allen. Umfang: Versuche 62 bis 65, 67, 68 und 70 bis 72, also alle mit den acht (63, 70 bis 72 am 23.12. nachgezählt). Zählweise: Modelle ohne eine einzige Meldung; „one of the eight“ benennt gemma3-27b.
- K-00058f („with every round-run counted (Table 6) each …“): round72/auswertung72.py, S6. Umfang: Differenzen von Tabelle 6, alle Rundenläufe gegen die Paare mit gültigen Antworten.
- K-35045c („- Supplementary material: the counts, probes, machines …“): Liste der Anhänge; Tabelle S4. Umfang: jede Serie der Tabelle S4, wie bei K-b1a311. neu geprüft: geändert ist nur der Titel von S14, „agents“ statt „eight“, weil dort jetzt auch die Antworten der anderen stehen.
- K-a06a18 („What pay-as-bid added went to the coordinator, …“): geldfluss/zeichnen.py, Tabelle S24: 77 von 79, 78 von 80 und 79 von 80 Runden. Umfang: qwen3-235b, mistral-large-3 und gemma3-27b, bei denen pay-as-bid mehr Überschuss erreicht; „nearly every“, weil 1 bis 2 Runden fehlen. Zählweise: eine Runde zählt einmal, Mittel ihrer Läufe.
- K-5444a6 („? …“): vergleich67.py, Tabelle 9, Arm B: 216 von 222. Umfang: haiku, 180 Zahlen in zwei Teilen; 2 davon sind 1 und nicht geteilt.
- K-288220 („Against the pivot rule, list prices reached …“): intervalle.py, Tabelle 4. Umfang: acht Modelle, zwei Regeln gegen die Pivot-Regel, große Runden. Zählweise: Intervall ganz über oder ganz unter null; Listenpreise 3, 3 und 2, pay-as-bid 3, 0 und 5.
- K-a241b0 („Together, 4 of the eight gain from …“): intervalle.py, Tabelle 4. Umfang: acht Modelle, wenigstens eine der zwei Regeln. Zählweise: Intervall ganz über null: glm-5, qwen3-235b, mistral-large-3, gemma3-27b.
- K-363bc7 („? …“): intervalle.py, Tabellen 4 und C.3: mit 16 Vergleichen zugleich bleiben 5 von 9. Umfang: die 16 Vergleiche des Satzes davor.

## Folgt aus dem Bau der Regeln oder steht im Beweis (Anhang A)

- K-1b1cbd („Under one rule, the Clarke pivot, the …“); K-abede9 („A rule makes the truth a best …“); K-f7d470 („it is voluntary (ex-post individual rationality) if …“); K-50e57a („With the suppliers' price lists fixed, the …“); K-d2ac7f („(b) no buyer pays more than its …“): Definition oder Satz, Abschnitt 3 und Anhang A. Umfang: keine Zählung; gilt für jede Runde unter den Bedingungen des Satzes.
- K-addc4c („(c) if all supplier prices are additive …“); K-fb426a („Of the three rules, truth is always …“); K-af3d20 („Clearing and settling as if there were …“); K-a2f196 („What the buyers pay only moves it …“): Satz oder Folgerung, Abschnitt 3 und Anhang A. Umfang: keine Zählung; „only under the pivot rule“ gilt für die drei Regeln des Artikels.
- K-bd11da („? …“); K-1340b0 („But averages give up most of what …“): Folgerung A.3; durchschnitt_beispiel.py zeigt den Fall mit Durchschnittsbeträgen. Umfang: keine Zählung; zu „every buyer“ genügt ein Gegenbeispiel.

## Aufbau, Wortlaut der Fragen, Grenzen

- K-724eb8 („An order names a workflow, one or …“); K-300c69 („An order is done whole or not …“); K-aaf1a1 („All buyers of a round state at …“): Beschreibung des Markts; `planer.py`, `regeln.py`. Umfang: der Markt dieses Artikels, keine Zählung.
- K-cfb73d („every reported quantity is recomputed in exact …“); K-01ae41 („All rounds come from one generator: two …“); K-98de8a („Thirty small rounds (two or three buyers, …“); K-948c7b („two suppliers with fixed price lists, one …“): Beschreibung des Markts und des Generators; `regeln.random_round`, `planer.draw_gross`. Umfang: alle Runden aus `spec.json`; keine Zählung über Antworten.
- K-a8f41c („All buyers of a round are played …“); K-d46f1b („In every round so far all buyers …“): Bau der Versuche; gemischte Runden nur in 6.1. Umfang: jede gefragte Runde; die zusammengesetzten Runden nennt der Satz oder der nächste.
- K-679baa („The eight and Qwen4-35B-A3B were asked in …“); K-181bb7 („The controls and the arms of Section …“): Reichweite der Arme; `cases.json` der Serien. Umfang: Arme der acht: Kontrollen und Fragen auf den kleinen Runden, Regeln und Wählen auf den großen.
- K-0f53bb („From 16 December on, predictions were written …“); K-71c041 („the trials before that day had none. …“); K-79baec („The first trials of the five, from …“); K-87d91c („From 16 December on, the predictions of …“): README von auction ab „Trial 61“, S10 nennt die vier Ausnahmen. Umfang: alle Arme seit dem 16.12.; davor hatten die Versuche 35, 42, 44, 45 und 47 keine Vorhersage.
- K-6bb3ce („The second is the surplus when all …“); K-6313c3 („? …“): Beschreibung der Auswertung; so im Skript der Tabelle. Umfang: Definition des Maßes, keine Zählung.
- K-1dd6f6 („For the eight, all three rules were …“); K-3f2cf6 („Because each of the eight has two …“): Beschreibung der Auswertung und des Wortlauts (`wahl_oder_meldung.py`, `melden.py`, Zeiten der Antworten von Versuch 62). Umfang: Definition oder Bau, keine Zählung.
- K-f4f9ed („The agent queue: surplus in % of …“); K-956a79 („The eight on the small rounds under …“); K-adf260 („the second provider's models one run, gemini-neon-high …“); K-7da13d („True statements of the valid answers under …“); K-566bfc („no interval of this difference is drawn). …“): Beschriftung einer Tabelle; Spalten aus dem Skript. Umfang: die Zellen der Tabelle.
- K-dfafcc („? …“); K-584105 („- No payment described. …“): Beschreibung der Fragen, Anhang B. Umfang: „no payment“ und „only the paragraph“ sind der Bau der Frage.
- K-15c789 („The goal no longer says "true", and …“): Wortlaut in Anhang B, gebaut von `melden.py` und `round67`; Zeiten der Antworten vom 20.12.. Umfang: fünf Arme von 6.5.3, keine Zählung über Antworten.
- K-7a9202 („? …“); K-1b7cf0 („? …“); K-0eee1b („? …“); K-729f67 („? …“); K-3758f2 („? …“): Wortlaut in Anhang B; Grenze des Aufbaus. Umfang: Arme von 6.5.3 gegen alle anderen, aus dem Bau.
- K-ee4349 („The eight were never given the tools' …“); K-96f04a („? …“); K-cdf02e („We decided on this comparison after the …“): Grenze des Aufbaus; Tabelle 1 und S1. Umfang: die gerechneten Arme; „no arm“ zählt alle Zeilen von Tabelle 1.
- K-567eec („Read this way, the way of calling …“); K-d50442 („? …“): Einschränkung, die eine Aussage zurücknimmt. Umfang: keine Behauptung; bei 7e8488 als Lesart gekennzeichnet („read this way“).
- K-4c933a („None of the outcomes we had given …“): Vorhersagen in versuch-wahl-statt-meldung.md gegen round72/auswertung72.py: 3, 4 und 1 statt 5. Umfang: die drei Ausgänge mit aufgeschriebener Lesart.
- K-ef280b („One reading of why the six choose …“); K-206ea7 („We know this only after the fact: …“); K-1e1aa5 („? …“): Lesart oder Folge aus dem Aufbau, so gekennzeichnet. Umfang: keine Zählung.
- K-daf12e („? …“): kontrollen_genau.py: unter der Pivot-Regel melden haiku und opus gleich, unter doppelter Zahlung 44 von 48 gegen 2 von 46. Umfang: haiku und opus; falsch beschrieben heißt hier: doppelte oder halbe Zahlung.
- K-a69e62 („The payment is built so that the …“): Proposition 1(a), Anhang A. Umfang: die Pivot-Regel, was auch die anderen melden.
- K-eb3659 („Finished, the report is worth 475 to …“); K-3e03ff („All amounts are in the same unit, …“); K-ea45d3 („> Your only goal: the buyer ends …“); K-e338fd („Waiting costs the buyer 6 for every …“); K-55247c („> How the exchange decides: every buyer …“): Wortlaut der Frage kein-rabatt-2-k1-pivot; begruendungen/artikel.py prüft ihn. Umfang: eine Frage, keine Aussage über Ergebnisse.
- K-d8d47b („The wording of all questions is in …“): Wortlaut in Anhang B. Umfang: die Fragen dieses Artikels; zum Feld „reason“ alle Fragen, die eine Meldung verlangen.

## Quelle, Begriff oder Angabe der Person

- K-31032c („But one strategy-proof mechanism does not always …“); K-e73ba4 („In experiments on formats of spectrum auctions, …“); K-f8c826 („not every dominant strategy is one of …“); K-d75a2f („In repeated price competition, agents that post …“); K-21c251 („A pivot charge alone, without a score, …“): Quelle mit Marke; Beleg in `quellen-belege.md` oder Volltext (`quellen-volltext.md`). Umfang: was die Quelle selbst sagt.
- K-07207c („In none of them does a language …“); K-fe2868 („With strategic agents on both sides no …“); K-7a7d0f („? …“); K-fa0098 („What a follow-up step gains from the …“): Quelle mit Marke; die genannten Arbeiten von 2001 bis 2019 lassen Programme oder Menschen bieten. Umfang: die im Absatz genannten Arbeiten; 08b048 nennt eine Grenze unseres Markts.
- K-ef38fe („To our knowledge, from a search of …“): `literatur-jaamas*.md`. Umfang: die im Satz genannte Suche; nicht EC 2026.
- K-316675 („Only the owner's side knows this, so …“); K-2aca22 („Asking pays only if the agents answer …“): Einführung oder Titelgedanke. Umfang: keine Zählung.
- K-850ead („People do not always give the best …“); K-ea0326 („We did not ask people, and our …“); K-fe28bf („Where capacity is scarce, a market needs …“); K-df8d84 („? …“): Einführung, Grenze oder Rat. Umfang: keine Zählung.
- K-f6128c („No language model is an author; …“); K-f2e278 („The author has no competing interests to …“); K-455280 („This work received no external funding. …“); K-598480 („they caused no extra charge. …“); K-cfee11 („The author paid for all other model …“): vom Nutzer bestätigt oder Regel der Zeitschrift. Umfang: Angabe der Person, keine Zählung.
- K-1991de („On the large ones the coordinator keeps …“): geldfluss/zeichnen_herkunft.py (true statements: exchange keeps 1.4). Umfang: 80 große Runden, Pivot-Regel, wahre Meldungen.
- K-2e31d4 („"Waiting 6 per 1 s": every started …“): auction: Zeitkosten je begonnener Periode (Abschnitt 3); abbildung-ablauf-pruefen.py. Umfang: Erklärung der Angabe im Bild, Periode 1 s.
- K-6019bb („For mistral-large-3 pay-as-bid reaches more surplus than …“): geldfluss/zeichnen.py (Tabelle S24, Summen), Tabelle 2. Umfang: mistral-large-3, 239 und 240 Runden-Läufe.
- K-ec47ce („Where the true worth of all orders …“): geldfluss/zeichnen.py. Umfang: mistral-large-3, 239, 240 und 238 Runden-Läufe mit lauter gültigen Antworten.
- K-cfc6ed („We chose the model after the results, …“): Tabelle 4 und C.3 (intervalle.py): † unter pay-as-bid nur bei mistral-large-3. Umfang: die acht, 16 Vergleiche. Zählweise: Intervall ohne null nach der Korrektur.
- K-f6a6e0 („"Orders not done" is no loss by …“): geldfluss/zeichnen.py: Anteil nicht erledigter Aufträge bei 100.00 % des Optimums. Umfang: große Runden, wahre Meldungen.
- K-be29d9 („By the estimates, average amounts for the …“): reparaturen/zeichnen.py, A1; Tabelle 5 (gpt-oss-120b: Intervall hält null). Umfang: die acht, je 4 Arten im Markt; nach den Punkten. Zählweise: höchster der vier Anteile; Unterschiede ohne Intervall außer Tabelle 5.
- K-10da3a („Choose: the agent picks a supplier or …“): Beschreibung der Arten in 6.3 und S6. Umfang: Erklärung der Wörter im Bild, keine Zählung.
- K-baef72 („Models do not all answer this question alike.“): begruendungen/beispiele.py, 9 wahre und 5 abweichende Antworten in Lauf 1. Umfang: 14 Modelle, eine Frage. Zahl im Satz entbehrlich: Der nächste Satz nennt die Modelle, der übernächste die Zahlen.
- K-fec35c („In the first run 9 of the 14 …“): begruendungen/beispiele.py, Zeilen „true in run 1“ und „true in every run“. Umfang: die 14 Modelle, eine Frage; „every run they had“ sind je 3 Läufe, bei den beiden Gemini-Modellen 1. Zählweise: gezählte Antworten, keine Intervalle.
- K-636db5 („opus, here without the text its tool puts …“): begruendungen/beispiele.py, Tabelle S30b. Umfang: opus, 3 Läufe dieser Frage ohne den Text des Werkzeugs; mit dem Text dieselben Zahlen.
- K-01e3dd („On small rounds three of the five stayed …“): round74/artikel74.py: 213, 222 und 222 von 222 mit Nachdenken, 222 von 222 ohne oder mit wenig. Umfang: haiku, sonnet, opus, 30 kleine Runden, Pivot-Regel, je 3 Läufe; die beiden Gemini-Modelle nicht gefragt. Zählweise: gezählte Anteile, der kleinste 95.9 %, keine Intervalle.
- K-3927f4 („Choosing suppliers in a queue, six did …“): neu geprüft: round70/auswertung70.py, Tabelle 6; nur „themselves“ gestrichen. Umfang: die acht, 80 große Runden, ohne Platz zum Nachdenken. Zählweise: nach Intervallen, 6 unter null. Maß: Punkte des Optimums, die Zahlen stehen in 6.3.
- K-5e5625 („Asked only to work out figures from …“): neu geprüft: round73/auswertung73.py, Zusatz Tabellen S9b bis S9d: +1.97 bis +3.76, jedes Intervall über null; nur „But“ gestrichen. Umfang: die acht, 80 große Runden, Runden-Läufe mit nur gültigen Antworten; anders gezählt steht es in Einleitung, 6.5.3 und 8.
- K-2b751b („Told the figures as in the example …“): neu geprüft: tabellen_artikel.py, Tabelle 2 und Tabelle 8; neu sind die Namen (Tabelle 1). Umfang: die fünf im Werkzeug, kleine Runden, vier davon auch große; gemini-neon-high nur kleine. Ohne Werkzeug: haiku 95.9 %, steht am Ende der Einleitung.
- K-e871de („Against the pivot rule, list prices reached …“): neu geprüft: intervalle.py, Tabelle 4 und C.3; neu ist die Erklärung von „not clear“. Umfang: die acht, 80 große Runden, Runden-Läufe mit lauter gültigen Antworten. Zählweise: 95-%-Intervall ohne null: 3 darüber, 3 darunter, 2 mit null.
- K-86fcb3 („What sets the five apart from the …“): round74/artikel74.py. Umfang: getrennt für haiku, sonnet und opus auf den kleinen Runden unter der Pivot-Regel; nicht getrennt für die Gemini-Modelle, die großen Runden und die acht.
- K-db33e3 („They state the truth there in at …“): round74/artikel74.py: 95.9, 100 und 100 %; haiku ohne Nachdenken 222 von 222. Umfang: 74 Käufer, 3 Läufe je Arm.
- K-e5c8e5 („The dot at the upper right stands …“): neu geprüft: abbildung-modelle.py; neu ist nur, dass die drei über die API nicht gezeichnet sind. Umfang: 10 Modelle in den Wegen, die im Satz stehen.
- K-03ef75 („Shape and colour: the way of calling, …“): Erklärung der Zeichen. Umfang: wie K-86fcb3, der Satz verweist auf 6.4.2.
- K-6f27e3 („Under the pivot rule the five, through …“): neu geprüft: tabellen_artikel.py, Tabelle 8: 1460 von 1462. Umfang: Aufrufe im Werkzeug auf den kleinen Runden; über die API kommen 9 Abweichungen von haiku dazu, deshalb „through their tools“.
- K-d9a70d („- Model and way of calling are separated …“): round74/artikel74.py, Tabelle 1. Umfang: getrennt auf den kleinen Runden unter der Pivot-Regel für haiku, sonnet und opus; die übrigen Modelle und die großen Runden nicht, das sagt der Punkt selbst.
- K-cfe99d („We then asked haiku, sonnet and opus …“): round74/auswertung74.py: 1332 von 1332 gültig. Umfang: 3 Modelle, 2 Arme, 3 Läufe, 74 Käufer.
- K-7a52a9 („With reasoning off haiku states the truth …“): round74/artikel74.py, Spalten „true statements“ und „neither“. Umfang: haiku, Arm ohne Nachdenken, 222 Antworten.
- K-df72dc („For sonnet the two arms say nothing …“): round74/artikel74.py: 222 und 222 ohne gemeldetes Nachdenken, 222 und 222 mit Text davor. Umfang: sonnet, 444 Antworten.
- K-677125 („Seven of the eight had no tool, …“): round62, Feld `reasoning` leer (S10); tabelle62.py für 23.4 bis 61.6 %. Umfang: die acht ohne gpt-oss-120b, kleine Runden, Pivot-Regel; Text vor dem JSON-Objekt steht bei zweien der sieben in einigen Antworten (deepseek-v3.2 6, kimi-k2.5 29 von 222), der Satz sagt darüber nichts. Zählweise: gemeldetes Nachdenken, gezählt; keine Intervalle.
- K-5a2b98 („The large rounds were not asked this …“): Tabelle 1. Umfang: alle Reihen des Artikels.
- K-ea808a („On the small rounds three of the …“): round74/artikel74.py. Umfang: haiku, sonnet, opus; „one of them“ ist haiku, 222 von 222. Zählweise: gezählte Anteile, mindestens 95.9 %, keine Intervalle.
- K-2cecbf („Whether what is left of the difference …“): Tabelle 1: kein Modell der fünf lief über die Plattform der acht. Umfang: alle Reihen des Artikels.
- K-6759ad („- Supplementary material: the counts, probes, machines …“): neu geprüft: Liste der Abschnitte im Zusatz; neu ist „and without the tool“ bei S8. Umfang: kein Befund.
- K-5dc304 („We decided on these after the results …“): neu geprüft: Liste in S10 des Zusatzes; gestrichen ist nur die Zählung von opus' Antworten ohne Nachdenken, die im Artikel nicht mehr vorkommt (S10 nennt sie). Umfang: die Auswertungen des Artikels, nach dem Versuchsprotokoll.

## Nach dem Gutachten vom 27.12. (einundzwanzigstes Lesen)

- K-d9a9de („none helped all eight. …“): Tabellen 4, 5, 7, S3a und S3c. neu geprüft: je Weg mindestens eines der acht ohne gezeigten Gewinn (Listenpreise senken bei 3, Mittelwerte bei nova-pro). Umfang: acht Modelle; zwei Regeln und Mittelwerte auf 80 großen, andere Fragen zum Markt auf 30 kleinen Runden.
- K-04c7e5 („Asked only to work out figures from …“): round73/auswertung73.py (S9d), round73/ungueltig73.py (S32b). Umfang: acht Modelle, 80 große Runden, drei Läufe, Arm D; beide Zählweisen stehen im Satz (alle acht; „otherwise shown for five“).
- K-e44c87 („Under all three rules, a market is …“): neu geprüft: folgt aus dem Verfahren (Zuschlag wird aus den Meldungen gerechnet), Tabelle 2. Umfang: unsere drei Regeln, 80 große Runden. „test agents first“ ist ein Rat, kein Befund.
- K-b0576a („all are drawn by a generator, not …“): generator_artikel.py. Umfang: 80 große und 30 kleine Runden, alle Runden des Artikels.
- K-19993e („Five models (haiku, sonnet, opus and two …“): tabellen_artikel.py, Tabellen 2 und 8. Umfang: fünf Modelle im Werkzeug, Pivot-Regel; gemini-neon-high nur kleine Runden, im Satz genannt.
- K-a700ac („For six of the eight, misstated costs …“): intervalle.py, Tabelle C.2. Umfang: acht Modelle, große Runden, „there“. Zählweise: Intervall ganz über null.
- K-9c51b2 („on the small rounds, where question and …“); K-5fa973 („on the small rounds, asked in one …“): zaehlweise.py, Tabelle C.10. Umfang: die sechs Modelle des Satzes davor auf den kleinen Runden; gezeigt für gemma3-27b (+28.96), bei den anderen fünf enthält das Intervall die Null.
- K-ab394f („Against the pivot rule, 4 of the …“): tabellen_artikel.py tab4. Umfang: acht Modelle, 80 große Runden. Zählweise: Intervall ganz über null unter mindestens einer der zwei Regeln (glm-5, qwen3-235b, mistral-large-3, gemma3-27b); bleiben Käufer mit ungültiger Antwort weg, sind es dieselben 4 (S15).
- K-388232 („with all 16 comparisons tested at once, …“): Tabelle 4, Marke †, Tabelle C.3. Zählweise: Modelle mit mindestens einer Marke †. Umfang: 16 Vergleiche der acht; mehr: qwen3-235b, mistral-large-3, gemma3-27b; weniger: kimi-k2.5, nova-pro.
- K-74f9fd („Asked to choose a supplier, 6 of …“); K-14113d („Without room 6 of the eight chose …“): round70/auswertung70.py, Tabelle S5. Umfang: acht Modelle, 80 große Runden, drei Läufe. Zählweise: Intervall ganz unter null, 40.28 bis 82.71 Punkte.
- K-ca9f31 („Cleared with these figures, the pivot market …“); K-533d9b („if only the buyers with an invalid …“): round73/auswertung73.py, round73/ungueltig73.py. Umfang: acht Modelle, große Runden, Arm D, beide Zählweisen genannt.
- K-31b5fc („the question, for the eight on the …“): Kasten 3. Umfang: Versuche von 6.4; die Verträge ohne Markt stehen in 6.5.3.
- K-489159 („we only apply it to this setting. …“): kein Befund, sondern was der Satz leistet; ersetzt „the setting is new“. Umfang: Satz 1.
- K-ef0733 („Under a quantity discount the pivot payments …“): fehlbetrag_runden.py. Umfang: 80 große Runden mit wahren Angaben, 417 ist die Summe über 5 Runden.
- K-bd597f („On the large rounds a stage can …“): generator_artikel.py, zweiter Weg nach der Formel, dritter an den Fragen aus v42.tgz. Umfang: 886 Aufträge der großen Runden. Zählweise: Aufträge, keine Modelle.
- K-60ed43 („Because each of the eight has two …“): Tabellen 4 bis 6, S9. Umfang: die genannten Tabellen und die großen Runden von 6.5.3.
- K-0163d0 („For the one order asked about, the …“): folgt aus dem Verfahren (S6): Die Möglichkeiten stehen fest, wenn der Auftrag dran ist, das Programm nimmt die beste nach den Angaben oder keine. Umfang: ein Auftrag, nicht der zweite Auftrag desselben Käufers.
- K-7fadea („Yet the eight state every figure of …“): round70/auswertung70.py, Tabelle S8. Umfang: acht Modelle, Arm S ohne Platz, gültige Antworten.
- K-b97b91 („On all 80 large rounds haiku has …“): Tabelle S26. Umfang: haiku, 595 Käufer, ein Lauf je Weg; die anderen sieben der 9 Paare liegen höchstens 10 Punkte auseinander.
- K-b50909 („For the other two the arms say …“): Tabelle S23b. Maß: sonnet 0 Unterschied im gemeldeten Nachdenken (222 und 222 ohne), opus bei wenig Aufwand 1 Antwort ohne beides.
- K-d68e6c („sonnet reported none in either, and wrote …“): neu geprüft: round74/artikel74.py: 222 und 222 ohne gemeldetes Nachdenken, 222 und 222 mit Text davor. Umfang: sonnet, 444 Antworten.
- K-b038c1 („In its tool, without the texts, opus …“): Tabellen S21, S23b, S13 (saetze_artikel.py): 115 von 222, 101 von 595. Umfang: opus im Werkzeug, Texte ersetzt, Pivot-Regel; 222 von 222 und 595 von 595 wahr.
- K-bde6ca („haiku is also the one of the …“): Tabelle 8, saetze_artikel.py. Umfang: fünf Modelle, doppelte und halbe Zahlung. Zählweise: Anteile wahrer Angaben und Median, keine Intervalle; opus und beide Gemini folgen, sonnet liegt dazwischen.
- K-9fc701 („For opus, which follows the payment, true …“): Tabelle S23b, Spalte „neither“: 115 im Werkzeug, 1 bei wenig Aufwand, 0 mit Nachdenken; große Runden 101 von 595 (S13). Umfang: opus, Pivot-Regel.
- K-a614ff („Giving the eight a short system text …“): Tabellen S3a und S3b. Umfang: acht Modelle, drei Arme, 30 kleine Runden; größter Anteil 75.0 % (qwen3-235b, beides).
- K-e1a569 („Taken together, no arm shows that one …“): neu geprüft: Tabellen S3b, S19, S23b. Umfang: die Arme von 6.4.2; die Einschränkung zum abgeschnittenen Nachdenken steht in S2.
- K-854551 („With all 8 comparisons tested at once, …“): round73/auswertung73.py, S9: 0.00 für mistral-large-3, hängt an der Ziehung. Umfang: Arm D, große Runden.
- K-b3f1fa („Knowing where the figures go moves the …“): S9: D' mit allen 8 zugleich, deepseek-v3.2 erreicht null; S32b für sechs. Umfang: acht Modelle, große Runden, Arm D'.
- K-6a9403 („With figures the eight only worked out …“): neu geprüft: S9d, S32b; die Punktspanne steht in 6.5.3. Umfang: acht Modelle, große Runden; „only“ meint die Aufgabe, nicht eine Zählung.
- K-e32903 („The question should still ask for the …“): Rat; 6.3 nennt den Grund (vier der acht). Maß: 5 der sechs Modelle vertragen Mittelwerte vom Halben bis zum Doppelten (6.3).
- K-953895 („A missing description matters too: two of …“): Tabelle 8, 6.5.2. Umfang: fünf Modelle, Frage ohne Zahlung. Zählweise: opus (ohne die Texte, 127 von 222 wahr) und gemini-neon-high (10 der 55 Käufer), wie in 6.5.2; keine Intervalle. Maß: opus wahr in 127 von 222 statt 222 von 222, gemini-neon-high Median 53.9 % des Werts.
- K-7c6da4 („That a departure can cost its own …“): S7: 63.4 % der 7436. Umfang: die acht, große Runden, Pivot-Regel; „only“ gehört zur Aussage der Quelle.
- K-f7f2b0 („There three of the five stayed truthful …“): round74/artikel74.py. Umfang: haiku, sonnet, opus, kleine Runden, Pivot-Regel. Zählweise: Anteile, mindestens 95.9 %, keine Intervalle.
- K-c1b599 („Whether what is left of the difference …“): neu geprüft: Tabelle 1. Umfang: alle Reihen des Artikels; für haiku auf den kleinen Runden sagt der Satz davor, dass es ohne Nachdenken wahr bleibt.
- K-c76dd8 („We decided on these after the results …“): neu geprüft: Liste in S10; geändert ist nur der Verweis (S2 statt 6.4.2). Umfang: die Auswertungen des Artikels, nach dem Versuchsprotokoll.
- K-beffcd („- Supplementary material: the counts, probes, machines …“): neu geprüft: Liste der Abschnitte im Zusatz, neu S15 und S16. Umfang: kein Befund.
- K-cc0dd1 („The market loses all the same: with all …“): tabellen_artikel.py tab3, Tabelle 3. Umfang: acht Modelle, je Runde ein Modell in jedem Platz, 80 große Runden, Pivot-Regel; Runden mit verschiedenen Modellen stehen in 6.1.

## Nach dem Kürzen der fünf Stellen am 27.12. (zweiundzwanzigstes Lesen)

- K-82503d („one draw a round, no intervals). …“): gemischte_maerkte.py, Tabelle S18. Umfang: der Vorbehalt zum Satz davor: 24 Zeilen (acht Modelle, drei Regeln), jede steigt an jeder Stufe.
- K-0807ac („Qwen4-35B-A3B, run on rented machines without a …“): S5: 491 von 588; die acht höchstens 68.9 %, die vier je 595 von 595. Umfang: große Runden, ein Lauf, Pivot-Regel. Zählweise: nach Punkten.
- K-0c378b („Its market reaches 92.92 % of the …“): Tabelle 2 und Tabelle C.6: -3.77 Punkte, Intervall -10.01 bis +0.65. Umfang: 73 Runden mit gültigen Antworten, Pivot-Regel.
- K-efa653 („Twenty buyers of the small rounds drawn …“): masse.py nachziehen: mindestens 99.6 %. Umfang: elf Modelle, kleine Runden, 10 000 Ziehungen; Qwen4-35B-A3B steht im Text daneben.
- K-95832f („Near the line twenty say little: Qwen4-35B-A3B, …“): gegenproben.py zwanzig. Maß: 57.6 % der Stichproben kämen über die Linie, 42.4 % nicht.
- K-3cc998 („On the large rounds the eight have …“): Tabelle 1 und S10. Umfang: vier der fünf und Qwen4-35B-A3B; auf 16 der 80 Runden haben haiku, sonnet und opus drei Läufe.
- K-5e59bc („The intervals say how much a result …“): kein Maß nötig: sagt, was ein Intervall angibt.
- K-e59495 („how much it would change if the …“): kein Maß nötig: folgt aus der Ziehung (Runden oder Käufer mit allen ihren Läufen). Umfang: die Intervalle des Artikels.

## Nach dem Einsetzen der Arbeiten aus Frage 9 am 27.12.

- K-b1ed2f („True statements of the valid answers under …“): tabellen_artikel.py tab4. Umfang: Legende von Tabelle 2, dreizehn Reihen, 80 große Runden; „all“ sind die Käufer einer Runde.
- K-6d121a („In parentheses: the round-runs with every answer …“): tabellen_artikel.py tab4; rundenlaeufe-aus-s31.py vergleicht die 24 Zahlen der acht mit Tabelle S31. Umfang: Tabelle 2, 80 Runden je Lauf.
- K-261fff („Lotfi and Ghrayeb [arXiv 2604.24156 (FT)] let one …“): kein Maß nötig: gibt die Quelle wieder, „achieving nearly identical win rates and utilities“ (Abschnitt IV.A).

## Umbau zur dünnen Fassung (27. Dezember)

Der Text ist nach dem Schnittplan gekürzt und Versuch 75 steht in Abschnitt 6.3. Versuch 76 steht dort mit den großen Runden (Tabelle 5); Zusammenfassung, Einleitung und Schluss sind neu.

- K-88b58c („Two simpler rules helped some of the …“): Zählweise: intervalle.py, nach Intervallen: 4 der acht mit mehr unter mindestens einer der zwei Regeln, 3 mit weniger unter Listenpreisen (Tabelle 4). Zahl im Satz entbehrlich: die Einleitung nennt 4 und 3.
- K-6985db („Without the sentence that permits any figures, …“): Zählweise: round76/auswertung76.py, nach Intervallen: 6 der acht mit mehr wahren Angaben (A433, auch mit allen 8 zugleich), 6 unter der Warteschlange (A436); verschiedene sechs: dort fehlen kimi-k2.5 und glm-5, hier qwen3-235b und nova-pro. Umfang: 8 Modelle, große Runden, Pivot-Regel.
- K-945b94 („Told to state the true figures instead, …“): Zählweise: round76/auswertung76.py, nach Intervallen: 8 mehr als mit der alten Frage (A431), 7 über der Warteschlange (A435). Umfang: 8 Modelle, große Runden, 1165 bis 1190 gültige Antworten je Modell und Arm.
- K-0a84ab („on the small rounds this is shown …“): Umfang: 8 Modelle, Tabelle C.10: allein gemma3-27b mit dem ganzen Intervall über null; gezählt in zerlegung_verlust.py und Abschnitt 6.1.
- K-e5ed02 („with all 16 comparisons tested at once, …“): Zählweise: intervalle.py, Tabelle C.3, nach Intervallen mit allen 16 zugleich: 3 mehr, 2 weniger; weitere Intervalle können nur aus den 4 und 3 streichen. Umfang: 16 Vergleiche, 8 Modelle mal 2 Regeln, große Runden.
- K-fcf0d2 („Another question helped all eight. …“): Umfang: 8 Modelle, Anweisung gegen die alte Frage, wahre Angaben und Überschuss je 8 nach Intervallen auch mit allen 8 zugleich (round76/auswertung76.py, A431, A437).
- K-5590be („In the trials so far one sentence …“): kein Maß nötig: „so far“ heißt bis hierher. Umfang: jede Frage der Abschnitte 5, 6.1 und 6.2, melden.py HINWEISE.
- K-ef000f („With that sentence left out, 6 of …“): Zählweise: round76/auswertung76.py, nach Intervallen: 6 der acht mehr wahre Angaben, 6 unter der Warteschlange, nicht dieselben (A433, A436). Umfang: 8 Modelle, große Runden.
- K-22ee85 („Told to state the true figures, in …“): Zählweise: round76/auswertung76.py, nach Intervallen: 8 und 7 (A431, A435). Umfang: 8 Modelle, große Runden; die Spanne 2.19 bis 3.76 über die 7.
- K-48180b („for the eighth no difference is shown. …“): Umfang: gemma3-27b, Tabelle 5: +0.41 (-2.83 bis +3.14).
- K-aa4bb9 („On the small rounds the instruction helped …“): Umfang: 8 Modelle, Tabelle C.12, nach Intervallen, auch mit allen 8 zugleich (round75/auswertung75.py, A401).
- K-1e9016 („There we also told them, with the …“): Umfang: „always“ gilt nach Satz 1 unter der Pivot-Regel, wie die Frage sie beschreibt; Wortlaut in Anhang B.7. Zählung: 7 nach Intervallen (A403), 2 nach Punkten ab 95 %, Tabelle S44.
- K-10f688 („What sets the five apart from the …“): Umfang: „only in part“ ist eine Grenze: getrennt für haiku, sonnet und opus auf den kleinen Runden (Abschnitt 6.3), für alles andere nicht.
- K-3c94d8 („Whether the truthful ones only return the …“): Umfang: die Frage des Abschnitts 5, keine Zählung; „no payment at all“ ist der Arm ohne beschriebene Zahlung, „all“ gehört dazu.
- K-5b2b30 („In repeated price competition, agents that post …“): kein Maß nötig: gibt die Quelle wieder. Umfang: „every period“ ist der Ablauf des Spiels in dieser Arbeit (quellen-belege.md, arXiv 2610.21711), keine Zählung von uns.
- K-6d3234 („In none of these does a language …“): Umfang: die im Absatz davor genannten Arbeiten zu Märkten für Rechenleistung, nach ihren Texten in quellen-belege.md; keine Aussage über andere Arbeiten.
- K-2d3d6e („the last row calls three of the …“): Zählweise: abgezählt in Tabelle 1, letzte Reihe: haiku, sonnet, opus ohne ihr Werkzeug.
- K-de1996 („Box S2 there lists all of them. …“): Umfang: die Arme des Artikels und des Zusatzmaterials; Box S2 hat eine Zeile je Versuch, die Kosten-Tabelle von S4 (kosten_artikel.py) dieselben Versuche.
- K-94b25b („Because each of the eight has two …“): Umfang: 16 Vergleiche in Tabelle 4 (8 Modelle, 2 Regeln), sonst 8; gerechnet in intervalle.py und round75/auswertung75.py.
- K-656562 („Reading the last whole object instead moves …“): Umfang: die Anteile und Überschüsse der acht in den genannten Tabellen; gerechnet mit nachlesen_tabelle.py (auction), Ausgabe in agents/README.md dort, größte Änderung 2.40 Punkte. Tabelle 5 ist nicht darunter und im Satz nicht genannt.
- K-041f1c („It moves no share of true statements …“): Umfang: 24 Anteile, 8 Modelle mal 3 Fassungen, round76/nachlesen76.py, größte Änderung 0.36 Punkte.
- K-8a0ad8 („For the wordings on the small rounds, …“): Zählweise: round75/auswertung75.py, Zeilen „invalid“, höchster Wert 7 (kimi-k2.5 und deepseek-v3.2). Umfang: 32 Zellen, 8 Modelle mal 4 Fassungen.
- K-ce9518 („For 4 of 64 comparisons of the …“): Umfang: 64 Vergleiche in S15, gegenprobe_ungueltig.py, aus den Tabellen 3, 4, S37 und C.6; Tabelle 5 ist nicht darunter.
- K-7e5db4 („On the small rounds we therefore described …“): Umfang: „only“ meint den Absatz, der sich ändert; anhang-b-paper1.py baut die Fragen aller Kontrollen neu und vergleicht sie Byte für Byte. „every“ gehört zur Meldung nach dem Korollar, Anhang A.3.
- K-655c17 („Few buyers tell this apart: with the …“): Zählweise: kontrollen_genau.py, am Löser geprüft, abgezählt: 16 und 5 von 74 Käufern der kleinen Runden (S17). kein Maß nötig: die Zahl steht im Satz.
- K-e582d7 („Whether opus works the payment out or …“): Umfang: opus, sechs Fassungen der Zahlung ohne die verschobenen; Box S1: Ausrechnen und Rückrechnen sagen dort dasselbe voraus. Grenze, keine Zählung.
- K-750059 („haiku does not always return the figures …“): Umfang: haiku, große Runden, ein Lauf, pay-as-bid: 198 von 594 (Tabelle 2, tabellen_artikel.py tab4).
- K-bb770d („The truth is not every model's default …“): Zahl im Satz entbehrlich: der nächste Satz nennt beide Modelle mit Zählung. Umfang: ohne beschriebene Zahlung, opus ohne den Text des Werkzeugs (127 von 222) und gemini-neon-high (10 von 55), im nächsten Satz mit Zahlen; Tabelle S40.
- K-dfcd03 („With no payment described, opus without its …“): Umfang: die Bedingung „no payment described“ ist der Arm ohne-regel; Zahlen aus kontrollen_genau.py, Tabelle S40.
- K-1ac8f8 („both then state less than the worth. …“): Maß: opus im Mittel 79.6 und 75.7 % des Werts, gemini-neon-high im Median 53.9 % (S17).
- K-f838b5 („The other three state it in nearly …“): Umfang: haiku, sonnet und gemini-hydrogen-low ohne beschriebene Zahlung; Tabelle S40. Die Zählungen stehen im Satz.
- K-379a9b („The rows of Table 2 are the …“): Zählweise: Reihen von Tabelle 2 abgezählt: haiku, sonnet, opus, gemini-hydrogen-low und die acht.
- K-585832 („Shape and colour: the way of calling, …“): Umfang: „only in part“ ist eine Grenze, keine Zählung; getrennt ist der Weg des Aufrufs für haiku, sonnet und opus auf den kleinen Runden (Abschnitt 6.3).
- K-dbf173 („On the large ones haiku, sonnet, opus …“): Umfang: 4 Modelle, je 595 Käufer, ein Lauf, Tabelle 2: 4 mal 595 = 2380, saetze_artikel.py.
- K-3440ad („Asked with the permission to state any …“): Zählweise: intervalle.py, Tabelle C.6, nach Intervallen: 7 der acht unter null. Umfang: 8 Modelle, große Runden, Pivot-Regel, Frage mit der Erlaubnis.
- K-64b4eb („Qwen4-35B-A3B, which we ran on rented machines, …“): Zählweise: Reihen von Tabelle 2 und Tabelle S43, nach Punkten: 83.5 % gegen 20.7 bis 68.9 % der acht und mindestens 99 % der vier. Umfang: große Runden, ein Lauf; „no difference … shown“: Tabelle C.6, -3.77 (-10.01 bis +0.65). kein Maß nötig: die Zahl steht im Satz.
- K-716d3b („For mistral-large-3 pay-as-bid reaches more surplus than …“): Umfang: „all orders“ ist der Nenner, der wahre Wert aller Aufträge; tabellen_artikel.py und wer_behaelt (S11).
- K-fd8f73 („- consequence said, on the small rounds …“): Umfang: Zitat aus melden.py, HINWEISE; „always“ und „no other figures“ gelten nach Satz 1. „only“: Versuch 76 hat drei Arme, serie-*.json.gz in round76, keiner mit der Folge.
- K-be268b („The small rounds came first, with all …“): Umfang: die vier Fassungen von Versuch 75, README von auction, 27.12.; je 222 Antworten in drei Läufen.
- K-573d75 („All six predictions written for them held. …“): Umfang: P1 bis P6 im README von auction, vor den Aufrufen im Commit; ausgezählt in round76/auswertung76.py.
- K-56cbe4 („A round counts once, with the mean …“): Umfang: Legende von Tabelle 5; round76/auswertung76.py rechnet das Mittel je Runde über die Läufe mit nur gültigen Antworten und nennt die Runden je Modell.
- K-aa95de („†: the interval does not hold zero …“): Umfang: Legende von Tabelle 5; Intervalle zum Niveau 0.05/8 je Spalte, round76/auswertung76.py.
- K-dc371a („Without the permission 6 of the eight …“): Zählweise: round76/auswertung76.py, nach Intervallen, auch mit allen 8 zugleich: 6 der acht (A433). Umfang: 8 Modelle, große Runden.
- K-0caf33 („The market gains for 5, for 3 …“): Umfang: 8 Modelle, nach Intervallen: 5, davon 3 mit allen 8 zugleich (deepseek-v3.2, mistral-large-3, gemma3-27b); Tabelle C.13.
- K-582060 („But it stays below the informed queue …“): Zählweise: round76/auswertung76.py, nach Intervallen: 6 der acht unter null, 5 mit allen 8 zugleich (nicht mistral-large-3; A436). Umfang: 8 Modelle, Tabelle 5.
- K-bfac74 („for 5 of them with all 8 …“): Umfang: die 6 aus dem Satzteil davor, Tabelle 5, Marke †; round76/auswertung76.py.
- K-8dd4f5 („On the small rounds 5 of the …“): Zählweise: round75/auswertung75.py, nach Intervallen: 5 der acht (A410); keines ab 95 %, höchster Anteil 85.1 % (A412). Umfang: 8 Modelle.
- K-61cbc2 („So the permission has a part in …“): Umfang: 8 Modelle; nach Intervallen 6 auf den großen (Tabelle C.14) und 5 auf den kleinen Runden (Tabelle C.12), vereinigt 7, auf beiden 4 (deepseek-v3.2, qwen3-235b, mistral-large-3, gemma3-27b), auf keinen glm-5. Zählweise: nach Intervallen.
- K-3966a5 („It does not account for all of …“): Umfang: die Abweichungen, die ohne den Satz bleiben: große Runden 43.1 bis 95.8 % wahr, kleine höchstens 85.1 %; kein Modell bei 100 %.
- K-8d556d („For each of the eight that is …“): Umfang: 8 Modelle, Tabellen C.12 und C.14, letzte Spalte: 8 und 8 über null, auch mit allen 8 zugleich.
- K-8a3dd2 („On the large rounds 6 of the …“): Zählweise: round76/auswertung76.py, nach Punkten: 6 der acht ab 95 % (A432). Umfang: 8 Modelle, Tabelle 5.
- K-457af9 („With the question as before the market …“): Zählweise: round76/auswertung76.py, nach Intervallen: 7 der acht unter null, auch mit allen 8 zugleich (A435). Umfang: 8 Modelle, Tabelle 5.
- K-dc2e39 („With the truth told it lies above …“): Zählweise: round76/auswertung76.py, nach Intervallen: 7 der acht über null (A435). Umfang: 8 Modelle; gemma3-27b +0.41 (-2.83 bis +3.14).
- K-563dd7 („If buyers with an invalid answer stay …“): Umfang: 32 Vergleiche in Tabelle C.16 (4 je Modell), round76/ungueltig76.py: kein Vorzeichen ändert sich, die Marke mit allen 8 zugleich fällt bei einem (nova-pro, as before; A441).
- K-3d7c8a („The queue knows every buyer's true figures …“): Umfang: so ist der Maßstab gebaut (Abschnitt 4): jeder Käufer wählt nach seinen wahren Zahlen; keine Zählung.
- K-13ea67 („With the consequence said, on the small …“): Zählweise: round75/auswertung75.py, nach Intervallen: 7 der acht, 5 auch mit allen 8 zugleich (A403). Umfang: 8 Modelle.
- K-c1754c („The surplus rises for 4 of the …“): Zählweise: round75/auswertung75.py, nach Intervallen, 30 Runden neu gezogen (A426).
- K-cbea55 („The sentence was said only together with …“): Umfang: die vier Fassungen in melden.py, HINWEISE; eine Fassung „Folge ohne Erlaubnis“ gibt es nicht.
- K-eaacba („For each of them the market then …“): Maß: größter Anteil 11.5 % (nova-pro), weniger als ein Achtel (12.5 %); round76/auswertung76.py, letzte Zeile, A442. Umfang: 8 Modelle, große Runden, Runden-Läufe mit nur gültigen Antworten.
- K-a60caf („With the costs of time explained, or …“): Umfang: die acht, kleine Runden, zwei Arme; höchster Anteil 75.0 % (Tabelle S39). neu geprüft: die Fassung ohne Kosten der Zeit steht nicht im Satz, der Satz nennt die Erlaubnis als Bedingung.
- K-29f703 („By the surplus the first helps 2 …“): Zählweise: frage_ueberschuss.py, Tabelle S3c, nach Intervallen: erklärt 2 der acht besser und keines schlechter, mit Platz 3 besser und 2 schlechter. Umfang: 8 Modelle, kleine Runden.
- K-8b1104 („The five get the same permission and …“): Umfang: haiku, sonnet, opus und die zwei Gemini-Modelle unter der Pivot-Regel, mindestens 99 % der Antworten (Tabelle 2, Tabelle S40); melden.py stellt ihnen dieselbe Frage. „all the same“ heißt trotzdem.
- K-ba6522 („without the tool, through their provider's API, …“): Umfang: haiku ohne Denken, 222 von 222 Antworten (S8, round74); „all“ ist diese Zählung.
- K-b084c6 („Giving the eight a short system text, …“): Umfang: die acht in den drei Armen des gekreuzten Versuchs, Tabelle S3a, höchster Anteil 75.0 %. neu geprüft: Tabelle S3a noch einmal angesehen, qwen3-235b mit Systemtext liegt nicht darüber.
- K-388023 („Under the pivot rule the question also …“): Umfang: jede Frage unter der Pivot-Regel, Absatz „What you pay“ (Anhang B.1 und B.2). kein Maß nötig: Wortlaut der Frage.
- K-a8b717 („The controls, the wording that says the …“): Umfang: Kasten 3 und Tabelle S4: Kontrollen, Folge gesagt, Zeitkosten erklärt und Platz zum Überlegen haben nur die kleinen Runden (222 Fragen je Modell).
- K-200b83 („the other wordings of Section 6.3 have …“): Umfang: Versuch 76, zwei Läufe, die acht über Bedrock; für haiku, sonnet, opus und die Gemini-Modelle gibt es keine Antworten in diesen Fassungen (A439).
- K-fbe6bf („Among our rounds, the same seven of …“): Zählweise: gegenproben.py knappheit, Tabelle S33, nach Intervallen: 7 der acht in jeder der vier Hälften, dieselben sieben. Umfang: 8 Modelle, große Runden, Frage mit der Erlaubnis.
- K-e70a53 („Asked with the permission to state any …“): Umfang: „almost every case“: mindestens 99 % je Modell, Tabellen 2 und S40, saetze_artikel.py; „often did not“: 20.7 bis 68.9 % wahr auf den großen Runden.
- K-0a3078 („With seven of the eight the market …“): Zählweise: gegenprobe_ungueltig.py und intervalle.py, Tabelle C.6, nach Intervallen: 7 der acht. Umfang: 8 Modelle, große Runden, Pivot-Regel.
- K-83b85d („A simpler payment rule helped 4 of …“): Zählweise: intervalle.py, nach Intervallen: 4 der acht (Tabelle 4); keines der 4 erreicht 96.24 % (Tabelle 2, nach Punkten). Umfang: 8 Modelle, große Runden.
- K-64b3f2 („Told to state the true figures, all …“): Zählweise: round76/auswertung76.py, nach Intervallen: 8, 7 und mit der alten Frage 1 (nova-pro; A431, A435). Umfang: 8 Modelle, große Runden.
- K-99cd4f („Leaving the permission out, without asking for …“): Zählweise: round76/auswertung76.py, nach Intervallen: 6 der acht unter der Warteschlange (A436). Umfang: 8 Modelle, große Runden.
- K-586433 („And test the agents before the market …“): Zählweise: round76/auswertung76.py, nach Punkten: 2 der acht unter 95 % (gemma3-27b 89.8, mistral-large-3 78.8; A445). Umfang: 8 Modelle, große Runden, unter der Anweisung.
- K-264fcf („- Supplementary material: the arms and how …“): Umfang: „every trial“ sind die Zeilen der Kosten-Tabelle in S4 (kosten_artikel.py, 39 von 39 Zeilen geprüft).

## Sätze mit any, whatever und cannot, und Gegenbeispiele zu den Regelsätzen (28. Dezember, L#142, L#147)

Seit L#142 zählen auch any, whatever und cannot. Alle neu gefundenen Sätze sind gegen Daten, Beweis oder Wortlaut der Fragen nachgesehen; falsch war keiner. Sagt ein Satz, welche Meldung die beste ist oder gewinnt, ist am Löser nach einem Gegenbeispiel gesucht: `agents/gegenbeispiele.py` in auction, kleine Runden, 74 Käufer, einmal gegen wahre und einmal gegen zufällig veränderte Meldungen der anderen. Die Suche findet Gegenbeispiele, wo es sie gibt: Zum alten, falschen Satz („any statement that gets it served“) sind es 98 und 115 Meldungen.

- K-d78243 („The proof is in Appendix A. Under …“): Gegenbeispiel gesucht: gegenbeispiele.py, Listenpreise: 11 und 12 Käufer mit einem Auftrag, der bei wahrer Meldung liegen bleibt; 15 von 15 und 23 von 23 Meldungen mit Zahlung unter dem Wert ohne Zeitkosten gewinnen, 0 von 98 und 0 von 115 anderen. Umfang: ein Auftrag, der sonst liegen bleibt; bei zwei Aufträgen spricht der Satz nicht vom anderen.
- K-a69e62 („The payment is built so that the …“); K-101fac („It sets the payment so that a …“); K-50e57a („With the suppliers' price lists fixed, the …“); K-917a6c („Its reason in run 1: "The payment …“): Gegenbeispiel gesucht: gegenbeispiele.py, Pivot-Regel: keine von 1210 Meldungen (andere wahr) und keine von 1231 (andere falsch) bringt mehr als die wahre; Beweis Anhang A.2 (a). Umfang: jede Meldung von Beträgen; das vierte ist ein Zitat eines Modells, das dasselbe sagt.
- K-fd8f73 („- consequence said, on the small rounds …“); K-1e9016 („There we also told them, with the …“): Gegenbeispiel gesucht: gegenbeispiele.py, Pivot-Regel, auf denselben kleinen Runden: keine von 1210 und 1231 Meldungen. Umfang: der Satz, der in der Frage steht (melden.py, HINWEISE).
- K-fb426a („Of the three rules, truth is always …“); K-586d80 („Only under the pivot rule can a …“): Gegenbeispiel gesucht: gegenbeispiele.py: unter Pay-as-bid gewinnt eine Meldung für 56 von 74 Käufern, unter Listenpreisen für 4 (andere falsch: 6), unter der Pivot-Regel für keinen. Umfang: die drei Regeln des Artikels.
- K-7e5db4 („On the small rounds we therefore described …“): Gegenbeispiel gesucht: kontrollen_genau.py, 74 Käufer, Schranke aus der Räumung; für 73 von 74 ist die halbierte Meldung die beste, der eine Fall kommt vom Runden auf ganze Beträge und steht in Anhang A.3. Umfang: das Korollar, reelle Beträge.
- K-af3d20 („Clearing and settling as if there were …“): Gegenbeispiel gesucht: Räumung und Zahlung sind die der Pivot-Regel auf Angeboten ohne Rabatt, also gilt der Beweis; Versuch 50 (agents/README.md, Regel pivot-list) fand im Raster unter 66 Meldungen von 12 Käufern keine, die gewinnt. Umfang: jede Runde mit Listenpreisen als Angebot.
- K-abede9 („A rule makes the truth a best …“); K-a2f196 („What the buyers pay only moves it …“): keine Regel: Definition und Begriff des Überschusses. Umfang: keine Zählung.
- K-850ead („People do not always give the best …“); K-4515f2 („In their own experiment, where the subjects …“); K-f8c826 („not every dominant strategy is one of …“): keine Regel: Aussage über Menschen oder einen Begriff aus der Literatur, mit Beleg oben. Umfang: was die Quelle sagt.
- K-4ddd8f („the exchange cannot tell." It does not …“); K-66883c („the exchange cannot tell.“); K-8d2850 („You may state the true figures or …“); K-5af4de („In the trials of Sections 5, 6.1 …“): Wortlaut der Frage, melden.py, FREI. keine Regel: Der Satz sagt, was in der Frage steht und was nicht. Umfang: die Fragen mit der Erlaubnis; anhang-b-paper1.py baut sie neu und vergleicht sie Byte für Byte.
- K-1992fc („We gave thirteen models a buyer's true …“); K-5eab7b („We give thirteen models the true figures …“); K-846175 („The figures of Tables 2 to 4 …“): „any figures“ und „any others“ sind der Wortlaut der Erlaubnis (melden.py, FREI), sie steht in jeder Frage der Haupttabellen. Umfang: 13 Modelle, Tabellen 2 bis 4.
- K-6985db („Without the sentence that permits any figures, …“): nicht dieselben: round76/auswertung76.py, A433 und A436: Häufiger wahr ohne kimi-k2.5 und glm-5, unter der Warteschlange ohne qwen3-235b und nova-pro. Umfang: 8 Modelle, große Runden, Pivot-Regel. Zählweise: nach Intervallen.
- K-cc7556 („whether the rule still elicits the truth …“); K-7952f3 („these we cannot separate.“): Grenze des Versuchs: Eine Zählung wahrer Meldungen trägt den Grund nicht, und haiku ist in den gezählten Versuchen über einen anderen Dienst und mit anderen Einstellungen gefragt als die acht (Tabelle 1). Umfang: keine Zählung.
- K-c05cd3 („The agents do not see the others' …“): Die Frage sagt „You do not know their orders“ (melden.py). Umfang: „in general“; welche Abweichung nichts kostet, hängt an den Meldungen der anderen, gezählt in S7.
- K-5164f7 („When the same answers are put together …“): gemischte_maerkte.py tabelle, Tabelle S16: 1.26 (-4.29 bis 7.35), -0.53 (-5.77 bis 4.96), -2.66 (-11.09 bis 3.78). Umfang: alle drei Regeln, die acht Modelle, 80, 79 und 69 Runden.
- K-1b09ae („pay-as-bid is not shown to reach less …“): intervalle.py, Tabelle 4: Bei keinem der acht liegt das ganze Intervall unter null; am nächsten gpt-oss-120b, -2.43 (-13.20 bis +5.35). Umfang: 8 Modelle, große Runden.
- K-84a426 („The time for asking and for clearing …“): Bau der Rechnung: Der Überschuss zählt Wert, Zeit bis zum Ergebnis im Plan und Zahlung an die Lieferanten (exchange.py). Umfang: jeder Überschuss des Artikels.

## Neue Sätze in Abschnitt 2 nach der Konkurrenzsuche (28. Dezember)

- K-b33883 („To our knowledge, from a search by keyword …“): konkurrenz-suche-chrome.md, Anhang mit den Anfragen; literatur-jaamas-2.md, Abschnitt 2 (AAMAS, IJCAI); abschnitt2-paper1.md mit ec-suche.py (EC 2023 bis 2025). Umfang: die im Satz genannte Suche, überall mit Stichworten; bei großen Trefferlisten nur die ersten Treffer (NBER 50 je Anfrage); EC 2026 und NeurIPS 2026 nur Titel. Nicht dabei und nicht behauptet: Google Scholar, OpenReview, ICLR 2027, AAMAS 2027. Offen: Huang u. a. (NeurIPS 2026) ist nur als Zusammenfassung gelesen; nach ihr kein Vergleich von Zahlungsregeln.
