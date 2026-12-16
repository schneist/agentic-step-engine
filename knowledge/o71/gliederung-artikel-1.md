---
type: plan
title: "Gliederung des gekürzten Artikels (Paper 1) nach der Bewertung, den ablehnenden Gutachten und Versuch 61"
status: draft
updated: 2026-12-16
topic: O#71
---

# Gliederung Paper 1 (zweite Fassung, 16. Dezember)

Grundlage: [Bewertung von Aufbau und Umfang](bewertung-umfang-2026-12-16.md), [ablehnende Gutachten und Versuch
61](gegenlesen-ablehnend-2026-12-16.md); Nutzer: „Outline first“, „control experiment“, „Ja, update the outline and
send to reader“. Noch keine Änderung am Entwurf. Wortziele ohne Tabellen; heute etwa 13 400 (Zählung des Lesers).
Englisch wie der Artikel. Zusammenfassung und Hauptaussagen gehen als Vorlage an den unabhängigen Leser
([gegenpruefung-jaamas-paper1.md](gegenpruefung-jaamas-paper1.md)).

**Title** unchanged: *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Abstract** (draft 2 in the submission to the reader, after the reader's report). Opens with "When AI agents buy
computing work for people, a market allocates it by what the agents state the work is worth." New against the first
outline: the controls of trial 61 (the top-tier model moves to the new best figures; the lowest tier keeps the given
ones); the cost of misstatements as a range by model; list prices with both ranges;
Proposition 2 no longer in the abstract.

| § | Section | Words | What stays or comes in | What goes (where), and the reviewers' fixes |
|---|---|---|---|---|
| 1 | Introduction | 900 | motivation, the question, three rules, main finding with the controls, 3 contributions | session-savings paragraph (one sentence), queue paragraph, "What we add"; contribution 4 one sentence |
| 2 | Related work | 750 | LLMs as bidders, compute markets, deficit literature; **new: strategyproof cost sharing** (Moulin and Shenker, to be read and marked before citing) | "Inside a firm" (cut), "Price discovery" one sentence |
| 3 | The market | 450 | buyers' orders all-or-nothing; suppliers post price schedules with discounts; **called "a market with posted supply schedules", not "two-sided exchange"** | "Why a discount" ~80 words + supplement |
| 4 | Three prices | 750 | **formal definitions**: type space, dominant-strategy truthfulness, ex-post individual rationality, efficiency relative to posted supply; three rules; Proposition 1; the deficit **"can run", with the general condition (sum of marginal costs below total cost)** and both discount schedules defined; Proposition 2 **as a corollary of known results, "for real amounts" at every use**, with free disposal or verifiable orders stated; pivot at list prices **as one rule that keeps both guarantees, not "the best"** | fee, share, Threshold, Examples X and Y (Paper 2) |
| 5 | Experimental design | 700 | rounds, models (**model ids, the command-line tool and its system text, effort and thinking settings, errors asked again and counted**), runs, measures, baselines; checks in 60 words | cost one sentence + supplement; German note removed |
| 6 | Results: what the models state under each rule | 2000 | 6.1 three directions (Table 1, **up under list prices for two of three models of one provider, down under pay-as-bid for all four, on average**); 6.2 **controls (trial 61): scaled pivot, inert sentence, no rule; which models move to the new best figures and which keep the given ones, also where they are not best; how often an answer names the rule (opus: 142 of 222 under pivot, 1 and 0 under the scaled words, 109 without a rule)** (new Table 2; whether the top tier works the payment out or applies a general rescaling is not separated); 6.3 cost of misstatements **as a range by model with the spread over runs**, against queue and planner (Figure 1, **intervals over rounds and runs**); 6.4 runs (Table 3); 6.5 tokens (Table 4) | queue decomposition, 13 priority rules, cost of time (supplement); program-call anecdote |
| 7 | Results: who pays for truth | 1100 | operator's income; the deficit in the application; Table 5 with pivot and pivot at list prices, **loss 0.93 % on drawn discounts and 0.98 to 8.88 % with the measured fixed part** | 58 short rounds, rewordings, side-by-side, Threshold, fee (Paper 2); outside money (cut); the optional share row (dropped: it would bring a rule back without its definition) |
| 8 | Discussion | 500 | rules LLM agents will face; **what the controls say about recognising, rescaling and working out, and the probe that would separate them** | firm paragraph (cut) |
| 9 | Limitations | 500 | one provider in the controls and the free rule; one wording family; drawn rounds; fixed suppliers; **one-shot calls without feedback**; **the share rule on rounds without a discount, where it pays as the pivot rule and opus still states less (35 of 110), not explained by trial 61** | repeated caveats of who pays, sessions, queue |
| 10 | Conclusion | 200 | the two findings, open questions | the ~15 repeated numbers |

Total about 8 070 words plus tables 1 to 5 and Figure 1.

**Appendices in the paper:** A proofs (Example N with free disposal or the assumption stated; Example 2 optional),
B wording (one full prompt + differences per rule, including the five texts of trial 61), C the application behind
Section 7 (C.1 short).

**Supplementary material:** rest of B, C.2 to C.5, D (cost and duration), E (sessions), F (queue decomposition).

**Paper 2 (later or workshop):** fee, share, Threshold; trials 53, 54, 55 and 60; trials 35, 37, 38 on the covered rule.

**Further measurements that would strengthen Paper 1 (not decided):** the controls of trial 61 for the second
provider's model (on the user's computer); the free rule for the second provider; a two-level bootstrap for Figure 1
(no model calls).

**Style rules for the rewrite:** standard terms once (truthful report, unilateral deviation, ex-post individual
rationality, budget deficit), then plain words; each number once in the results, at most once more in abstract or
conclusion; no script paths, trial numbers or research history in the main text; rates in tables instead of counts in
paragraphs.

**Process:** abstract, title, main statements and contributions go to an independent reader before the rewrite
(L#40, L#58); new sentences go to a second reading (L#70).
