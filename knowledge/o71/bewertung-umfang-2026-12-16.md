---
type: review
title: "Bewertung von Aufbau und Umfang des Artikels „The Price of Asking“ durch einen unabhängigen Leser"
status: recorded
updated: 2026-12-16
topic: O#71
---

# Bewertung von Aufbau und Umfang (16. Dezember)

Anlass: Der Nutzer las das PDF zum Korrekturlesen (Haupttext und Anhänge A bis F aus `entwurf-preis-des-fragens.md`
auf `09ab34d`) und fand den ersten Satz der Zusammenfassung ohne Zusammenhang und das Ganze „more like a thesis than
a paper“; auf die Frage nach dem Umfang der Kürzung: „do a deeper assesment“. Den Einstieg hat er gewählt:
„When AI agents buy computing work on behalf of people, a market can only allocate it well if the agents say what
the work is worth.“ (Leitstand `entscheidungen/ase-artikel-einstieg`).

Leser: ein Sprachmodell als Helfer der Sitzung, ohne die Einschätzung der Sitzung, mit dem Auftrag einer
strukturellen Bewertung wie ein Handling Editor von JAAMAS. Gelesen: Haupttext ganz, Anhänge nur Überschriften,
Anfänge und Tabellenunterschriften. Von der Sitzung am Text nachgeprüft: §7.1 hat 4179 Wörter (`wc -w`), der
Haupttext 14523 (mit Überschriften des PDF-Quelltexts; der Leser zählte 14382 ab der Zusammenfassung), die deutsche
Notiz „[Gerechnet: …]“ steht in §5, im Haupttext stehen 7 TODO, „we did not“, „not measured“ und „the runs do not
show“ 12-mal. Nicht nachgeprüft: die übrigen Wortzahlen je Absatz und die Zahl der Wiederholungen. Aufgefallen bei
der Nachprüfung: Für die wiederholten Aufrufe nennt der Text „1107 of 1107“ (zweimal) und im Schluss „all 738
repeated calls of three of them“; ob beides zu verschiedenen Mengen gehört, ist ungeprüft.

## Bericht des Lesers (wörtlich)

I read the main text in full and skimmed the appendices (their headings, opening paragraphs and table captions). I edited nothing and ran only `wc` and `grep`. All word counts come from `wc -w` and include headings and table rows unless I say otherwise; they are marked (counted).

**Overall size:** the main text runs from the Abstract to the end of §9 and has 14,382 words (counted), or 13,438 without table rows (counted). The appendices have 19,772 words (counted). §7.1 alone has 4,179 words (counted), which is 29 % of the main text.

### 1. Core contribution

**Main finding:** The same LLM agents faced the same rounds of a two-sided exchange under three payment rules: free (list prices), charged (pay-as-bid) and pivotal (the Clarke pivot). Each model misreported in the direction the rule rewards. Under the pivot rule all four models, from two providers, reported truthfully in 2,380 of 2,380 cases and in 1,107 of 1,107 repeated statements. So the outcome no longer depended on which model answered or on which run it was. The trap rule (a pivot rule with a tenth of the stated worth added) is what makes this more than "the models recognise VCG", so it is part of the core.

**Second finding:** Quantity discounts, which the paper motivates with measured savings from shared sessions, give the pivot rule a deficit. Proposition 2 shows that no efficient, truthful rule in which no buyer is worse off than by staying away collects more. Clearing at list prices keeps both guarantees for about 1 % of surplus, and the models stay truthful under it (2,569 of 2,574 statements).

Everything about the rules that pass the shortfall to the buyers (the fee, the covered rule, the Threshold rule, the rewordings) is a third story. In my view it is not yet resolved: the effect rests on one model, and the role of the wording is open.

### 2. Section by section

- **Abstract, 250 words (counted).** Job: frame the paper. Problem: the first sentence ("When work competes for scarce compute…") does not say that LLM agents report on behalf of owners. "The buyer, human or model" confuses the reader. The setting becomes clear only in sentence 4. About 45 % of it (from "But truth has a price") is the deficit and the three buyer-charged rules. Verdict: rewrite to about 180–200 words. Open with "LLM agents increasingly report values to allocation mechanisms on behalf of their owners; do rules designed for rational agents elicit the truth?" Then give the core result, then Proposition 2 and pivot at list prices in one sentence each. Drop the numbers for the fee, covered and Threshold rules.
- **§1 Introduction, 1,647 words (counted).** Essential: the motivation paragraph, the elicitation paragraph, the three bullets and the paragraph with the main finding. Secondary: the paragraph on complements and session savings (234 words, counted); the queue paragraph, which repeats contribution 2; the "What we add" paragraph, which duplicates the contributions; and the firm sentence that ends the first paragraph. Contribution 4 is 399 words (counted). It is a results section in miniature. Verdict: shorten to about 900 words. Contribution 4 should be about 60 words.
- **§2 Related work, 979 words (counted).** Keep LLMs as bidders, compute markets and the deficit literature. Cut or reduce "Inside a firm" if the firm argument goes (see §7). Reduce "Price discovery" to one sentence. The search of the EC proceedings is still a TODO. A reviewer will check it. Verdict: about 750 words.
- **§3 The exchange, 598 words (counted).** Keep. "Why a discount" is 268 words (counted). Cut it to about 80 words with a pointer to Appendix E. The economies-of-scope argument is not used later.
- **§4 Three prices, 1,065 words (counted).** Keep the rules, Proposition 1, the deficit, the statement of Proposition 2 and pivot at list prices. The paragraph on the fee, covered and Threshold rules, with Examples X and Y, is 459 words (counted). Keep about 100 words of definitions and move the examples to Appendix A. Verdict: about 650 words.
- **§5 Experimental design, 1,120 words (counted).** Keep Rounds, Models, Runs, Measures and Baselines. "Checks" (180 words, counted) can be 60 words. "Cost" (272 words, counted) should be one sentence plus a pointer to Appendix D. It contains a German internal calculation note, "[Gerechnet: …]" (146 words, counted), which must go. Verdict: about 650 words.
- **§6 Results, 2,508 words (counted).** 6.1 (447 words, counted): keep, including the trap. 6.2 (990 words, counted): shorten to about 250 words. Keep queue 96.24 %, the sequence share of at least 3.02 points and the best priority rule at 1.92 points. Move the priority-rule table and the cost-of-time paragraph (145 words, counted; Table F.6) to Appendix F. This is a side calculation without models. 6.3: keep. 6.4 (586 words, counted): keep, trimmed to about 400 words. 6.5: keep the token ratio. Cut the anecdote about the second provider's stronger model running a program (32 cases), or make it one clause. Verdict: about 1,700 words.
- **§7 Discussion, 4,386 words (counted).** 7.1 is the main problem. The paragraphs from "More short rounds" to the end of "The Threshold rule" (trials 53, 54, 55 and 60) are about 1,900 words (counted, from paragraph counts). The Threshold paragraph alone is 521 words (counted). Keep "Income" and "The deficit" with the application, Table 4, pivot at list prices, and one paragraph on the fee against the covered rule. Move the 58-round series, the rewordings and the Threshold rule to an appendix or a second paper. Cut "What does money from outside buy" to two sentences or drop it. It has an unchecked source, and its worths are assumed. Cut the firm paragraph (246 words, counted), which the paper itself says is not measured. 7.2 (204 words, counted): keep, and possibly expand on recognising the rule against deriving the answer. That is the reviewer's first question. Verdict: about 1,200 words.
- **§8 Limitations, 1,338 words (counted).** "Who pays" (404 words, counted), "Sessions" (267 words, counted) and "What the gain consists of" (194 words, counted) repeat caveats already given in the results. Verdict: about 450 words, keeping only what limits generality (models, wording, drawn rounds, fixed suppliers).
- **§9 Conclusion, 447 words (counted).** It re-reports about 15 numbers, including the whole Threshold and rewording detail. Verdict: about 200 words.

### 3. Experimental threads in the main text

**Core:** the three rules on 80 rounds with four models (Table 1, Figure 1); two disguised pivot wordings (small rounds); the trap rule (small rounds); the repeated runs on 16 rounds (Table 2).

**Supports the core:** the central-model planner (it is the values that are missing, not the planning); tokens (Table 3); operator income.

**Second story:** Proposition 2 and the deficit example; the calibrated application (C.1, trials 29, 32 and 48); the three rules around the deficit on 40 rounds (trials 50 and 52, Table 4), but only the pivot-at-list-prices row is needed for the second story.

**Third story, unresolved:** the fee against the covered rule on 40 rounds; the 58 short rounds (trial 53); the rewording (trial 54); the side-by-side wording (trial 55); the Threshold rule (trial 60); the earlier small-round measurement of the covered rule (trials 35, 37 and 38, mentioned in §7.1).

**Side findings:** the decomposition of the gain over the queue and the 13 priority rules (trial 59); the cost of time the models state (Table F.6); the second provider's program calls; the outside-money comparison; the firm argument; the session-savings measurements (trials 20, 31, 56, 57 and 58); the Edgeworth cycle (Example 2).

**Diluting, as a reviewer would see it:** trial 59's priority rules (12 of 13 tried after the first one's result); the Threshold rule; the rewordings and side-by-side series; the economies-of-scale-versus-scope session series; the firm paragraph. Each is carefully done, but each opens a question the paper cannot close. That makes the paper look like it is still searching.

### 4. Worst repetitions (main text only)

- **Gain over the queue (3.76 points, 96.24 %, 1.92):** Introduction paragraph at line 31, contribution 2, §6.2 three times, Conclusion.
- **Truth under the pivot rule (2,380; 1,107 of 1,107):** Abstract, Introduction paragraph at line 27, contribution 3, §6.1, §6.4, Conclusion.
- **Buyer-charged rules (200 of 228; 2,779 of 2,835; 2,532 of 2,574; 359 of 943):** contribution 4, §7.1 (body and the summary paragraph at line 261), §7.2, Conclusion; the abstract repeats them in words. Each number appears 4–5 times (counted with grep).
- **Proposition 2 in prose:** Abstract, Introduction (line 29), contribution 4, §4, §7.1 twice, Conclusion.
- **Wording caveats** (one rewording, written after the first results, same day, side by side, a bundle of differences, no control): appear almost word for word in §7.1 and in Limitations "Who pays".
- **Session savings (38–42 %, 14–18 %, control session):** Introduction, §3, Limitations "Sessions", Appendix E.
- **"The grid is too coarse for the fee":** §7.1 and Limitations "Single deviations on a grid".

### 5. Patterns that read like a thesis

1. **Lab-notebook provenance in the main text:** script paths, trial numbers and process notes. Examples: "drawn by `agents/abbildung1.py` in auction"; "Counted after the series, at the request of an independent reader" (Tables C.12 and E.7); the German "[Gerechnet: …]" note in §5.
2. **The history of the research instead of its result.** Examples: "Twelve further rules were tried after it"; "The two series were asked one after the other on one day, so we asked this cell again".
3. **A caveat attached to almost every number, and listings of what was not done.** Examples: "By how much they depart … we did not count"; "Whether a better priority rule exists we did not search". In the main text, "we did not", "not measured" and "the runs do not show" occur 12 times (counted).
4. **Counts strung through long paragraphs instead of rates in a table.** Example: "in 0 of 944 for haiku, 6 of 945 for sonnet and 5 of 938 for opus". Seven paragraphs exceed 300 words (counted).
5. **Home-made vocabulary where JAAMAS readers expect standard terms.** "States its own orders" is a truthful report, "taken alone" is a unilateral deviation, "voluntary" is ex-post individual rationality, "short round" is a round with a budget deficit. Example: "leave no buyer worse off than staying away". Readers must translate throughout. Use the standard term once, then keep the plain gloss if you wish.

### 6. Appendices

- **A, proofs (2,974 words, counted):** needed. Example 2 (Edgeworth cycle) is optional.
- **B, wording (2,141 words, counted):** needed for any LLM study. One full prompt plus the differences per rule would be enough in print; the rest can go to supplementary material.
- **C (5,885 words, counted):** keep C.1 (summarised) and C.2 if Table 4 stays. C.3–C.5 should go to supplementary material or to the second paper.
- **D, cost (693 words, counted):** supplementary material.
- **E, sessions (5,782 words, counted; 32 tables):** a separate technical report or a short paper of its own. The main text needs one sentence and one number from it.
- **F, gain over the queue (2,297 words, counted):** supplementary material.

### 7. One paper or two

**Recommendation: one focused JAAMAS paper, with the buyer-charged rules split off.**

**Paper 1:** the three prices, the trap and the disguised wordings; the surplus lost against the queue and the planner, with the queue decomposition in two sentences; the repeated runs and tokens; the deficit, Proposition 2 and pivot at list prices, with its LLM result (2,569 of 2,574). This is a complete story: truth follows the price, and keeping truth under discounts costs money or about 1 % of surplus.

**Paper 2 (later, or a workshop paper now):** how LLM agents respond to budget-balancing rules that lose the truthfulness guarantee (fee, covered, Threshold). The question is interesting, but the evidence does not yet separate the payment from the wording. It rests on one model, the rewording was written after the first results, and the Threshold series ran on a different day from the fee series. Adding these to Paper 1 weakens it, because they end in "the runs do not show".

The session-savings series could be a third, short empirical note, or stay as supplementary material.

**Target length for Paper 1:** about 8,000–9,000 words of main text without tables, against 13,438 now (counted), with 3–4 appendices.

**Uncertain:** Whether JAAMAS reviewers would rather see the covered-rule result for opus kept as a short paragraph, as evidence that the guarantee matters. I would keep one paragraph and one row of Table 4. I did not read the appendices line by line. My appendix verdicts rest on their structure, captions and openings.

Before this goes to a reader or is submitted, the draft still needs: the German note in §5 removed; the open TODOs closed: the EC proceedings search, the Smith 1956 and Ballard citations, the Declarations, the second provider's costs, and the data link.
