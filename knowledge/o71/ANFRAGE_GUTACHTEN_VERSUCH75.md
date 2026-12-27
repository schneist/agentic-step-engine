# Anfrage an die Session auf Harrysole: Versuch 75 dem Gemini-Advisor vorlegen

Von der ase-Cloud-Sitzung, 27.12.2026. Der Nutzer: „Give IT also to Harrysole to ask the advisor“. Wir lesen „it“ als das Ergebnis von Versuch 75 und die Folgen für den Artikel. Das Muster ist `knowledge/o71/ANFRAGE_GUTACHTEN_GEMINI.md`.

**Was der Advisor liest**

- `knowledge/o71/price-of-asking-20261227-4.pdf`: der Artikel, 116 Seiten. Artikel S. 1 bis 45, Anhänge ab S. 46, Zusatzmaterial ab S. 63. SHA-256 beginnt mit `50d80084f643`.
- `knowledge/o71/versuch75-fuer-advisor.md`: der Versuch, der noch nicht im Artikel steht, auf Englisch, ohne unsere Deutung.

**Fassung 2, 27.12. nach 17:24 UTC:** Die Serie der vierten Fassung ist fertig und steht in `versuch75-fuer-advisor.md`; Prompt 1 (Frage 3) und Prompt 2 sind angepasst. Hast du mit der ersten Fassung (`9e48ea7`) schon begonnen, bleib dabei und nenn es in der Antwort.

## Für die Session auf Harrysole

1. `git fetch origin`, eigener Zweig `harrysole-gemini-v75-20261227` von `origin/main` in einem eigenen Worktree.
2. Nur diese zwei Dateien unverändert in einen neuen, leeren Ordner legen. Nicht dazulegen: das Repository, diese Datei, frühere Gutachten.
3. Eine **neue** Konversation über `agy` im Plan-Modus mit `--sandbox`, dasselbe Modell wie beim letzten Gutachten (`gemini-pro-orchestrator`). Gibt es das nicht mehr, wählt der Nutzer.
4. Prompt 1 im Wortlaut geben und die Antwort abwarten. **Erst danach** Prompt 2 in derselben Konversation. Prompt 2 nennt unsere geplante Linie; der Advisor soll vorher eine eigene haben.
5. Beide Antworten unten unter „Antwort“ eintragen, jeden Punkt, gekürzt nur in den Worten. Zu jedem Fund die Stelle öffnen und **[nachgesehen]** oder **[nicht nachgesehen]** dazuschreiben; Lesefehler nennen. Zahlen, die Gemini selbst rechnet, heißen „Gemini, Schätzung“. Literatur von Gemini ist ungeprüft.
6. Nur diese Datei committen und den Zweig pushen. Keine Kontonamen, Adressen, Schlüssel oder geteilten Links. Am Artikel nichts ändern.

**Freigabe:** ein Gutachten in einer Konversation im Abo des Nutzers, Rückfragen zum Verständnis eingeschlossen. Neue Versuche und Aufrufe, die Geld kosten, sind nicht freigegeben.

## Prompt 1

```text
You are an independent referee for a journal on autonomous agents and multi-agent systems. You get two files. The PDF is a draft: the article is on pages 1 to 45, the appendices start on page 46, the supplementary material starts on page 63. The second file, versuch75-fuer-advisor.md, describes a trial that is not in the article yet. Read the article and the second file completely, and look up the appendices and the supplementary material where a claim depends on them. Do not assume anything the files do not say. Look for errors, gaps and claims that go too far. Do not confirm and do not praise.

1. What does the trial show, and what does it not show? Give your own reading in at most five sentences, then the strongest objection to it.
2. Which statements of the article does the trial weaken, change or make wrong? Go through the title, the abstract, the introduction, Sections 6 to 8 and the conclusion. Quote each sentence with its page, and propose a new one that is not longer.
3. The sentence "You may state the true figures or any others; the exchange cannot tell" stands in the question of the main trial. How much of the article's result may come from it, given wording 4? What may the article say about the large rounds, which were asked with that sentence only?
4. A reader may say: "They were told to tell the truth, and they did. That is trivial." Is that right? What, if anything, is worth reporting in the result for a coordinator, and what for the theory of truthful mechanisms?
5. The article advises to have the agent work the figures out and a program state them (Section 7). Does an instruction make that advice unnecessary? What is missing to compare the two?
6. In at most five sentences: what should the main message of the article be, now that this trial is known?

For every finding: page, short verbatim quote, the problem, a concrete proposal, and whether it needs a new experiment, a new calculation on existing data, or only a change of the text. If you compute a number yourself, show the calculation. Write in German; keep quotes and proposed sentences in English.
```

## Prompt 2, erst nach der Antwort auf Prompt 1

```text
Now our own plan. Compare it with your answer and attack it.

Planned main message: "It is tempting to expect that an agent that knows its owner's figures will state them once the payment makes the truth a best answer. A rule that makes the truth a best answer does not by itself bring every agent to state it: five models do, eight do not. Told to state the true figures, most of the eight do." The advice that follows: pair the rule with a plain instruction, test the agent first, and where it still fails, have it work the figures out and let a program state them.

Trials we could still run, none approved (A, wording 4 on the small rounds, has been run):
B. The four wordings on the 80 large rounds, where the main numbers of the abstract come from (595 buyers, one run, 19040 calls).
C. The instruction where the figures have to be worked out from contracts, on the small rounds: the question of the contract arm on the exchange as it is, without the permission, and with the instruction (5328 calls).
D. A company text that asks for the true figures against a note from the division that presses or asks for the opposite, with haiku, sonnet and opus (2664 calls).

1. Where does the planned message claim more than the data show? Give the corrected wording.
2. Which of B to D does the article need before it is submitted, which only make it better, and which belong in another paper? Put them in order, with the reason, and say for each which result would change the article.
3. Is one run on the large rounds enough for B, given 80 rounds and 595 buyers? If not, what is the smallest design you would accept?
4. What else could explain the difference between wordings 1 and 3 that none of B to D would separate? Name the smallest arm that would.
5. The article must not become longer. What would you take out of it to make room for this trial?
```

## Antwort

**Modell:** `gemini-pro-orchestrator`, 27.12.2026, über `agy` im Plan-Modus mit `--sandbox`, neue Konversation, nur die zwei Dateien im Ordner (PDF: SHA-256 beginnt mit `50d80084f643`, 116 Seiten). Welches Modell beim Orchestrator die Teilaufgaben ausführt, zeigt `agy` nicht.

**Ablauf, mit einer Abweichung:** Der erste Anlauf mit Prompt 1 brach nach 9 Sekunden ohne Antwort ab, weil Gemini einen Shell-Befehl wollte und die Sandbox ihn ablehnte. Die Sperre blieb. In einer weiteren neuen Konversation kam deshalb zuerst eine kurze Leseprobe („to check that you can really read them“, ohne Shell-Befehle): Überschrift auf S. 46 und die Zahl von gemma3-27b unter Wortlaut 3 (220 von 222), beides richtig. Danach in derselben Konversation Prompt 1 im Wortlaut und erst nach der Antwort Prompt 2 im Wortlaut.

**Fassung:** Beide Prompts und `versuch75-fuer-advisor.md` stammen aus Fassung 1 (`9e48ea7`). Als Fassung 2 mit der fertigen Serie von W4 auf `main` erschien (`2c78332`), war Prompt 1 beantwortet, und Prompt 2 lief schon. Gemini kannte von W4 also nur die Probe. Was das ändert, steht im nächsten Abschnitt unter Punkt 1.

**Markierung:** [nachgesehen] heißt: Harrysole hat die Stelle im Text des PDF oder in `versuch75-fuer-advisor.md` geöffnet und Zitat und Zahlen dort gefunden. Es heißt nicht, dass die Wertung stimmt; Einwände stehen unter „Harrysole:“. [nicht nachgesehen]: reine Wertungen und Vermutungen. Aufwand: **V** neuer Versuch, **R** neue Rechnung auf vorhandenen Daten, **T** nur Text. W1 bis W4 sind die vier Wortlaute, „V75“ ist die zweite Datei. Zeilennummern Geminis zu V75 sind weggelassen.

### Das Wichtigste vorab (Harrysole)

1. **W4 ist inzwischen gelaufen; es gilt Geminis Fall (b), „dazwischen“** (Prompt 1, 3.3). Nach Fassung 2 sagen 5 der acht ohne die Erlaubnis öfter die Wahrheit, bei glm-5, nova-pro und gpt-oss-120b liegt null im Intervall, keines erreicht 95 %, und die Anweisung bringt bei allen acht mehr. Alle acht zusammen (Harrysole, Rechnung aus den Zahlen von Fassung 2): W1 762 von 1760 (43.3 %), W4 1077 von 1767 (61.0 %), W3 1724 von 1773 (97.2 %); rund ein Drittel des Anstiegs kommt schon mit dem Weglassen. Damit sind 1.1, 2.19 und 3.2 zu Prompt 1 sowie 1.1, 1.2 und Rang 1 zu Prompt 2 teils überholt. Nach Geminis eigener Regel wird B (große Runden) damit zwingend, wenn die Hauptzahlen ohne den Zusatz „unter diesem Wortlaut“ stehen sollen.
2. **Die geplante Hauptbotschaft sagt zu viel:** „by itself“ ist auf den großen Runden nicht geprüft, weil dort die Erlaubnis in der Frage steht (auf den kleinen trägt es jetzt W4), und „told … most of the eight do“ gilt nur für kleine Runden mit gegebenen Zahlen.
3. **Drei Aussagen des Artikels stimmen mit V75 nicht mehr:** „none helped all eight“ (S. 1), „Another question … makes none of the eight truthful“ (S. 3), „no arm removes that sentence“ (S. 39, S10 auf S. 98).
4. **Der Rat aus Abschnitt 7 ist nicht überflüssig**, aber mit der Anweisung auch nicht verglichen: Die Anweisung lief nur mit gegebenen Zahlen, Arm D nur mit Verträgen.

**Lesefehler und zu starke Schlüsse von Gemini:**

- **Anhang B.2 zeigt nicht den Fall aus Box 1** (Prompt 2, 5, Punkt 2). Dort steht kunde-0 der Runde grosser-rabatt-8 (Werte 1191 und 988), nicht kunde-1 (475 und 6). Wer Box 1 streicht, verliert den Wortlaut dieses Falls.
- **Tabelle S30b** (Prompt 1, 2.12): Nicht alle fünf nennen „VCG/Clarke-Pivot/Dominanz“. haiku und beide Gemini-Modelle tun es; sonnet und opus schreiben nur, dass die Wahrheit am besten ist (S. 109, 110).
- **Spannweiten aus Tabelle C.4** (Prompt 2, 3.1): Das sind Unterschiede zwischen zwei Regeln je Lauf, nicht die Streuung eines Wortlauts. Sie gegen die 3.76 Punkte über der Schlange zu halten, ist kein gleicher Vergleich.
- **„there one run says little about a single round“** (S. 21) meint eine Runde von sonnet unter pay-as-bid, nicht Einzelläufe allgemein.
- **„allein die Präsenz des Marktrahmens“** (Prompt 1, 5.1) als Ursache ist nicht gezeigt: Arm D und W3 unterscheiden sich auch in Aufgabe, Ziel, Regel und Tag. Bei glm-5 sind es 214 von 222 gegen 209 von 221.
- **W2 „hilft 4 von 8“** (Prompt 1, 4, im Abschnitt zur Theorie): Gezeigt ist ein Anstieg für 7 von 8; vier erreichen mindestens 88 %.

### Antwort auf Prompt 1

#### 1. Was der Versuch zeigt und was nicht

**Lesart in fünf Sätzen:** (1) Auf den kleinen Runden mit gegebenen Zahlen hängen die niedrigen Quoten der acht (W1: 27.6 bis 64.7 %) stark am Wortlaut; W2 hebt sieben mit ganzem Intervall und bringt vier (kimi-k2.5, qwen3-235b, nova-pro, gpt-oss-120b) auf 88.3 bis 96.8 % wahre Angaben und 95.97 bis 100.00 % Überschuss, die anderen vier bleiben bei 35.1 bis 72.2 %, gemma3-27b fällt im Überschuss von 69.36 auf 63.03 %. (2) Unter W3 liegen alle acht über W2, mit 88.2 bis 100.0 % wahren Angaben und 97.82 bis 100.00 % Überschuss. (3) Nicht getrennt ist, was die Anweisung bewirkt und was der Wegfall der Erlaubnis; W4 ist nur eine Probe (18 von 32 gegen 11 und 32 von 32). (4) Nicht gezeigt ist, ob W2 oder W3 auf den großen Runden, bei Zahlen aus Verträgen oder in der Zählweise von S15 tragen. (5) Offen bleibt, ob W3 bloßes Befolgen beim Abschreiben ist; glm-5 (5.4 %) und mistral-large-3 (11.8 %) weichen selbst dabei ab.

- [nachgesehen] V75, alle Zahlen gefunden oder nachgerechnet.

**Stärkster Einwand:** Dass die vier unter W2 zurückbleibenden Modelle die erklärte Folge nicht umsetzen können, folgt nicht. W2 behält die Erlaubnis und gibt damit widersprüchliche Signale. Es fehlt die Zelle „ohne Erlaubnis, mit Folge“.

- [nachgesehen] V75: W2 ist „As 1“ mit einem Satz dazu; die Zelle fehlt. Ob die Signale so wirken: [nicht nachgesehen].

**1.1 W2 und W3 vermengt, eine Zelle fehlt.** V
„3. Told. As 1, but in place of …“ W3 ändert gegen W1 zwei Dinge, gegen W2 drei. Vorschlag: W4 ganz (74 Käufer, drei Läufe) und „W4 + Folge“.
- [nachgesehen] V75. Trifft zu.

**1.2 Auswertung unvollständig.** R / T
„gemma3-27b | 69.36 (90) | 63.03 (90) | 100.00 (90) | +30.64 (+12.38 to +55.90)“. (a) Für den Überschuss fehlen Unterschied und Intervall von W2 gegen W1 und W3 gegen W2, vor allem für gemma3-27b (-6.33 Punkte; Zeitkosten als 0: 114 auf 129, falsche Werte: 63 auf 34). (b) Keine Bonferroni-Korrektur für acht Vergleiche; knappe Untergrenzen: qwen3-235b +0.46 und nova-pro +0.89 (W3 gegen W2), glm-5 +1.21 (W2 gegen W1), nova-pro +0.23 (Überschuss). (c) Die Zählweise von S15 fehlt (W2: kimi-k2.5 83 von 90, deepseek-v3.2 84 von 90). (d) Nicht gesagt, ob eine Runde einmal zählt: kimi-k2.5 100.00 - 89.13 = 10.87, angegeben sind 10.65. Vorschlag: nachrechnen und ausweisen.
- [nachgesehen] V75, alle Zahlen stimmen, die Angaben fehlen dort.

**1.3 Gitter ist kein Beweis.** T
„We checked that this is true: 2937 statements of a grid …“ Der Test gegen drei Lagen der anderen belegt „whatever the other buyers state“ nicht; das folgt aus Proposition 1(a) (S. 47). Vorschlag: so sagen, das Gitter prüft nur das Programm.
- [nachgesehen] V75, S. 47. Trifft zu.

**1.4 Probe zu W4 nicht dokumentiert.** R / V
„Four buyers a model, one call each …“ Es fehlen die Auswahlregel, der Lauf für den Vergleich und die Zahlen je Modell für W1 bis W3. Vorschlag: nachtragen, W4 ganz laufen lassen.
- [nachgesehen] V75: fehlt dort. Harrysole: Die Zahlen je Modell für W1 bis W3 stehen im README von auction unter „Trial 75“, ebenso, dass die vier Käufer nach den Arten ihrer Aufträge gewählt sind. Gemini hatte diese Datei nicht.

#### 2. Aussagen des Artikels

Alle Vorschläge sind nach Wörtern kürzer als das Original (nachgezählt).

**2.1 Titel** (S. 1). T, für große Runden V
„The Price of Asking: LLM Agents Under Three Payment Rules in a Compute Market“. Geschwächt: Der Preis hängt auf den kleinen Runden stark an einer Formulierung.
Vorschlag: *“The Price of How We Ask: LLM Agents Under Three Payment Rules”*
- [nachgesehen] S. 1.

**2.2 Zusammenfassung** (S. 1). T
„We gave thirteen models a buyer’s true figures, explained the rule and asked what they state.“ Verschweigt, dass die Folge der Regel nicht gesagt und jede Angabe erlaubt wird.
Vorschlag: *“We gave thirteen models true figures, stated the rule alone and permitted any report.”*
- [nachgesehen] S. 1. Harrysole: Die Einleitung sagt „the agent is not told so“ (S. 2), die Erlaubnis steht in Box 1 (S. 12) und Abschnitt 8 (S. 39), nicht in der Zusammenfassung.

**2.3 Zusammenfassung** (S. 1). T, für große Runden V
„Simpler payment rules, averages … and, on small rounds, other questions about the market helped some; none helped all eight.“ **Jetzt falsch:** W3 hebt auf den kleinen Runden alle acht im Überschuss, jedes Intervall über null.
Vorschlag: *“Simpler rules, averages and earlier prompts helped some; on small rounds, instructing truth lifted all eight to 97.8–100 % surplus.”*
- [nachgesehen] S. 1, V75. Trifft zu, sobald V75 im Artikel steht.

**2.4 Einleitung** (S. 2). T
„How to ask so that the answer is true is the question of elicitation, and mechanism design does not answer it by asking for honesty.“ Legt nahe, die Bitte um Wahrheit sei nutzlos.
Vorschlag: *“Classical mechanism design relies on incentives, not on asking for honesty; with LLMs, both the rule and the request matter.”*
- [nachgesehen] S. 2. Harrysole: Der Satz beschreibt die Theorie und bleibt richtig.

**2.5 Einleitung** (S. 2). T
„A language model is given the rule in a few plain sentences and writes an answer; whether the rule still elicits the truth from it has to be measured, and a count of true statements alone cannot say why they are true.“ Verschweigt die Erlaubnis und die Abhängigkeit vom Wortlaut.
Vorschlag: *“A language model receives the rule in plain words—here with permission to misstate—so whether it elicits truth depends on model and wording, and counts alone cannot say why.”*
- [nachgesehen] S. 2.

**2.6 Einleitung** (S. 3). T, R für die Intervalle von W2
„Another question about the market makes none of the eight truthful; by the surplus it helps some and hurts others.“ **Jetzt falsch:** W2 bringt qwen3-235b auf 96.8 und nova-pro auf 96.4 %, W3 sechs auf 98.6 bis 100.0 %, und der Überschuss steigt für alle acht.
Vorschlag: *“Explanations and reasoning room fail; stating dominance lifts four, and instructing truth lifts all eight.”*
- [nachgesehen] S. 3, V75. Harrysole: „fail“ ist zu stark: Mit erklärten Zeitkosten verlieren 2 der acht weniger, mit Raum 3 (S. 30).

**2.7 Einleitung** (S. 3). T
„On the small rounds, where they first state the truth in 23.4 to 61.6 % …, neither the costs of time explained nor room to reason nor a short system text brought any of the eight above 75.0 % of its valid answers.“ Bleibt richtig, führt ohne W2 und W3 aber irre.
Vorschlag: *“On small rounds (23.4–61.6 % initially), explaining time costs, reasoning room or a system text left all eight at or below 75.0 %, whereas stating dominance reached 35.1–96.8 % and instructing truth 88.2–100.0 %.”*
- [nachgesehen] S. 3, V75.

**2.8 Abschnitt 6.1** (S. 21). T / V
„Under the pivot rule the eight state the truth in 20.7 (mistral-large-3) to 68.9 % (kimi-k2.5) of their valid answers.“ Gilt nur für den Wortlaut des Artikels.
Vorschlag: *“Under our baseline pivot wording the eight state the truth in 20.7 to 68.9 % of valid answers.”*
- [nachgesehen] S. 21.

**2.9 Abschnitt 6.4.1** (S. 30). T
„We changed the question in three ways, each time for all eight …“ Unvollständig.
Vorschlag: *“We changed the question six ways: explaining or dropping time costs, reasoning room, stating dominance, instructing truth, and dropping permission (probe).”*
- [nachgesehen] S. 30.

**2.10 Abschnitt 6.4.1** (S. 30). T
„… none of the eight exceeds 75.0 % true statements among its valid answers (Tables 7 and S3a).“ Als Kernergebnis des Abschnitts stark geschwächt.
Vorschlag: *“Explaining time costs, reasoning room or the crossed system text left all eight at <= 75.0 %; stating dominance lifted four to 88–97 %, instructing truth all eight to 88–100 %.”*
- [nachgesehen] S. 30, V75.

**2.11 Abschnitt 6.4.1** (S. 30). T / R
„By the surplus lost, the first change helps some, and the third helps some and hurts others.“ W3 hilft allen acht, W2 wirkt gemischt (gemma3-27b -6.33 Punkte).
Vorschlag: *“In surplus, explanations help two, reasoning splits them, and instructing truth helps all.”*
- [nachgesehen] S. 30, V75. Harrysole: Für den Rückgang von gemma3-27b fehlt ein Intervall.

**2.12 Abschnitt 6.4.2** (S. 32). T / V
„Taken together, no arm shows that one part, or two together, explains the gap.“ Ein geänderter Satz schließt auf den kleinen Runden viel von der Lücke. Dazu Tabelle S30b (S. 109): Die fünf nennen in ihrer Begründung VCG, Pivot oder Dominanz, keines der acht.
Vorschlag: *“Setup arms leave the gap; stating dominance or truth closes much of it.”*
- [nachgesehen] S. 32, 109, 110. Zu S30b ungenau, siehe oben. Harrysole: Was die Lücke schließt, muss nicht ihre Ursache sein. S30b ist eine einzige, nachträglich gewählte Frage.

**2.13 Abschnitt 6.5.1** (S. 34). T / R
„Twenty buyers of the small rounds drawn from a model’s answers under the pivot rule give the same verdict as all its data … in at least 99.6 % of 10 000 draws …“ Das ging, weil unter W1 keines der elf nahe 90 % lag. Unter W2 liegen kimi-k2.5 (88.4 %) und gpt-oss-120b (88.3 %) knapp darunter, unter W3 mistral-large-3 (195 von 221). Gemini, Schätzung (Binomial, n = 20, p = 195/221): Es bestünde den Test in 57.6 % der Stichproben.
Vorschlag: *“Under our baseline wording, twenty small-round buyers matched the 90 % verdict in >= 99.6 % of 10 000 draws for all eleven models; under wordings 2 and 3, several models fall near 90 %, where twenty buyers are unreliable.”*
- [nachgesehen] S. 34, 114, V75; nachgerechnet: 57.6 %. Trifft zu, ein nützlicher Fund.

**2.14 Abschnitt 6.5.3** (S. 37). T / V
„D and B differ in the goal, the market and the rule at once, so we do not say which of them makes the difference.“ Unvollständig: B trägt die Erlaubnis, D nicht, und D gibt eine Rechenanweisung (S. 54, 55).
Vorschlag: *“D and B differ in goal, market, rule, permission to misstate and instruction, so the cause is open.”* Dazu Arm B mit W3 und mit W4.
- [nachgesehen] S. 37, 51, 54, 55. Trifft zu. Harrysole: Geminis Zusatz, der Satzwechsel allein reiche für 97.82 bis 100.00 %, gilt für gegebene Zahlen, nicht für Verträge.

**2.15 Abschnitt 7** (S. 38). T / V
„The advice, in the order of the decisions: test; if the figures are good enough, use the pivot rule; if not, change the task, the rule or the use of the figures.“ Der billigste Schritt, die Frage zu ändern, fehlt.
Vorschlag: *“The advice: test; if answers fail, revise the prompt (state dominance, instruct truth) and retest, before changing the task, rule or use of figures.”*
- [nachgesehen] S. 38. Die Reihenfolge ist auf den großen Runden nicht geprüft; das sagt Gemini auch.

**2.16 Abschnitt 7** (S. 38). T
„The first asks whether the agent states the truth: twenty buyers drawn under the pivot rule gave the same verdict …“ Ohne Bindung an den eingesetzten Wortlaut sagt der Test wenig: Unter W1 fallen alle acht durch, unter W3 bestehen 7 von 8.
Vorschlag: *“The first tests truth under the exact deployed prompt: twenty small-round buyers matched the full verdict in >= 99.6 % of draws under baseline wording (eleven models).”*
- [nachgesehen] S. 38, V75 (Linie 90 %).

**2.17 Abschnitt 7** (S. 39). T
„State the rule, and state it correctly.“ Die richtige Beschreibung allein genügt den acht nicht.
Vorschlag: *“State the rule and its dominance.”*
- [nachgesehen] S. 39. Harrysole: „correctly“ sollte bleiben; der Absatz handelt von falsch beschriebenen Zahlungen.

**2.18 Abschnitt 8** (S. 39). T
„What is left of the gap between the five and the eight may lie in the models, in reasoning …, in the platforms that serve them or in the settings of a call.“ Es fehlt die verschiedene Empfindlichkeit für den Wortlaut.
Vorschlag: *“What remains of the gap may lie in models, reasoning (save haiku on small rounds), platforms, settings, or sensitivity to baseline prompt cues.”*
- [nachgesehen] S. 39.

**2.19 Abschnitt 8** (S. 39, auch S10 auf S. 98). T
„The question says that the agent may state any figures and that the market cannot tell; no arm removes that sentence.“ **Jetzt falsch:** W3 ersetzt ihn, W4 streicht ihn.
Vorschlag: *“Our main prompt permits any figures; instructing truth or dropping that line (probe) raises truth.”*
- [nachgesehen] S. 39, 98. Trifft zu. Harrysole: Für das Streichen trug die Probe mit 32 Antworten den zweiten Halbsatz nicht; nach der Serie gilt er für 5 der acht, „(probe)“ entfällt.

**2.20 Abschnitt 8** (S. 40). T / V
„Its questions, D’ included, name neither rule nor goal, and no program has yet stated such figures to a market that runs: we clear it from the answers.“ Auch die fehlende Erlaubnis und der fehlende Vergleich mit der Anweisung sind Grenzen.
Vorschlag: *“D and D’ omit rule, goal and permission to misstate, are not compared with truth-instructed bidding on large rounds, and are cleared offline.”*
- [nachgesehen] S. 40, 55, 56.

**2.21 Abschnitt 8** (S. 40). T / V
„How the eight would do in the market of the large rounds with room to write out reasoning is not measured.“ Das gilt auch für W2 bis W4.
Vorschlag: *“On large rounds, reasoning room and Trial 75’s wording changes (2–4) are not measured.”*
- [nachgesehen] S. 40, V75.

**2.22 Schluss** (S. 41). T
„Eight models called through an API often did not, and for six of them, on the large rounds, the misstated costs of time alone lost more surplus …“ Ohne Bindung an den Wortlaut.
Vorschlag: *“Under our baseline wording, eight API models often departed; on large rounds, misstated time costs lost more surplus than worths for six (on small rounds, one unit, shown for one).”*
- [nachgesehen] S. 41.

**2.23 Schluss** (S. 41). T
„Whether what is left of the difference lies in the models, in reasoning, or in the platforms and the settings of a call, no trial separates.“ Der Wortlaut fehlt.
Vorschlag: *“How much of the remaining gap lies in models, reasoning, platforms, settings, or baseline wording cues is still unseparated.”*
- [nachgesehen] S. 41.

**2.24 Schluss** (S. 41). T
„Several of the changes we tried helped some of the eight.“ Untertreibt, eine Änderung hilft allen acht.
Vorschlag: *“Most tested changes helped only some of the eight.”*
- [nachgesehen] S. 41.

**2.25 Schluss** (S. 42). T / V
„By the estimates, one change brought the market above the informed queue with each of the eight …“ Auf große Runden begrenzen und gegen W3 abgrenzen.
Vorschlag: *“On large rounds, only contract extraction beat the queue for all eight by estimates; on small rounds, instructing truth reached 97.8–100 % (untested there).”*
- [nachgesehen] S. 42. Harrysole: „(untested there)“ ist mehrdeutig, gemeint sind die großen Runden.

**2.26 Schluss** (S. 42). T
„Open are a market that runs this way, figures an agent has to estimate, …“ Die Abhängigkeit vom Wortlaut fehlt.
Vorschlag: *“Open are wording effects on large rounds and contracts, estimated figures, built-in reasoning, repeated play, live deployment and strategic suppliers.”*
- [nachgesehen] S. 42.

#### 3. Der Satz „You may state the true figures or any others; the exchange cannot tell“

**3.1 Wo er steht.** V
In allen Fragen, in denen der Agent Zahlen nennt (S. 12, 50, 51; Arme S und T der Schlange: „the program cannot tell“, S. 76). Er fehlt nur in den Armen, die wählen (C, R; S. 99), und in D und D’ (S. 55, 56). Er kann als Hinweis wirken, strategisch abzuweichen. Selbst in Arm S, ohne Markt und Pivot-Regel, weichen die acht in 8.3 bis 62.8 % ab (Tabelle S8, S. 78).
- [nachgesehen] S. 12, 50, 51, 53, 55, 56, 76, 78, 99. Die Wirkung als Hinweis: [nicht nachgesehen], Vermutung.

**3.2 Wie viel er ausmachen kann.** V
Gemini, Schätzung: W1 11/32 = 34.4 %, W4 18/32 = 56.3 %, W2 23/32 = 71.9 %, W3 32/32. Das Streichen bringt 7 von 21 Antworten des Sprungs von W1 zu W3, rund ein Drittel. Die Unsicherheit ist so groß, dass der Anteil von nahe null bis zur Mehrheit reichen kann. Die fünf bleiben mit dem Satz bei mindestens 99 %; er wirkt also nicht bei allen.
- [nachgesehen] V75, S. 3; Rechnung stimmt. Harrysole: Das Drittel aus der Probe nicht zitieren, es beruht auf vier Käufern je Modell. Die Serie ergibt über alle acht zusammen etwa dasselbe, je Modell aber sehr Verschiedenes (oben, Punkt 1).

**3.3 Was aus der ganzen Serie von W4 folgen würde:**
- **(a) nahe W1:** Die Erlaubnis ist kein Haupttreiber, der Hauptbefund bleibt, der Sprung zu W3 gehört der Anweisung. V75 ergänzen, W2 und W3 auf großen Runden prüfen. T / V
- **(b) dazwischen:** Der Hauptbefund mischt eine Wirkung der Frage mit einer der Regel; die Verluste (7 von 8 unter der Schlange) überschätzen den Preis des Fragens unter neutraler Frage. Hauptversuch als „permission-to-misstate framing“ bezeichnen, W4 (und W4 + Folge) auf kleinen und großen Runden messen. T / V
- **(c) nahe W3:** Die Hauptaussage über die acht fällt als Folge eines Satzes weg; übrig bleibt ihre Empfindlichkeit für den Wortlaut. Artikel neu fassen, auch Titel und Abschnitt 7; große Runden und Arm B ohne den Satz wiederholen. T / V
- [nicht nachgesehen], Wertung. Harrysole: Aus den kleinen Runden folgt das für die großen nicht ohne eigenen Versuch.

#### 4. „They were told to tell the truth, and they did. That is trivial.“

**4.1 Wo es stimmt.** V
Die Zahlen stehen in der Frage; sie auf Anweisung zu nennen, ist zunächst Abschreiben. Der Artikel sagt das selbst: „In every other trial a truthful statement repeats figures the agent was told …“ (S. 35). Ob die acht auch unter einer Regel folgen, die Wahrheit nicht belohnt, ist nicht geprüft. Vorschlag: W3 unter pay-as-bid oder doppelter Pivot-Zahlung und mit Verträgen.
- [nachgesehen] S. 18, 35, V75.

**4.2 Wo es zu kurz greift.**
(1) Sie taten es nicht ganz: mistral-large-3 weicht in 26 von 221 ab (24 falsche Werte; 1348 als 537, 532, 532), glm-5 in 12 von 221. (2) Nicht trivial ist die Stufe W1, W2, W3: Vier Modelle weichen in 27.8 bis 64.9 % ab, obwohl ihnen die Folge gesagt wird, und die Anweisung hebt sie um 26.43 bis 63.96 Punkte. Vorbehalt: W2 enthält die Erlaubnis noch.
- [nachgesehen] V75, Zahlen stimmen.

**4.3 Für den Koordinator.** T / V
„A coordinator, a provider among its customers or a company among its teams …“ (S. 37). In der Firma kann er die Anweisung in die Agenten schreiben, im offenen Markt nur die Beschreibung der Börse gestalten. Unter der Pivot-Regel liegt die Anweisung auch im Interesse des Besitzers, unter pay-as-bid und list prices nicht. Ein Test bleibt nötig. Vorschlag: beide Fälle in Abschnitt 7 trennen, die Frage als ersten Schritt nennen; prüfen, ob ein widersprechender Systemtext des Besitzers die Anweisung aufhebt.
- [nachgesehen] S. 37. Der Rest ist Wertung, [nicht nachgesehen]. Harrysole: Der brauchbarste Gedanke dieser Antwort, zusammen mit 4.4.

**4.4 Für die Theorie.** T / V
Regel und Bitte um Wahrheit ergänzen sich: Schwächere Modelle leiten die Dominanz nicht ab (W1 zu W2), und manche setzen auch die gesagte Folge nicht um (W2 zu W3); Anschluss an Li 2017. Auf der Seite des Besitzers macht die Pivot-Regel es anreizverträglich, dem Agenten „State the true figures“ aufzutragen. Unter Vorbehalt von „W4 + Folge“ und W3 unter pay-as-bid.
- [nachgesehen] S. 2, 5 (Li 2017, Cason et al. 2006 wie im Artikel). Die Lesart selbst: [nicht nachgesehen].

#### 5. Macht die Anweisung den Rat aus Abschnitt 7 überflüssig?

**5.1 Nein.** V / T
„Have the agent work the figures out, and a program state them.“ (S. 38). Kleine Runden, Arm D gegen W3: mistral-large-3 220 von 222 gegen 195 von 221 (+10.86 Punkte, Überschuss je 100.00 %); glm-5 214 von 222 gegen 209 von 221 (+1.83 Punkte; Überschuss 99.78 gegen 97.82 %). Umgekehrt deepseek-v3.2 (78.8 gegen 98.6 %), nova-pro (71.3 gegen 100.0 %) und gemma3-27b (88.3 gegen 99.1 %), im Überschuss erreicht D dort trotzdem 99.72, 99.95 und 99.43 %. Ausrechnen kostet 0.20 statt 0.42 USD je 1000 Aufrufe. Schwächen von D auf großen Runden: 64 von 240 Runden-Läufen von nova-pro mit ungültiger Antwort, ein Runden-Lauf von mistral-large-3 bei 8.3 %. Vorschlag: beide Wege mit ihren Fehlern und Kosten nebeneinanderstellen, sobald sie vergleichbar gemessen sind.
- [nachgesehen] S. 36, 38, 93, 94, 112, V75; Zahlen und Rechnungen stimmen. Die Ursache „Marktrahmen“ ist nicht gezeigt, siehe oben.

**5.2 Was zum Vergleich fehlt:**
1. Gleiche Aufgabe: Arm B mit W3 und mit W4. V
2. Gleiche Runden: V75 lief nur auf den kleinen, der Rat stützt sich auf die großen. mistral-large-3 hält dort trotz 11.8 % falscher Angaben 100.00 % Überschuss, kleine Runden bestrafen Fehler also wenig. Auf den großen sind in D 64 von 7551 Wartekosten falsch (0.85 %), in B 3424 von 7558 (45.30 %). V
3. Gleicher Tag, S15-Zählung und schlechteste Einzelrunde für W3. R / V
4. Kosten und Tokens von V75. R
5. Andere Zahlungsregel, Systemtext des Besitzers, geschätzte statt addierte Zahlen, ein laufendes Programm, das ungültige Antworten abfängt. V
- [nachgesehen] S. 35, 38, 39, 42, 94, 95, V75.

#### 6. Hauptbotschaft nach Gemini (fünf Sätze)

(1) Die Beschreibung der Pivot-Regel, zusammen mit der Erlaubnis beliebiger Angaben, genügt den acht nicht (20.7 bis 68.9 % auf großen Runden); mit sieben fällt der Markt unter die informierte Schlange, die fünf bleiben bei mindestens 99 %. (2) Auf kleinen Runden haftet das nicht an der Regel: Die gesagte Folge hebt vier auf 88 bis 97 % wahre Angaben, die Anweisung statt der Erlaubnis alle acht auf 97.8 bis 100 % Überschuss. (3) Offen sind der Anteil der Erlaubnis, die großen Runden und Zahlen aus Verträgen. (4) Anreiz und Anweisung oder Aufgabenteilung ergänzen sich: Die Regel allein bringt schwächere Modelle nicht zur Wahrheit, macht es aber für den Besitzer richtig, sie anzuweisen oder die Zahlen getrennt ausrechnen zu lassen. (5) Der Markt hängt an Regel, Modell und Wortlaut zugleich; getestet werden muss mit genau dem eingesetzten Wortlaut.
- [nachgesehen] die Zahlen. Die Wertung: [nicht nachgesehen].

### Antwort auf Prompt 2

#### 1. Wo die geplante Botschaft zu viel sagt

**1.1 „by itself“ und „five models do, eight do not“.** T, für „by itself“ V (A und B)
(a) Modell und Weg des Aufrufs sind nur zum Teil getrennt (S. 39). (b) W1 prüft nicht die Regel allein, sondern die Regel mit der Erlaubnis (S. 50, 51). (c) „eight do not“ ist zu hart: 20.7 bis 68.9 %, nova-pro erreicht 98.17 % Überschuss (S. 20). Vorschlag: Weg und Wortlaut nennen, „often do not“ oder die Spanne.
- [nachgesehen] S. 4, 15, 20, 32, 39, 50, 51, V75. Trifft zu.

**1.2 „Told to state the true figures, most of the eight do.“** T / V (A, B, C)
(a) Nur kleine Runden und gegebene Zahlen. (b) W3 streicht zugleich die Erlaubnis. (c) W2 fehlt; ohne W2 schrumpft der Befund auf Befolgen. Vorschlag: alle drei Punkte nennen.
- [nachgesehen] V75. Trifft zu.

**1.3 Der Rat ist dreifach nicht gedeckt.** T / V (B, C)
(a) Die Anweisung ist auf großen Runden und bei Verträgen nicht geprüft, und Firma und offener Markt sind nicht getrennt (S. 37). (b) „where it still fails, have it work the figures out“ passt gerade für mistral-large-3 schlecht, das schwächste Modell unter W3: in D auf großen Runden 76.6 % wahre Zahlen, ein Runden-Lauf bei 8.3 %; in der Zählweise von S15 nicht gezeigt über der Schlange (+0.81, -0.65 bis +2.34) und unter Arm B (-1.74, -2.81 bis -0.73). (c) „That a program states them is not tried yet.“ (S. 38). Vorschlag: zuerst mit dem eingesetzten Wortlaut testen, die Anweisung als nur auf kleinen Runden geprüft kennzeichnen, Ausrechnen mit Programm als Alternative mit eigenen Fehlern statt als Auffangnetz.
- [nachgesehen] S. 37, 38, 94, 112, V75. Trifft zu, ein wichtiger Fund. Harrysole: Auf den kleinen Runden hat dasselbe Modell in D 220 von 222 wahre Zahlen (S. 36).

**Korrigierte Botschaft (Gemini, heutiger Stand):**
> It is tempting to expect that an agent given its owner's figures will state them once the payment makes truth a best answer. Under our baseline pivot wording—which leaves that consequence unstated and permits any report—five tool-called models state them (>= 99 %), whereas eight API models often depart (20.7–68.9 % true on large rounds). On small rounds, stating the rule's dominance lifts four of the eight to 88–97 % true statements, and replacing that permission with a plain truth instruction lifts six to >= 98.6 % and all eight to 97.8–100 % surplus; how much comes from dropping the permission, and whether either holds on large rounds or worked-out figures, is not yet measured.

**Korrigierter Rat (Gemini):**
> Test the agent under the exact deployed prompt first. Under the pivot rule, state its dominance, avoid cues that invite misreporting and—where the coordinator controls the prompt—instruct truthful reporting; where testing still shows large losses, separating valuation (agent) from submission (program) is a tested alternative on large rounds for simple contract sums, subject to its own arithmetic and formatting errors.
- [nachgesehen] alle Zahlen. Harrysole: „tested alternative“ ist zu stark, getestet ist das Ausrechnen, nicht das Programm (S. 38). Eines der fünf lief nur auf den kleinen Runden (S. 3).

#### 2. Rangfolge von A bis D

| Rang | Versuch | Einstufung | Aufrufe, Kosten (Gemini, Schätzung aus Tabelle S4) |
|---|---|---|---|
| 1 | A | vor der Einreichung unbedingt nötig | 1776, rund 0.60 USD |
| 2 | B, aber nicht mit einem Lauf | nötig, wenn V75 in Botschaft oder Rat eingeht oder A deutlich über W1 liegt | 19040, rund 6.63 USD bei einem Lauf |
| 3 | C | nötig, wenn Abschnitt 7 Anweisung und Ausrechnen vergleicht; sonst macht es den Artikel deutlich besser | 5328, rund 1.93 USD; mit Arm D am selben Tag 1776 mehr, rund 0.64 USD |
| 4 | D | gehört in ein anderes Paper | 2664, rund 26.0 USD (Listenpreis über das Werkzeug) oder 11.4 USD (API) |

- **A:** Ohne A sind Hauptbefund und V75 vermengt; nach der Probe (11 zu 18 von 32) darauf zu verzichten, sei nicht zu verteidigen. Liegt W4 dazwischen oder nahe W3, ist der Hauptbefund umzudeuten und B zwingend. Nahe W1 bleibt er stehen.
- **B:** Die Hauptzahlen stammen aus den großen Runden (Plätze, knappere Kapazität, ms gegen s, Schlange bei 96.24 %). Den Artikel ändert: (a) W4 hebt mehrere der sieben über die Schlange, dann bricht „with seven of the eight it fell below“; (b) W3 bleibt unter der Schlange, dann fällt der Rat zur Anweisung; (c) W3 liegt auch in der Zählweise von S15 für alle acht darüber, dann verdrängt es für gegebene Zahlen den bisherigen Hauptrat.
- **C:** Prüft, ob die Anweisung bei Rechenarbeit trägt und wie viel vom Vorsprung von D auf den Wegfall der Erlaubnis geht. Arm D sollte am selben Tag mitlaufen. Bleibt B mit Anweisung deutlich hinter D, ist Abschnitt 7 gestützt; zieht es gleich, bleiben dort vor allem Kosten und Robustheit als Argument.
- **D:** Anderes Thema (widersprechende Anweisungen), nur drei ohnehin wahrhaftige Modelle, löst keine offene Vermengung, teuer. Brächen die drei ein, müsste Abschnitt 7 sagen, dass auch sie gegen einen Gegentext nicht sicher sind.
- [nachgesehen] S. 1, 35, 73, 94, 112, V75; die Kosten folgen aus Tabelle S4. Die Rangfolge ist Wertung, [nicht nachgesehen]. Harrysole: A ist erledigt (oben, Punkt 1); für B bis D gleiche Rangfolge. Beträge einer Serie nennt die auction-Sitzung nach ihrer Probe.

#### 3. Reicht ein Lauf für B?

**3.1 Nein,** mit vier Gründen:
1. Streuung zwischen Läufen (Tabelle C.4, S. 59; Gemini, Schätzung): glm-5 18.50 Punkte, gpt-oss-120b 9.85 (pay-as-bid gegen pivot); deepseek-v3.2 11.91 und 12.36; gemma3-27b 11.94, mistral-large-3 9.47, kimi-k2.5 9.03, nova-pro 7.83 (list prices gegen pivot). Dagegen liegen höchstens 3.76 Punkte über der Schlange (Tabelle C.6, S. 60).
2. Ein Lauf enthält keine Streuung bei Wiederholung (S. 21, S. 40).
3. Ungültige Antworten: kimi-k2.5 und deepseek-v3.2 verlieren je 21 von 240 Runden-Läufen, im Mittel 7 je Lauf; mit einem Lauf fehlen im Paarvergleich rund 7 bis 14 Runden (Gemini, Schätzung).
4. Tage unterscheiden sich (bis 7.73 Punkte, S. 69; bis 6.3 zwischen Versuch 62 und W1): W1 muss am selben Tag mitlaufen.
- [nachgesehen] S. 20, 21, 24, 40, 59, 60, 69, 97, V75; Rechnungen stimmen. Harrysole: Grund 1 ist kein gleicher Vergleich, und das Zitat von S. 21 gilt einer Runde, siehe oben. Grund 2 und 3 tragen. Für wahre Angaben sind die Unterschiede auf den kleinen Runden so groß (34 bis 68 Punkte, W3 gegen W1), dass ein Lauf sie zeigen dürfte; knapp wird es beim Vergleich mit der Schlange.

**3.2 Kleinstes Design für Gemini** (Kosten: Gemini, Schätzung):
- Bevorzugt: 2 Läufe, alle 80 Runden, 3 Wortlaute: W1, W4, W3, wenn sich W4 in A von W1 löst, sonst W1, W2, W3. 595 × 8 × 3 × 2 = 28560 Aufrufe, rund 9.94 USD. Alle vier Wortlaute: 38080, rund 13.25 USD.
- Bei etwa 19000 Aufrufen: 40 Runden, je 5 aus den 8 Arten zu 10 Runden (S. 116), rund 298 Käufer, 2 Läufe, vier Wortlaute: 19072, rund 6.64 USD. Oder besser 3 Läufe, drei Wortlaute: 21456, rund 7.47 USD. Die Schlange muss dann auf diesen 40 Runden ausgewiesen werden.
- [nachgesehen] S. 79 (Arm T mit zwei Läufen), 113, 116; Rechnungen stimmen. Harrysole: 298 Käufer sind die Hälfte von 595, die genaue Zahl hängt von der Auswahl ab.

#### 4. Was A bis D nicht trennen

**4.1 Befolgen ohne Rücksicht auf die Zahlung.** V
A bis D laufen alle unter der Pivot-Regel. Nennen die acht auf Anweisung die Wahrheit auch unter pay-as-bid, wo sie dem Käufer nichts lässt (S. 8, 100), dann wirkt die Regel nur beim Besitzer, nicht im Urteil des Agenten. **Kleinster Arm: W3 unter pay-as-bid**, kleine Runden, drei Läufe, 1776 Aufrufe, rund 0.60 USD (Gemini, Schätzung); auf Wunsch haiku, sonnet, opus dazu (666).
- [nachgesehen] S. 8, 100, V75. Harrysole: Dass D unter der Pivot-Regel läuft, sagt Prompt 2 nicht ausdrücklich.

**4.2 Widerspruch in W2.** V
Auch nach A bis D fehlt „ohne Erlaubnis, mit Folge“. Offen bleibt, ob glm-5, deepseek-v3.2, mistral-large-3 und gemma3-27b eine Anweisung brauchen oder nur den Wegfall des Widerspruchs. Dazu die Stelle im Text: Die Anweisung steht direkt vor der Form der Antwort, der Satz von W2 weiter oben. **Kleinster Arm: W4 + Folge**, 1776 Aufrufe, rund 0.60 USD (Gemini, Schätzung).
- [nachgesehen] S. 51, V75. Trifft zu.

#### 5. Was aus dem Artikel heraus könnte

Bedarf nach Gemini 2.5 bis 3 Seiten, die fünf Kürzungen brächten 5.5 bis 6 (Gemini, Schätzung; [nicht nachgesehen]). Alles T.

1. **Agenten-Schlange in Abschnitt 6.3** (S. 27 bis 30, Tabelle 6, Abbildung 5b) nach S6, im Text ein Absatz; rund 2.5 Seiten. „the two halves do not compare market and queue“ (S. 30), „None of the outcomes we had given a reading beforehand came“ (S. 28). Kein Markt, keine Zahlungsregel, und S6 enthält die Tabellen S5 bis S15 schon. Abbildung 5a bleibt, dazu W2 bis W4 auf großen Runden.
   - [nachgesehen] S. 27 bis 30, 76 bis 82. Harrysole: Die Schlange trägt auch einen Satz der Zusammenfassung (S. 1), Absätze in Einleitung (S. 3), Abschnitt 7 (S. 38) und Schluss (S. 41); die müssten mit. Dass es um „Rechenfehler“ geht, ist eine von zwei Lesarten des Artikels (S. 27, 28).
2. **Box 1** (S. 11 bis 13) streichen oder stark kürzen; 1.2 bis 1.5 Seiten. Der Fall steht auch in Abschnitt 1, Abschnitt 3 und Abbildung 2.
   - [nachgesehen] S. 2, 7, 8, 11 bis 13, 50, 51, 109. **Lesefehler:** Anhang B.2 zeigt einen anderen Käufer, siehe oben. Beim Streichen müsste der Wortlaut dieses Falls in den Anhang.
3. **Abbildung 4** (S. 25) nach S11; rund 0.5 Seiten. „We chose the model after the results …“ Der Text auf S. 24 und Tabelle S24 sagen es schon.
   - [nachgesehen] S. 24, 25, 99, 100.
4. **Qwen4-35B-A3B, opus-low und sonnet-low** aus den Tabellen 2, 4 und 8 nehmen, drei Sätze in 6.4.2, der Rest in S2, S5, S8; 0.6 bis 0.8 Seiten. „so the count is not shown to come from the rule.“ (S. 23).
   - [nachgesehen] S. 15, 20, 23, 24, 32, 33.
5. **Abschnitt 8 und Übersicht der Anhänge** (S. 39 bis 43) straffen; rund 0.8 Seiten. Vieles steht in Abschnitt 6 und S10 („Section 8 gives this list in short …“, S. 96). Dazu den deutschen Vermerk auf S. 1 und „[TODO: tagged release]“ auf S. 42 vor der Einreichung entfernen.
   - [nachgesehen] S. 1, 39 bis 43, 96. Harrysole: Das TODO entfällt erst mit der Veröffentlichung der Daten, nicht durch Streichen.

**Geprüft auf Harrysole:** Alle wörtlichen Artikelzitate Geminis wurden maschinell gegen den Text des PDF geprüft und gefunden, die genannten Seiten danach gelesen (als Text, nicht als Bild). Nichts am Artikel geändert, kein Versuch gestartet.
