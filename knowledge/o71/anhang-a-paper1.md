---
type: draft
title: "Anhang A zu Paper 1: Beweis von Proposition 1 und Folgerung zu den Kontrollen (Vorschlag, englisch)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Anhang A zu Paper 1 (Vorschlag der Review-Sitzung, 22. Dezember)

Für die auction-Sitzung, die den Entwurf ändert. Gekürzt aus [anhang-a.md](anhang-a.md), das für Paper 2 bleibt: Satz 2, Annahme „runs take time“, W⁰_b und die Beispiele sind weg. Neu sind der Satz zu v_b in (b), der Satz zur exakten Räumung und **A.3 ganz** (Gutachten Punkt 7). Die neuen Sätze hat noch kein unabhängiger Leser gelesen; geschrieben mit Claude Code (Sprachmodell).

---

## A.1 Setting

The suppliers' bids and the statements of the other buyers are fixed throughout. A buyer b has orders. An order has a *workflow* (with what it asks of a run: a least rate of acceptance, repetition until accepted) and *amounts*: a worth and, optionally, a cost of waiting for every started period until its last run is accepted, or a cost for every started period after a deadline. In this appendix amounts are real numbers from 0; the program takes whole amounts and a worth of at least 1 (A.3).

One assumption is used throughout. *Known workflows:* which workflows a buyer's orders have, and what they ask of a run, is known; a buyer states amounts.

F is the set of feasible awards given the workflows of b's orders; it does not depend on b's amounts, since a deadline costs and does not forbid. The clearing is taken to be exactly optimal. For x in F,

- v_b(x) is the worth of b's orders done in x less their costs of waiting and of lateness at the times in x. It is linear in b's amounts.
- S_−b(x) = Σ_{a≠b} v_a(x) − c(x) is the stated surplus of the others.
- W* = max over F of v_b(x) + S_−b(x), attained at x*.
- W_−b is the largest S_−b(x) among awards in which no order of b is done: the optimum without b.

The horizon is finite and costs of time count started periods, so v_b and S_−b take finitely many values on F and the maxima exist. The pivot payment is p_b = W_−b − (W* − v_b(x*)). A buyer's utility is v_b(x) − p_b with its true amounts.

## A.2 Proposition 1

**(a) Whatever the others state, no buyer is better off with any statement of amounts than with its true ones.**

*Proof.* Whatever b states, the clearing picks a feasible x, and b's utility is v_b(x) − p_b = [v_b(x) + S_−b(x)] − W_−b with b's true v_b. W_−b does not depend on b's statement. The bracket is the surplus of x with b's true amounts; if b states them, this is the clearing's objective, which the clearing maximises over all feasible x. Any other statement leads to a feasible x and so to no larger bracket. ∎

The argument covers every amount a buyer states for its orders, and needs the workflows to be the true ones: a buyer that leaves out a requirement of its order can be served a run that is worth nothing to it. The sequence of runs on a place is part of x, so the proof holds with places.

**(b) p_b ≤ v_b(x*), and a buyer none of whose orders is done pays nothing.**

Here v_b is as stated: the bound is on what the buyer says its orders are worth to it net of its costs of time, and only for a truthful buyer is that what they are worth.

*Proof.* The best award without b is feasible with b, its orders undone, so W* ≥ W_−b, i.e. p_b ≤ v_b(x*). If none of b's orders is done, x* is feasible without b, so W_−b = W* and p_b = 0. ∎

Nothing bounds p_b from below without part (c): under a discount on every unit it can be less than 0.

**(c) If all supplier prices are additive, each buyer pays at least the unit prices of its own stages, and the buyers' payments cover the suppliers.**

*Proof.* Remove the orders of b from x* and keep everything else. This is feasible without b: quantities and capacities only decrease, and on every place the remaining runs keep their order. Its surplus is at least W* − v_b(x*) + c_b, where c_b is the sum of the unit prices of b's stages: the suppliers are paid c_b less (additivity), and where b's runs are gone the runs behind them on a place start no later, so that no other buyer's cost of waiting rises. Hence W_−b ≥ W* − v_b(x*) + c_b, i.e. p_b ≥ c_b. Summing over b gives Σ_b p_b ≥ c(x*). ∎

The arithmetic of the three proofs is checked in Lean 4 (`knowledge/o71/lean/Boerse.lean` in the repository `schneist/agentic-step-engine`, version 4.36.0, without Mathlib and without `sorry`). This is a modest check: each proof is a few lines of linear arithmetic over an abstract set of awards, and every property of the clearing it uses enters as a hypothesis. Nothing links the Lean text to the program.

## A.3 What is best under the control payments

**Corollary.** Under the assumptions of A.1, whatever the others state:

- (a) if the buyer pays k times the pivot payment, k > 0, stating every amount divided by k is a best statement;
- (b) if the buyer pays the pivot payment and a for each of its orders done, and every worth is at least a, stating every worth less a, with the costs of time unchanged, is a best statement. A negative a is a rebate, and the best worths are then higher by its size.

*Proof.* The payment is computed from the award x: the pivot payment is W_−b − S_−b(x), and W_−b does not depend on b's statement. (a) With b's true v_b its utility is v_b(x) − k·(W_−b − S_−b(x)) = k·[v_b(x)/k + S_−b(x)] − k·W_−b. The bracket is the clearing's objective when b states v_b/k, which is what dividing every amount by k gives, since v_b is linear in the amounts. The clearing then maximises it over all feasible awards, and no other statement leads to a larger one. (b) With n(x) the number of b's orders done in x, the utility is [v_b(x) − a·n(x) + S_−b(x)] − W_−b, and v_b(x) − a·n(x) is b's value when every worth is lower by a. ∎

Three remarks. First, "a best statement" does not mean the only one: the true figures can be a best statement too, wherever they lead to an equally good award (Section 4 counts the buyers for which they do not). Second, the program takes whole amounts and a worth of at least 1, and rounds half the pivot payment down. Halving an odd amount is then not exact, and under half the payment the corollary holds up to less than one unit; at the solver the scaled statement is a best one for 73 of 74 buyers under twice the payment (one off by rounding) and for 74 of 74 under half of it. Third, the control payments lack a guarantee the pivot rule has: under twice the payment, or with a surcharge, a truthful buyer can pay more than its orders are worth to it. They are instruments of the experiment, not proposals for a market.

---

## Vorschläge für den Haupttext (Abschnitte 3 und 4)

1. Proposition 1, Vorspann: „With the suppliers' schedules fixed, the buyers' workflows known and the clearing exactly optimal:“ statt „With the suppliers' schedules fixed:“.
2. Proposition 1 (b): „no buyer pays more than its done orders are worth to it by its own statement, net of its costs of time, and …“ statt „… are worth to it, and …“.
3. Abschnitt 4, *Scaled* und *Shifted*: nach „The best statement is then …“ den Verweis „(Corollary, Appendix A.3)“.

## Prüfvermerk

- A.1 und A.2: Text aus `anhang-a.md`; geändert sind nur die im Kopf genannten Stellen. Die Annahme „runs take time“ kommt in den Beweisen (a) bis (c) nicht vor.
- A.3: `python3 knowledge/o71/folgerung-probe.py` zählt 150 erfundene Fälle mit je 701 Meldungen nach (Beträge so gewählt, dass die Hälfte ganz ist und jeder Wert über dem Aufschlag liegt); keine Meldung übertrifft die der Folgerung. Gegenprobe mit `tools/gegenprobe.sh`: Meldet der Käufer unter doppelter Zahlung die wahren Zahlen statt der Hälfte, wird es rot. Das prüft die Rechnung, nicht das Programm der Börse; dafür stehen die Zählungen am Löser.
- 73 von 74 und 74 von 74: `agents/README.md` in auction (Versuch 61, „one off by rounding“) und Abschnitt 4 des Entwurfs; hier nicht neu gerechnet. Dort sind die Meldungen der anderen die wahren.
- A.3 ist nicht in Lean.
