---
type: review
title: "Ablehnende Gutachten zum Artikel „The Price of Asking“ und zur Gliederung von Paper 1 (Theorie; Versuche)"
status: recorded
updated: 2026-12-16
topic: O#71
---

# Ablehnende Gutachten (16. Dezember)

Anlass: Nutzer nach der [Gliederung](gliederung-artikel-1.md): „do an adv review“. Zwei Sprachmodelle als Helfer der
Sitzung lasen den Entwurf (`entwurf-preis-des-fragens.md` und die Anhänge A bis F auf `09ab34d`, wie im PDF zum
Korrekturlesen) und die Gliederung, jeder mit dem Auftrag, Gründe für eine Ablehnung zu suchen: einer die Theorie
(Sätze, Beweise, Neuheit), einer die Versuche (Fragen, Zählungen, Statistik, Wiederholbarkeit). Keine Modellaufrufe
in auction, keine Änderung an Dateien. Aussagen der Gutachter über Literatur sind aus dem Gedächtnis und ungeprüft
(keine Literaturmarke, L#38).

## Von der Sitzung nachgeprüft (Versuche)

- **Zelle ohne Rabatt unter der überdeckten Regel** (Gutachten Versuche, Punkt 1): `round35/serie.json`, Zeilen
  `summary` der Gruppe `kein-rabatt`, Regel `pivot-covered`: `jointShort` 0 bei allen drei Modellen (kein
  Fehlbetrag, die Zahlung ist dort die der Pivot-Regel); eigene Aufträge bei haiku in 104 von 111, sonnet 82 von 111,
  opus 35 von 110 gültigen Antworten; `withGain` 0 bei allen. Opus weicht also in 75 von 110 ab (110 − 35), ohne
  dass eine Antwort gewinnt. Unter der Pivot-Regel auf denselben Runden: 110, 111 und 111 von 111. Stimmt.
- **Erkennen der Regel** (Punkt 1): `agents/README.md`, Versuch 37: in den verdeckten Wortlauten nennen 170 bis 192
  von 222 Antworten von haiku und opus die Regel („VCG“, „Clarke“); „this trial does not separate deriving from
  recognising“. Der Entwurf nennt die Zahl nicht; §7.2 sagt „whether the agent recognises the rule or derives the
  answer“. Stimmt.
- **Obergrenze nur im Arm „free“** (Punkt 2): Der Satz „a stated worth above 10000 counts as 10000“ steht in Anhang B
  einmal, beim Wortlaut der Regel „free“; §4 und §8 nennen die Obergrenze als Wahl. Stimmt; ob sie die Richtung nach
  oben erzeugt, ist ungeprüft (eine Probe wäre ein Arm mit der Obergrenze in allen Regeln).
- Nicht nachgeprüft: alle übrigen vom Gutachter selbst gerechneten Zahlen (als „(computed)“ markiert), darunter
  257 und 252 von 595 Antworten mit einem niedrigeren Wert unter „free“, 16.6 % und 11.57 % Verlust, 5109 von 5115.

## Von der Sitzung nachgeprüft (Theorie)

- **„the best rule that stays truthful and needs none“** (Gutachten Theorie, Punkt 4): Der Satz steht so in §7.1
  („What does money from outside buy?“). Das Gegenbeispiel von der Sitzung von Hand nachgerechnet, nicht am Löser:
  ein Anbieter, erster Lauf 100, jeder weitere 60 (p = 100, f = 40, die Preisliste aus „The deficit“ in §4), zwei
  Käufer mit Wert 90. Zu Listenpreisen kostet jeder Lauf 100 > 90: niemand wird bedient, Überschuss 0. Gleiche
  Kostenanteile (80 je Käufer, wenn beide mindestens 80 melden, sonst 100 für einen allein): beide bedient, Kosten
  160 gedeckt, Überschuss 180 − 160 = 20; die wahre Meldung 90 ist beste Antwort auf jede Meldung des anderen
  (meldet der andere unter 80, wäre der Preis 100 > 90). „best“ trägt der Text also nicht.
- **Kein Verweis auf Kostenteilung** (Punkt 4): im Entwurf samt Anhängen 0 Treffer für „Moulin“, „cost shar“,
  „Shapley“. Stimmt. Ob die genannte Literatur das aussagt, ist ungeprüft.
- **Satz 2 ohne Einschränkung** (Punkt 1): Die Zusammenfassung sagt „for real-valued amounts“, §4 „The proof is for
  real amounts“; Beitrag 4 der Einleitung und §7.1 nennen die Einschränkung nicht; Anhang A: „we have no bound for
  them and claim none“. Stimmt.
- **„Saying more costs exactly that much more“** (Punkt 8) steht im Text; §4 definiert die Zahlung unter „charged“
  als den gemeldeten Wert der erledigten Aufträge. Ob eine höher gemeldete Wartezeit die Zahlung senkt, ist am
  Programm ungeprüft.
- **„short 417 in 5 rounds and keeps 9 438“** (Punkt 5) steht so in §7.1. Stimmt.
- Nicht nachgeprüft: alle übrigen Handrechnungen des Gutachters ([H]), darunter Punkt 3 (freie Verfügung, zweite
  Identität in Beispiel N) und Punkt 5 (Rabatt auf alle Einheiten), und alle Aussagen über Literatur ([M]).

## Gutachten Versuche (wörtlich)

**Verdict: major revision, bordering on reject.** Strongest reason: the paper's own data contain a rule that is payoff-identical to pivot, under which the strongest model leaves the truth in about two thirds of answers. So "the answer follows what it costs to give" is not what was measured; "the answer follows how the payment paragraph is worded" fits at least as well.

### Fatal or near-fatal

**1. Truth under pivot is not shown to be caused by the rule.**
Claim: "four models of two providers state true orders in all 2380 cases, without being told this is best" (Abstract); "The stronger models follow what the statement costs" (§6.1).
- **Recognition is measured and omitted.** README trial 37: answers name VCG/Clarke in 170–192 of 222 (haiku, opus) under the *disguised* wordings, and it concludes "this trial does not separate deriving from recognising". The paper reports only "change nothing".
- **Textbook phrase on all 2380.** B.1: "You pay what your presence costs everybody else … not counting your own part (your stated worth less your stated cost of waiting…)".
- **Echo is the default for haiku.** The prompt hands over "The buyer's orders, as they truly are" and asks for the same fields. Haiku echoes 544/595 under the free rule, 161–170/222 in the trap and 198/594 under pay-as-bid (zero payoff). Its 595/595 says nothing about pivot.
- **The second provider's model** got neither trap nor free rule. Rule-sensitivity is shown for two models of one provider.
- **The trap is weak.** It adds "On top of that, you pay one tenth of the worth you stated". A model keyed on "I pay my stated number, so shade" passes without deriving anything.
- **Disconfirming cell.** On the 15 small rounds with no discount the covered rule equals pivot (Prop. 1c: no shortfall). There opus states below the truth in 75 of 110 and sonnet in 28 of 111 (computed from `round35/serie.json`). This contradicts §7.2: "A rule under which truth is dominant is robust to the model and to the run".

Fix: reword to a behavioural claim ("under one textbook wording, in one-shot calls, four models returned the figures they were given") and add the controls below.
Paper 1: does not survive. It keeps the headline and moves the covered-rule evidence to Paper 2, which worsens the problem.

**2. The arms do not differ "only in the rule"; the free direction is confounded and two-sided.**
Claim: "only the rule differs between the three" (§1); "the two stronger of three models often overstate" (Abstract).
- The free arm alone adds "a stated worth above 10000 counts as 10000", an advertised target. Opus has an order at the ceiling in 385/595.
- Every arm says "You may state the true figures or any others; the exchange cannot tell".
- Honest denominators: overstating cases are haiku 22/595 (3.7 %), sonnet 292/595 (49.1 %), opus 427/595 (71.8 %) (percentages computed).
- Unreported: sonnet states some worth *lower* in 257/595 cases and opus in 252 (computed, `round45/serie.json`). At least 101 and 105 of these (computed) are not explained by the 156 and 147 unprofitable orders.
- The second provider was not asked.

Fix: "two of three models of one provider"; add a silent-cap arm or put the ceiling text in all arms; report up and down per model.
Paper 1: unchanged, does not survive as worded.

**3. "Neither the model nor the run" is a ceiling result plus under-powered variance shares.**
Claim: "under the pivot rule it depends on neither" (§9); "29 to 92 % of its variation lying between runs" (§1).
- 1107/1107 is determinism of three same-family models on one template; it is not robustness to "which model arrives".
- Variance shares come from 3 runs × 16 rounds with no intervals. The 92.2 % rests on one round (100 / 96.4 / 17.9 %).
- Figure 1 intervals resample rounds only. §6.4 itself shows this is too narrow for sonnet, so "+1.19 [0.02; 2.33]" above the queue is unsupported (run 3 lies 5.42 points lower).
- No multiplicity control anywhere.

Fix: say "for these models"; use a two-level bootstrap (rounds and runs); drop or bound the shares.
Paper 1: keeps Table 2 and the claim; rewording suffices.

### Major

**4. "Misstatements cost up to 7.2 %" (Abstract).** It is the maximum of 7 cells: the weakest model, one run, all buyers the same model. It is not even the maximum: 16.6 % in one setting (README trial 42) and 11.57 % in haiku's run 3 (computed, 100 − 88.43). The other models lose 0.76–2.58 %. The queue baseline has no model in the loop (a perfectly rational taker), which is asymmetric. Of the 3.76 points, 3.02 are sequencing, not elicitation. Fix: give the range per model with run spread; say "scheduling". Paper 1: keeps "cost of misreports"; reword.

**5. Reproducibility.**
- Undated aliases; all series fall within 7–13 Dec 2026.
- Calls go through a coding CLI whose system text is "not ours and not shown". Median input is 4341 tokens (computed, `round35`) for a question of at most 487 words (computed, B.1).
- Second provider: raw answers are not public, and README trial 44 says "the evaluation ran there and was not repeated". That is 595 of the 2380 cases. Its CLI cannot withhold tools.
- `melden.sh` sets errored or refused calls aside and re-asks them; the count is not reported.

Fix: rerun the pivot/charged core through a raw API with a pinned snapshot and empty system text; publish everything.

**6. Selective denominators for "all".** Pivot is not 100 % elsewhere in the repository. Haiku has 220/222 on the small rounds and 218/222 under the rebate wording. With feedback over five periods sonnet has 72–74 of 74 (trial 36, dropped). All single-shot pivot statements: 5109 of 5115 (computed). §8 never names "no repetition or feedback", though data exist. Fix: report the full count and the limitation.

**7. Who pays (Table 4, 58 rounds, rewordings, Threshold).**
- Survives: pivot at list prices (2569/2574, 0.93 %).
- Confounded: fee against covered against Threshold. It rests on one model; clause and payment are inseparable; series ran on different days; rounds were selected on deficit; the 80 % level was chosen post hoc; rewordings were written after results; sign tests are on post-hoc contrasts.
- Should not be in a paper: Threshold against fee across days, cap-word counts, outside-money arithmetic.

Paper 1 removes these, which is right. It must keep the no-discount covered cell as a control, not as an "optional row".

**8. "Agents" and the program anecdote.** Subjects are one-shot respondents without tools. The "15 of 16" anecdote is differential non-response by rule (the stronger second-provider model's pay-as-bid result rests on 1 answer), with counts the README marks "not checked here". Drop it; Paper 1 does.

### Minor

- "Every model understates": haiku is below truth in 389/594 (computed).
- Invalid answers remove whole rounds (haiku 79 rounds).
- Thinking and effort settings are unreported; Table 3 mixes providers (README: 1074 of 1169 Gemini output tokens are thinking).
- The 16 repeat rounds lie below the 80.
- "64.9 % of the gain" is a ratio without an interval.
- §5 has a German bracket; TODOs remain in §2, §6.2, §7.1 and the Declarations.
- Twelve of thirteen priority rules are post hoc (disclosed).

### Minimum experiment before submission

"No new model calls needed" (outline) is wrong. Run on the 30 small rounds, 74 buyers, 3 runs, four models including the second provider:
- **(A) Scaled pivot**, "you pay twice / half what your presence costs everybody else". No own statement appears in the payment; the best statement is half / double the truth (my derivation, to be verified at the solver).
- **(B) Pivot plus an inert clause** naming the stated worth.
- **(C) No payment paragraph** (echo base rate).

That is 4 arms × 222 × 4 models = 3552 calls (computed). Add trap and free rule for the second provider's model, and plain pivot through a raw API.

Fixable by rewording alone: issues 3, 4, 6, 7, 8 and the denominators of 2.

### Spot-checks (all match)

| Number | Paper | Data |
|---|---|---|
| 2380/2380 | Abstract, Table 1 | `round42` + `round44` `serie.json`, recounted |
| Losses 7.19 / 2.58 / 0.76 / 0.87 % | §6.3 | joint rows, recomputed |
| Operator keeps 37.1 / 13.4 / 24.7 % | §7.1 | `round42` joint balance |
| Free rule 544 / 87 / 48 own orders, 22 / 292 / 427 above | Table 1 | `round45/serie.json` |
| Table 2 | §6.4 | README trial 47 |
| 1327/1331 | §6.1 | README trial 37 |
| 96.24 % (queue) | §6.2 | README trials 42 and 45 |

### Tried to break, could not

- The pivot and pay-as-bid counts.
- The trap for sonnet and opus: they leave the truth and gain (60.7 % and 79.7 % of the grid gain, README).
- The rebate wording: it says "You first owe … the worth you stated", yet sonnet 222/222 and opus 221/221 stay truthful. This argues against a pure "mentions stated worth, so shade" heuristic, though they name VCG there.
- Pivot at list prices.

### Not checked

- Bootstrap and solver code, proofs and Lean.
- Appendices D–F; the numbers in C.3–C.5 and the Threshold series.
- Raw answers on `rohdaten`; whether thinking was on.
- Every citation (none verified).
- No model calls were made.

Verified items are those marked "(computed)" or tied to a file or README section. Everything else is judgement, and the computed counts should be re-checked before they are relied on in any text.

## Gutachten Theorie (wörtlich)

**Verdict: major revision (reject as a theory contribution).** Strongest reason: Proposition 2 is a short corollary of known results, it is not proved for the whole-amount mechanism that was actually run, and its only non-standard step exists because the cost function is non-monotone. Yet the abstract, contribution 4 and §7.1 lean on it without those qualifiers.

Tags: [V] verified in the draft or Lean text; [H] my own hand calculation, not run at the solver; [J] judgement; [M] from memory, unverified.

### Fatal or near-fatal

**1. Proposition 2 does not cover the experiment.**
- Claim: "So Proposition 2 leaves no efficient rule that charges the buyers and keeps both guarantees" (§7.1); likewise contribution 4 and the conclusion, with no qualifier.
- [V] The proof needs every λ in [0,1]. The program takes whole amounts and worth ≥ 1, and Remark 3 says "we have no bound for them and claim none". Remark 2 shows the statement is false without waiting costs.
- [V] So "for real-valued amounts" does real work; only the abstract keeps it.
- [J] A lattice-path version of Step 1 should give "pivot plus an error of order grid step × number of amounts × range of the coefficient"; I have not proved it.
- Fix: prove that bound, or write "on the continuous relaxation" at every use, including "the covered rule … Proposition 2 leads one to expect".
- Paper 1: not fixed; the outline keeps Proposition 2 in the abstract and is silent on whole amounts.

**2. Novelty of Proposition 2.**
- Claim: "we prove … that no efficient, voluntary rule charging it to buyers keeps truth always a best answer" (Abstract).
- [V] The type space is a cone with values linear in amounts; Step 1 is an envelope argument on rays.
- [M] A theorist would say: efficient plus dominant-strategy on a convex domain gives Groves (Holmström); ex-post IR at the worst-off type caps h_b at the infimum of W* over own types; so the pivot is revenue-maximal iff a "null type" exists. That is the ex-post analogue of Krishna–Perry and, I believe, textbook.
- [V] Remark 4 nearly concedes this; the abstract and contributions do not.
- Fix: rename it "Corollary (known)", say "we note" instead of "we prove", keep the self-contained proof in the appendix.
- Paper 1: survives only if demoted.

**3. Step 3, assumption T and Example N are artefacts of a non-monotone cost.**
- [V] Example N: 1 report costs 100, 2 cost 80.
- [H] In §5's generator (threshold 2 to 4, 10 to 40 % off every unit) total cost falls at the threshold when the discount exceeds 1/threshold, so this is possible for thresholds 3 and 4.
- [H] Let the clearing overbuy (free disposal, c̃(q) = min over q′ ≥ q of c(q′)). Then W⁰_b = W_−b; Remark 1's two-line argument suffices; T, Remark 2 and negative pivot payments disappear.
- [H] Without it, "known workflows" is load-bearing: in Example N, A alone pays 100; with a second worthless order of its own it pays 80; with a second identity it nets 59, below the true cost of 80.
- [V] Proposition 1(a) in §4 says "any statement"; only Appendix A restricts to amounts.
- Fix: add free disposal, or state in §4 that the set of orders and identities is verifiable and that (iii) is required of types that would never submit (worth 0, large waiting cost).
- Paper 1: unchanged.

**4. A false optimality claim and a missing baseline.**
- Claim: "pivot at list prices, the best rule that stays truthful and needs none" (§7.1).
- [H] Counterexample: p = 100, f = 40 (Example 1's schedule), two buyers worth 90 each. Pivot at list prices serves nobody, surplus 0. Equal cost shares (80 each if both state ≥ 80, otherwise 100 alone) are dominant-strategy, voluntary, exactly balanced, and give surplus 20.
- [M] This is the Moulin–Shenker cost-sharing mechanism. That literature (strategyproof cost sharing under submodular costs, budget balance versus efficiency) is the natural frame and is absent ([V] no "Moulin", "Shapley" or "cost shar" in the draft).
- Fix: delete "best"; write "one such rule, not shown optimal"; add the baseline or the citation.
- Paper 1: the sentence goes with "outside money (cut)", but list prices remain the sole remedy. I would still reject that framing.

### Major

**5. The deficit is overgeneralised.**
- Claim: "under quantity discounts the pivot rule runs a deficit, one fixed part of a session" (contribution 4).
- [V] Example 1 uses an incremental schedule; the 40 rounds use all-units discounts (Remark 1: "of this kind"); §3 defines only the latter.
- [H] For all-units discount d at threshold k: with n > k unit buyers each pays p − d and the deficit is 0; at n = k each pays p − k·d and the deficit is k(k−1)d, which can exceed total cost.
- [V] Only 5 of 40 discount rounds are short, and the exchange keeps 9 438 against 417.
- [J] The deficit belongs to increasing returns (sum of marginal costs below total cost), not to "quantity discounts"; capacity rents offset it.
- Fix: "can run"; define both schedules; replace "one fixed part" with the general condition.
- Paper 1: no change planned.

**6. "About 1 %" overclaims by omission.**
- Claim: "avoids it, guarantee intact, at about 1 % of surplus in discount rounds" (Abstract).
- [V] The guarantee claim holds: list-price cost ≥ c, so Proposition 1(a) to (c) apply and efficiency is what is lost.
- [V] 0.93 % is on rounds whose discounts are "drawn, not fitted". With the measured fixed part the loss is 0.98 to 8.88 % (Table C.2), and in 3 of 6 settings it is at least 0.90 per unit of subsidy saved.
- [V] The rule gives up surplus in all 40 rounds to avoid a shortfall in 5 that the other 35 cover many times ("a matter of cash").
- [M] Under Bayesian IC and interim IR, an aggregate VCG surplus is the condition for exact balance (Krishna–Perry, as Remark 4 itself describes).
- Fix: give both ranges and say that ex-post, round-by-round coverage is the requirement being bought.
- Paper 1: abstract wording open; must carry both ranges.

**7. "Two-sided exchange."**
- Claim: "We build a two-sided exchange for agent work" (Abstract, keywords).
- [V] Suppliers are fixed, posted and paid as bid.
- [J] This is a one-sided allocation with a posted cost function. Myerson–Satterthwaite (which opens the deficit paragraph) is a different source of deficit. Example 2 (Edgeworth cycle) is not the reason for posted supply; the standard alternatives are two-sided VCG or trade reduction. "Efficient" means relative to posted prices, not costs.
- Fix: "market with posted supply schedules".
- Paper 1: title and term unchanged.

**8. Free / Charged / Pivotal is one-dimensional.**
- [V] Pay-as-bid charges stated worth less stated waiting cost, and every done order waits at least one period. So "Saying more costs exactly that much more" is false for the waiting-cost figure: stating more lowers the payment.
- [V] Under Free the statement can get a buyer served at a loss, and ceilings are an extra difference between rules.
- [J] "The price of true words … in income" compares the pivot rule with unoptimised shading (haiku 37.1 %), not with equilibrium pay-as-bid.

### Minor

- [V] §4 "on whole amounts a rule can collect one unit more for every order" reads as a bound; it is one example.
- [V] "Every buyer pays at most its pivot payment" is at the rule's own award; with ties individual payments differ, the deficit bound does not.
- [V] The Lean satisfiability witness (`beispiel`) has W⁰ = W_−b = 0, so it never exercises Step 3; add Example N.
- [V] Lean for Proposition 1 encodes the content of (c) as hypothesis `hremove`; it is an arithmetic check only, as the text says.
- [V] The type space is never defined (is the deadline date stated? how do acceptance rates below 100 % enter v_b? is (b) ex post or in expectation?).
- [V] "Under the other two rules truth is not a best answer" should read "not always".
- [M] Missing lines: core-selecting payments (Day–Milgrom; Ausubel–Milgrom), d'Aspremont–Gérard-Varet, false-name bidding (Yokoo et al.), obviously strategy-proof mechanisms (Li), supply-chain and task-dependency auctions (Walsh–Wellman; Babaioff–Nisan), strategy-proofness in the large (Azevedo–Budish), procurement with volume discounts (Davenport–Kalagnanam).

### Tried to break, held

- [V] Step 1: the Riemann-sum bound is correct; g is bounded and monotone.
- [V] Steps 2 to 4, including the join at zero of waiting-cost and deadline types.
- [H] Deficit bound: any such rule's deficit is at least (n−1)W* − Σ_b W_−b, independent of tie-breaking.
- [V] Proposition 1(a) to (c), including places.
- [H] Arithmetic of Examples X, Y and N; Remark 2 and Remark 3 counterexamples.
- [H] "A statement can gain only in a round that is short".
- [V] Lean `proposition2` states the paper's one-buyer bound (over Rat, clearing properties as hypotheses; the sum over buyers is absent, as Remark 5 says).

### The outline (Paper 1)

- Worsens: with Examples X and Y and the three rules gone, Proposition 2 has nothing left to bite on; the optional "share row for opus" would bring back a rule without its definition or example. Drop the row, or move Proposition 2 to Paper 2 and keep one cited sentence.
- Keeps: issues 1, 2, 3, 5, 7 and 8.
- Removes: issue 4's sentence and Example 2.
- Related work at 750 words must still add cost sharing.
- "Standard terms once" is not enough: §4 needs formal definitions of the type space, dominant-strategy truthfulness, ex-post IR and efficiency relative to posted supply.

### Not checked

- No Lean run, no scripts, no solver; the "7 counter-checks" are unverified.
- No empirical counts beyond those quoted; Appendices B, D, E, F and C.2 to C.5 unread.
- No cited paper was consulted; every [M] needs a source check.
- Whether the program's clearing meets the hypotheses.
- All [H] items are single hand calculations in simplified one-supplier cases, so review them before relying on this report.

## Nachtrag: Kontrollversuch 61 (16. Dezember)

Nutzer: „control experiment“, dann „Ja, 3 runs, cap 55 USD“. Versuch 61 in auction (`agents/README.md`, Abschnitte
„Trial 61“; Arme `98c9f4a`, Probe `2b59b11`, Serie `accdd20`, Rohdaten `ff38075`): die 74 Käufer der 30 Runden von
Versuch 35, fünf Texte für „What you pay“ (Pivot; Pivot mit wirkungslosem Satz über den gemeldeten Wert; doppelter
Pivot, beste Meldung etwa die Hälfte; halber Pivot, beste etwa das Doppelte; keine Regel), haiku, sonnet, opus, drei
Läufe, 3330 Aufrufe, 33.50 USD. Ergebnis (aus `kontrolle61.py`):

- opus: unter dem doppelten Pivot Median 50.0 % des Werts, 161 von 220 gültigen nahe der besten Höhe, eigene Aufträge
  14; unter dem halben Median 200.0 %, 188 von 221, eigene 23; unter Pivot 222 von 222 eigene.
- haiku: eigene Aufträge in 207 bis 222 von 222 in jedem Arm, auch ohne Regel (221).
- sonnet: dazwischen (eigene 103 und 86 von 222 unter doppelt und halb).
- Der wirkungslose Satz über den gemeldeten Wert bewegt kein Modell (222, 221, 222 von 222).
- Ohne Regel nennen die Modelle die gegebenen Zahlen: 221, 213, 203 von 222.

Für den Punkt 1 des Gutachtens Versuche heißt das: Bei opus folgt die Meldung der Zahlung, auch wo sie die Wahrheit
nicht zur besten macht; bei haiku ist die wahre Meldung unter Pivot das Abschreiben der gegebenen Zahlen. Nicht
geprüft: das Modell des zweiten Anbieters; die Runden mit Fehlbetrag der überdeckten Regel.
