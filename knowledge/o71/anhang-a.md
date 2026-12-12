---
type: draft
title: "Anhang A des Artikels „The Price of Asking“: Beweise und Beispiele (englisch)"
status: draft
updated: 2026-12-10
topic: O#71
---

# Anhang A: Beweise und Beispiele (Entwurf, 10. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Die Beweise von Proposition 1 stammen aus dem Entwurf vom 8.12. ([entwurf-jaamas-3-6.md](entwurf-jaamas-3-6.md), Abschnitt 4.2). Der Beweis von Proposition 2 ist neu geschrieben: Der alte Schritt (b) („meldet b, dass ihm nichts etwas wert ist, wählt die Räumung eine für die anderen beste Zuteilung ohne b“) stimmt nicht, wenn ein Rabatt auf jede Einheit einen wertlosen Auftrag für die anderen nützlich macht (Beispiel N, am Löser gerechnet: `agents/satz2_beispiel.py` in auction). Der neue Beweis braucht die Literatur nicht mehr für den Schritt entlang der Strahlen und nennt die Annahme, an der er hängt. Literaturmarken wie im Entwurf (L#38). Geschrieben mit Claude Code (Sprachmodell); der Beweis ist von einem unabhängigen Leser (ebenfalls ein Sprachmodell, ohne den Verlauf der Sitzung) gegengelesen, nicht von einem Menschen (Vermerk am Ende).

---

## A.1 Setting

The suppliers' bids and the statements of the other buyers are fixed throughout. A buyer b has orders. An order has a *workflow* (with what it asks of a run: a least rate of acceptance, repetition until accepted) and *amounts*: a worth and, optionally, a cost of waiting for every started period until its last run is accepted, or a cost for every started period after a deadline. In this appendix amounts are real numbers from 0; the program takes whole amounts and a worth of at least 1 (Remark 3).

Two assumptions are used throughout. *Known workflows:* which workflows a buyer's orders have, and what they ask of a run, is known; a buyer states amounts. *Runs take time:* every way of doing an order lasts at least one started period. In our rounds a run lasts 5 to 120 s; the program would also accept a duration of 0.

F is the set of feasible awards given the workflows of b's orders; it does not depend on b's amounts, since a deadline costs and does not forbid. For x in F,

- v_b(x) is the worth of b's orders done in x less their costs of waiting and of lateness at the times in x. It is linear in b's amounts.
- S_−b(x) = Σ_{a≠b} v_a(x) − c(x) is the stated surplus of the others.
- W* = max over F of v_b(x) + S_−b(x), attained at x*.
- W_−b is the largest S_−b(x) among awards in which no order of b is done: the optimum without b.
- W⁰_b = max over F of S_−b(x): the best for the others when b's orders may be done. W⁰_b ≥ W_−b.

The horizon is finite and costs of time count started periods, so v_b and S_−b take finitely many values on F and the maxima exist. The pivot payment is p_b = W_−b − (W* − v_b(x*)). A buyer's utility is v_b(x) − p_b with its true amounts.

## A.2 Proposition 1

**(a) Whatever the others state, no buyer is better off with any statement of amounts than with its true ones.**

*Proof.* Whatever b states, the clearing picks a feasible x, and b's utility is v_b(x) − p_b = [v_b(x) + S_−b(x)] − W_−b with b's true v_b. W_−b does not depend on b's statement. The bracket is the surplus of x with b's true amounts; if b states them, this is the clearing's objective, which the clearing maximises over all feasible x. Any other statement leads to a feasible x and so to no larger bracket. ∎

The argument covers every amount a buyer states for its orders, and needs the workflows to be the true ones: a buyer that leaves out a requirement of its order can be served a run that is worth nothing to it. The sequence of runs on a place is part of x, so the proof holds with places.

**(b) p_b ≤ v_b(x*), and a buyer none of whose orders is done pays nothing.**

*Proof.* The best award without b is feasible with b, its orders undone, so W* ≥ W_−b, i.e. p_b ≤ v_b(x*). If none of b's orders is done, x* is feasible without b, so W_−b = W* and p_b = 0. ∎

Nothing bounds p_b from below without part (c): under a discount on every unit it can be less than 0 (Example N).

**(c) If all supplier prices are additive, each buyer pays at least the unit prices of its own stages, and the buyers' payments cover the suppliers.**

*Proof.* Remove the orders of b from x* and keep everything else. This is feasible without b: quantities and capacities only decrease, and on every place the remaining runs keep their order. Its surplus is at least W* − v_b(x*) + c_b, where c_b is the sum of the unit prices of b's stages: the suppliers are paid c_b less (additivity), and where b's runs are gone the runs behind them on a place start no later, so that no other buyer's cost of waiting rises. Hence W_−b ≥ W* − v_b(x*) + c_b, i.e. p_b ≥ c_b. Summing over b gives Σ_b p_b ≥ c(x*). ∎

The arithmetic of the three proofs is checked in Lean 4 (`knowledge/o71/lean/Boerse.lean`, version 4.36.0, without Mathlib and without `sorry`). This is a modest check: each proof is a few lines of linear arithmetic over an abstract set of awards, and every property of the clearing it uses enters as a hypothesis. Nothing links the Lean text to the program.

## A.3 Proposition 2

**Proposition 2.** Let amounts be real numbers from 0, workflows known and runs take time (A.1), and let every order be allowed to carry a cost of waiting of any size (assumption T). Consider a rule for the buyers that

- (i) chooses an award that maximises the stated surplus,
- (ii) makes the true statement a best response whatever the others state, and
- (iii) leaves no buyer that states the truth with less than it has by staying away (utility at least 0).

Then at every profile of statements every buyer pays at most its pivot payment. The pivot rule is such a rule (Proposition 1), so it collects the most from every buyer, and if the suppliers are paid their bids, its deficit is the least any such rule can have.

*Proof.* Fix the rule, the statements of the others, and a buyer b with true orders θ. Write v for its true v_b. For λ in [0, 1] let λθ be the orders of θ with every amount multiplied by λ; a buyer with these orders values x at λ·v(x). Let x(λ) and p(λ) be the award and b's payment when b states λθ, and U(λ) = λ·v(x(λ)) − p(λ) the utility of the buyer with orders λθ when it states them.

*Step 1: along the ray, utility rises as the optimum does.* By (ii), the buyer with orders λθ does not gain by stating μθ: U(λ) ≥ λ·v(x(μ)) − p(μ) = U(μ) + (λ − μ)·g(μ), with g(μ) = v(x(μ)). Let G(λ) = max over F of λ·v(x) + S_−b(x), the optimum when b states λθ. By (i), x(μ) attains G(μ), so G(λ) ≥ μ·v(x(μ)) + S_−b(x(μ)) + (λ − μ)·v(x(μ)) = G(μ) + (λ − μ)·g(μ). Both inequalities hold for every λ and μ. Exchanging λ and μ gives, for μ < λ,

(λ − μ)·g(μ) ≤ U(λ) − U(μ) ≤ (λ − μ)·g(λ), and the same for G.

So g does not fall, and D = U − G satisfies |D(λ) − D(μ)| ≤ (λ − μ)·(g(λ) − g(μ)). Cut [0, 1] into n equal parts: |D(1) − D(0)| ≤ (1/n)·Σ_k (g(k/n) − g((k − 1)/n)) = (g(1) − g(0))/n. This holds for every n, so D(1) = D(0):

U(1) − U(0) = G(1) − G(0) = W* − W⁰_b.

*Step 2: buyers to whom nothing is worth anything all have the same utility.* The buyer with orders 0θ values every award at 0. Let s and s′ be two statements with the workflows of θ, each the true orders of a buyer that values every award at 0. By (ii) the first buyer does not gain by stating s′, so −p(s) ≥ −p(s′), and conversely. So all such buyers pay the same amount −u₀ and have utility u₀, which depends on the others' statements and on the workflows of θ only. With Step 1,

U(1) = u₀ + W* − W⁰_b, that is, b pays v(x*) − (W* − W⁰_b) − u₀. (∗)

*Step 3: the buyer whose orders are not worth doing.* Let θ′ be the orders of θ, each with worth 0 and, by (T), a cost of waiting of w a period in place of whatever cost of time it had. F is unchanged, and so is W⁰_b. Runs take time (A.1), so an order that is done waits at least one started period: a buyer with orders θ′ values an award that does one of its orders at −w or less, and such an award has a surplus of at most W⁰_b − w. Choose w > W⁰_b − W_−b. Then every optimal award at θ′ leaves the orders of b undone, the optimum is W_−b, and the buyer's value is 0. Its ray ends at a buyer that values every award at 0, so (∗) applies to it with the same u₀ and the same W⁰_b: its utility is u₀ + W_−b − W⁰_b, which by (iii) is at least 0. Hence u₀ ≥ W⁰_b − W_−b.

*Step 4.* With (∗): b pays at most v(x*) − (W* − W⁰_b) − (W⁰_b − W_−b) = W_−b − (W* − v(x*)), its pivot payment. Summing over the buyers bounds what the rule collects by what the pivot rule collects at the same award, and the suppliers receive the same there. ∎

**Remark 1 (why the buyer to whom nothing is worth anything is not enough).** If the suppliers never ask less for more work, an order worth nothing is never worth doing for the others, W⁰_b = W_−b, and Step 3 is not needed: (iii) for the buyer of Step 2 gives u₀ ≥ 0 and (∗) is the bound. Under a discount on every unit this fails. *Example N* (computed at the solver, `agents/satz2_beispiel.py`): one supplier asks 100 for a report and, from 2 reports on, 60 less for every report, so that 1 report costs 100 and 2 cost 80. Buyer A has an order worth 500, buyer B one worth 1. Both are done (a surplus of 421 against 400 with A alone): B's order is done because it makes A's report cheaper. Under the pivot rule A pays 79 and B pays −20; the exchange pays B and is short 21. Here W⁰_B = 420 and W_−B = 400. If B's order carries a cost of waiting of 1000 a period, it is not done, the surplus is 400, and B pays 0. On our 40 large rounds with a discount, whose discounts are of this kind, no pivot payment at the true orders is below 0 (286 buyers).

**Remark 2 (without assumption T the statement is false).** Let orders carry a worth only. In Example N let A pay as under the pivot rule and let B, when its order is done, pay 80 less what A stated, and nothing if A stated 80 or more. For B this is (∗) with u₀ = 0: W⁰_B is A's stated worth less 80, or 0 if that is less. The award is optimal. B's payment does not depend on the worth it states, and its order is done exactly when its stated worth is at least that payment, so truth is a best response whatever A states; its utility is never below 0. The rule meets (i) to (iii) on these orders, and where A states 100 or more it collects 0 from B, 20 more than the pivot rule (enumerated on whole amounts: every worth of A from 0 to 200 and of B from 0 to 150 against every statement of B, `agents/satz2_beispiel.py bemerkung2`). With a cost of waiting allowed it fails (iii): a buyer B whose order is worth 0 and costs it 10 of waiting when done is served (410 against 400), values that at −10 and pays 0.

**Remark 3 (whole amounts).** The program takes whole amounts and a worth of at least 1. There a rule can collect one unit more than the pivot rule for every order: with one buyer and one supplier at price c, serve the buyer if its stated worth is at least c + 1 and charge c + 1. This is optimal (at a worth of exactly c serving and not serving are equally good), truthful and voluntary, and collects c + 1 where the pivot rule collects c; a buyer with k such orders at k suppliers pays k more. Step 1 uses every λ between 0 and 1 and has no counterpart on whole amounts; we have no bound for them and claim none. [**TODO**: a bound on whole amounts, or leave it.]

**Remark 4 (what is known).** That a rule with (i) and (ii) is a Groves rule, so that payments are fixed up to a term that does not depend on the buyer's own statement, is a known characterisation [Green and Laffont 1977 (ABS); Holmström 1979 (ABS)]; Step 1 proves what is needed of it here directly, along rays, which suffices because the value of an award is linear in the amounts. That among efficient mechanisms a generalisation of the Vickrey–Clarke–Groves mechanism maximises the planner's revenue is a known result as well [Krishna and Perry 1997 (FT)]. It is stated for types that are distributed independently, for mechanisms that are incentive compatible in the Bayesian sense and individually rational at the interim stage (the expected payoff of every type is at least a given level, which may depend on the type), and for expected payments: among such efficient mechanisms the Vickrey–Clarke–Groves mechanism based on each agent's "most reluctant" type maximises the expected payment of each agent (their Theorem 1), and one of them balances the budget if and only if that mechanism runs an expected surplus (their Theorem 2). That class is larger than the rules of Proposition 2; Proposition 2 bounds every payment, not its expectation, and uses no distribution. In those terms Step 3 says that the buyer that is hardest to keep in is not the one to whom nothing is worth anything but the one whose orders are not worth doing, and that the pivot rule is the Groves rule based on it. Proposition 2 asks for truth as a best response whatever the others state. Rules that make truth best only on average over the others' orders are not covered and were not studied.

**Remark 5 (Lean).** Steps 1 to 4 are in Lean 4 (`knowledge/o71/lean/Proposition2.lean`, version 4.36.0, without Mathlib and without `sorry`; `tools/lean-probe.sh` checks it). The text takes an abstract set of awards, a set of statements with a value for every award, and a rule that gives every statement an award and a payment; (i), (ii) and (iii) are its hypotheses, together with the two rays and what Step 3 says of the buyer whose orders are not worth doing (a value of at most −w where one of its orders is done, 0 otherwise, w > W⁰_b − W_−b). Its conclusion is the bound of the proposition for one buyer. Three limits. Amounts are rational numbers there, since the core of Lean has no real numbers; the argument uses the rules of an ordered field and that every number is exceeded by a whole one. The sum over the buyers and the sentence on the deficit are not in the text. And as in A.2 nothing links the Lean text to the program: that the clearing is optimal, and that a run takes time, are hypotheses. That the hypotheses can hold together is shown in the text on one buyer with an order worth 500 and one supplier at a price of 100, where the pivot rule meets all of them and the buyer pays exactly the bound, 100. With the conclusion sharpened by 1, with (i), (ii) or (iii) weakened by 1, or with w not above W⁰_b − W_−b, Lean rejects the text (7 counter-checks in the script). `knowledge/o71/lean/Fehlbetrag.lean` holds the earlier form of the argument, which assumes W⁰_b = W_−b (Remark 1).

## A.4 Examples

Examples 1, X, Y and N are computed at the solver with the program's payment functions, every figure asserted against the calculation by hand; Example 2 is an enumeration.

**Example 1 (the deficit; `agents/subvention.py`).** One supplier asks p for the first run of a session and p − f for every further one; n buyers each want one run, worth more than p. The supplier receives n·p − (n − 1)·f. Without one buyer the others save p − f, so each pays p − f, and the exchange is short f. Checked for n = 2, 3 and 5.

**Example X (under the fee truth is not a best response; `agents/gebuehr_beispiel.py`).** p = 100, f = 40, 2 buyers with an order worth 500 each. At the true orders each pays 60 and 20 of the shortfall of 40 and gains 420. If one buyer states 61, both orders are still done and its own pivot payment stays 60, but the other's rises to 99: without that buyer an order stated at 61 would not be done. The shortfall is 1, the first buyer pays 61 and gains 439. Every statement from 61 to 98 gains, the lower the more; from 99 on nothing is gained. A buyer that is alone and states 98 is not served. Under the covered rule the statement of 61 saves 20.

**Example Y (under the fee a buyer served can be worse off than staying away; same script).** A third buyer has an order worth 61. Each pays 60 under the pivot rule, and the third gains 1. The shortfall of 40 in equal parts is 14, 13 and 13: the third pays 73 for an order worth 61. Under the covered rule its part is 0.

**Example N** is in Remark 1.

**Example 2 (no resting point on the supplier side).** Two suppliers without costs can each deliver 2 reports; 3 orders of one report each are worth 10. Each supplier names a whole price from 1 to 10 and receives it per report; the cheaper one delivers 2, the other the third. None of the 100 pairs of prices is a resting point, under each of 3 rules for ties (enumerated in full). By hand: if the other asks more than 6, it pays to undercut it by 1; if it asks 5 or less, it pays to go back to 10 for the one order the other cannot serve; then the other undercuts again. This is Edgeworth's cycle for sellers with limited capacity [Levitan and Shubik 1972 (ABS)] in the terms of the exchange, and the reason the article takes the suppliers' prices as posted.

---

## Prüfvermerk

- Beispiele: `agents/satz2_beispiel.py` (N; die Zählung der Pivot-Zahlungen auf den 40 Runden mit Rabatt: 286 Käufer, kleinste Zahlung 0, 5 Runden mit Fehlbetrag, zusammen 417 wie in Versuch 43, 64 s), `agents/gebuehr_beispiel.py` (X, Y), `agents/subvention.py` (Beispiel 1), alle in auction. Beispiel 2 unverändert aus dem Entwurf vom 8.12. (dort vollständig aufgezählt, hier nicht neu gerechnet).
- Bemerkung 2 ist nicht am Löser gerechnet (die Regel ist im Programm nicht gebaut), aber vollständig aufgezählt: `agents/satz2_beispiel.py bemerkung2`, 30351 Fälle, in 15251 davon 20 mehr als die Pivot-Regel; die erste, falsche Fassung der Regel wird als Gegenprobe rot. Die 410 gegen 400 im letzten Satz sind von Hand: 500 + 0 − 10 − 80 gegen 500 − 100.
- Unabhängiger Leser (10.12., ein Helfer ohne Verlauf, mit `agents/satz2_beispiel.py` und `agents/gebuehr_beispiel.py` am Löser): Schritte 1 und 4 und die Folgerung zum Fehlbetrag ohne Befund (die Bilanz der Pivot-Regel ist an jedem optimalen Zuschlag dieselbe); Schritt 2 gilt nur unter Meldungen mit denselben Workflows, Schritt 3 nur, wenn jeder Lauf Zeit braucht (das Programm ließe eine Dauer von 0 zu), Proposition 1 (a) nur für Meldungen von Beträgen: Alle drei stehen jetzt als Annahmen in A.1. Bemerkung 2 war in der ersten Fassung falsch („B zahlt immer 0“ ist keine beste Antwort, wenn A weniger als 80 meldet); die Regel ist berichtigt. Er hat versucht, die Proposition unter den Annahmen zu brechen (Groves-Regel mit W⁰_b, Gleichstände, Fristen, mehrere Aufträge), ohne Erfolg. Im Hauptentwurf fand er „on whole amounts true up to one unit“ falsch (k Aufträge: k Einheiten mehr); dort berichtigt.
- Lean (10.12., nachgetragen): `tools/lean-probe.sh <lean>` nimmt die 4 Dateien in `knowledge/o71/lean/` an (Lean 4.36.0, 16 Sätze, keiner an `sorryAx`) und lässt 7 Gegenproben an `Proposition2.lean` laufen, jede in dem Satz abgelehnt, den sie treffen soll. Die Probe selbst wird rot, wenn ein Beweis durch `sorry` ersetzt ist (Lean nimmt die Datei dann mit Warnung an; die Probe meldet „hängt an sorryAx“). Lean kommt mit `tools/lean-holen.sh <verzeichnis>` als Release-Archiv des Projekts (in einem leeren Verzeichnis getestet: 30 s). „Lean ist in der Sitzung nicht installiert“ in der ersten Fassung von Bemerkung 5 war falsch: Es lag seit dem 7.12. im Scratchpad, nur nicht im Suchpfad (L#46).
- Krishna und Perry am Volltext gelesen (12.12., Fassung vom 14.04.1998 im Archiv unter 9703010, von der Zusammenfassung bis zum Beweis von Theorem 2; die Anwendungen danach und der Anhang mit Lemma 1 nicht): Bayessche Anreizverträglichkeit, Teilnahme interim (Definition 2), unabhängige Typen, erwartete Zahlungen; das bestätigt die Lesung im Browser des Nutzers vom 8.12. ([literatur-jaamas-3.md](literatur-jaamas-3.md)). Ob Proposition 2 aus Theorem 1 dort folgt oder umgekehrt, ist nicht untersucht; Remark 4 sagt nur, worin sich die Aussagen unterscheiden.
- Nicht geprüft: ob die Zeitschrift den Beweis im Anhang oder im Text will; die Summe über die Käufer und der Satz zum Fehlbetrag sind nicht in Lean.
