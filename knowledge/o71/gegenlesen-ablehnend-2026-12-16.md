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

