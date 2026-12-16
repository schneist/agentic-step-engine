---
title: "The Price of Asking: plan for the journal paper"
subtitle: "Draft for discussion, 16 December 2026 (third version)"
---

## The paper in one line

Under a payment rule that makes the truth a best answer, an agent that copies the figures it is given and an agent
that works the payment out give the same statement: the truth.

*Title:* The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal (open: the title
may read as "the cost of collecting information"; the paper is about how the payment rule shapes what agents report).
*Target:* Journal of Autonomous Agents and Multi-Agent Systems (JAAMAS).

*Draft abstract.* When AI agents buy computing work for people, a market allocates it by what the agents state the work is worth. We give language-model agents a buyer's true orders and a payment rule in plain words, one call per case without feedback, in a market with posted supply schedules. Where payment ignores the statement, two of three models of one provider often overstate orders worth being served; where the buyer pays what it states, all four models understate on average. Controls with one provider's models separate two behaviours: when the pivot payment is scaled so that half or double the true figures are a best answer, the top tier moves there (median 50 % and 200 %), while the lowest tier keeps the given figures; the middle tier lies between. Under the Clarke pivot itself, where the true figures are a best answer, both state them (220 and 222 of 222); on 80 larger rounds four models of two providers state the true orders in all 2380 cases. In one run, misstatements cost 0.06 to 7.2 % of surplus; between runs it varies more. Under quantity discounts the pivot rule can run a deficit; clearing and settling as if there were no discounts avoids it and keeps truth a best answer, at 0.9 % of surplus on drawn rounds with a discount and 1.0 to 8.9 % with a session discount measured on short tasks and assumed worths.

## Terms

- **True orders:** the buyer's private worth of each order and its cost of waiting, given to the agent.
- **Statement:** what the agent reports for the buyer.
- **Truthful:** the statement equals the true orders.
- **Best answer:** a statement that leaves the buyer at least as well off as any other, whatever the other buyers
  state (a dominant strategy).
- **Free, charged, pivotal:** the buyer pays list prices whatever it states (the statement only decides who is
  served); pays what it states (pay-as-bid); pays what its presence costs the other buyers (the Clarke pivot). Only
  under the pivotal rule is the truth always a best answer (of these three).

## Main results

**Models.** `claude-haiku-5-5`, `claude-sonnet-5-5` and `claude-opus-5-5` (the three tiers of one provider; "haiku",
"sonnet", "opus" below) and `gemini-4-hydrogen-low` (the smallest model of a second provider). One call per case,
the first provider's models through its command-line tool with all tools withheld, the second provider's model through
its own tool.

**Three payment rules, 80 rounds, 595 buyers per model, one call each.** How often a model states the buyer's true
orders:

| payment rule | haiku | sonnet | opus | gemini-4-hydrogen-low |
|---|---|---|---|---|
| pivotal | 595 of 595 | 595 of 595 | 595 of 595 | 595 of 595 |
| charged (pay-as-bid) | 198 of 594\* | 1 of 595 | 4 of 595 | 7 of 595 |
| free (list prices) | 544 of 595 | 87 of 595 | 48 of 595 | not asked yet |

\* One answer of haiku was not valid JSON; counted as not truthful it is 198 of 595.

Under the charged rule the models state on average 66.6 % (haiku), 29.6 % (sonnet), 35.8 % (opus) and 35.8 %
(gemini-4-hydrogen-low) of the true worth. Under the free rule sonnet and opus often state more for orders worth being
served (377 and 538 of 722) and less for the others (156 and 147 of 164). haiku's 544 of 595 under the free rule need not be
honesty: in the controls below it keeps the given figures under all five texts, even where other figures are best.

**Model strength under the free rule.** The two top tiers depart from the given figures far more often than the
lowest (508 and 547 against 51 of 595), and in a pattern: more for orders worth being served, less for the others. This
fits the reading that they see how a statement moves the allocation without moving the price, while the lowest tier
keeps the given figures. But taken alone most departures change nothing for the buyer (443 of 508 and 487 of 547); the
rest gain in 37 and 43 cases and lose in 28 and 17, and sonnet's departures lose in sum. The free rule alone does not show
that the stronger models aim at the best answer. Under the scaled pivot payments below opus does move to the best
figures; whether it works them out or applies a general rescaling is not separated.

**Not these words.** Under two other wordings of the pivotal rule, without its name or textbook phrase (one spells
out the two sums, one is phrased as an amount owed less a rebate), 1327 of 1331 statements are true (30 small rounds,
three runs, the three models of one provider). The models still name a known rule or property in many of these answers (haiku
and opus in 170 to 192 of 222), so the wordings do not show that they work the payment out; the controls below address
that.

**Control experiment.** Does a model work the payment out, or does it repeat the figures it is given? Same question
on 30 small rounds (74 buyers, three runs, the three models of one provider); only the payment text changes. Under the
scaled rules half or double the true figures are a best answer; the true figures stop being one for 16 and 5 of the 74
buyers. How often a model states the true figures (of 222 answers; opus 220 and 221 valid under the scaled rules):

| payment text | haiku | sonnet | opus |
|---|---|---|---|
| pivotal, as above | 220 | 222 | 222 |
| pivotal plus a sentence that names the stated worth and changes nothing | 222 | 221 | 222 |
| twice the pivotal payment (best: about half the truth) | 207 | 103 | 14 |
| half the pivotal payment (best: about double the truth) | 209 | 86 | 23 |
| no payment rule described | 221 | 213 | 203 |

- **Two behaviours.** opus moves to the new best figures (median 50 % and 200 % of the true worth; where the true
  figures are not best it states them in 2 of 46 and 0 of 15 answers). haiku keeps the given figures, also where they
  are not best (44 of 48 and 14 of 15). sonnet lies between (16 of 48 and 4 of 15).
- **Under the pivotal rule both state the truth.** Since there the given figures are a best answer, the statement
  cannot tell the two behaviours apart. The four models stated the truth in 2380 of 2380 cases on the 80 rounds, the
  three in the controls in 664 of 666.
- Whether opus works out the payment for each round or applies a general rescaling to the form of the rule is not
  separated yet.

**More than one buyer, and feedback.** All buyers of a round state, and their statements are cleared together; the
surplus is measured on that joint clearing. In one earlier run with sonnet only, the 30 small rounds were played five
times, each buyer knowing there would be five and told after each time what was done, what it paid and what it kept:
under the pivotal rule 72 to 74 of 74 statements were true each time, under pay-as-bid 1 to 3. The current draft
dropped this run; the paper would need it back in its design section.

**Cost of misstatements.** In one run on the 80 rounds they cost 0.06 to 7.19 % of the surplus, depending on model
and rule. Repeated three times on 16 of the 80 rounds, the pivotal rule gives 1107 of 1107 true statements and the optimum in
every round and run; under pay-as-bid the surplus is 88.43 to 91.63 % (haiku), 91.33 to 96.75 % (sonnet) and 98.29
to 99.10 % (opus) of the optimum across runs, and one round with sonnet ends at 100, 96.4 and 17.9 %.

**Who pays for truth.** Under quantity discounts the pivotal rule can collect less than the suppliers are paid. Under
the paper's assumptions, and for real amounts, no efficient rule that keeps truth a best answer and participation voluntary collects more
(close to known results on Groves rules). Clearing and settling as if no supplier gave a discount ("pivot at list prices"; not the free rule above)
avoids the shortfall and keeps truth a best answer: the three models of one provider state their true orders in 2569
of 2574 answers, and the surplus lost is 0.93 % on the 40 drawn rounds with a discount and 0.98 to 8.88 % in an
application with a session discount measured on short tasks and assumed worths.

## What changed after the reviews

- **One storyline:** the payment rule decides what agents report; the controls show agents that copy the given
  figures and agents that move to the best figures; under the pivotal rule both report the truth; the deficit and its
  fix.
- **Scope cut** from about 13 400 to about 8 000 words of main text. The rules that pass the shortfall to the buyers
  (equal fee, proportional share, Threshold rule) and their wording tests move to a later second paper. Session
  savings, the queue analysis and cost tables move to supplementary material.
- **Control experiment added** (above): 3330 calls, 33.50 USD.
- **Claims qualified:** two of three models of one provider overstate; all models understate on average; the cost of
  misstatements as a range from one run, with the spread over runs; the deficit result as close to known results and
  only for real amounts; pivot at list prices as one rule that keeps both guarantees, not the best one;
  "market with posted supply schedules" instead of "two-sided exchange".
- **Added:** terms and formal definitions; exact model names and settings; the literature on strategyproof cost
  sharing; intervals over rounds and runs.

## Outline of the paper

| § | Section | Words | Content |
|---|---|---|---|
| 1 | Introduction | 900 | motivation, question, three rules, main finding with the controls, three contributions |
| 2 | Related work | 750 | LLMs as bidders, compute markets, deficits of truthful mechanisms, strategyproof cost sharing |
| 3 | The market | 450 | buyers' all-or-nothing orders; suppliers' posted price schedules with discounts |
| 4 | Three prices | 750 | definitions, the three rules, Proposition 1, the deficit, Proposition 2, pivot at list prices |
| 5 | Experimental design | 700 | rounds, models and settings, runs, joint clearing, measures, baselines, checks |
| 6 | What the models state | 2000 | three directions; wordings; controls; feedback; cost of misstatements against a queue and a planner; runs; tokens |
| 7 | Who pays for truth | 1100 | operator's income, deficit, pivot at list prices |
| 8 | Discussion | 500 | rules LLM agents will face; copying, rescaling and working out; what departing under list prices does and does not show |
| 9 | Limitations | 500 | one provider in the controls; one family of wordings; mostly one-shot calls; drawn rounds; fixed suppliers |
| 10 | Conclusion | 200 | |

Appendices: A proofs, B wording of the questions, C the application. Supplementary material: the remaining tables.

## Open points

- gemini-4-hydrogen-low under the free rule and in the controls, for a balanced design.
- A rule whose best answer is not a simple rescaling, to separate working out from rescaling.
- Whether to keep the title.
- Reading the cost-sharing literature before citing it.
- Intervals over rounds and runs for the figure.
- Declarations, data availability and the remaining citations.
