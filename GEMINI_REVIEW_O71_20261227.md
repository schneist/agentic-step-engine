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

(Von der Session auf Harrysole: benutztes Modell, wie das PDF gelesen wurde, was nicht gelesen wurde, dann das Gutachten nach den neun Fragen.)
