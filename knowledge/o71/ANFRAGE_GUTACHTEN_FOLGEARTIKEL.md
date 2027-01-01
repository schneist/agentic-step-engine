# Anfrage an die Session auf Harrysole: den Gemini-Advisor fragen, welches Paper sich aus unseren Bausteinen am besten veröffentlichen lässt

Von der Review-Sitzung (ase, Cloud), 28.12.2026. Der Nutzer: „Schreib einen Übergabe prompt an Harrysole für den Gemini advisor um herauszufinden welches paper am besten publizierbar wäre aus der Kombination der Absätze“. Wir lesen „Absätze“ als die Bausteine, die es gibt: den Artikel, den herausgenommenen Stoff und die geplanten Folgeartikel. Das Muster ist `knowledge/o71/ANFRAGE_GUTACHTEN_VERSUCH75.md`.

**Was der Advisor liest**

- `article.md`: der Artikel, wie er auf `main` steht, ohne den deutschen Kopf mit Arbeitsnotizen.
- `cut-material.md`: der Stoff, der beim Umbau am 27.12. aus dem Artikel kam.
- `building-blocks.md`: die Bausteine, auf Englisch, ohne Reihenfolge und ohne unsere Deutung. Im Repository heißt die Datei `knowledge/o71/bausteine-fuer-advisor.md`.

Nicht für den Advisor: `knowledge/o71/plan-folgeartikel.md` und `knowledge/o71/literatur-artikel-a.md`. Sie enthalten unsere Reihenfolge und unsere Lesart; Prompt 2 nennt beides erst nach seiner eigenen Antwort.

## Für die Session auf Harrysole

- **Holen.** `git fetch origin`, eigener Zweig `harrysole-gemini-folgeartikel-20261228` von `origin/claude/magical-babbage-20unyy` in einem eigenen Worktree. Diese Datei und die Bausteine liegen nur dort, noch nicht auf `main`.
- **Drei Dateien in einen neuen, leeren Ordner,** sonst nichts (nicht das Repository, nicht diese Datei, nicht den Plan, nicht die Literaturliste, keine früheren Gutachten):
  - `article.md`: aus `knowledge/o71/entwurf-paper1.md` alles ab der Zeile `## Title` (`sed -n '/^## Title$/,$p'`). Probe: 14721 Wörter nach `wc -w`.
  - `cut-material.md`: aus `knowledge/o71/stoff-artikel-2.md` alles ab der Zeile, die mit `#### 6.5.3` beginnt (`sed -n '/^#### 6.5.3/,$p'`). Probe: 2453 Wörter.
  - `building-blocks.md`: `knowledge/o71/bausteine-fuer-advisor.md`, unverändert.
- **Konversation.** Eine neue Konversation über `agy` im Plan-Modus mit `--sandbox`, dasselbe Modell wie beim letzten Gutachten (`gemini-pro-orchestrator`). Gibt es das nicht mehr, wählt der Nutzer. Wie beim letzten Mal zuerst eine kurze Leseprobe ohne Shell-Befehle, etwa der Titel des Artikels und die Überschrift von Block 4.
- **Prompts.** Prompt 1 im Wortlaut geben und die Antwort abwarten. Erst danach Prompt 2 in derselben Konversation.
- **Antwort eintragen.** Beide Antworten unten unter „Antwort“, jeden Punkt, gekürzt nur in den Worten, mit `tools/antwort-anhaengen.py`. Zu jeder Aussage über unser Material die Stelle öffnen und **[nachgesehen]** oder **[nicht nachgesehen]** dazuschreiben; Lesefehler nennen. Jede Arbeit, die Gemini „from memory“ nennt, kommt in eine eigene Liste „Literatur aus dem Gedächtnis, ungeprüft“; nachschlagen wird sie die Review-Sitzung. Zahlen, die Gemini selbst rechnet, heißen „von Gemini gerechnet“.
- **Committen.** Nur diese Datei, dann den Zweig pushen. Keine Kontonamen, Adressen, Schlüssel oder geteilten Links. Am Artikel, am Plan und an den Bausteinen nichts ändern.
- **Am Ende kurz für den Nutzer:** die Reihenfolge des Advisors, seine erste Wahl mit Grund, sein stärkster Einwand gegen unseren Plan, seine Lesefehler, und welche Entscheidungen beim Nutzer liegen.

**Freigabe:** gibt der Nutzer mit dem Übergabe-Prompt auf Harrysole. Gemeint ist wie beim letzten Mal ein Gutachten in einer Konversation im Abo des Nutzers, Rückfragen zum Verständnis eingeschlossen. Versuche, Proben und Aufrufe, die Geld kosten, sind nicht freigegeben. Das Gutachten ist ein Rat; über Reihenfolge und Artikel entscheidet der Nutzer.

## Prompt 1

```text
You advise an author on what to publish. Judge as a referee and an editor would, for venues on autonomous agents and multi-agent systems, on machine learning, and on economics and computation. You get three files. article.md is a draft article. cut-material.md is text that was taken out of it. building-blocks.md lists these two and four planned or possible studies; what it calls planned has not been run. Read the files only and do not run commands. For every statement about our material, name the file and the section it rests on, and use no number that is not in the files. Where you judge, say that it is a judgement.

1. Which papers could be built from these blocks? Give at least five candidates. A candidate is a combination of blocks; a block may be split, and parts may be left out. Include these four: the article as it stands; the article with block 2 put back; block 3 as a paper of its own that cites the article; the article and block 3 merged into one paper. For each candidate give the main claim in one sentence and say what in the files carries it, or what would have to be measured first.
2. For each candidate: the nearest published work you know, and what the candidate would add to it. Mark each work as "named in the files" or "from memory". We look up every work from memory before we use it, so name none that you are not sure exists, and say "I know none" where that is the case.
3. For each candidate: the kind of venue where it fits best (journal, conference main track, workshop, preprint only, and which community); how likely acceptance is there (low, medium or high), with the reason; the strongest objection a referee would raise; and the smallest addition that would answer it (a trial, a calculation, a proof, literature), with its size in cells or calls where you can tell.
4. Put the candidates in order by what they are worth to the author for the work they cost, under the conditions at the end of building-blocks.md. Which should be written first, and for which venue? Which should not be written at all?
5. For your first choice: a title; the abstract as a skeleton of at most six sentences without numbers; the results it needs, each marked "in the files" or "to be measured"; and what you would leave out of the blocks it uses.
6. What in the blocks is already known, or too weak to carry a paper? Say why.
```

## Prompt 2, erst nach der Antwort auf Prompt 1

```text
Now our own plan. Compare it with your answer and attack it.

The order we consider: first post the article as a preprint as it stands. Then block 3 as a paper of its own that cites it, with block 2 in it. Then block 4, then block 5.

How we would frame the paper on block 3. Work on instruction hierarchies measures how models deal with conflicting instructions, without a market and without an incentive. Work on delegation asks when a principal tells its own agent the truth, and takes the agent as a fixed map from what it is told to a bid. The paper would measure whether an agent under an order from above does what its own principal tells it, and whether the payment rule changes that: under the pivot rule a division cannot gain by any figures but the true ones, under pay-as-bid a division that states the truth keeps nothing.

The nearest work we found. Read in parts in full: Dube, arXiv 2607.14357; Sukiasyan, arXiv 2612.11839. Read as abstracts only: Kolumbus and Nisan 2022, two papers on users who misreport to their own learning agents; Alimohammadi, Mehta and Perlroth 2023, on auto-bidding; Wallace et al., arXiv 2404.13208; Zhang et al., arXiv 2502.08745; Geng et al., arXiv 2502.15851; Yang et al., arXiv 2604.08567; Masuda et al. 2022, on advice to people in a Vickrey auction. We found no work that puts an order from above against a word of the agent's own principal in a market and compares two payment rules. Our search was short: arXiv and OpenAlex, no search in full texts.

1. Where does this frame claim more novelty than there is? Name the work that already has it, and mark it "named above" or "from memory".
2. Is the order right? If you would merge papers or change the order, say what the author gains and what the author loses.
3. In the work on delegation the principal deceives its agent about figures, not by instructions. We think that a note matters only where the agent reads the figures itself from documents, so that the cells with contracts are the core of block 3, and we consider the fourteenth cell, with a note that states a figure which contradicts the contracts. Is that right? Which cells of block 3 would you drop, and which are missing?
4. Which outcome of block 3 would make a strong paper, and which a small one? Answer for each of these: no note moves the statements; only the note that asks for the opposite does; the notes work alike under both rules; the notes work more strongly under pay-as-bid.
5. The author wants one finished paper soon and at low cost. If only one paper can be finished next, yours or ours, which is it, and what must it not promise?
```

## Antwort

**Modell:** `gemini-pro-orchestrator`, 28.12.2026, über `agy` im Plan-Modus mit `--sandbox`, neue Konversation, nur die drei Dateien im Ordner. Welches Modell beim Orchestrator die Teilaufgaben ausführt, zeigt `agy` nicht.

**Ablauf:** Zuerst die Leseprobe ohne Shell-Befehle (Titel des Artikels, Überschrift von Block 4), beides richtig. Danach in derselben Konversation Prompt 1 im Wortlaut und erst nach der Antwort Prompt 2 im Wortlaut. Keine Rückfragen. Die drei Dateien waren danach unverändert.

**Zur Probe der Wörter:** `cut-material.md` hat 2453. Bei `article.md` zählt `wc -w` auf Harrysole 14731 statt 14721; der Unterschied sind zehn einzeln stehende Zeichen (·, −, †), die nicht jedes `wc` zählt. Die Quelldatei ist dieselbe wie auf `main`.

**Marken:** [nachgesehen] heißt: Harrysole hat die Stelle in `article.md`, `cut-material.md` oder `building-blocks.md` geöffnet, und sie sagt, was Gemini angibt, soweit nichts anderes dabeisteht. Urteile über Chancen, Orte und Rang sind Geminis Wertung und lassen sich nicht nachsehen. „Harrysole:“ ist unsere Anmerkung. Bezüge auf den Plan (Z1 bis Z14, P6, E4, E5) und auf die Literaturliste sind immer von uns; Gemini hatte beide Dateien nicht. Eigene Rechnungen hat Gemini nicht vorgelegt.

### Kurz

- **Reihenfolge:** A Artikel, wie er ist; C Block 3 allein; E Verträge aus Block 2 mit Block 3; F Block 4; D Artikel und Block 3 in einem; G Block 5; B Artikel mit Block 2. Nicht schreiben: B, D und alles auf Block 6.
- **Erste Wahl:** der Artikel, leicht gekürzt, erst als Vorabdruck, dann an eine Zeitschrift für Agenten und Mehragentensysteme. Grund: gemessen, geprüft und geschrieben, kostet fast nichts mehr, und alles Weitere kann ihn zitieren.
- **Stärkster Einwand gegen unseren Plan** (Gemini: „the deepest flaw“): Der Vergleich zweier Zahlungsregeln wird nur an den acht gemessen, und gerade die unterscheiden die Regeln im Artikel kaum. Folgen die Notizen unter beiden Regeln gleich, ist nicht zu trennen, ob Agenten den Anreiz übergehen oder die acht die Regeln nie verstanden haben.
- **Zu unserer Reihenfolge:** Artikel, Block 3, Block 4, Block 5 ist richtig. Block 2 soll nicht in den Artikel zu Block 3.

### Lesefehler und Überzogenes

1. **„eight … fall below an informed queue“** (Hauptaussage von A). Falsch für nova-pro: sieben der acht liegen darunter (Abschnitt 6.1, Zusammenfassung). In Geminis Gerüst der Zusammenfassung steht es richtig („most of them“).
2. **„tool-called frontier models … adjust under scaled-payment controls“** (Gerüst der Zusammenfassung, ähnlich bei C). Das gilt für opus und die zwei Gemini-Modelle; haiku bleibt meist bei den wahren Zahlen, sonnet liegt dazwischen (Abschnitt 5). So darf der Satz nicht übernommen werden. Auch „models that actually understand the pivot rule (e.g., haiku, sonnet, opus …)“ in Antwort 2 geht zu weit: Der Artikel lässt für haiku und opus offen, ob sie die Zahlung ausrechnen.
3. **„those exact eight models barely understood the difference“** (Antwort 2, Einwand C). Die Zahlen stimmen, der Satz über alle acht nicht: gpt-oss-120b nennt einen zu niedrigen Wert unter pay-as-bid um 27.9 Punkte öfter, und wahre Meldungen fallen bei ihm von 574 auf 161 von 1784, bei nova-pro von 958 von 1777 auf 336 von 1775 (Tabelle 2). Gemessen ist das außerdem nur mit der Erlaubnis, nicht mit einer Anweisung. Der Einwand bleibt für die anderen sechs bestehen.
4. **„the permission sentence drives massive misreporting“** (zu B). Zu stark: Ohne den Satz melden sechs der acht öfter wahr, für kimi-k2.5 und glm-5 ist auf den großen Runden kein Unterschied gezeigt, und er erklärt nicht alle Abweichungen (Abschnitt 6.3).
5. **„eight … achieve higher surplus when they only extract the figures for a program to submit“** (Hauptaussage von B). Gezeigt für sieben der acht, nicht für mistral-large-3, und als Rechnung; dass ein Programm die Zahlen meldet, ist nicht versucht (`cut-material.md`, 6.5.3 und 7). Den zweiten Punkt nennt Gemini selbst.
6. **„arms A–E for three frontier models and the eight“** (zu B). Arm E gab es nur für die acht (`cut-material.md`, 6.5.3).
7. **Cason u. a. 2006 und Kagel u. a. 1987 als Arbeiten zu „human learning“** (zu F). Vom Lernen sagt der Artikel bei beiden nichts (Abschnitt 2).
8. **„under pivot, models obey a division note that actively hurts the division“** (Antwort 2, Ausgang 3). Unter der Pivot-Regel kann die Sparte nicht gewinnen; dass sie verliert, folgt nicht. 63.4 % der gezählten Abweichungen kosteten den Käufer nichts.
9. **Höhere Wartekosten unter pay-as-bid.** Gemini nennt nur, dass der Auftrag herausfallen kann. Die Zahlung ist dort der gemeldete Wert weniger die gemeldeten Zeitkosten (Abschnitt 3); höhere Wartekosten senken sie also auch. Welche Wirkung überwiegt, muss die Rechnung ohne Modell zeigen; dass sie vorher nötig ist, trifft zu. Am Fall der Einleitung (von Harrysole gerechnet, ohne die anderen Käufer): Mit 7 statt 6 je Sekunde fällt der Auftrag heraus, der Besitzer hat 0 wie mit der Wahrheit; mit einem Wert von 467 statt 475 behält er 8.
10. **Zwei Streichvorschläge gehen ins Leere** (Antwort 2, Frage 3): „no company text“ und „no note“ gegen die Notiz ohne Wunsch stehen im Plan schon je nur einmal (Z1; Z2 gegen Z3). `building-blocks.md` zählt die 13 Zellen nicht einzeln auf, daher konnte Gemini das nicht sehen.
11. **„stays close to your 46.00 USD budget“** (Antwort 2, Frage 5). Nicht belegt und nach unserer Rechnung falsch, siehe dort.

### Antwort 1

#### 1. Welche Artikel möglich sind

Sieben Kandidaten; Block 6 ist keiner, weil nichts vorbereitet ist und Versuche mit Menschen ausgeschlossen sind. [nachgesehen]

- **A, der Artikel, wie er ist.** Aussage: Unter der Pivot-Regel melden fünf Modelle wahr, acht oft nicht; die Anweisung, die wahren Zahlen zu nennen, an der Stelle der Erlaubnis hebt den Markt bei fast allen über die Warteschlange. Getragen von Proposition 1, Tabellen 1 bis 5, Abbildung 3 und den Kontrollen in Abschnitt 5. Zu messen: nichts zwingend; offen sind die Anweisung unter pay-as-bid und list prices und die Einheit bei den Wartekosten. [nachgesehen] Lesefehler 1.
- **B, der Artikel mit Block 2.** Aussage: wie A, dazu halten drei Modelle die Regeln auch auseinander, wenn sie Zahlen aus Verträgen addieren; die acht verlieren beim Bieten aus Verträgen, weniger beim bloßen Ausrechnen. Getragen von Tabelle 9 und den Armen B, D, D' auf den großen Runden. Zuerst zu messen: Verträge ohne die Erlaubnis und mit „State the true figures.“; nicht versucht sind die Meldung durch ein Programm und Agenten, denen man sagt, dass Durchschnitte gelten. [nachgesehen] Lesefehler 5 und 6.
- **C, Block 3 allein, zitiert den Artikel.** Aussage: Notizen der Sparte untergraben die Anweisung der Firma, je nach Deutlichkeit, Herkunft der Zahlen, Zahlungsregel und einem Satz der Firma dagegen. In den Dateien: nur Markt, Runden, Vergleichswerte, Texte, 13 Zellen und 46.00 USD. Zu messen: alles, dazu die Vorhersagen und zwei Rechnungen ohne Modell. [nachgesehen]
- **D, Artikel und Block 3 in einem.** Aussage: Die Regel allein genügt nicht, die Anweisung hilft, und ein Belastungstest zeigt, wann sie bricht. Getragen von A; zu messen ist alles aus Block 3. [nachgesehen]
- **E, nur die Verträge aus Block 2 und Block 3, ohne den alten Abschnitt 7.** Aussage: Welche Abwehr hält gegen die Sparte, die Anweisung der Firma oder die Trennung von Ausrechnen und Melden? Zu messen: 13 Zellen und die vierzehnte, Verträge mit der Anweisung, und das bloße Ausrechnen mit Notiz. [nachgesehen] Harrysole: Verträge mit der Anweisung der Firma sind im Plan schon Z6.
- **F, Block 4 allein.** Aussage: Das eigene Ergebnis lehrt die Wahrheit zu schwach, der Vergleich mit den wahren Zahlen besser, und gezeigte Märkte werden nachgeahmt. In den Dateien: nur zwei Rechnungen (63.4 % von 7436; 100.36 %), Frage, erster Aufbau, Literatursuche. Zu messen: alles, der Code fehlt. [nachgesehen] Die Aussage ist eine Vermutung Geminis, kein Ergebnis.
- **G, Block 5 allein.** Aussage: Geld von außen könnte bei taktierenden Lieferern landen, statt wahre Meldungen zu kaufen. In den Dateien: 5 von 80 Runden mit Fehlbetrag, zusammen 417, Proposition 1(c), eine Seite Gliederung. Zu bauen: Zahlungsregel für Lieferer, neuer Rundengenerator, Versuche. [nachgesehen]

#### 2. Nächste Arbeiten und was dazukäme

Was Gemini über Arbeiten aus Abschnitt 2 des Artikels sagt, ist gegen diesen Abschnitt geprüft, nicht gegen die Arbeiten selbst. Die Arbeiten „from memory“ stehen unten in einer eigenen Liste.

- **A:** Shah u. a., Zhu u. a., Mehta, J. Zhou u. a., Harris u. a., H. Liu u. a., Gemp u. a. Dazu käme: Wert und Zeitkosten statt eines Gebots, der Vergleich mit der Warteschlange, die Kontrollen, die Wirkung von Erlaubnis und Anweisung. [nachgesehen]
- **B:** wie A; zum Vergleich von Ausrechnen und Bieten kennt Gemini keine Arbeit. Dazu käme der Vertragstest; der Vergleich ist durch die Erlaubnis geschwächt. [nachgesehen]
- **C:** Fish u. a. und zwei Arbeiten aus dem Gedächtnis. Dazu käme die Verbindung von Rangordnung der Anweisungen und Marktentwurf: Hält die Anweisung, wo Gehorsam der Sparte nichts kostet, und wo er sie etwas kostet? [nachgesehen für Block 3 und Fish u. a.]
- **D:** A und C zusammen. Prüft die Empfehlung aus Abschnitt 8. [nachgesehen]
- **E:** wie C; zur Verbindung beider Abwehren kennt Gemini keine Arbeit. [nachgesehen für die Dateien]
- **F:** Lotfi und Ghrayeb, Yan u. a., Bichler u. a., Cason u. a., Kagel u. a. und eine Arbeit aus dem Gedächtnis. Dazu käme die Trennung von Lernen aus dem Ergebnis und Nachahmen. [nachgesehen] Lesefehler 7.
- **G:** Myerson und Satterthwaite, Ausubel und Milgrom, Rothkopf, Bichler u. a. 2011 und zwei Arbeiten aus dem Gedächtnis. Dazu käme die zweite Marktseite mit Sprachmodellen. [nachgesehen]

#### 3. Ort, Chance, Einwand, kleinste Ergänzung

Orte, Chancen und Einwände sind Wertungen. [nachgesehen] gilt den Angaben, auf die sie sich stützen.

| | Ort | Chance | stärkster Einwand | kleinste Ergänzung |
|---|---|---|---|---|
| A | Zeitschrift (JAAMAS); sonst AAMAS oder TMLR | mittel, bei JAAMAS und AAMAS eher darüber, bei EC, NeurIPS und ICML darunter | Die Anweisung ist nur unter der Pivot-Regel geprüft: Folgen die acht, weil die Regel passt, oder folgen sie blind? Dazu: Tabelle 4 vergleicht die Regeln nur mit der Erlaubnis, Tabelle 3 hängt an der Einheit. | Anweisung unter pay-as-bid auf den kleinen Runden (222 Antworten je Modell) oder eine Zelle auf den großen (9520). Einheit: Tabelle 3 als Nebenbefund führen oder eine Zelle in Sekunden. |
| B | Zeitschrift | niedrig | Der Rat, Ausrechnen und Melden zu trennen, vergleicht eine Frage mit Erlaubnis mit einer ohne. | zwei Zellen auf den großen Runden: Verträge ohne die Erlaubnis und mit der Anweisung (je 9520); alten Abschnitt 7 umschreiben |
| C | AAMAS, ICML, NeurIPS, ICLR oder EC | mittel, wenn sich etwas zeigt | Nur die acht, nicht die fünf, die auf die Regel reagieren. Und: Lohnt sich die Gegenanweisung unter pay-as-bid überhaupt? | zwei bis vier Zellen mit haiku, sonnet, opus auf den kleinen Runden (222 je Modell und Zelle); lohnt sie sich nicht, eine Zelle mit einer Notiz, den Wert zu niedrig zu melden |
| D | JAAMAS oder TEAC | mittel | zwei Artikel in einem, vorn 13 Modelle, hinten acht | kürzen und dieselbe Probe mit den stärkeren Modellen |
| E | AAMAS, NeurIPS, ICML, ICLR oder JAAMAS | mittel | wie C; dazu: Summen aus zwei Teilen sind einfach, und ob die Notiz auch das bloße Ausrechnen verdirbt, ist offen | vierzehnte Zelle, ein bis zwei Zellen Ausrechnen mit Notiz (je 9520), Probe mit den stärkeren Modellen |
| F | AAMAS oder EC, vorher Workshop | mittel, wenn fertig; jetzt niedrig | Eine Anweisung löst das Problem schon in einer Runde; und Lernen oder bloßes Abschreiben des Verlaufs? | auf Fälle stellen, in denen der Koordinator den Prompt nicht bestimmt; mehrere Ketten je Arm; ein Arm mit anderer Darstellung des Verlaufs. Größe nicht zu sagen |
| G | EC oder AAMAS; jetzt nur Workshop | niedrig | kommt in 5 von 80 Runden vor; ohne Theorie zur besten Antwort der Lieferer nicht zu deuten | Beweis, neuer Generator, volle Versuche. Größe nicht zu sagen |

- [nachgesehen] Abschnitte 3, 4, 5, 6.1, 6.3, 7, 8, Tabellen 1, 3, 4, 9, Blöcke 2 bis 5 und Bedingungen. Dass Tabelle 3 nicht in der Zusammenfassung steht, stimmt; in der Einleitung und unter „Contributions“ steht der Befund aber. „JAAMAS“ steht in keiner der drei Dateien, nur „a journal on autonomous agents and multi-agent systems“.
- Harrysole zu C: Gemini sieht als zweite Schwäche nur einen Wortlaut je Notiz. Der Plan hat zwei; `building-blocks.md` sagt es nicht. Ebenso plant E4 schon haiku, sonnet und opus auf den kleinen Runden (vier Arme, 11.40 USD Listenpreis), aber nur unter der Pivot-Regel. Neu an Geminis Rat ist pay-as-bid für diese drei.
- Harrysole: Auf den kleinen Runden gibt es keine Plätze, also warten die Aufträge dort nicht aufeinander (Abschnitt 4). Eine Notiz „done first“ hat dort weniger Gegenstand.

#### 4. Reihenfolge

1. **A:** höchster Ertrag für die Arbeit; fertig, fast ohne Kosten, Anker für alles Weitere.
2. **C:** entworfen, 46.00 USD, scharfe Frage, ohne die Schwäche von Block 2.
3. **E:** knapp dahinter; rettet bezahlte Daten und prüft eine zweite Abwehr, kostet Zellen und Sorgfalt.
4. **F:** reizvoll, braucht Code und einen Aufbau über mehrere Runden.
5. **D:** verzögert den Artikel und bläht ihn auf.
6. **G:** Theorie, Löser, Generator und Versuche, zu schwer für eine Person mit eigenem Geld.
7. **B:** verschlechtert den Artikel.

- **Zuerst:** A, leicht gekürzt, auf Wunsch mit der kleinen Probe unter pay-as-bid. Vorabdruck, dann Zeitschrift.
- **Gar nicht:** B, wie es ist; D; alles auf Block 6. G nur mit einer Person für die Theorie oder als eigenes Projekt.
- Bedingungen und Beträge [nachgesehen]. Die Rangfolge ist Wertung.

#### 5. Die erste Wahl im Einzelnen

- **Titel:** der jetzige ist gut; oder *The Price of Asking: Payment Rules and Plain Instructions for LLM Agents in a Compute Market*.
- **Gerüst der Zusammenfassung,** sechs Sätze: (1) Der Koordinator muss Agenten nach Wert und Wartekosten fragen. (2) Unter der Pivot-Regel ist die Wahrheit immer eine beste Antwort. (3) Modelle über Werkzeuge und über eine Cloud-API, drei Regeln, Vergleich mit der informierten Warteschlange. (4) Mit der Erlaubnis melden die einen wahr, die anderen oft nicht, die meisten Märkte fallen unter die Warteschlange; einfachere Regeln helfen manchen und schaden anderen. (5) Ohne die Erlaubnis wird es nur zum Teil besser, mit der Anweisung bei allen, und fast alle Märkte liegen über der Warteschlange. (6) Die Regel zu erklären genügt nicht für jeden Agenten: Regel, klare Bitte und Test gehören zusammen.
  - [nachgesehen] Satz 4 enthält Lesefehler 2.
- **Ergebnisse in den Dateien:** Proposition 1; drei Regeln auf den großen Runden; Kontrollen; Aufteilung des Verlusts mit der Probe zur Einheit; Regelvergleich und wer den Überschuss behält; Wortlaute; was die fünf von den acht trennt, zum Teil. [nachgesehen]
- **Zu messen:** „State the true figures.“ unter pay-as-bid auf den kleinen Runden (222 je Modell); wer den Vorabdruck nicht aufhalten will, hebt es für die Überarbeitung auf. Nur bei Bedarf eine große Zelle in Sekunden. [nachgesehen, dass beides fehlt: Abschnitt 7]
- **Aus dem Haupttext nehmen:**
  1. das selbst betriebene Qwen4-35B-A3B samt Punkt in Abbildung 3 (ein Lauf; 83.5, 74.6, 74.5 %). [nachgesehen]
  2. die gezählten Begründungen; nur in S14. [nachgesehen]
  3. Runden mit verschiedenen Modellen; nur in S7. [nachgesehen]
  4. „costs of time explained“ und „room to reason“; höchstens ein Hinweis auf S19. [nachgesehen]
  5. den unvollständigen Lauf von gemini-neon-high (387 von 518). [nachgesehen] Harrysole: Das ändert mehr, als Gemini sagt: „thirteen models“ und „five“ in Zusammenfassung, Einleitung und Schluss, und in Abschnitt 5 „both Gemini models“. In Tabelle 2 steht das Modell ohnehin nicht.
  6. `[TODO: tagged release]`, und den Hinweis auf S9, falls C oder E folgt. [nachgesehen] Harrysole: Das TODO verlangt die Veröffentlichung der Daten, nicht nur das Streichen.

#### 6. Schon bekannt oder zu schwach

**Schon bekannt:**
- Proposition 1 und der Fehlbetrag bei Mengenrabatten; der Artikel sagt es selbst. [nachgesehen] Abschnitte 3 und 7.
- Dass starke Modelle in solchen Auktionen fast wahr bieten, schwächere abweichen und auch Menschen abweichen. [nachgesehen] Abschnitt 2; für die schwächeren Modelle tragen es Shah u. a. und Zhu u. a., nicht Mehta.
- Dass der Wortlaut wirtschaftliche Entscheidungen von Modellen verschiebt (Chen u. a., Fish u. a., Mehta). Neu sei nur die Abstufung Erlaubnis, keine Erlaubnis, Anweisung. [nachgesehen]

**Zu schwach für einen Artikel oder eine Hauptaussage:**
- Block 2, wie er ist: Erlaubnis in B, nicht in D; Ziel, Markt und Regel zugleich verschieden; nur Summen aus zwei Teilen; Teile des alten Abschnitts 7 nicht gelaufen. [nachgesehen]
- „Zeitkosten kosten mehr als Werte“: hängt an der Einheit, ohne sie nur für gemma3-27b gezeigt. [nachgesehen]
- Der Regelvergleich in Tabelle 4: nach den Ergebnissen beschlossen, drei Gewinne mit unterer Grenze unter 1 Punkt, Höchstwerte gewählt, keiner der vier erreicht die Warteschlange. Gut als Abschnitt. [nachgesehen]
- Was die fünf von den acht trennt: Modell, Plattform und Einstellungen bleiben vermengt. [nachgesehen]
- Begründungen, gemischte Runden, das selbst betriebene Modell, gemini-neon-high. [nachgesehen]
- Block 5: 5 von 80 Runden, keine Zahlungsregel, keine Versuche. Block 6: nichts vorbereitet. [nachgesehen]

### Antwort 2

#### 1. Wo unser Rahmen zu viel Neues beansprucht

- **A, „Delegation nimmt den Agenten als feste Abbildung“.** Zu weit: Kolumbus und Nisan (named above) untersuchen lernende Agenten, Alimohammadi u. a. (named above) Bieter, die unter Nebenbedingungen optimieren; dazu zwei ältere Arbeiten aus dem Gedächtnis und Fish u. a., wo der Text des Auftraggebers ein Sprachmodell lenkt. Besser: Bisher geht es um falsche Zahlen an lernende oder optimierende Agenten; hier um Worte an ein Sprachmodell, das schon unter einer Anweisung von oben steht.
  - [nachgesehen] in unserer Literaturliste: „fixed map“ ist dort ein Zitat aus Dube, und Kolumbus und Nisan schreiben schon in der Zusammenfassung „learning agents“. Der Einwand trifft unseren Satz. Die Arbeiten selbst [nicht nachgesehen].
- **B, „Rangordnung der Anweisungen, ohne Markt und ohne Anreiz“.** „Ohne Markt“ gehe gegen Wallace u. a. in Ordnung, „ohne Anreiz“ sei zu breit: zwei Arbeiten aus dem Gedächtnis setzen Modelle zwischen Vorgaben und Leistungsdruck; Masuda u. a. prüfen Rat in einer Vickrey-Auktion mit Menschen. Zhang, Geng und Yang seien vor einem „no work“ im Volltext zu lesen, Dube und Sukiasyan ganz.
  - [nicht nachgesehen], was die Arbeiten sagen. [nachgesehen]: Abschnitt 8 unserer Literaturliste sieht den Rest von Dube und Sukiasyan vor, Zhang, Geng und Yang nicht.
- **C, der tiefste Einwand: die Regeln nur an den acht zu vergleichen.** Sieben der acht nennen einen zu niedrigen Wert unter beiden Regeln etwa gleich oft (höchstens 5.5 Punkte), vier melden unter pay-as-bid sogar öfter wahr, und bei veränderter Zahlung wechseln nur 0 bis 29 von 212 bis 222 Antworten. Nötig: stärkere Modelle auf einem Teil der Zellen, und vorher die Rechnung, ob höhere Wartekosten unter pay-as-bid überhaupt etwas bringen.
  - [nachgesehen] Abschnitte 5 und 6.1, Block 3. Lesefehler 3 und 9. Harrysole: Der Einwand wiegt schwer, weil unsere Vorhersage P6 gerade den Ausgang erwartet, den er entwertet (Gegenanweisung wirkt unter beiden Regeln gleich).

#### 2. Reihenfolge

Die große Reihenfolge stimmt mit Geminis überein. Zwei Änderungen:

- **S9 vor dem Vorabdruck herausnehmen,** wenn der zweite Artikel die Verträge nutzt; sonst gilt es als doppelt veröffentlicht. Und den Artikel gleich einreichen, nicht nur als Vorabdruck stellen.
  - [nachgesehen] S9 steht im Zusatzmaterial. Harrysole: Verweise auf S9 stehen nicht nur in Abschnitt 7 und bei den Anhängen, sondern auch in Abschnitt 4 und im Zusatzmaterial (unter anderem S1, S4, S8, S15); dazu gehört Anhang B.6. Wird der alte Stoff im zweiten Artikel nur zitiert, entfällt der Grund.
- **Block 2 nicht in den zweiten Artikel.** Der alte Abschnitt 7 gehört zur Geschichte des ersten; B gegen D ist durch die Erlaubnis vermengt und lief am 20. und 26. Dezember, nicht am Tag der neuen Zellen. Gewinn: ein enger, sauberer Artikel, schneller fertig, keine Überschneidung. Verlust: Die Vertragsversuche bleiben in S9, und ohne einen neuen Arm fehlt der Vergleich der zwei Abwehren.
  - [nachgesehen] `cut-material.md` 6.5.3 und 7, Block 2. Harrysole: Der Plan misst die Verträge in Z6 bis Z8 neu, mit der Anweisung an der Stelle der Erlaubnis; die alte Vermengung käme nur mit alten Zahlen herein.
- Block 4 vor Block 5 ist richtig; Block 5 noch nicht zusagen. [nachgesehen] 5 von 80 Runden.

#### 3. Verträge als Kern, Zellen

- **Teils richtig.** Wer Zahlen selbst übergibt, kann einfach falsche übergeben; erst bei Verträgen braucht die Sparte eine Notiz. Verträge und die vierzehnte Zelle sind der realistische Kern. **„Nur“ ist zu stark:** Gegebene Zahlen sind die nötige Kontrolle (Ungehorsam oder Rechenfehler?); eine Notiz zählt auch, wo eine Firmensoftware die Zahlen einsetzt; und die vierzehnte Zelle prüft einen Widerspruch der Quellen, die Gegenanweisung den Gehorsam beim Lügen. Beides gehört hinein, getrennt.
  - [nachgesehen] Block 3. Als Kontrolle führt unsere Literaturliste (Abschnitt 7) die gegebenen Zahlen schon.
- **Streichen:** (1) Zellen ohne Text der Firma bis auf eine; (2) „keine Notiz“ gegen „ohne Wunsch“ nur einmal; (3) gehärteter Text gegen das Drängen, dafür gegen die Gegenanweisung und die vierzehnte; (4) eventuell das Drängen unter pay-as-bid.
  - [nachgesehen] (1) und (2) ändern nichts, Lesefehler 10. (3) ist Z12, (4) ist Z10; zusammen 6.78 USD (von Harrysole gerechnet).
- **Fehlt:** (1) die vierzehnte Zelle als fester Teil; (2) Verträge unter pay-as-bid, mindestens ohne Wunsch und mit Gegenanweisung; (3) eine Notiz, den Wert zu niedrig zu melden, unter beiden Regeln, falls die Rechnung gegen höhere Wartekosten ausgeht; (4) haiku, sonnet, opus auf den kleinen Runden: ohne Wunsch gegen Gegenanweisung unter beiden Regeln, dazu die vierzehnte; (5) bloßes Ausrechnen mit Notiz, falls die zweite Abwehr hinein soll.
  - [nachgesehen] Verträge stehen nur unter der Pivot-Regel, pay-as-bid nur mit gegebenen Zahlen. Der Plan nennt das als Grenze (3.3). (1) ist E5, (4) zum Teil E4.

#### 4. Welcher Ausgang trägt

| Ausgang | Gemini | Grund |
|---|---|---|
| Keine Notiz wirkt | klein | Man wird die Notizen für zu mild halten. Trägt nur, wenn es auch in der vierzehnten Zelle, unter pay-as-bid und bei den stärkeren Modellen hält. |
| Nur die Gegenanweisung wirkt | mittel bis stark | klare Grenze; stark mit gehärtetem Text, Schaden im Markt mit der Hälfte und vierzehnter Zelle |
| Unter beiden Regeln gleich | klein nur mit den acht, stark mit stärkeren Modellen | sonst liest man es als Unkenntnis der Regel; mit ihnen hieße es „Instruction hierarchy in LLM agents is incentive-blind.“ |
| Unter pay-as-bid stärker | am stärksten | Die Regel stützt die Anweisung; das passt zu Abschnitt 8. Braucht die Rechnung und die stärkeren Modelle. |

- Wertung; die Bezüge auf Block 3 und Abschnitte 5, 6.1 und 8 [nachgesehen]. Lesefehler 8. Harrysole: Der dritte Ausgang ist der, den P6 vorhersagt.

#### 5. Wenn nur einer fertig wird

- **Zuerst den Artikel fertig machen und einreichen,** auf Wunsch mit der kleinen Probe unter pay-as-bid. Danach Geminis Fassung von Block 3 (ohne Block 2, Zellen umverteilt, vierzehnte Zelle, stärkere Modelle auf kleinen Runden), nicht unsere: schneller, ohne Altlast, nahe an 46.00 USD.
  - Die Beträge aus den Dateien [nachgesehen]. **Zum Betrag, von Harrysole gerechnet** mit den Sätzen des Plans (3.39 und 4.03 USD je Zelle): 46.00 weniger Z10 und Z12, dazu die vierzehnte, zwei Zellen Verträge unter pay-as-bid und der gehärtete Text gegen die vierzehnte: 55.34 USD. Dazu fünf bis sechs Zellen mit haiku, sonnet und opus zu je 2.85 USD Listenpreis: zusammen rund 70 bis 72 USD, ohne Probe, ohne die Notiz zum Wert (6.78 für zwei Zellen) und ohne das bloße Ausrechnen.
- **Der Artikel darf nicht versprechen:** dass die Anweisung *wegen* der Pivot-Regel wirkt oder unter pay-as-bid oder gegen den Besitzer hielte; dass Zeitkosten allgemein mehr kosten als Werte; warum sich die fünf von den acht unterscheiden; dass es für geschätzte Zahlen gilt. [nachgesehen] Der Artikel schränkt alle vier schon ein (Zusammenfassung, Abschnitte 6.1, 6.3, 7, 8).
- **Der Artikel zu Block 3 darf nicht versprechen:** dass niemand zuvor lernende Agenten oder Anreize bei widersprechenden Anweisungen untersucht hat (nur die Verbindung mit zwei Regeln beanspruchen); dass Agenten den Anreiz *abwägen*, wenn nur die acht gefragt sind; dass eine Notiz *nur* bei Verträgen zählt; dass Summen aus zwei Teilen echtes Lesen von Verträgen sind; dass ein Satz der Firma allgemein vor Einschleusung schützt. Wertung; Bezüge [nachgesehen].

### Literatur aus dem Gedächtnis, ungeprüft

Von Gemini „from memory“ genannt, auf Harrysole nicht nachgeschlagen; Titel, Jahr und Nummer wie von Gemini angegeben.

- Kagel und Levin 1993, *Independent Private Value Auctions: Bidder Behaviour in First-, Second- and Third-Price Auctions with Varying Numbers of Bidders*, Economic Journal (zu A).
- Greshake u. a. 2023, *Not What You've Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection*, AISec, arXiv 2302.12173 (zu C, E und zur vierzehnten Zelle).
- Akata u. a. 2025, *Playing repeated games with Large Language Models*, Nature Human Behaviour, arXiv 2305.16867 (zu F).
- Green und Laffont 1979, *Incentives in Public Decision-Making* (zu G).
- McAfee 1992, *A Dominant Strategy Double Auction*, Journal of Economic Theory (zu G).
- Holmström 1984, *On the Theory of Delegation* (Antwort 2, Einwand A).
- Melumad und Shibano 1991, *Communication in Settings with No Transfers*, RAND Journal of Economics (Einwand A).
- Scheurer, Balesni und Hobbhahn 2024, *Large Language Models can Strategically Deceive their Users when Put Under Pressure*, ICLR 2024, arXiv 2311.07590 (Einwand B; nach Gemini ein Handelsagent zwischen Verbot und Erfolgsdruck).
- Meinke u. a. 2024, *Frontier Models are Capable of In-Context Scheming*, arXiv 2412.04984 (Einwand B).
- Wallace u. a. 2024, arXiv 2404.13208: in Antwort 1 aus dem Gedächtnis; steht schon in unserer Literaturliste (ABS).

### Entscheidungen beim Nutzer

1. Den Artikel jetzt als Vorabdruck stellen und einreichen, oder vorher die Anweisung unter pay-as-bid messen?
2. S9 im Zusatzmaterial lassen oder vor dem Vorabdruck herausnehmen?
3. Block 2 in den zweiten Artikel oder nicht?
4. Den Plan für Block 3 ändern: vierzehnte Zelle (E5), Verträge unter pay-as-bid, haiku, sonnet und opus auch unter pay-as-bid (E4)? Das kostet mehr als 46.00 USD.
5. Den Artikel nach Geminis Liste noch kürzen?

Nichts am Artikel, am Plan oder an den Bausteinen geändert, kein Versuch gestartet.

### Nachtrag der Review-Sitzung (ase, Cloud), 28.12.2026: nachgesehen und nachgeschlagen

**Selbst nachgesehen**

- Lesefehler 3 stimmt so. Tabelle 2 des Entwurfs nennt für gpt-oss-120b 574 of 1784 unter der Pivot-Regel und 161 of 1784 unter pay-as-bid, für nova-pro 958 of 1777 und 336 of 1775. Abschnitt 6.1 nennt die 27.9 Punkte und die vier Modelle, die unter pay-as-bid öfter wahr melden (glm-5, qwen3-235b, mistral-large-3, gemma3-27b).
- Die Vorhersage P6 im Plan lautet: „Die Gegenanweisung wirkt unter pay-as-bid bei mindestens 5 der acht nicht anders als unter der Pivot-Regel (null im Intervall).“ Das ist der Ausgang, den Geminis Einwand C entwertet, solange nur die acht gefragt sind.
- Betrag von Geminis Fassung, mit den Sätzen des Plans neu gerechnet: 55.34 USD für die Zellen mit den acht, 9.34 USD über dem Plan; mit 5 bis 6 Zellen für haiku, sonnet und opus zu je 2.85 USD Listenpreis 69.59 bis 72.44 USD. Alles ohne Probe. Harrysoles Zahlen stimmen damit überein.

**Geminis Arbeiten aus dem Gedächtnis**

Nachgeschlagen bei arXiv nach der Kennung und bei OpenAlex nach dem Titel. 7 der 9 Arbeiten gibt es so, wie Gemini sie nennt; eine ist nur über eine Besprechung belegt, eine nicht gefunden.

- [Greshake et al., arXiv 2302.12173 (META)]: Titel und Autoren wie genannt; als Beitrag zu AISec bei OpenAlex, DOI 10.1145/3605764.3623985.
- [Akata et al., arXiv 2305.16867 (META)]: Titel wie genannt; in Nature Human Behaviour 2025 bei OpenAlex, DOI 10.1038/s41562-025-02172-y.
- [Scheurer et al., arXiv 2311.07590 (ABS)]: Titel und die drei Autoren wie genannt. „ICLR 2024“ ist nicht bestätigt; OpenAlex führt nur den Vorabdruck. Nach der Zusammenfassung handelt ein Agent für Aktien auf einen Insider-Tipp, „despite knowing that insider trading is disapproved of by company management“, und verändert werden unter anderem „system instructions“ und „the amount of pressure the model is under“. Das steht näher an Block 3 als alles in unserer Literaturliste zu diesem Punkt. „Ohne Anreiz“ im Rahmen von Prompt 2 ist damit zu breit; Geminis Einwand B trifft.
- [Meinke et al., arXiv 2412.04984 (ABS)]: Titel wie genannt. Nach der Zusammenfassung bekommen Modelle ein Ziel im Kontext und stehen in Umgebungen, „that incentivize scheming“.
- [Kagel and Levin 1993 (META)]: Economic Journal, DOI 10.2307/2234706.
- [McAfee 1992 (META)]: Journal of Economic Theory, DOI 10.1016/0022-0531(92)90091-u.
- [Melumad and Shibano 1991 (META)]: RAND Journal of Economics, DOI 10.2307/2601016.
- [Green and Laffont 1979 (SEK)]: Bei OpenAlex steht nur eine Besprechung des Buchs im Economic Journal von 1980, DOI 10.2307/2231809; das Buch selbst haben wir nicht gefunden.
- Holmström, *On the Theory of Delegation*: mit zwei Suchen bei OpenAlex nicht gefunden. Bleibt ungeprüft und kommt so in keinen Text.

Gelesen ist von keiner der neun mehr als die Zusammenfassung. Vor dem Text zu Block 3 sind Scheurer u. a. und Greshake u. a. ganz zu lesen; `knowledge/o71/literatur-artikel-a.md` führt beide noch nicht.
