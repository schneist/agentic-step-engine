# Anfrage an die Session auf Harrysole: den Artikel vom 27.12.2026 dem Gemini-Advisor geben

Von der ase-Cloud-Sitzung. Der Nutzer am 27.12.: „bitte das neue pdf ins repo und einen prompt der harrysole es an den gemini advisor gibt“. Das Muster ist `GEMINI_REVIEW_O71_20261206.md`.

**Was der Advisor liest:** `knowledge/o71/price-of-asking-20261227.pdf`, 113 Seiten, erzeugt aus dem Stand `8247a51`. Artikel S. 1 bis 43, Anhänge A bis C ab S. 44, Zusatzmaterial ab S. 61. SHA-256 beginnt mit `d07453358f74`.

## Für die Session auf Harrysole

1. `git fetch origin`, eigener Zweig `harrysole-gemini-o71-20261227` von `origin/main` in einem eigenen Worktree.
2. Nur das PDF unverändert in einen neuen, leeren Ordner legen, den Gemini lesen darf. Nicht dazulegen: das Repository, diese Datei, frühere Gutachten. Der Advisor soll unbeeinflusst lesen.
3. Den Prompt unten im Wortlaut geben, über `agy` im Plan-Modus (nur lesend), in einer neuen Konversation. Modell: am 6.12. war es `gemini-pro-orchestrator-argon`. Bietet `agy models` es nicht mehr an, wählt der Nutzer. Lieber nicht `gemini-hydrogen-low` oder `gemini-neon-high`: Beide werden im Artikel untersucht.
4. Vorher prüfen, dass er das PDF wirklich liest: Er soll die Überschrift auf S. 44 und die erste Zeile von Tabelle S23b (S. 89) nennen. Ob `agy` PDF lesen kann, ist hier ungeprüft. Kann er es nicht, mit `pdftotext -layout` in Text wandeln und das in der Antwort nennen; die Bilder fehlen ihm dann.
5. Das Gutachten unten unter „Antwort“ eintragen: jeden Punkt, gekürzt nur in den Worten. Zu jedem Fund die zitierte Stelle im PDF öffnen und **[nachgesehen]** oder **[nicht nachgesehen]** dazuschreiben, bei einem Lesefehler von Gemini auch das. Zahlen, die Gemini selbst rechnet, heißen „Gemini, Schätzung“. Literatur, die Gemini nennt, ist ungeprüft.
6. Nur diese Datei committen und den Zweig pushen. Keine Kontonamen, Adressen, Schlüssel oder geteilten Links. Am Artikel nichts ändern.

**Freigabe:** ein Gutachten in einer Konversation im Abo des Nutzers, Rückfragen zum Verständnis eingeschlossen. Neue Versuche und Aufrufe, die Geld kosten, sind nicht freigegeben.

## Prompt für den Gemini-Advisor

```text
You are an independent referee for a journal on autonomous agents and multi-agent systems. The attached PDF is a draft: the article is on pages 1 to 43, the appendices A to C start on page 44, the supplementary material starts on page 61. Read the article completely, and look up the appendices and the supplementary material wherever a claim of the article depends on them. You have nothing else, and you should not assume anything that the PDF does not say.

Look for errors, gaps and claims that go too far. Do not confirm, do not praise, and do not summarise beyond question 1.

1. In at most five sentences: what is the question, what was done, what was found? Then your recommendation (accept, minor revision, major revision, reject) and the one reason that decides it.
2. The main claims. List the up to six claims that carry the article. For each: is it supported by the tables, is its scope stated correctly (which models, which rounds, which payment rule), and what is the strongest objection?
3. The comparison of the five and the eight models (Introduction, Section 6.4.2, Section 8, Table S23b). What do the trials allow one to say about why the groups differ, and does any sentence say more or less than that?
4. Mechanism and theory (Section 3, Appendix A). Is Proposition 1 stated and proved correctly? Is it clear when the truth is a best answer and when it is not?
5. Method and statistics (Section 4, Appendix C). Drawing of rounds, number of runs, intervals, invalid answers, comparisons decided after the results were known: what would you not accept, and what would settle it without new experiments?
6. Consistency. Do numbers or statements in the abstract, the introduction, Section 6, the conclusion and the supplementary material contradict each other?
7. Readability. Where did you have to read twice? Which terms are used before they are explained?
8. Length. The article should become shorter. Which paragraphs would you cut or move to the supplementary material, in which order, and what would the reader lose?
9. Related work. Which claim about novelty would you doubt, and because of which work? Name only works you are sure exist, and mark each as "from memory, not checked".

Rules for your answer. Order the findings of each question by importance. For every finding give the page, the section, a short verbatim quote, the problem, and a concrete proposal (for wording: the new sentence in English, not longer than the old one). Mark whether a finding needs a new experiment, a new calculation on existing data, or only a change of the text. If you compute a number yourself, show the calculation. If you did not read a part, say which. Write the findings in German; keep quotes and proposed sentences in English.
```

## Antwort

**Modell:** `gemini-pro-orchestrator` („Orchestrator (Carbon)“), 27.12.2026, über `agy` im Plan-Modus mit `--sandbox`, neue Konversation `72b8f59e-0a85-4d39-a8b5-cd809c913319`. `gemini-pro-orchestrator-argon` bietet `agy models` nicht mehr an; der Nutzer hat dieses Modell gewählt. Welches Modell beim Orchestrator die Teilaufgaben ausführt, zeigt `agy` nicht.

**Was Gemini bekam:** einen Ordner nur mit dem PDF (SHA-256 beginnt mit `d07453358f74`, 113 Seiten), zuerst den Lesetest, dann in derselben Konversation den Prompt oben im Wortlaut. Der Lesetest nannte den Zweck („to check that you can really read it“), sonst nichts über den Artikel.

**Wie das PDF gelesen wurde:** direkt, ohne `pdftotext`. Im Lesetest stimmten die Überschrift auf S. 44 („Appendix A: Proof of Proposition 1, …“) und die erste Zeile von Tabelle S23b (haiku, 222 of 222, 100.00 (90), 0, 0, 0, 1335, 372). Nach eigener Angabe las Gemini alle 113 Seiten als extrahierten Text, dazu Seitenbilder von allen Abbildungen (S. 8, 10, 18, 23, 27, 99), von Anhang A (S. 44 bis 46) und von S. 89. Alle übrigen Seiten las es nur als Text, nicht als Bild. Nicht gelesen: nach eigener Angabe nichts.

**Markierung:** [nachgesehen] heißt: Harrysole hat die Stelle im PDF geöffnet (als Text, S. 99 auch als Bild) und Zitat und Zahlen dort gefunden. Es heißt nicht, dass die Wertung stimmt; Einwände stehen unter „Harrysole:“. Alle wörtlichen Zitate aus dem Artikel wurden zusätzlich maschinell gegen den Text des PDF geprüft und gefunden. [nicht nachgesehen]: Literatur und reine Wertungen. Aufwand je Fund: **V** neuer Versuch, **R** neue Rechnung auf vorhandenen Daten, **T** nur Text.

### Das Wichtigste vorab (Harrysole)

- **Lesefehler von Gemini, nicht übernehmen:** 6.1 (Kosten in Abschnitt 7 angeblich vertauscht). Der Artikel stimmt, der Satz ist nur mehrdeutig.
- **Vorschlag mit falscher Aussage, nicht wörtlich übernehmen:** 2.1. „all eight [fell below] if invalid buyers stay out“ widerspricht Tabelle S31.
- **Vieles räumt der Artikel selbst schon ein.** Das steht jeweils dabei. Neu ist dann höchstens, dass es an prominenterer Stelle stehen sollte.

### Frage 1: Zusammenfassung und Empfehlung

Gemini gibt Frage, Vorgehen und Befund zutreffend wieder (in fünf langen Sätzen).

**Empfehlung: Major Revision.** Entscheidender Grund nach Gemini: Die Hauptaussagen sind belastet (a) durch die unaufgelöste Vermengung von Modell und Aufrufweg, Reasoning und Plattform (die fünf gegen die acht), (b) durch zwei Fehler im Prompt der großen Runden (Einheit `ms` gegen `s`; `lateCost` fehlt in Ziel, Zuteilung und Zahlung) und (c) durch den Ausschluss ganzer Runden-Läufe bei einer ungültigen Antwort (bis 43,8 %). Ohne gezielte Nachmessung und konsistente Neuauswertung sei der Artikel nicht veröffentlichungsfähig.

- [nachgesehen] (a) S. 30, 31, 37; (b) S. 47 „for every started 7000 ms“ gegen S. 48 „for every started 7 s“, in Ziel, Zuteilung und Zahlung nur „waiting“; (c) S. 108: 105 von 240 bei nova-pro unter Listenpreisen.
- Harrysole: `lateCost` fehlt ebenso auf den **kleinen** Runden (S. 49), es ist also kein Fehler nur der großen. Der Artikel hat das geprüft („costs of time explained“, Box 3 S. 14, Abschnitt 6.4.1): Kein Modell der acht kommt damit über 75,0 % (S. 28). Gemini erwähnt das hier nicht.

### Frage 2: Die Hauptaussagen

**2.1 Kluft unter der Pivot-Regel und Verlust an Überschuss** (S. 1; S. 3; S. 18 bis 20; Tabellen 2, 3, C.6). V / R
„Five, through their providers’ tools, stated them in at least 99 % of answers; eight, through a cloud API, in 20.7 to 68.9 % …“
Zahlen gestützt, Geltungsbereich im Abstract unvollständig: (a) Auf den großen Runden nur vier der fünf, mit einem Lauf. (b) Bleiben Käufer mit ungültiger Antwort weg, liegt auch nova-pro nicht mehr nachweislich über der Schlange (+1.18, -0.35 bis +2.68). (c) Der Vergleich gilt für einen Generator mit wenig Knappheit (Schlange schon bei 96.24 %). Stärkster Einwand: Die Gruppen unterscheiden sich zugleich in Modell, Tool, Reasoning, Plattform und Sampling. Dazu kommen der Satz „You may state the true figures or any others; the exchange cannot tell“ und, in Runden ohne Rabatt (309 von 595 Käufern), die falsche Aussage, die Zahlung könne unter null liegen.
Vorschlag: „Käufer bleibt weg“ als Hauptauswertung; Satz: *“Truthful agents beat an informed queue by under 4 points; seven of eight fell below, and none beat it when invalid buyers stay out.”*
- [nachgesehen] S. 1, 13, 18, 24, 38, 48, 58, 109.
- Harrysole: (a) steht in der Einleitung (S. 3 „one of them on the small rounds only“), nicht im Abstract. (b) steht auf S. 24, (c) und beide Einwände zum Wortlaut stehen auf S. 38. Geminis Zwischenfassung „all eight if invalid buyers stay out“ ist **falsch**: nova-pro liegt dann im Schätzwert weiter darüber. Auch „none beat it“ müsste „none is shown to beat it“ heißen.

**2.2 Falsche Zeitkosten kosten mehr als falsche Werte** (S. 1; S. 3; S. 20; S. 40; Tabellen 3, C.2, C.10, S32). V oder T
„for six, misstated costs of time lost more surplus than misstated worths.“
Auf den großen Runden gestützt, auf den kleinen nicht: über alle acht +5.19 (-1.44 bis +13.29), einzeln nur gemma3-27b. Abstract, Einleitung und Schluss nennen das nicht. Stärkster Einwand: Auf den großen Runden steht die Wartezeit in der Frage in ms, im Antwortfeld in s. Ob der Befund daran hängt, ist für fünf der sechs offen.
Vorschlag: große Runden mit einer Einheit wiederholen oder einschränken: *“on large rounds (with a ms/s mismatch), time-cost errors dominated for six.”*
- [nachgesehen] S. 1, 3, 20, 40, 47, 48, 56, 61, 109.
- Harrysole: trifft zu. Abschnitt 6.1 („Is it the unit?“) und Abschnitt 8 („Units“) sagen es offen; Einleitung und Schluss sagen „on the large rounds“, aber weder die Einheit noch das Ergebnis der kleinen Runden.

**2.3 Einfachere Regeln helfen einzelnen Modellen** (S. 1; S. 3; S. 21 bis 23; Tabellen 4, C.3, C.6, S32). R / T
„Against the pivot rule, list prices reached more surplus for 3 of the eight and less for 3 …“
Gestützt für gültige Runden-Läufe, aber: (a) mit Bonferroni nur 3 Modelle (2 unter Listenpreisen, 1 unter pay-as-bid); (b) bleiben Käufer mit ungültiger Antwort weg, fällt pay-as-bid von 3 auf 2 (qwen3-235b +4.82, -0.22 bis +10.13); (c) die Obergrenzen 10000 / 300 / 4000 sind gesetzt; (d) nova-pro unter Listenpreisen beruht auf 135 von 240 Runden-Läufen. Stärkster Einwand: nachträglicher Vergleich mit knappen Intervallen.
Vorschlag: *“After multiplicity adjustment, list prices beat the pivot rule for 2 of the eight and lost for 2; pay-as-bid beat it for 1 (3 models in all).”*
- [nachgesehen] S. 3, 8, 21, 22, 38, 56, 109. Der Vorschlag passt zu Tabelle C.3.
- Harrysole: (a), (b) und (d) stehen in Abschnitt 6.2, (c) in Abschnitt 8. Es geht um die Gewichtung.

**2.4 Durchschnitte und Wählen mit Raum helfen vielen, keines allen** (S. 23 bis 28; Tabellen 5, 6, S5 bis S15). R / V / T
„So no way of using the agents is best for all eight, but for each of the eight at least one of the four arms ended within 5 points of the informed queue …“
Zahlen stimmen. Überdehnt, weil: (a) die Durchschnitte sind eine Rechnung mit Mittelwerten des Generators auf Angaben unter der Pivot-Regel; (b) die Agenten-Schlange fragt einzelne Aufträge an einem anderen Tag, „state, with room“ hat zwei Läufe; (c) der Pivot-Markt lief auf großen Runden nie mit Raum. Stärkster Einwand: „bester von vier Armen innerhalb einer nachträglich gesetzten 5-Punkte-Grenze“ ist ein Winner’s Curse ohne Prüfung auf anderen Daten.
Vorschlag: streichen oder die Runden teilen (Auswahl auf 20, Bewertung auf 60); Satz: *“No single arm suited all eight: choosing with room came within 5 points of the informed queue for six, stating without room for the other two (selected post hoc).”*
- [nachgesehen] S. 24 bis 27, 39, 75 bis 80.
- Harrysole: (a) bis (c) und die nachträgliche Auswahl räumt der Artikel ein (S. 24, 26, 27, 39). Neu ist der Vorschlag, die Runden zu teilen.

**2.5 Andere Fragen heilen keines; das Tool allein erklärt die Kluft nicht** (S. 3, 4; S. 28 bis 31; S. 37; S. 40; Tabellen 7, S3a, S23b). V / T
„So for these three the gap there does not rest on the tool.“
Gilt nur für kleine Runden, nur für die Pivot-Regel und nicht für die Gemini-Modelle. sonnet (222 von 222) und opus mit wenig Aufwand (161 von 222) schrieben Text vor das JSON; haiku fiel mit Reasoning um 4.05 Punkte. Stärkster Einwand: Das einzige sauber ohne Tool, Reasoning und Vortext geprüfte Modell ist haiku (218 von 222), und gerade haiku bleibt bei skalierter Zahlung bei den gegebenen Zahlen. Ob Modelle, die der Regel folgen (opus, Gemini), ohne Tool und Reasoning wahr bleiben, ist nicht gezeigt.
- [nachgesehen] S. 4, 30, 31, 32, 64, 89, 90.
- Harrysole: trifft zu; die Verbindung von S23b mit Abschnitt 6.5.1 zieht der Artikel an diesen Stellen nicht. S. 90 sagt „So only haiku was asked without both“.

**2.6 Kontrollen, und nur ausgerechnete Zahlen bringen alle acht über die Schlange** (S. 16, 17; S. 31 bis 35; Tabellen 8, 9, S9d, S32b). T / V
„For each of the eight it lies above the informed queue (96.24 %) with its whole interval, by 1.97 points (mistral-large-3) to 3.76.“
Gilt unkorrigiert und für gültige Runden-Läufe. Mit Bonferroni reicht mistral-large-3 in D an null (0.00), ebenso deepseek-v3.2 in D’. Bleiben Käufer mit ungültiger Antwort weg: in D 5 von 8, in D’ 6 von 8, nova-pro in D’ bei -0.69. Die Wahrheit hört nur bei 2 bis 16 von 74 Käufern auf, eine beste Angabe zu sein. Stärkster Einwand: (a) Die Kontrollen trennen „rechnet die Zahlung aus“ nicht von „kehrt die Rechenvorschrift um“. (b) D und D’ nehmen gegenüber B zugleich Ziel, Erlaubnis zur Falschangabe, Angebote und Regel weg und prüfen nur das Addieren zweier Zahlen.
Vorschlag: *“On valid round-runs, D reaches 98.11 to 100.00 % of the optimum, exceeding the informed queue (96.24 %) by 1.97 to 3.76 points unadjusted (for five models if invalid buyers stay out).”*
- [nachgesehen] S. 16, 17, 35, 52 bis 54, 92, 93, 110.
- Harrysole: „5 von 8“ steht auf S. 3, 35, 36 und 39, die Vermengung von D und B auf S. 35. **Im Haupttext fehlt** die Bonferroni-Korrektur aus S9 (S. 93).

### Frage 3: Die fünf und die acht

**Was die Versuche nach Gemini zu sagen erlauben:** (1) Unter den gewählten, vermengten Bedingungen gibt es eine scharfe Kluft. (2) Auf kleinen Runden unter der Pivot-Regel bleiben sonnet und opus über die API bei 100 %, haiku bei 95.9 % mit und 100 % ohne Reasoning. (3) Weder ein kurzer Systemtext noch Raum zum Schreiben schließt die Kluft (höchstens 75.0 %). (4) Der Aufrufweg allein bewegt gemma3-27b um 13.51 Punkte. **Nicht erlaubt:** dass eingebautes Reasoning keine Rolle spielt; dass das Tool für Gemini oder auf großen Runden keine Rolle spielt; welcher Anteil auf Modell, Reasoning, Plattform oder Sampling entfällt.
- [nachgesehen] S. 28, 30, 65 bis 69, 89. Harrysole: Zu (4) unterscheiden sich laut S. 65 auch Quantisierung, Sampling, Schnittstelle und Tag; „Aufrufweg allein“ ist zu stark. Die drei Aussagen, die Gemini nicht erlaubt, macht der Artikel auch nicht (S. 4, 31, 37).

**3.1 Abschnitt 6.4.2 verschweigt den Text vor dem JSON bei opus** (S. 30 gegen S. 89, 90). V / T
„For sonnet the two arms say nothing about reasoning: it reported none in either, and wrote text before the JSON object in each answer (Table S23b).“
opus schrieb mit wenig Aufwand in 161 von 222 Antworten Text vor das JSON und meldete in 60 von 222 Reasoning; ohne beides ist nur 1 Antwort. Die Beschriftung „reasoning on/off“ führt bei sonnet in die Irre. Sieben der acht schrieben nur kurzes JSON (Median 71 bis 98 Tokens), der Vergleich der Formate ist also ungleich.
Vorschlag: *“Neither sonnet nor opus tests no-reasoning cleanly: both wrote text before JSON (222 and 161 of 222 answers), and opus reasoned in 60 (Table S23b).”*
- [nachgesehen] S. 30, 63, 89, 90 (60 = 222 - 162). Trifft zu: Der Haupttext nennt es nicht, das Zusatzmaterial schon.

**3.2 „(except for haiku)“ ohne Geltungsbereich** (S. 4; S. 37; S. 40). T / V
„Whether what is left of the difference lies in the models, in reasoning (except for haiku), or in the platforms and the settings of a call, no trial separates.“
Reasoning wurde bei haiku nur auf kleinen Runden und nur unter der Pivot-Regel abgeschaltet. Und haiku bleibt auch bei doppelter und halber Zahlung bei den gegebenen Zahlen; das sagt nichts über Modelle, die der Regel folgen.
Vorschlag: *“No trial separates whether the remaining gap stems from models, reasoning (except haiku on small pivot rounds), platforms, or call settings.”*
- [nachgesehen] S. 4, 31, 32, 37, 40.

**3.3 „does not rest on the tool“ geht zu weit** (S. 4). T
haiku fiel über die API mit Reasoning um 4.05 Punkte; ohne die zwei Texte auf großen Runden um 21.72 (pay-as-bid) und 13.11 Punkte (Listenpreise); opus ohne beschriebene Zahlung um 34.23.
Vorschlag: *“Thus, on small pivot rounds, the tool alone cannot explain the gap.”*
- [nachgesehen] S. 4, 84, 89, 102.
- Harrysole: nur zum Teil. Der Satz davor nennt kleine Runden und Pivot-Regel, „there“ bezieht sich darauf. Die drei anderen Zahlen stammen aus Armen **mit** Tool (nur die Texte ersetzt) und anderen Regeln, und der Artikel sagt, dass diese Unterschiede nicht den Texten zuzuordnen sind (S. 30). Der vorgeschlagene Satz ist trotzdem klarer.

**3.4 Abschnitt 8 glättet haikus Rückgang** (S. 37). T
„On the small rounds haiku, sonnet and opus stay truthful without their tool, and haiku without reasoning (Section 6.4.2).“
95.9 % mit Reasoning und die Beschränkung auf die Pivot-Regel fehlen.
Vorschlag: *“On small pivot rounds, haiku (95.9 %/100 %), sonnet and opus stayed truthful via API (Section 6.4.2).”*
- [nachgesehen] S. 37, 89.

**3.5 Lokaler Vergleich: Schätzwert gegen Obergrenze** (S. 30; S. 66). R oder T
„Qwen4-35B-A3B lies 26.66 points above the nearest of the eight on these rounds, more than the way of calling moves gemma3-27b.“
Die 26.66 haben kein Intervall und werden mit der Obergrenze 22.07 verglichen. Nach den Einzelintervallen (83.1 bis 92.8; 54.0 bis 69.0) liege die Untergrenze der Differenz „deutlich unter 22,07“ (Gemini, Schätzung).
Vorschlag: Intervall der Differenz rechnen oder den Vergleich streichen.
- [nachgesehen] S. 30, 60, 65, 66. Trifft zu: Ein Intervall für 26.66 steht dort nicht; dass die Obergrenze gemeint ist, sagt nur S. 66.

**3.6 Vorhandener Befund zu opus fehlt im Haupttext** (S. 31 gegen S. 87, 89, 104). T
„On the small rounds haiku, sonnet and opus do not need the tool or its text to state the truth, and haiku does not need built-in reasoning.“
Im Tool ohne die Texte meldete opus in 115 von 222 (klein) und 101 von 595 Antworten (groß) kein Reasoning, alle wahr. Kein kausaler Beleg (Selbstauswahl), gehört aber in 6.4.2.
- [nachgesehen] S. 31, 87, 89, 104. Harrysole: Das schwächt Geminis eigenen Einwand in 2.5 etwas ab.

### Frage 4: Mechanismus und Theorie

**4.1 Satz zu Listenpreisen ist mit Zeitkosten falsch** (S. 9). T
„Under list prices a buyer whose order is worth more than its price gains by any statement that gets it served; under pay-as-bid a truthful buyer is left with nothing.“
Ein Auftrag kann mehr wert sein als sein Preis und nach den Wartekosten trotzdem Verlust bringen, wie im eigenen Beispiel auf S. 2 (Wert 475, Preis 41, Ergebnis -202; Wartekosten 636). Und wer wahr schon bestens bedient wird, gewinnt durch eine andere Angabe nichts.
Vorschlag: *“Under list prices, overstating can gain by securing a profitable schedule; under pay-as-bid, truthful buyers earn zero and understating can gain.”*
- [nachgesehen] S. 2, 9. **Trifft zu**, nachgerechnet: 475 - 106 · 6 - 41 = -202. Es fehlt „net of its costs of time“.

**4.2 F nicht formal definiert, Lücke im Beweis von (c)** (S. 7; S. 45, 46). T
„Remove the orders of b from x* and keep everything else. … the runs behind them on a place start no later …“
(a) Weder Abschnitt 3 noch A.1 definieren die zulässigen Zuteilungen formal (Kapazität, Plätze, Reihenfolge, zwei Stufen, Horizont). (b) Beim Vorziehen wird nicht gezeigt, dass Stufe 2 weiter nach Stufe 1 liegt. Einfacher: die Startzeiten der anderen unverändert lassen. (c) Proposition 1(c) auf S. 9 sagt nur „no discount“, Anhang A.2 dazu „no fixed fee and no minimum quantity“.
Vorschlag: *“(c) if supplier prices are purely additive (unit prices only, no discount, fixed fee or minimum quantity), each buyer pays at least its stages’ unit prices, covering suppliers.”*
- [nachgesehen] S. 7, 9, 45, 46. Harrysole: Die Aussage selbst ist nicht in Frage gestellt, es geht um Vollständigkeit.

**4.3 Wann die Wahrheit eine beste Antwort ist** (S. 7 bis 9; S. 25; S. 44, 45, 74, 76). R / T
(1) Abschnitt 3 sagt nicht, dass die Wahrheit nur schwach dominant ist und viele Falschangaben dasselbe bringen (später 63.4 % der Abweichungen). (2) Warum „known orders“ nötig ist, steht erst in A.1; dass eine nur angenäherte Zuteilung Proposition 1(a) aufhebt, fehlt. (3) Im Arm „state“ der Agenten-Schlange ist die Wahrheit ebenfalls eine beste Antwort, ganz ohne Pivot-Regel; trotzdem weichen die acht in 8.3 bis 62.8 % ab (Gemini, aus Tabelle S8). Der Artikel ordnet das nicht ein. (4) „on our 80 large rounds the market is short 417 in 5 rounds“: Summe oder Höchstwert? Welcher Anteil der Zahlungen an die Lieferanten?
Vorschlag: kurzer Absatz in Abschnitt 3; *“across our 80 large rounds, 5 rounds show a combined shortfall of 417 [X % of supplier payments]”*.
- [nachgesehen] S. 7 bis 9, 20, 25, 44, 74, 76 (100 - 91.7 und 100 - 37.2). Harrysole: Dass exakte Zuteilung vorausgesetzt ist, steht in Proposition 1 selbst („the clearing exactly optimal“). Punkt (3) ist neu und nützlich. Ob 417 die Summe ist, sagt das PDF nicht.

**4.4 Notation und Rundung** (S. 7, 8; S. 46). T
(a) Abschnitt 3 nutzt v_b(x) für wahre und angegebene Beträge, Anhang A trennt v und v̂. (b) Bemerkung 2 in A.3 gilt nur für ganze v_b(x) und Abrunden nach unten auch bei negativer Zahlung (Gegenbeispiel bei Runden Richtung null: v = 0, p = -3 gegen v = 2, p = 1). (c) Der Lean-Hinweis prüft wenig und liegt in einem Repository, das „Data availability“ nicht nennt.
- [nachgesehen] S. 7, 8, 40, 45, 46. Harrysole: Zu (b) steht „the program takes whole amounts“ schon in derselben Bemerkung; offen bleibt nur die Rundung negativer Zahlungen.

### Frage 5: Methode und Statistik

**5.1 Ausschluss ganzer Runden-Läufe bei einer ungültigen Antwort** (S. 15; S. 18, 22, 24, 26; S. 108 bis 110). R
„In Tables 2 to 5 a round-run with an invalid answer is left out. …“
Nicht als Hauptauswertung annehmbar: (a) trifft Runden mit vielen Käufern stärker; weg fallen 105 von 240 (nova-pro, Listenpreise), 82 von 240 (nova-pro, D’), 70 von 240 Paaren (glm-5, Agenten-Schlange). (b) Im echten Markt fiele nur der eine Käufer aus. (c) S15 schwächt Hauptaussagen (nova-pro über der Schlange; qwen3-235b unter pay-as-bid; D nur noch 5 von 8). (d) Tabelle 6 behält alle Läufe, Tabellen 2 bis 5 nicht; Tabellen 2 und 5 mischen Gewichtung nach Runden-Läufen und nach Runden.
Vorschlag: „Käufer bleibt weg“ als Hauptauswertung in allen Tabellen, Anteil ungültiger Antworten in die Haupttabellen, Zusammenhang mit der Rundengröße prüfen.
- [nachgesehen] S. 15, 24, 26, 39 („170 of 240 pairs … are left“), 108 bis 110.
- Harrysole: „widerlegt“ (Gemini) ist zu stark: 4 von 64 Vergleichen ändern, ob ein Unterschied **gezeigt** ist, und einer davon (glm-5 gegen die Schlange mit angegebenen Zahlen) zugunsten des Markts. Die Zahlen für die Umstellung liegen mit S31 bis S32b weitgehend vor.

**5.2 Intervalle ohne Streuung zwischen Läufen** (S. 15; S. 19; S. 54, 55; S. 95). R / V
„The answers are held fixed, so what a further run of the same round would change is not in the intervals …“
sonnet unter pay-as-bid: Streuung zwischen 3 Läufen 3.12, aus dem Ziehen der Runden 1.29 Punkte; eine Runde bei 100, 96.4 und 17.9 %. Tabelle C.1 druckt für Einzelläufe trotzdem schmale Intervalle (96.32 bis 98.43), und „100.00 to 100.00“ sieht nach Varianz null aus.
Vorschlag: zweistufiges Ziehen (Runden und Läufe) für die Modelle mit 3 Läufen; exakte Untergrenzen für Zellen mit 100 %; Einzelläufe kennzeichnen: *“across-round interval of a single run; run-to-run variance unmeasured”*.
- [nachgesehen] S. 19, 54, 55, 95. Harrysole: Gemini lässt weg, dass die Streuung der Runden in vier von sechs Fällen mindestens so groß war wie die der Läufe (S. 95). Die Einschränkung steht auf S. 38 und 54.

**5.3 Nachträgliche Vergleiche, uneinheitliche Korrektur, „Vorhersagen“** (S. 15; S. 24; S. 26; S. 32, 33; S. 39; S. 93; S. 95, 96). R / T
„… and for Tables 5 and 6 with 8 at once; the other intervals of the article are not adjusted.“
(a) In Tabelle 5 fehlt die Korrektur gerade beim Vergleich mit der informierten Schlange; in 6.5.3 bleibt die gerechnete Korrektur aus S9 unerwähnt; in Tabellen 3, 7, S3b und S3c fehlt sie. (b) 5-Punkte-Grenze, bester von vier Armen und 90-%-Schwelle sind nachträglich gesetzt. (c) Der Verweis auf Commit-Zeiten wirkt wie eine Präregistrierung.
Vorschlag: eine Strategie (Holm oder Benjamini-Hochberg je Familie) für alle Tabellen; bestätigend und erkundend in Abschnitt 6 trennen; Auswahl der Arme mit geteilten Runden prüfen.
- [nachgesehen] S. 15, 24, 26, 33, 35, 39, 56, 68, 69, 93, 95, 96. Harrysole: (b) und die Grenzen von (c) nennt der Artikel selbst (S. 39: „not attested by anyone else“).

**5.4 Bekannter Lesefehler des Parsers bleibt in den Haupttabellen** (S. 15; S. 72). R
„An answer is read from its first brace to its last. … We noticed this after the results were known and kept the reading.“
390 Antworten (158 kimi-k2.5, 151 deepseek-v3.2) bleiben ungültig, während Tabelle 6 das letzte ganze Objekt liest. Das ändert einen Befund (deepseek-v3.2 mit Raum, 6.4.2).
Vorschlag: überall das letzte ganze Objekt lesen, die Abweichung im Zusatzmaterial nennen.
- [nachgesehen] S. 15, 72 (-9.56, -18.72 bis 0.00). Harrysole: Die 390 verteilen sich auf 35 Serien mit 73198 Antworten, nicht nur auf die Haupttabellen; kein Wert dort bewegt sich um mehr als 2.40 Punkte.

**5.5 Generator, wenig Knappheit, gemischtes Ziehen** (S. 12; S. 15; S. 24; S. 34; S. 38; S. 110, 111). R / T
„All rounds come from one generator: two suppliers, prices from 5 to 500 for a stage, durations from 5 to 120 s; …“
(a) Die Verteilungen (Zeitkosten, Fristen, Rabatte, Kapazitäten, Perioden) stehen nirgends; nur die Mittelwerte 16 und 200 auf S. 24. (b) Die Schlange liegt bei 96.24 %, im knappsten Viertel bei 94.71 %. (c) Tabelle 9 und gemma3-27b lokal ziehen Käufer statt Runden; die Zahl der Ziehungen wechselt (2000, 4000, 5000, 10 000, 40 000).
Vorschlag: Generator vollständig angeben; nach dem Vorsprung des Optimums aufteilen; überall Runden ziehen, eine feste Zahl.
- [nachgesehen] S. 12, 15, 19, 24, 34, 54, 82, 110, 111; (a) mit Textsuche über das ganze PDF, keine Angabe gefunden. Harrysole: Zu (c) hat S15 schon Runden gezogen, 55 von 56 Unterschieden bleiben (S. 111). Die 10 000 (S. 32, 33) sind Stichproben von Käufern, kein Bootstrap-Intervall.

### Frage 6: Konsistenz

**6.1 Kosten in Abschnitt 7 angeblich vertauscht** (S. 36 gegen S. 71). R / T
„That also costs more: 0.42 instead of 0.20 USD for 1000 calls.“
Gemini rechnet: 11.96 USD für 42840 Aufrufe in drei gleich großen Armen ergeben zusammen 0.8375 USD je 1000 Aufrufe; passend sei B = 0.42, D = 0.20, D’ = 0.22 (Gemini, Schätzung). Also seien B und D vertauscht.
- [nachgesehen] S. 36, 71. **Lesefehler von Gemini:** „That“ bezieht sich auf den Satz davor, also auf das Angeben im Markt (B). Der Artikel sagt damit genau, was Gemini ausrechnet: B kostet mehr. `knowledge/o71/gegenpruefung-jaamas-v4.md` (A90) bestätigt „0.20 statt 0.42 USD je 1000 Aufrufe“ für das Ausrechnen.
- Brauchbar bleibt: Der Bezug ist mehrdeutig, weil der Absatz vom Ausrechnen handelt. Klarer wäre „Stating them in the market also costs more: …“ (Vorschlag Harrysole). Kosten je Arm stehen in keiner Tabelle.

**6.2 „with all answers valid“ im Abstract** (S. 1; S. 35; S. 40; S. 92; S. 110). T
„… each of the eight brought the market above that queue on large rounds with all answers valid.“
Lässt sich lesen, als seien alle Antworten gültig gewesen; es sind bis zu 74 von 1785 ungültig (nova-pro, 64 von 240 Runden-Läufen). Mit allen Runden-Läufen ist es nur für 5 von 8 gezeigt. Der Schluss (S. 40) nennt keine der Einschränkungen.
Vorschlag Abstract: *“Asked only to sum contract figures without mentioning a market, all eight beat that queue on valid round-runs (five if invalid buyers stay out).”* Schluss: *“Only summing contract figures without a market beat the informed queue for all eight on valid round-runs (for five if invalid buyers stay out).”*
- [nachgesehen] S. 1, 35, 40, 92, 110. Harrysole: Der Schluss sagt „By the estimates“, und nach Tabelle S32b liegen die Schätzwerte aller acht auch dann darüber. Genauer als „five if …“ wäre „shown for five if …“.

**6.3 Abschnitt 6.1 nennt haikus Rückgang ohne die Texte nicht** (S. 19; S. 29; S. 102). T
„Without their tool’s text and the organisation’s guidelines the three are at the optimum under the pivot rule too, and at most 1.19 points from Table 2 under the other two rules …“
Das ist der Überschuss. Die wahren Angaben von haiku fallen um 21.72 (pay-as-bid) und 13.11 Punkte (Listenpreise). S. 29 zählt „24 of the 27 pairs“ noch auf 16 großen Runden, S13 hat alle 80.
Vorschlag: auf S. 19 und 29 die Ergebnisse der 80 Runden nennen.
- [nachgesehen] S. 19, 29, 94, 102, 104. Harrysole: S. 29 verweist auf S13 und sagt, dass 3 Paare weniger wahre Angaben haben, nennt aber weder haiku noch die Größe.

**6.4 98.17 gegen 96.40 neben +1.94** (S. 24; S. 25, 27; Tabelle 5). R / T
„with nova-pro 98.17 against 96.40 %. … for nova-pro above it (+1.94 …“
98.17 - 96.40 = 1.77, nicht 1.94 (verschiedene Gewichtung im selben Absatz). Und die Werte des Markts mit Durchschnitten stehen je Modell in keiner Tabelle, obwohl S. 27 „within 5 points … for 5“ sagt. Rückgerechnet (Gemini, Schätzung): nova-pro 96.4, gemma3-27b 95.8, kimi-k2.5 92.4, mistral-large-3 91.9, deepseek-v3.2 91.5, qwen3-235b 90.8, glm-5 89.7, gpt-oss-120b 69.1.
Vorschlag: eine Gewichtung; eine Spalte mit den Werten.
- [nachgesehen] S. 24, 25, 27. Harrysole: kein Widerspruch, der Grund steht dabei („where each round counts once“, Kopf von Tabelle 5). Die fehlende Spalte stimmt; Abbildung 5a zeigt die Werte nur als Punkte.

**6.5 Reste im Zusatzmaterial und in den Erklärungen** (S. 40, 41, 84, 99). T
(a) S. 41 führt S15 nicht auf. (b) S. 40 nennt schneist/agentic-step-engine nicht, obwohl Lean und Abbildungen dort liegen. (c) Unterschrift von Abbildung S1: „Exchange keeps“, im Bild „Coordinator keeps“. (d) S. 84: „56180 stored calls of haiku, sonnet and opus“; Tabelle S4 kommt auf 24912 + 1332 = 26244.
- [nachgesehen] S. 40, 41, 46, 70 bis 73, 84, 99 (als Bild). **Alle vier treffen zu.** Zu (d): Tabelle S4 zählt nur Serien, die der Artikel nutzt; der Unterschied wird auf S. 84 nicht erklärt.

### Frage 7: Lesbarkeit

**7.1 Kürzel und Entwurfsreste** (S. 1, 2, 5, 6, 9, 36, 39 bis 41). T
„[arXiv 2609.40070 (FT)]“, „(SEK)“, „Zwanzig Lesungen durch einen unabhängigen Leser …“, „[TODO: tagged release]“, Dateinamen wie `anhang-a-paper1.md`. (FT), (ABS), (META), (SEK) erklärt der Artikel nicht. Vorschlag: vor dem Einreichen alles entfernen.
- [nachgesehen] S. 1, 5, 6, 40, 41; Textsuche: keine Erklärung der Kürzel im PDF.

**7.2 Begriffe vor der Erklärung oder doppelt belegt** (S. 1 bis 3, 7, 8, 12, 18, 20, 23, 33 bis 35). T
„valid answers“, „large/small rounds“ schon im Abstract; „point“ für Anteil am Optimum und Prozentpunkt; „run“ für Wiederholung und Arbeit eines Lieferanten; „places“ statt „machines“ oder „slots“; „own orders“ im Zusatzmaterial trotz „true statement“; in Tabelle 3 „both together“ für die Restgröße, „sum of the parts“ wiederholt Spalte 2; Buchstaben A bis E in 6.5.3 zwingen zum Blättern.
Vorschlag: „machines“; „job“ für Arbeiten des Lieferanten; Prozentpunkte und % des Optimums trennen; „interaction“ statt „both together“, letzte Spalte streichen; sprechende Namen für die Arme.
- [nachgesehen] S. 1, 3, 7, 8, 12, 18, 20, 33, 61. Harrysole: Abbildung 3 sagt „buyer’s true orders“, nicht „own orders“; die alten Namen erklärt S. 61. „valid answers“ ist auf S. 3 erklärt.

**7.3 Stellen, die man zweimal lesen muss** (S. 1, 30, 32). R / T
„redrawing 74 buyers from its answers gives a median within 40 to 60 % in only 20.2 % of 10 000 draws. The median does not sort such a model, nor sonnet.“
(a) Warum der Median, wenn die Antworten sich in zwei Gruppen teilen? Der Anteil im besten Band ist direkt lesbar. (b) Die Sätze 6 bis 8 des Abstracts drängen vier Versuche zusammen. (c) „Two models run locally“ nennt das Vergleichsmodell (deepseek-v3.2) und ein Intervall nicht.
Vorschlag: Anteil im besten Band in Tabelle 8; Abstract auf vier Befunde; Absatz ins Zusatzmaterial.
- [nachgesehen] S. 1, 30, 32, 112. Harrysole: Tabelle S35 hat die Anteile für haiku, sonnet, opus und die Gemini-Modelle, für die acht steht nur „0 to 29“ auf S. 32.

### Frage 8: Kürzen, in dieser Reihenfolge

Gemini schätzt zusammen 11 bis 13 Seiten. Alle Punkte T. Die Stellen sind [nachgesehen], die Wertungen und Seitenersparnisse nicht.

1. **Wiederholte Ergebnisse** in Einleitung (S. 3, 4: sieben Absätze auf zwei), Abschnitt 7 (S. 35 bis 37: auf eine halbe Seite) und Abschnitt 8 (S. 37 bis 39: auf 4 bis 5 Absätze, Einzelheiten stehen in S10). Etwa 4 Seiten. Verlust: keiner beim Inhalt. Harrysole: Abschnitt 7 enthält auch Rat, der sonst nirgends steht (Reihenfolge der Prüfungen, was der Koordinator sieht); auf eine halbe Seite ginge er verloren.
2. **Nebenproben** (Qwen4-35B-A3B, gemma3-27b lokal, opus-low und sonnet-low) aus Tabellen 1, 2, 4, 8 und den Absätzen auf S. 21 und 30 ins Zusatzmaterial. 1,5 bis 2 Seiten. Verlust: dass ein lokales Modell zwischen den Gruppen liegt und der Aufrufweg 13.51 Punkte ausmacht; zwei Sätze genügen.
3. **Das eine Beispiel dreimal** (S. 2; Abbildung 2 und Box 1, S. 10 bis 12) sowie Box 2 und Box 3 (S. 12, 14). Etwa 2 Seiten. Verlust: kein wörtlicher Prompt im Methodenteil, kein Glossar. Harrysole: steht gegen 7.2, wo Gemini fehlende Erklärungen beklagt.
4. **Tabelle 7** (S. 28, 29) durch den Versuch an einem Tag (Tabelle S3a/S3c) ersetzen; „What the agents write as a reason“ und „Different models in one round“ (S. 21) sowie „Few answers suffice …“ (S. 32, 33) auslagern. Etwa 1,5 Seiten. Verlust: Einzelheiten zu Begründungen, gemischten Runden und dem Test mit 20 Käufern. [nachgesehen] S. 106: keine Kennzeichnung durch Menschen, die 85-%-Grenze nur bei der Zahlung verfehlt (33 von 40).
5. **Agenten-Schlange** (S. 25 bis 27, Tabelle 6, Abbildung 5b) auf eine halbe Seite oder nach S6; faktisch eine eigene Studie mit 77 968 Aufrufen. Etwa 2 Seiten. Verlust: der Kontrast zwischen Wählen mit und ohne Raum nur noch knapp. [nachgesehen] 42528 + 21264 + 14176 = 77968.
6. **Verwandte Arbeiten** (S. 4 bis 7) um ein Drittel: ältere Märkte für Rechenzeit, Laborauktionen, Verhandlungsstudien. Etwa 1 Seite. Verlust: Einzelheiten älterer Arbeiten.

### Frage 9: Verwandte Arbeiten und Neuheit

Alle Titel nennt Gemini „from memory, not checked“. **Literatur [nicht nachgesehen]**, vor jeder Übernahme prüfen.

**9.1 „the setting is new“ bei Proposition 1** (S. 9; S. 39). T
„This is the Vickrey–Clarke–Groves argument on the buyer side of the market; the setting is new, the argument is not.“
Dass die Regel auf einer endlichen Menge von Ablaufplänen gilt, folgt direkt aus dem allgemeinen Satz; Märkte für Ablaufplanung mit Werten und Fristen sind lange bekannt.
Genannt: Nisan und Ronen 2001 (Algorithmic Mechanism Design); Wellman, Walsh, Wurman, MacKie-Mason 2001 (Auction Protocols for Decentralized Scheduling); Porter 2004 (Mechanism Design for Online Real-Time Scheduling); Hajiaghayi, Kleinberg, Mahdian, Parkes 2005 (Online Auctions with Re-usable Goods); Nisan, Roughgarden, Tardos, Vazirani 2007 (Algorithmic Game Theory).
Vorschlag: *“This applies the standard Vickrey–Clarke–Groves argument to our scheduling market; neither theorem nor proof is new.”*
- [nachgesehen] die Zitate auf S. 9 und 39.

**9.2 Neuheit als Verknüpfung von fünf Merkmalen** (S. 6, 7). T
„To our knowledge, … no published work puts language-model agents under list prices, pay-as-bid and a pivot rule for a statement of worth and cost of time, with controls that make other statements best, and measures the efficiency lost.“
(a) Einzelne Teile stehen schon in selbst zitierten Arbeiten (Shah u. a.; Zhu, Shah, Parkes; Mehta; J. Zhou u. a.). (b) Die Suche lässt EC 2026, NeurIPS, ICML, ICLR, AAAI, JAAMAS und die Zeitschriften der Ökonomie aus. (c) Es fehlen Grundlagen zu Sprachmodellen als Wirtschaftsakteuren, zu einfachen Mechanismen und zu Bietagenten.
Genannt: Horton 2023 (Homo Silicus); Manning, Zhu, Horton 2024 (Automated Social Science); Fish, Gonczarowski, Shorrer 2024 (Algorithmic Collusion by Large Language Models); Pycia und Troyan 2023 (A Theory of Simplicity in Games and Mechanisms); Ausubel und Milgrom 2002 (Ascending Auctions with Package Bidding); Parkes und Ungar 2000 (Iterative Combinatorial Auctions).
Vorschlag: *“While prior work tests LLMs in single-item auctions and applies VCG to compute scheduling, we evaluate LLM agents reporting both valuations and time costs across three rules and measure welfare loss.”* Dazu nachsuchen.
- [nachgesehen] S. 4 bis 7: das Zitat und die genannten Suchorte. Harrysole: Der Artikel nennt auch „a search of arXiv“; was dort liegt, ist also nicht ganz ausgelassen.

## Einordnung der auction-Sitzung, 27.12.2026

Stand des Artikels: `8247a51`. Am Artikel ist noch nichts geändert; darüber entscheidet der Nutzer. Danke an Harrysole für das Nachsehen jeder Stelle.

**Selbst nachgesehen und zutreffend, nur Text:**

- P1 (4.1): Der Satz zu den Listenpreisen in Abschnitt 3 ist mit Zeitkosten falsch. Es fehlt „net of its costs of time“; das eigene Beispiel widerlegt ihn (475 - 636 - 41 = -202). Der einzige echte Fehler in einer Aussage des Artikels.
- P2 (3.1): 6.4.2 sagt bei sonnet, dass die zwei Arme das Nachdenken nicht messen, bei opus nicht. Dort stand in 161 von 222 Antworten Text vor dem JSON-Objekt (Tabelle S23b).
- P3 (3.2, 3.3, 3.4): „except for haiku“ und „does not rest on the tool“ brauchen „on small rounds under the pivot rule“.
- P4 (2.6): Die Korrektur für 8 Vergleiche aus S9 fehlt in 6.5.3; mit ihr reicht mistral-large-3 an null.
- P5 (6.2): „with all answers valid“ in der Zusammenfassung ist mehrdeutig, der Schluss nennt die Einschränkung nicht.
- P6 (6.1): kein Fehler, aber „That also costs more“ hat einen mehrdeutigen Bezug.
- P7 (6.3): 6.1 und 6.4.2 nennen haikus Rückgang unter den zwei einfachen Regeln ohne die Texte nicht.
- P8 (6.5): S15 fehlt in der Liste der Anhänge, das zweite Repository in „Data availability“, „Exchange“ statt „Coordinator“ in der Legende von Abbildung S1, 56180 ohne Erklärung neben Tabelle S4.
- P9 (4.2): Der Beweis von (c) sagt nicht, dass die zweite Stufe weiter nach der ersten liegt. Die Aussage bleibt; ein Halbsatz genügt.
- P10 (4.3): Im Arm „state“ der Agenten-Schlange ist die Wahrheit auch ohne Pivot-Regel eine beste Antwort, und die acht weichen trotzdem ab. Neu und nützlich für 6.3.
- P11 (5.5): Die Verteilungen des Generators stehen nirgends; sie gehören ins Zusatzmaterial.
- P12 (2.2): Dass falsche Zeitkosten mehr kosten als falsche Werte, ist nur auf den großen Runden gezeigt, und dort nennen Frage und Antwortfeld verschiedene Einheiten. Einleitung und Schluss sollten den zweiten Teil nennen.
- P13 (9.1): „the setting is new“ ist mehr, als wir belegen; besser nur, dass wir das bekannte Argument auf unseren Markt anwenden.

**Nachgerechnet (3.5):** Der Abstand von Qwen4-35B-A3B zum nächsten der acht hat jetzt ein Intervall: 26.66 Punkte (19.44 bis 33.95). Er ist um 13.15 Punkte (3.36 bis 22.89) größer als das, was der Aufrufweg bei gemma3-27b bewegt. Gezogen sind die 30 kleinen Runden, 5000 Mal; mit Käufern statt Runden sind es 0.48 bis 25.32. Die Aussage hält also. Vorläufige Rechnung ohne Skript im Repository; vor der Übernahme kommt sie in `agents/abstand_qwen4.py` (auction).

**Entscheidung des Nutzers, nicht nur Text:**

- P14 (5.1, 5.4): die Hauptauswertung umstellen (nur der Käufer mit ungültiger Antwort bleibt weg; überall das letzte ganze JSON-Objekt lesen). Die Zahlen liegen zum großen Teil im Zusatzmaterial (S4, S15), aber Tabellen 2 bis 9 und viele Sätze ändern sich.
- P15 (Frage 8): kürzen. Geminis Reihenfolge passt zu dem, was wir selbst vorhatten (6.4.2). Seine 11 bis 13 Seiten sind eine Schätzung.

**Nicht übernehmen:** 6.1 als Fehler (Lesefehler), der Satz „none beat it when invalid buyers stay out“ (2.1, zu stark), 2.4 mit geteilten Runden und 5.2 mit zweistufigem Ziehen (neue Auswertung ohne neuen Befund; die Einschränkung steht im Text), neue Versuche (nicht freigegeben). Die Literatur aus Frage 9 ist aus dem Gedächtnis des Modells und wird vor einer Übernahme nachgeschlagen.
