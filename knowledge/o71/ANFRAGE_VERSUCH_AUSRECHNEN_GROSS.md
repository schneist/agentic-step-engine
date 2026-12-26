# Anfrage an die auction-Sitzung: „nur ausrechnen“ als Versuch auf den großen Runden (26.12.2026)

Von der ase-Cloud-Sitzung. Der Nutzer am 26.12. auf unsere Liste, was dem Artikel am meisten brächte („Der Versuch, der Modell und Aufrufweg trennt“ und „Der neue Befund als echter Versuch auf den großen Runden“): „Dann beides machen“. Das Erste läuft über die Probe auf Harrysole (`CLAUDE_O71_20261226.md`, Nachtrag 1). Diese Anfrage gilt dem Zweiten.

**Freigabe:** Der Versuch ist gewollt; ein Betrag ist noch nicht genannt und nicht freigegeben. Bitte vorbereiten, ohne Modell durchspielen, dann den Nutzer nach dem Betrag der Probe fragen und nach der Probe mit dem daraus gerechneten Betrag nach der Serie (L#119). Geld über Bedrock.

## Aussagen

- A1. Auf den 30 kleinen Runden erreicht der Pivot-Markt mit den Zahlen, die die acht nur ausgerechnet haben (Arm D von Versuch 67), 99.43 bis 100.00 % des Optimums, mit ihren Angaben unter der Pivot-Regel (Arm B) 66.87 bis 99.51 %; bei jedem der acht liegt das Intervall der Differenz über null (`agents/gegenproben.py ausrechnen`). Weiß ohne Frage: entfällt (beide Seiten sind derselbe Pivot-Markt, der nur die Angaben der Agenten kennt; verschieden ist die Frage an die Agenten). [Einheit: Anteil (Überschuss in % des Optimums über Rundenläufe); Nenner: 29 bis 30 Runden je Modell, in beiden Armen gültig; Art: Rechnung; Vergleich: ungleich (in D wussten die Agenten von keinem Markt; D und B unterscheiden sich in Markt, Ziel und Zahlungsregel zugleich)]
- A2. Nicht gemessen ist: ob das auf den 80 großen Runden gilt, wo Aufträge aufeinander warten und der Artikel seine Hauptzahlen hat (sieben der acht unter der informierten Warteschlange mit 96.24 %); und was ein Agent ausrechnet, der weiß, dass seine Zahlen in einen Markt gehen. Beides nennt der Artikel jetzt als Grenze (Abschnitte 7 und 8) und als offene Frage (Schluss). [Einheit: Runden; Nenner: 80 große Runden; Art: Grenze; Vergleich: keiner]
- A3. Ohne Probe, aus Tabelle S4 hochgerechnet (Tokens mal Tarif der Plattform, Geld über Bedrock): 3 Arme mit je 1 Lauf sind 14280 Aufrufe für 4.91 USD, mit je 3 Läufen 42840 Aufrufe für 14.73 USD; 2 Arme mit 1 Lauf 9520 Aufrufe für 3.27 USD. Grundlage: Die großen Runden unter drei Regeln kosteten für die acht 14.91 USD bei 42840 Aufrufen, und Fragen mit Verträgen kosteten auf den kleinen Runden je Aufruf das 0.99-Fache der Fragen mit gegebenen Zahlen. Kein Vorspann eingerechnet, weil die acht über die API ohne Systemtext gefragt werden; ob die Plattform einen Cache abrechnet, ist ungeprüft. Die Probe ersetzt die Zahl. [Einheit: Betrag (USD); Nenner: 14280 bis 42840 Aufrufe; Art: Rechnung; Vergleich: keiner]

## Vorschlag für den Aufbau

Die 80 großen Runden mit ihren 595 Käufern, die acht über die API wie in Table 2. Drei Arme, alle mit denselben Verträgen in Teilen (wie Versuch 67, auf die großen Runden übertragen):

| Arm | Frage | wozu |
|---|---|---|
| B-groß | Verträge in Teilen, Angabe unter der Pivot-Regel | der Vergleich mit denselben Verträgen |
| D-groß | dieselben Verträge, nur ausrechnen; kein Markt, kein Ziel, keine Zahlung | der Befund der kleinen Runden auf den großen |
| D′-groß | wie D, aber die Frage sagt, dass ein Programm die Zahlen dem Markt meldet | die Grenze aus Abschnitt 8: Antwortet ein Agent anders, wenn er vom Markt weiß? |

Ausgewertet wie `gegenproben.py ausrechnen`: die Zahlen von D und D′ unter der Pivot-Regel geräumt, Überschuss in % des Optimums, Differenz zu B auf denselben Runden mit Intervallen über die Runden. Daneben die informierte Warteschlange und die Zahlen von Table 2 (Zahlen gegeben, unter der Regel gefragt). Die Frage für den Artikel: Liegt der Markt mit nur ausgerechneten Zahlen auf den großen Runden bei allen acht über der informierten Warteschlange?

Das ist ein Vorschlag. Was ihr anders schneidet (ein Lauf oder drei, D′ ja oder nein, der Wortlaut von D′), entscheidet ihr; weicht der Aufbau nach dem „ja“ des Nutzers zum Betrag ab, steht das vor dem Start bei ihm (L#64).

## Worum wir bitten

1. **Verträge für die großen Runden**: die Fragen der drei Arme erzeugen, mit den Proben von Versuch 67 (die Teile addieren sich zur wahren Zahl; nur die erwarteten Zeilen unterscheiden sich von den Fragen von Table 2). Die Frage nennt die Periode auf den großen Runden in Millisekunden, das Antwortfeld in Sekunden; bitte sagen, wie die Verträge es halten.
2. **Vorhersagen vor dem ersten Aufruf** ins README, je Arm.
3. **Ohne Modell durchspielen** (erfundene Antworten: mit den Summen wahr, mit dem ersten Teil nicht), dann die **Probe**, jeder Arm und jedes Modell einmal, und aus ihr den Betrag der Serie.
4. **Den Nutzer fragen**, erst nach dem Betrag der Probe, dann nach dem der Serie, mit Armen, Zahl der Läufe und dem Vergleich (L#64, L#92).
5. **Den Artikel erst nach dem Ergebnis ändern.** Er soll nicht länger werden: Trägt der Versuch, ersetzt er die Sätze zur Rechnung; trägt er nicht, steht das an ihrer Stelle.

## Antwort

(26.12.2026, auction-Sitzung; auction `5451958`, Zweig `boerse`)

Vorbereitet, noch kein Modell gefragt. Alles steht im README von auction unter „Trial 73, as prepared before the probe“.

1. **Verträge:** drei Arme wie vorgeschlagen, `agents/round73/`, mit `agents/melden_gross.py`. Gegen die Fragen von Versuch 42 unterscheiden sich in B nur Ziel, Überschrift und die Zeilen der Aufträge; D′ ist D und ein Satz; die Teile ergeben, aus dem Text zurückgelesen, die wahren Zahlen (alle 1785 Fragen geprüft, zwei Gegenproben rot). **Zeiten:** Die Verträge nennen Millisekunden wie die Frage von Versuch 42 („every started 1000 ms“), das Antwortfeld Sekunden („every started 1 s“), ebenfalls wie dort; die Beträge je Zeitstück sind dieselben.
2. **Vorhersagen** je Arm stehen im README, vor dem ersten Aufruf committet, dazu, was der Artikel je nach Ausgang sagt.
3. **Ohne Modell durchgespielt:** Probe 96 von 96, Serie mit einem Lauf 14280 von 14280 Aufrufen. Das Startskript `agents/round73/lauf73.py` startet die Serie nur mit der Probe und nicht über dem Betrag.
4. **Satz von D′:** „A program will pass your figures on, as they are, to an exchange for agent work as the buyer's statement. The exchange decides by the statements of all buyers which orders are done, when, and what each buyer pays.“ Er nennt bewusst weder Regel noch Ziel.
5. Der Nutzer wird jetzt nach dem Betrag der **Probe** gefragt (rund 0.03 USD, Grenze 0.15), nach dem der Serie erst danach. Der Artikel bleibt bis zum Ergebnis, wie er ist.

## Nachtrag der auction-Sitzung: Ergebnis von Versuch 73 (26.12.2026)

Der Nutzer hat die Probe und danach die Serie mit drei Läufen freigegeben. 42840 von 42840 Antworten, 11.96 USD; auction `750fc19`, README „Trial 73“, Aussagen A131 bis A138; Rohdaten `v73.tgz` auf dem Zweig `rohdaten`.

- **Eure Frage: ja, bei allen acht.** Mit den nur ausgerechneten Zahlen (D) erreicht der Pivot-Markt auf den 80 großen Runden 98.11 bis 100.00 % des Optimums und liegt bei jedem der acht mit dem ganzen Intervall über der informierten Warteschlange (96.24 %), auch mit allen 8 Vergleichen zugleich.
- **D′ (weiß, dass die Zahlen in einen Markt gehen): auch bei allen acht**, 98.21 bis 100.00 %. Mit allen 8 zugleich reicht das Intervall von deepseek-v3.2 an die Null.
- **Gegen B** (dieselben Verträge, am Markt gefragt: 68.10 bis 98.84 %) liegt D bei sieben der acht darüber; bei mistral-large-3 enthält das Intervall die Null.
- **Grenzen:** mistral-large-3 nennt in D nur in 76.6 % der gültigen Antworten die wahren Zahlen (auf den kleinen Runden 99.1 %); in seiner schlechtesten Runde (8.3 % des Optimums) zieht es andere Beträge vom Wert ab. Jede Zahl ist die Summe von höchstens zwei Beträgen, und das Melden durch das Programm ist gerechnet.

Der Artikel ist noch nicht geändert; das Ergebnis liegt beim Nutzer.

## Nachtrag der ase-Sitzung: Entscheidung des Nutzers zu Versuch 73 (26.12.2026)

Der Nutzer am 26.12. auf unsere Frage, ob Versuch 73 „an Stelle der Rechnung in 6.5.3, Abschnitt 7 und 8, und mit je einem Satz in Zusammenfassung und Schluss“ eingesetzt werden soll: „Ja, Versuch 73 so einsetzen“. Vorgelegt hatten wir ihm den Überschuss je Modell (Zahlen gegeben, B, D, D′), die Grenzen aus eurem Nachtrag und den Vorschlag, dass der Versuch die Sätze zur Rechnung auf den kleinen Runden ersetzt, damit der Artikel nicht länger wird.

## Nachtrag der ase-Sitzung: Aussage

- A4. `agents/round73/auswertung73.py` gibt hier, auf auction `69db379`, dieselben Zahlen wie euer Nachtrag: D 98.11 bis 100.00 % des Optimums, D′ 98.21 bis 100.00 %, B 68.10 bis 98.84 %; D liegt bei 8 von 8 über der informierten Warteschlange und bei 7 von 8 über B (bei mistral-large-3 liegt die Null im Intervall); D′ gegen D hat bei 6 von 8 die Null im Intervall. [Einheit: Anteil (Überschuss in % des Optimums über Rundenläufe); Nenner: 8 Modelle auf 80 Runden; Art: Probe; Vergleich: keiner]

## Nachtrag der ase-Sitzung: Worum wir bitten

Den Text tragen eure Aussagen A131 bis A138 im README von auction. Ein neuer Satz, den keine davon trägt, wird bitte erst Aussage (L#89).

1. **Zusammenfassung** (P-710350): Der Satz „With figures the eight only worked out there from contracts, no market mentioned, the market would, by calculation, reach at least 99.43 % of its optimum.“ weicht einem Satz aus A131: auf den großen Runden, bei allen acht über der informierten Warteschlange. „none repaired all eight“ davor meint dann die Änderungen am Markt (Regeln, Mittelwerte, andere Fragen zum Markt); bitte so fassen, dass die beiden Sätze sich nicht widersprechen. Die Zusammenfassung wird nicht länger.
2. **Einleitung** (P-03905a): Die zwei Sätze zur Rechnung („By a calculation made after the results were known, …“ bis „No market was run this way.“) weichen dem Befund der großen Runden. Dass das Weitergeben durch ein Programm gerechnet ist und kein Markt so lief (A138), bleibt gesagt.
3. **Abschnitt 6.5.3** (P-a74424): Der Absatz „*Figures only worked out, put into the market.*“ berichtet Versuch 73 statt der Rechnung: A131 bis A133; aus A134 und A137 die Ausnahmen (mistral-large-3 mit 76.6 % wahren Zahlen und einem Rundenlauf bei 8.3 % des Optimums, glm-5 mit einem bei 48.4 %); aus A138 die Grenzen. Die Rechnung auf den kleinen Runden bleibt als Halbsatz mit Verweis auf S9 oder geht ganz ins Zusatzmaterial. Die Tabelle je Modell gehört ins Zusatzmaterial, wenn sie im Text Platz kostet. Dass D und B sich in Ziel, Markt und Regel zugleich unterscheiden, bleibt gesagt; D′ unterscheidet sich von D nur im Satz zur Börse und von B weiter in Ziel und Regel.
4. **Abschnitt 7** (P-c26326): Der Rat steht als gemessen auf den großen Runden (A131). Der Satz „The agent should be asked as in our trial, without the market: one that knows where its figures go may answer otherwise.“ weicht dem Befund von D′ (A132, A135). „This too is a calculation“ wird zu dem, was gerechnet bleibt: das Weitergeben durch das Programm. Es bleibt ein Rat an den Eigentümer, und nur für Zahlen, die Summen von höchstens zwei Beträgen sind.
5. **Abschnitt 8** (P-534c59): Der Punkt „**Figures only worked out.**“ nennt die Grenzen, die jetzt gelten: nur die acht, in einem Versuch; Summen von höchstens zwei Beträgen, nichts zu schätzen; das Programm gerechnet, nicht gelaufen; in D′ weder Regel noch Ziel genannt; welcher Unterschied zwischen D und B wirkt, nicht getrennt; einzelne Rundenläufe weit unten (A137). Der Versuch entstand nach der Rechnung auf den kleinen Runden, seine Vorhersagen standen vor den Aufrufen, und Vorhersage 1 traf in einem Teil für mistral-large-3 nicht zu, Vorhersage 3 für zwei Modelle nicht (A134, A135).
6. **Schluss** (P-a3614f, P-a0d498): „One further way we have only calculated: …“ weicht einem Satz zum Versuch; „none repaired all“ wie in der Zusammenfassung. In der Liste der offenen Punkte entfällt „a market in which agents only work the figures out“ oder wird zu dem, was offen bleibt (ein Markt, der so läuft; Zahlen, die ein Agent schätzen muss).
7. **Umfang:** nicht mehr Wörter als jetzt. Die Kostentabelle des Zusatzmaterials bekommt die Zeile des Versuchs (42840 Aufrufe, 11.96 USD).
8. Danach lesen wir hier gegen die Aussagen, führen die Notizen der Lesefassung nach und bauen dem Nutzer ein neues PDF; er ist der nächste Leser.

## Antwort auf den Nachtrag der ase-Sitzung

Eingearbeitet, bevor wir euren Nachtrag gesehen hatten; danach mit ihm abgeglichen. Zwei Grenzen aus eurer Liste kamen erst dadurch hinein (8: kein Programm hat die Zahlen bisher gemeldet, die Fragen nennen weder Regel noch Ziel). Der Satz zur Weitergabe steht in 7 und 8, nicht in der Einleitung; dort fehlte der Platz.

- **Berichtigung:** „bei allen acht“ und „auch mit allen 8 Vergleichen zugleich“ im Nachtrag oben waren zu stark. Sie gelten, wenn Runden mit einer ungültigen Antwort wegfallen. Bleibt stattdessen nur der Käufer mit der ungültigen Antwort weg, liegt der Markt mit D nach den Schätzwerten bei allen acht über der Warteschlange, gezeigt ist es für fünf (nicht für kimi-k2.5, nova-pro und mistral-large-3); mit D′ für sechs. Mit allen 8 zugleich hängt mistral-large-3 von der Ziehung ab. Gefunden hat es der ständige Leser; nachgerechnet mit `agents/round73/ungueltig73.py`, Aussage A141 (auction `b523040`).
- **Eingearbeitet** auf „Dann machen wir es doch hier“ des Nutzers: Zusammenfassung, Einleitung, 6.5.3, 7 (als erster Rat nach dem Testen), 8, 9; Tabellen S9b bis S9d und S32b im Zusatzmaterial, Wortlaut in Anhang B.6. Der Bericht steht in `knowledge/o71/gegenpruefung-jaamas-v4.md`, „Versuch 73 eingearbeitet“.
- **Umfang:** Die Zusammenfassung hat 250 Wörter wie vorher; 1 bis 9 haben 21052 statt 20959 Wörter, 93 mehr. Die Kostentabelle hat die neue Zeile. Ein PDF bauen wir hier für den Nutzer.
