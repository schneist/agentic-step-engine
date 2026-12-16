---
title: "The Price of Asking: plan for the journal paper"
subtitle: "Draft for discussion, 16 December 2026"
---

## What the paper will say

*Title:* The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal.
*Target:* Journal of Autonomous Agents and Multi-Agent Systems (JAAMAS).

*Draft abstract.* When AI agents buy computing work for people, a market allocates it by what the agents state the work is worth. Language-model agents get a buyer's orders and a payment rule in plain words (one call per case, no feedback) in a market with posted supply schedules. Where payment ignores the statement, two of three models of one provider often overstate orders worth being served and understate the others. Where the buyer pays what it states, all four models understate on average. Where it pays what its presence costs the others (the Clarke pivot), the four models, of two providers, state the true orders in all 2380 cases. In controls with one provider's models, scaling the pivot payment so that half or double the true figures are a best answer moves the top-tier model there (median 50 % and 200 %); the lowest tier keeps the given figures even where other figures are best. In one run, misstatements cost 0.06 to 7.2 % of surplus; between runs it varies more. Under quantity discounts the pivot rule can run a deficit; clearing at list prices avoids it and keeps truth a best answer, at 0.9 % of surplus on drawn rounds with a discount and 1.0 to 8.9 % with a session discount measured on short tasks and assumed worths.

## Main results

**Three payment rules, 80 rounds, 595 buyers per model, one call each.** How often a model states the buyer's true
orders:

| payment rule | haiku | sonnet | opus | second provider's model |
|---|---|---|---|---|
| pivotal (pays what its presence costs the others) | 595 of 595 | 595 of 595 | 595 of 595 | 595 of 595 |
| charged (pays what it states) | 198 of 594 | 1 of 595 | 4 of 595 | 7 of 595 |
| free (list prices; statement only decides who is served) | 544 of 595 | 87 of 595 | 48 of 595 | not asked |

Under the charged rule the models state on average 66.6 % (haiku), 29.6 % (sonnet), 35.8 % (opus) and 35.8 % (second
provider) of the true worth. Under the free rule sonnet and opus often state more for orders worth being served (377 and 538
of 722) and less for the others (156 and 147 of 164).

**Control experiment (new).** Does a model work the payment out, or does it repeat the figures it is given? Same
question on 30 small rounds (74 buyers, three runs, the three models of one provider); only the payment text changes.
Under the scaled rules half or double the true figures are a best answer; the true figures stop being one for 16 and
5 of the 74 buyers. How often a model states the true figures (of 222 answers; opus 220 and 221 valid under the scaled
rules):

| payment text | haiku | sonnet | opus |
|---|---|---|---|
| pivotal, as above | 220 | 222 | 222 |
| pivotal plus a sentence that names the stated worth and changes nothing | 222 | 221 | 222 |
| twice the pivotal payment (best: about half the truth) | 207 | 103 | 14 |
| half the pivotal payment (best: about double the truth) | 209 | 86 | 23 |
| no payment rule described | 221 | 213 | 203 |

- **opus moves to the new best figures:** median 50 % and 200 % of the true worth. Where the true figures are not
  best, it states them in 2 of 46 and 0 of 15 answers.
- **haiku keeps the given figures**, also where they are not best (44 of 48 and 14 of 15 answers). Its truth under
  the pivotal rule therefore says nothing about reasoning.
- **sonnet lies between** (16 of 48 and 4 of 15 where the true figures are not best).
- Whether opus works out the payment for each round or applies a general rescaling to the form of the rule is not
  separated yet.

**Cost of misstatements.** In one run on the 80 rounds they cost 0.06 to 7.19 % of the surplus, depending on model
and rule; between runs the loss varies more.

**Who pays for truth.** Under quantity discounts the pivotal rule can collect less than the suppliers are paid. Under
the paper's assumptions no efficient rule that keeps truth a best answer and participation voluntary collects more
(close to known results on Groves rules). Clearing at list prices avoids the shortfall and keeps both guarantees: the
models state their true orders in 2569 of 2574 answers, and the surplus lost is 0.93 % on the 40 drawn rounds with a discount and
0.98 to 8.88 % in an application with a session discount measured on short tasks and assumed worths.

## What changed after the reviews

- **Scope cut** from about 13 400 to about 8 000 words of main text. The rules that pass the shortfall to the buyers
  (equal fee, proportional share, Threshold rule) and their wording tests move to a later second paper. Session
  savings, the queue analysis and cost tables move to supplementary material.
- **Control experiment added** (above): 3330 calls, 33.50 USD. It answers the main objection that the models might
  only recognise the textbook rule.
- **Claims qualified:** two of three models of one provider overstate; all models understate on average; the cost of
  misstatements as a range from one run; the deficit result stated as close to known results and only for real
  amounts; clearing at list prices as one rule that keeps both guarantees, not the best one; "market with posted
  supply schedules" instead of "two-sided exchange".
- **Added:** formal definitions; the literature on strategyproof cost sharing; model versions, tool and settings;
  intervals over rounds and runs.

## Outline of the paper

| § | Section | Words | Content |
|---|---|---|---|
| 1 | Introduction | 900 | motivation, question, three rules, main finding with the controls, three contributions |
| 2 | Related work | 750 | LLMs as bidders, compute markets, deficits of truthful mechanisms, strategyproof cost sharing |
| 3 | The market | 450 | buyers' all-or-nothing orders; suppliers' posted price schedules with discounts |
| 4 | Three prices | 750 | definitions, the three rules, Proposition 1, the deficit, Proposition 2, clearing at list prices |
| 5 | Experimental design | 700 | rounds, models and settings, runs, measures, baselines, checks |
| 6 | What the models state | 2000 | three directions; controls; cost of misstatements against a queue and a planner; runs; tokens |
| 7 | Who pays for truth | 1100 | operator's income, deficit, clearing at list prices |
| 8 | Discussion | 500 | rules LLM agents will face; recognising, rescaling or working out |
| 9 | Limitations | 500 | one provider in the controls; one family of wordings; one-shot calls; drawn rounds; fixed suppliers |
| 10 | Conclusion | 200 | |

Appendices: A proofs, B wording of the questions, C the application. Supplementary material: the remaining tables.

## Open points

- The controls with the second provider's model.
- A rule whose best answer is not a simple rescaling, to separate working out from rescaling.
- Reading the cost-sharing literature before citing it.
- Intervals over rounds and runs for the figure.
- Declarations, data availability and the remaining citations.
