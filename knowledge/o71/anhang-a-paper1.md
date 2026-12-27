---
type: draft
title: "Anhang A zu Paper 1: Beweis von Proposition 1 und Folgerung zu den Kontrollen (englisch)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Anhang A zu Paper 1

Zu [entwurf-paper1.md](entwurf-paper1.md), seit 22.12. statt [anhang-a.md](anhang-a.md), das für Paper 2 bleibt. Vorgeschlagen von der Review-Sitzung (`0a9988d`), gekürzt aus dem alten Anhang: Satz 2, Annahme „runs take time“, W⁰_b und die Beispiele sind weg. Neu sind der Satz zu v_b in (b), der Satz zur exakten Räumung und A.3 ganz (Gutachten Punkt 7). Geschrieben mit Claude Code (Sprachmodell).

---

## Appendix A: Proof of Proposition 1, and what is best under the control payments

### A.1 Setting

The suppliers' bids and the statements of the other buyers are fixed throughout. A buyer b has orders. An order has a *workflow* and *amounts*: a worth and, optionally, a cost of waiting for every started period until the order is done, or a deadline and a cost, paid once, if the order is done after it. In this appendix amounts are real numbers from 0; the program takes whole amounts and a worth of at least 1 (A.3).

Two assumptions are used throughout. *Exact clearing:* the award chosen maximises the stated surplus exactly. *Known orders:* how many orders a buyer has, and which workflows they have, is known; a buyer states only amounts. Under a discount the number matters: if a supplier asks 100 for one report and 80 for two, a buyer alone with one order worth 500 pays 100 under the pivot rule, and 80 if it adds a second order that it does not have, stated at 1 (computed at the solver, `agents/kontrollen_genau.py`).

F is the set of feasible awards given the workflows of b's orders; it does not depend on b's amounts, since a deadline costs and does not forbid. For x in F,

- v_b(x) is the true worth of b's orders done in x less their true costs of waiting and of being late at the times in x, and v̂_b(x) is the same with the amounts b states. Both are linear in the amounts.
- S_−b(x) = Σ_{a≠b} v̂_a(x) − c(x) is the stated surplus of the others.
- W\* = max over F of v̂_b(x) + S_−b(x), attained at the award x\*.
- W_−b is the largest S_−b(x) among awards in which no order of b is done: the optimum without b.

The horizon is finite and costs of time count started periods, so v̂_b and S_−b take finitely many values on F and the maxima exist. The pivot payment is p_b = W_−b − (W\* − v̂_b(x\*)), and since W\* = v̂_b(x\*) + S_−b(x\*), it is p_b = W_−b − S_−b(x\*): b's statement enters it only through the award. A buyer's utility is v_b(x\*) − p_b.

### A.2 Proposition 1

**(a) Whatever the others state, no buyer is better off with any statement of amounts than with its true ones.**

*Proof.* Whatever b states, the clearing picks a feasible x, and b's utility is v_b(x) − p_b = [v_b(x) + S_−b(x)] − W_−b. W_−b does not depend on b's statement. The bracket is the surplus of x with b's true amounts; if b states them, this is the clearing's objective, which the clearing maximises over all feasible x. Any other statement leads to a feasible x and so to no larger bracket. ∎

The sequence of runs on a place is part of x, so the proof holds with places.

**(b) p_b ≤ v̂_b(x\*), and a buyer none of whose orders is done pays nothing.**

The bound is on what the buyer says its orders done are worth to it, net of its costs of time; only for a truthful buyer is that what they are worth.

*Proof.* The best award without b is feasible with b, its orders undone, so W\* ≥ W_−b, i.e. p_b ≤ v̂_b(x\*). If none of b's orders is done, x\* is feasible without b, so W_−b = W\* and p_b = 0. ∎

Nothing bounds p_b from below without part (c): under a discount on every unit it can be less than 0.

**(c) If all supplier prices are additive (a unit price per run, no discount, no fixed fee and no minimum quantity), each buyer pays at least the unit prices of its own stages, and the buyers' payments cover the suppliers.**

*Proof.* Remove the orders of b from x\* and keep everything else. This is feasible without b: quantities and capacities only decrease, and on every place the remaining runs keep their order. Its surplus is at least W\* − v̂_b(x\*) + c_b, where c_b is the sum of the unit prices of b's stages: the suppliers are paid c_b less (additivity), and where b's runs are gone every other run can keep its start time, so that every order still runs its stages one after the other and no other buyer's cost of waiting or of being late rises. Hence W_−b ≥ W\* − v̂_b(x\*) + c_b, i.e. p_b ≥ c_b. Summing over b gives Σ_b p_b ≥ c(x\*). ∎

The arithmetic of the three proofs is checked in Lean 4 (`knowledge/o71/lean/Boerse.lean` in the repository `schneist/agentic-step-engine`, version 4.36.0, without Mathlib and without `sorry`). This is a modest check: each proof is a few lines of linear arithmetic over an abstract set of awards, and every property of the clearing it uses enters as a hypothesis. Nothing links the Lean text to the program. The corollary in A.3 is not in Lean.

### A.3 What is best under the control payments

**Corollary.** Under the assumptions of A.1, whatever the others state:

- \(a\) if the buyer pays k times the pivot payment, k > 0, stating every amount divided by k is a best statement;
- \(b\) if the buyer pays the pivot payment and a for each of its orders done, and every worth is at least a, stating every worth less a, with the costs of time unchanged, is a best statement. A negative a is a rebate, and the best worths are then higher by its size.

*Proof.* The pivot payment is W_−b − S_−b(x) at the award x (A.1), and W_−b does not depend on b's statement. (a) The buyer's utility is v_b(x) − k·(W_−b − S_−b(x)) = k·[v_b(x)/k + S_−b(x)] − k·W_−b. The bracket is the clearing's objective when b states v_b/k, which is what dividing every amount by k gives, since v_b is linear in the amounts. The clearing then maximises it over all feasible awards, and no other statement leads to a larger one. (b) With n(x) the number of b's orders done in x, the utility is [v_b(x) − a·n(x) + S_−b(x)] − W_−b, and v_b(x) − a·n(x) is b's value when every worth is lower by a. ∎

Four remarks, with counts at the solver for the 74 buyers of the small rounds, the others truthful (`agents/kontrollen_genau.py`).

First, "a best statement" does not mean the only one: the true figures can be a best statement too, wherever they lead to an equally good award. They stop being one for 16 buyers under twice the payment, 5 under half of it, 6 under the surcharge of 100 and 2 under the rebate.

Second, the program takes whole amounts. Doubling them is exact, and a statement that is best without rounding half the payment down is still best with it: utilities are then v_b(x) − p_b/2 rounded up, and this does not fall as v_b(x) − p_b/2 rises. So under half the payment the corollary holds in the program as it stands (74 of 74). Halving an odd amount is not exact, and the loss can exceed one unit, since a cost of waiting of 1 becomes 0 for every period: the halved statement is a best one for 73 of 74 buyers, and the other keeps 385 with it instead of 391.

Third, the program takes a worth of at least 1, so under the surcharge (b) needs every worth to be at least 101. For 7 of the 74 buyers one order is worth less, and we state it at 1. At the solver that is still a best statement for all of them (74 of 74 in all, under the rebate as well), but not by the corollary, and under a discount it can fail: with the supplier of A.1, another buyer's order worth 500 and b's order worth 10 with a cost of waiting of 1 for the one period it takes, stating 1 and 1 gets the order done and leaves b −71, while a stated cost of waiting of 22 leaves it undone and b at 0.

Fourth, the control payments lack a guarantee the pivot rule has: under twice the payment, or with a surcharge, a truthful buyer can pay more than its orders are worth to it. They are instruments of the experiment, not proposals for a market.

---

## Prüfvermerk

- A.1 und A.2: Text aus `anhang-a.md`; geändert sind die im Kopf genannten Stellen und, nach dem Leser vom 22.12., die Beschreibung der Aufträge (Frist kostet einmal, keine Abnahmequote), die Annahme „known orders“ und die Trennung von v_b (wahr) und v̂_b (gemeldet). Die Annahme „runs take time“ kommt in den Beweisen (a) bis (c) nicht vor.
- A.3: `python3 knowledge/o71/folgerung-probe.py` zählt 150 erfundene Fälle mit je 701 Meldungen nach (Beträge so gewählt, dass die Hälfte ganz ist und jeder Wert über dem Aufschlag liegt); keine Meldung übertrifft die der Folgerung. Gegenprobe mit `tools/gegenprobe.sh`: Meldet der Käufer unter doppelter Zahlung die wahren Zahlen statt der Hälfte, wird es rot. Das prüft die Rechnung, nicht das Programm der Börse; dafür stehen die Zählungen am Löser.
- 73 von 74 und 74 von 74: zuerst auf einem Raster (`melden.py`, Versuch 61), jetzt ohne Raster nachgerechnet (nächster Punkt). Die Meldungen der anderen sind dort die wahren.
- A.3 ist nicht in Lean.
- A.3 am Löser: `agents/kontrollen_genau.py` in auction (Schranke aus der Räumung statt eines Rasters; der Leser hatte dieselben Zahlen aus einem eigenen Skript).
