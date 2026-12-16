---
type: plan
title: "Gliederung des gekürzten Artikels (Paper 1) nach der Bewertung vom 16.12."
status: draft
updated: 2026-12-16
topic: O#71
---

# Gliederung Paper 1 (Vorschlag, 16. Dezember)

Grundlage: [Bewertung von Aufbau und Umfang](bewertung-umfang-2026-12-16.md); Nutzer: „Outline first“. Noch keine
Änderung am Entwurf. Wortziele ohne Tabellen; heute etwa 13 400 (Zählung des Lesers). Englisch wie der Artikel.

**Title** unchanged: *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Abstract** (~190 words). Opens: "When AI agents buy computing work on behalf of people, a market can only allocate
it well if the agents say what the work is worth." Then: the exchange, three rules, the direction of misreports,
truth under the pivot rule (four models, two providers), the cost of misreports, the deficit under discounts,
Proposition 2, clearing at list prices. No numbers for fee, share or Threshold.

| § | Section | Words | What stays | What goes (where) |
|---|---|---|---|---|
| 1 | Introduction | 900 | motivation, the question, three rules, main finding, 3 contributions | session-savings paragraph (one sentence), queue paragraph, "What we add", contribution 4 cut to one sentence |
| 2 | Related work | 750 | LLMs as bidders, compute markets, deficit literature | "Inside a firm" (cut), "Price discovery" to one sentence |
| 3 | The exchange | 450 | stages all-or-nothing, suppliers' offers with discounts | "Why a discount" to ~80 words + pointer to supplement |
| 4 | Three prices | 700 | three rules, Proposition 1, the deficit, Proposition 2, pivot at list prices | fee, share, Threshold and Examples X, Y (Paper 2) |
| 5 | Experimental design | 650 | rounds, models, runs, measures, baselines; checks in 60 words | cost to one sentence + supplement; German note removed |
| 6 | Results: truth follows the price | 1800 | 6.1 three directions + trap + disguised wordings (Table 1), 6.2 cost of misreports vs queue and planner (Figure 1), 6.3 same across models and runs (Table 2), 6.4 tokens (Table 3) | queue decomposition and 13 priority rules, cost of time (supplement); program-call anecdote |
| 7 | Results: who pays for truth | 1300 | income of the operator, deficit in the application, Table 4 with rows pivot and pivot at list prices; *optional*: one paragraph + one row on the share rule for opus | 58 short rounds, rewordings, side-by-side, Threshold, fee details (Paper 2); outside money (cut) |
| 8 | Discussion | 500 | rules LLM agents will face; recognising the rule vs deriving the answer | firm paragraph (cut) |
| 9 | Limitations | 450 | models, wording, drawn rounds, fixed suppliers | repeated caveats of who pays, sessions, queue |
| 10 | Conclusion | 200 | the two findings, open questions | the ~15 repeated numbers |

Total about 7 900 words plus tables 1 to 4 and Figure 1.

**Appendices in the paper:** A proofs (Example 2 optional), B wording (one full prompt + differences per rule),
C the application behind Section 7 (C.1 short, C.2 if the share row stays).

**Supplementary material:** rest of B, C.3 to C.5, D (cost and duration), E (sessions), F (queue decomposition).

**Paper 2 (later or workshop):** fee, share, Threshold; trials 53, 54, 55 and 60; the earlier small-round series of
the covered rule (trials 35, 37, 38). Open there: payment and wording not separated, one model, different days.

**Style rules for the rewrite:** standard terms once (truthful report, unilateral deviation, ex-post individual
rationality, budget deficit), then plain words; each number once in the results, at most once more in abstract or
conclusion; no script paths, trial numbers or research history in the main text; rates in tables instead of counts in
paragraphs.

**Process:** abstract, title, main statements and contributions go to an independent reader before the rewrite
(L#40, L#58); new sentences go to a second reading (L#70); no new model calls needed.
