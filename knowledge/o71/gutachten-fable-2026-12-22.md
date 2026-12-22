---
type: review
title: "Gutachten zu Paper 1 (Fable-Agent, 22.12.), wörtlich, mit Nachprüfung und Rahmen"
status: draft
updated: 2026-12-22
topic: O#71
---

# Gutachten zu Paper 1 (22. Dezember) und was daraus folgt

Auftrag des Nutzers, 22.12.: „do a fable review agent“. Gelesen: `entwurf-paper1.md` auf main 07e684f (letzte Änderung
3979a98), Anhang A und B. Ein Agent im Container der Review-Sitzung, nur lesend, ohne auction und Rohdaten.
Diese Datei ändert den Entwurf nicht.

## Entschieden vom Nutzer (22.12.)

- Paper 1 hat Vorrang, erste vollständige Fassung möglichst vor Jahresende („paper is prio preferably before the end of
  year to have a first complete version“).
- Rahmen: „a truth-rewarding rule alone doesn't make agents truthful, and can do worse than simpler rules is good“. Die
  Trennung in fünf und acht Modelle wird Beleg, nicht Hauptaussage.

## Vorgeschlagen, vom Nutzer nicht einzeln bestätigt

1. Zuerst die Leseweise der Antworten (letzte vollständige Antwort zählt) an den betroffenen Versuchen mit beiden Weisen
   auswerten; danach eine Regel wählen, Tabellen angleichen. Die Frage dazu steht beim Nutzer in der auction-Sitzung.
2. Intervalle zu Tabelle 2 bis 5 (Käufer bzw. Runden neu gezogen), dazu je Modell die **gepaarte** Differenz des
   Überschusses pivot minus pay-as-bid und pivot minus Listenpreise, nur über Runden, die unter beiden Regeln gültig sind.
   Der zweite Teil des Rahmens („can do worse“) steht erst im Text, wenn diese Differenzen ihn tragen; sonst wird er
   enger gefasst.
3. Neue Aussagen erst in die Vorlage (`gegenpruefung-jaamas-paper1.md`, `tools/vorlage-probe.py`), dann Titel,
   Zusammenfassung, Einleitung, Schluss; danach zweites Lesen.
4. Anhang B mit den fehlenden Wortlauten neu erzeugen (Kontrolltexte, ohne Zahlung, Verträge A bis D, erklärte
   Zeitkosten); Anhang A auf Proposition 1 kürzen; Abschnitt 6.2 straffen.
5. Keine neuen Versuche für diese Fassung. Der Entwurf wird nur in der auction-Sitzung geändert; die Review-Sitzung
   liefert Abschnitt 2 (offene Themen) und die Literaturliste als eigene Datei.

## Nachgeprüft am Entwurf

- Zeile 387: Tabelle 3 zeigt sechs Rückgänge und zwei Anstiege, der Text sagt vier und zwei. Ohne qwen3-235b (Auswahl)
  und gpt-oss-120b (27.98 gegen 27.53) wären es vier; das wäre zu sagen.
- Tabelle 4, Überschuss Listenpreise minus pivot: qwen3-235b 22.43, gemma3-27b 39.26, glm-5 8.33, Qwen4 1.98 Punkte.
  Pay-as-bid liegt bei sechs der acht über pivot. Nicht gepaart, ohne Intervall.
- mistral-large-3: 23.4 auf 66.7 % (Tabelle 6).
- Anhang B enthält die genannten Wortlaute nicht (grep); eine Literaturliste fehlt.

Vorbehalte zum Gutachten: „comprehension or format failure“ (Punkt 1) ist nicht gemessen und gehört nicht als Tatsache in
den Text. Dass die Modelle der Werkzeuge unter pay-as-bid kaum die eigenen Aufträge nennen (Stärken, Punkt 2), gilt nicht für haiku (198 von 594), und Tabelle 4 hat vier Modelle der
Werkzeuge, nicht fünf. Die zu Unrecht ungültigen Antworten konnte der Agent nicht sehen.

## Bericht (wörtlich)

### Referee report: "The Price of Asking" (entwurf-paper1.md, main at 07e684f)

#### Verdict

**Major revision.** The numbers are internally consistent and the paper is unusually honest about its confounds. But three things stand in the way:

1. The headline contrast (five tool-called models vs. eight API models) is confounded by design, and the paper's own arms show the eight's level moves 30–43 points with wording.
2. Tables 2–4 carry no uncertainty.
3. The text is a lab log rather than a paper: no reference list, appendices not cut, and the control and contract prompts are missing.

None of this needs new model calls for a first complete version. Items 1 and 3 are text work; item 2 is a recomputation from existing data.

#### Strengths

- **The design idea is good.** Three "prices of a statement" plus scaled and shifted pivot payments separate "keeps the given figures" from "moves to the best ones".
- **The charged arm is the best evidence that the five respond to the rule.** They hit 595 of 595 under pivot but 1, 4 and 7 of 595 under pay-as-bid (Table 4), so neither an honesty norm nor the organisation's guidelines explains their truthfulness. This deserves to be said outright.
- **Section 6.5 (figures from contracts) answers the "they just echo" objection** for haiku, sonnet and opus.
- **Denominators, invalid answers and unseparated readings are reported throughout.**

#### Findings, by severity

**1. The level of the eight is a property of one wording, but the abstract and conclusion present it as a property of the models as called.** (L34–35, L72–74, L818: "20.7 to 68.9 %")
- The paper's own data show the fragility: renaming figures as contracts moves mistral-large-3 from 23.4 to 66.7 % (Table 6); a 139-word system text moves gemma3-27b by 34 points (Table 3b).
- The question tells every model "You may state the true figures or any others; the exchange cannot tell" (B.1), and no arm removes it (admitted at L798).
- Seven of the eight do not shade when charged (L521), so their departures look like comprehension or format failure, not responses to incentives.
- Fix: say in the abstract and conclusion that the eight's level holds for one JSON-only wording and moves by up to 43 points under rewording; rename "misstate" to something like "do not return" where no incentive reading is supported.
- Text only; a no-invitation arm would be a new experiment, for the submission version.
- Partly raised before (the wording limitation in §8); not resolved in abstract or conclusion.

**2. No intervals for Tables 2–4, yet "seven of eight" claims rest on them.** (L276 TODO, L777)
- "Urgency costs more than worth for seven of eight" includes nova-pro at 1.10 vs 0.74 points (Table 5).
- "Below the queue" and "six of eight below pay-as-bid" are likewise bare point comparisons.
- Fix: bootstrap clustered by round for Tables 4 and 5 and the queue difference; count only models whose interval excludes zero.
- Recomputation from existing data; not checkable here. Raised before (the TODO); unresolved.

**3. The queue comparison is in the abstract but is not like-for-like, and the testbed leaves under 4 points of headroom.** (L36–37, L76–77, L581–586, L818)
- The queue is given truthful buyers; the market is given the models' statements.
- The queue reaches 96.19–96.42 % of the optimum, so the market can gain at most about 3.8 points in these rounds.
- The motivating sentence "a market can ration it by urgency only if…" is therefore weakly supported by this generator.
- The urgency-vs-worth sizes (Table 5) are also generator-dependent.
- Fix: keep the "true figures" qualifier, add "in these drawn rounds", and move the comparison out of the abstract or flag it as an upper bound for the queue.
- Text only. Raised before (earlier points 5 and 10); the qualifier is present, the headroom caveat is not in the abstract.

**4. The abstract omits the fourteenth model, which cuts against its framing.** (L32–38 vs L403–412, L511)
- Qwen4-35B-A3B, with no tool, no system text and no reasoning, states its own orders in 88.2 % (small rounds) and 83.5 % (large rounds).
- That is above every one of the eight and is the only evidence against "bare API means low".
- Fix: one sentence in the abstract.
- Text only. An earlier reading deliberately removed it; I disagree.

**5. Unpublished results the tables imply but the text underplays.**
- Pivot surplus is below pay-as-bid for six of the eight (stated once at L525, recomputed and correct).
- Pivot surplus is below list prices for three of the eight (glm-5, qwen3-235b, gemma3-27b) and for Qwen4 (92.92 vs 94.90). This is nowhere in the text.
- For a mechanism-design reader this is the sharpest result: with these agents the incentive-compatible rule is not the best rule.
- Fix: state it with the caveat that the round-runs differ between rules.
- Text only. Not found in the earlier review.

**6. "Two of the five" understate without a payment rule: thin evidence, and the qualifier is dropped later.** (L80–82 qualified; L738–739 and L821 unqualified)
- opus does so only in the text-replaced arm (127 of 222), which also changed account, day and tool version; with the tool's text it is 203 of 222.
- gemini-neon-high rests on 41 buyers in one run.
- Fix: carry the qualifier into §7 and §9.
- Text only.

**7. Proposition 1 is correct, but the scope in the main text is looser than in Appendix A, and the controls have no stated result.**
- Parts (a) to (c) are standard VCG and the proofs in A.2 hold; I checked (c) by hand (removing b's runs on a place delays no one; additivity gives c_b).
- L170–173 omit the appendix assumptions: known workflows, amounts only, exact optimisation.
- Part (b) holds for the *stated* v_b, net of time costs, so "worth to it" is true only for a truthful buyer.
- "Best statement is about half / worth ∓ 100" (L194–199) does follow: utility is 2[(v/2)(x) + S₋b(x)] − const, and v(x) − 100·n(x) + S₋b(x) − const. But it is only asserted plus a solver check against the others' *true* statements.
- Fix: add a two-line corollary to Appendix A with the integer and "worth at least 1" caveats.
- State up front that truth remains a best statement for 58 and 69 of 74 buyers under the scaled payments, so the control bites on 16 and 5 buyers.
- Text only. The 58/69 point was raised before; the corollary was not.

**8. Appendices do not match the paper.**
- Verified by grep: anhang-b.md contains none of the scaled, shifted, inert-sentence or no-payment texts, none of the contract wordings A to D of §6.5, and not the "costs of time explained" or "taken out" texts. L846–848 claim the control texts are there.
- B.2 and B.4 hold material for the other paper (fee, covered rule, central model).
- B.3 was not compared against sent files.
- anhang-a.md is still the companion paper's appendix (Proposition 2, Examples X/Y/2, German notes) and says the proof was read only by a language model.
- Fix: regenerate B and cut A to A.1–A.2 plus the corollary.
- Regeneration needs the auction repository; not doable here. Only the "explained" wording was flagged before.

**9. No reference list, and the novelty claim excludes EC.** (L127–131)
- Citations carry internal marks (FT/ABS/META) and there is no References section.
- The claim "to our knowledge" leaves out the EC proceedings, the main venue for this topic.
- Open related-work topics are already named in the TODO.
- Fix: build the list, drop the marks, do the EC search or weaken the claim.
- Text and literature work. EC was raised before; unresolved.

**10. Small inconsistencies** (everything else recomputed and agreed):
- L387 "the surplus lost falls for four models and rises for two": Table 3 shows six falls (kimi, glm, deepseek, qwen3\*, gpt-oss by 0.45, gemma) and two rises. Say which were excluded, or correct it.
- L325 "2 of 46": 16 buyers × 3 runs is 48; the two invalid answers are not mentioned. Explained in the earlier review, not in the text.
- L376 and L385 "near the spread between runs": the spread is never given, and 15.4 points is called "near" it.
- L239 "fourteen models" vs "thirteen" in the abstract and contributions: consistent only once Qwen4 is named.
- L69–71: the sentence "All five state… in almost every case" is duplicated.
- L603: the 218 and 222 are the text-replaced rows; say so.

**11. Readability.** About 13,400 words from title to conclusion.
- §6.2 is a single block of about 2,000 words, with one paragraph (L429–450) carrying roughly 25 numbers.
- Table 1 cells are paragraphs.
- Non-standard terms: "best answer" (dominant strategy), "voluntary" (individual rationality), "places", "own orders", "way of calling", "the five / the eight", "round-runs", "draw the buyers again" (bootstrap); "read this way" appears 7 times.
- Give the standard term once and keep it.
- Move to the supplement: the low-effort probes (L394–401), machine and power-failure details (L455–458, L773–774, L786–789), the other-account repetition (L673–683), most of the crossed-arm narrative (keep Table 3b and three sentences), and script names in captions.
- Add a schematic of a round and a bar figure for Table 5.
- Raised before in the same spirit for the older draft; the new draft has the same problem in §6.2.

**12. Reproducibility and declarations.**
- Snapshots not recorded (L250); sampling defaults TODO (L256).
- Providers are anonymised while model names identify them; decide one way.
- Declarations TODO (L833–841).
- "The author checked every statement" should be true before it is signed.

#### Must-fix before 31 December (no new model calls)

- Abstract, introduction and conclusion scoping: findings 1, 3, 4, 6.
- Intervals: finding 2.
- The pay-as-bid and list-price sentence: finding 5.
- Corollary and scope of Proposition 1: finding 7.
- Appendix A cut and Appendix B completed: finding 8.
- Reference list: finding 9.
- The L387 and L325 fixes: finding 10.
- §6.2 restructured: finding 11.
- TODOs closed or turned into stated limitations.

#### Can wait for the submission version

- An arm without "the exchange cannot tell".
- The eight on the large rounds with room to reason.
- Tool models without their tool.
- More congested rounds.
- The EC search, if the novelty claim is weakened meanwhile.
- Figures beyond Figure 1.
- Human proof-reading of Appendix A.

#### What I read, recomputed and did not check

**Read:** entwurf-paper1.md in full (850 lines), anhang-a.md and anhang-b.md in full. After writing the findings, I grepped gegenpruefung-jaamas-paper1.md and read the first 80 lines of bewertung-umfang-2026-12-16.md, only for the "raised before" marks.

**Recomputed** with `/tmp/claude-0/s/656752988802/scratchpad/fable-review/check.py`. All of these agree with the text except L387:
- Every percentage in Tables 2/3 (JSON-only) and Table 6, and the Table 4 pivot shares (20.7–68.9).
- Small-vs-large rank correlation 0.95 and the 12.9-point maximum.
- Table 5: parts sum to the loss, loss equals 100 minus Table 4 surplus, 1846 round-runs, 7 of 8, the without-gemma figures.
- "Six of eight below pay-as-bid" and "four more often under pay-as-bid".
- Qwen4: 83.5 / 74.6 / 74.5 %, and the differences 8.93, 9.01, 14.63, 12.59, 26.66, 13.51.
- Table 3b: rank correlations 0.90, 0.95, 0.69, 0.28, 0.48; the 7.01 maximum; the qwen3-235b 63.5 and 78.8 %.
- All §6.5 differences, including the other-account ones.
- Smaller counts: 2380, 1107, 285 = 41·5 + 40·2.

**Not checkable here** (auction repository and raw data absent):
- All paired intervals and bootstrap figures.
- Medians, token counts, zero-shares.
- The 3/1/4 counts by interval.
- Table 3 surplus columns and Figure 1 points.
- Whether the prompts in Appendix B match what was sent.
- The Lean files.
- Any citation: the arXiv numbers and titles are unverified by me.
- Whether the model identifiers correspond to released models.
