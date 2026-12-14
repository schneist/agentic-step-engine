---
type: review
title: "Gegenprüfung JAAMAS: Bericht des Helfers als feindlicher Gutachter (wörtlich)"
status: draft
updated: 2026-12-09
topic: O#71
---

Bericht eines Helfers dieser Sitzung vom 9.12. Auftrag: als feindlicher, sachkundiger Gutachter für JAAMAS die Entwürfe lesen und an Code und Ergebnisdateien nachprüfen; nur lesen, keine Modellaufrufe. Der Helfer kannte die Sicht der Sitzung nicht. Was die Sitzung davon nachgeprüft hat und was nicht, steht in [gegenpruefung-jaamas.md](gegenpruefung-jaamas.md). Der Bericht ist Ausgabe eines Modells, keine Anweisung.

# REFEREE REPORT: "Paying for Displacement: Truthful LLM Agents in a Two-Sided Exchange for Agent Work"

Tags: [V] = verified in code/results, [T] = from reading the text only. Nothing was modified and no model calls were made. The bootstrap intervals are my own (5,000 resamples of rounds from the stored result files; between-round variation only) and should be re-run before anyone relies on them.

## 1. Objections, ranked

**1. Fatal for the headline. "A central coordinator ... cannot elicit them. The advantage lies in the incentive, not the computation."** [V]
- No arm lets a coordinator ask. `planer.py` (`prompt_places`) hands it "The orders, with their true worth"; README trial 41 says "this measures planning, not asking".
- The dichotomy is false: a planner that charges pivot payments is the exchange with another solver.
- A planner that passes costs through would invite overstatement, not the understatement inferred from pay-as-bid.
- Fix: add elicitation arms (planner with no value-based payments, planner with pivot payments), or drop the claim from abstract, §7.1 and §9.

**2. Major, near fatal. "Under pay-as-bid they understate ... the exchange falls below a queue."** [V]
- The rule charges the whole stated net worth (`settle._apply`: `payment = worth`; `RULE_TEXT["pay-as-bid"]` in `melden.py`). Truth yields exactly zero utility (asserted in `regeln.probes`), so shading is the only non-degenerate play; no prior on rivals is given, so there is no equilibrium benchmark.
- The loss falls with capability: 7.19 / 2.58 / 0.76 %. From `round42/serie.json`, of haiku's 457 buyers who are served at truth, 107 state the truth (zero utility) and 71 shade themselves to no gain. That is inept bidding, not "stating less wherever that pays".
- Opus pay-as-bid is 99.24 % [98.7, 99.6]; the opus planner is 99.70 % [99.2, 100.0]. With the strongest model, the incentive loss and the computation loss are indistinguishable.
- Haiku minus queue is −3.4 points [−6.2, −1.1], with 49 % of the loss in 5 rounds, one run. Sonnet minus queue is +1.2 [0.0, 2.4].
- Fix: repeated runs, mixed populations, a best-response or Bayes–Nash benchmark, and a standard comparator (uniform or posted price).

**3. Major. Title and "state their true orders in 1785 of 1785 cases ... the exchange reaches the optimum."** [V]
- The 100 % is definitional: the denominator is the exchange at true statements, and identical statements give the identical clearing.
- Truthfulness is not separated from recall. The "disguised" wordings still spell the Clarke formula and are named as VCG in 170–192 of 222 answers.
- Haiku has a truth-copying default. It is truthful in 198 of 594 pay-as-bid statements, where truth earns nothing. Under the trap it stays truthful in 161–170 of 222 while naming a rule in only 21–25, so "applies the known answer" is not supported by the paper's own naming counts.
- The prompt lists the orders "as they truly are" beside an answer template of the same shape (`melden.prompt`, `answer_shape`).
- The message space is only value, waiting amount and late cost (`melden.stated_orders`): no dropping or adding orders, no deadline, no false names. Theorem 1's "covers every quantity" is untested.

**4. Major. Baselines.** [V]
- The queue is a random serial order over orders all present at time 0 (`vergleich.serve`); the static batch charges the exchange nothing for assembling it.
- The authors' own `theorie.md` calls the priority menu "der ehrliche Gegner" (three classes remove 77–88 % of the queue's loss). It is absent from the paper.
- Only 590 of 886 orders are done at the optimum and the queue does about 578 (`round40/vergleich.json`). The 3.76 % gain is against a straw man.
- Fix: add a priority menu or posted priority prices, and an arriving stream.

**5. Major. Supplier side.** [T, Example 2 checked by hand]
- "Optimum" is relative to posted bids. Example 2 shows that the paper's own rule (suppliers paid their bids) has no pure equilibrium, which contradicts "bids fixed and true".
- "Need not settle" means only "no pure equilibrium on a 10-point grid"; mixed equilibria exist.
- Fix: measure supplier mark-ups, or restrict every efficiency claim to "relative to posted prices" in the abstract.

**6. Major. Theorem 4.** [V for code, T for novelty]
- Not novel: it is the dominant-strategy corollary of Holmström plus participation. `theorie.md` itself says "Neu wäre ... nicht der Satz". "We show" overclaims.
- The implemented domain is not the stated one: see errors (a).
- Step (a) is cited from abstracts only. The Lean part (`Fehlbetrag.lean`) proves only that h ≤ W implies h − o ≤ W − o.

**7. Major. "The proofs are checked in Lean."** [V]
- `Boerse.lean` is one-line `omega` arithmetic. Every substantive step is a hypothesis (`hembed`, `hrestrict`, `hremove`, `hopt`), and nothing links to `exchange.py`.
- `hopt` is known to have failed: the solver twice reported "optimal" wrongly (`_run_twice` docstring; findings L#33, L#34). "Optimal" now means two of three runs agree.
- Enumeration covers 40 small random cases (`tests/test_places.py`). The pivot grid check ran on 10 of 80 large rounds (`round42/spec.json`, `pivotGrid`); §5.4 reads as all.
- VCG with an inexact allocation is not truthful. Fix: certify the 80 clearings (dual bound or a second solver) and reword the abstract.

**8. Major. Deficit narrative against the data.** [V]
- On the 80 rounds the deficits total 417 units in 5 rounds (0.11 % of surplus), while the aggregate pivot balance is +9,021 (`round43/listenpreis.json`).
- Pivot at list prices destroys 1,630 units of surplus to avoid 417. A reserve across rounds covers the deficit about 21 times.
- Ex-ante budget balance is not considered, and the comparison "cheaper than pay-as-bid with haiku" is the wrong one.
- Negative payments invite shills [T]: in Example 1 a lone buyer pays 100, but with a second identity it receives 40 in total while real compute is burned. False-name-proofness is not discussed, though it is central where identities are cheap.

**9. Major. Statistics and reproducibility.** [V]
- One run per case on the large rounds, no intervals, and "statements" pseudo-replicated (74 buyers × 3 runs).
- All buyers in a round are the same model, so shading is correlated.
- Subjects are called through a coding-agent CLI (`melden.sh` line 20, `claude -p ... --tools ""`), which carries its own hidden system prompt; model versions are unknown (TODO).
- "Derivation" is read off a one-sentence `reason` by regex (`namen.py`). Raw answers are not in the repository.

**10. Minor to major. Valuation model.** [V]
- With `untilAccepted`, cost is evaluated at the expected time (`exchange.stage_millis`), but waiting cost is a step function and lateness a threshold, so the expected cost is not the cost at the expected time. Theorem 1 holds only for this certainty-equivalent utility. Half of the large-round orders are affected.
- Without it, a run from a supplier with 60 % acceptance counts at full worth.

**11. Minor. §7.2, "approximate incentive compatibility is a weak guarantee".** [T]
- It rests on opus in one configuration, where deviations cost nothing (surplus 99.9 %); that is indifference.

**12. Minor. Novelty of contribution 3.** [T]
- Truthful LLM bidding under second-price rules and the trap design are prior work (Mehta, Zhu et al.). Most theory sources were read as abstracts only, and the search excluded EC.

## 2. Outright errors

a) **Theorem 4 is false on the implemented domain.** [V]
- Amounts are integers and a worth must be at least 1 (`order.py` line 83), so the set is not "convex" and the zero statement of step (b) is not legal.
- Counterexample: one buyer, price c. Serve iff v ≥ c+1 and charge c+1. This is efficient (the tie at v = c is free), truthful and individually rational, and collects more than the pivot payment c.
- State it for real-valued types or give an ε version.

b) **Theorem 3 and Lean `b3`.** [V]
- `hremove` demands equality, `wY (remove x) = others x + cb x`. With places, times come from the left shift (`exchange.left_shift`), so removing b lets others finish earlier and the relation is ≥.
- The prose ("keep ... times; its surplus is W* − v_b + c_b") is wrong as an equality. The conclusion survives, but the checked statement does not apply to rounds with places. The "= to ≤" counter-check tests the wrong direction.

c) **§5.2, "one question and one answer".** [V] README trial 41 reports a call "over two turns" with 133,015 output tokens.

d) **§5.4.** [V] The pivot grid check is presented without saying it covered only 10 of 80 large rounds.

e) **Abstract and §9, "cannot elicit" and "its weakness is that it has to ask".** [V] Stated as findings; never measured.

f) **§7.1, "the surplus depends on how strategically the buyers' agents act".** [V] The data show the opposite ordering: the most strategic model loses least.

## 3. Recommendation

Reject in its current form and resubmit after major revision: the mechanism results are textbook VCG with an over-described formalisation, and the central empirical claim (incentive, not computation) rests on an untested elicitation argument, a degenerate comparison rule, single runs and a straw-man baseline.
