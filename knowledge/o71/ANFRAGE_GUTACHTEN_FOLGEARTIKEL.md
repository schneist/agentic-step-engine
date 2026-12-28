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

Noch keine. Harrysole trägt sie hier ein.
