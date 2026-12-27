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
