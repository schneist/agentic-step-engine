# Gutachten von Claude: Plan für Paper 2 („Who Pays for Truth?“), Gegenprüfung

**Herkunft:** Claude Code auf Harrysole, 2.1.2027, eine Sitzung, eine Anfrage nach einem ablehnenden Gutachten.

**Weggelassen:** Die Anfrage mit dem Plan stand im Chat des Nutzers und steht hier nicht, ebenso ein Satz zum Faden-Graph am Ende. Sonst ist der Wortlaut der Antwort unverändert, nur die Überschriften sind eine Ebene tiefer gesetzt. Dieses Repository ist öffentlich.

**Prüfstand:** Das Rechenbeispiel ist mit einem kleinen Skript nachgerechnet (nicht eingecheckt). Die Literatur ist gesucht, aber nicht systematisch; gelesen sind Zusammenfassungen und Katalogeinträge (Crossref, OpenAlex, arXiv), keine Volltexte. Der Befund zu Evans u. a. 2001 stammt aus zweiter Hand, aus der Zusammenfassung einer späteren Arbeit. Die Zahlen zu den zwei GitHub-Projekten stammen aus deren README. Knight und Leveson 1986 ist aus dem Gedächtnis genannt, die Kennung nicht bestätigt.

## Antwort im Wortlaut

### Verdict

**Reject Paper 2 as outlined.** By head office's own objective, the lie in your example costs nothing. The example also misidentifies the supplier's best lie, and your Paper 1 already removes the gap that Paper 2 sets out to study. A smaller paper on how suppliers are paid could survive.

I recomputed the example, searched the literature and read two passages of your Paper 1 notes. I read abstracts and records, not full texts.

### Four faults that come before your questions

**1. The lie is only a transfer.** All three jobs run whether the supplier overstates by 0, 1840 or 2780, and firm surplus is 2780 each time. Head office "wants the surplus of the whole firm", so it should not care. A second department or an audit uses real resources to stop a transfer, so "do nothing" wins your own comparison. You need one of these:
- a cost of head office money
- rents that are wasted
- uncertain job values, so that lies kill good jobs
- suppliers with different costs, so that lies pick the wrong one

**2. 1840 is not the supplier's best lie.** It is the lie that maximises head office's payment.

| Stated first-run cost | Overstatement | Buyers pay | Head office pays |
|---|---|---|---|
| 100 | 0 | 180 | 40 |
| 1940 | 1840 | 180 | 1880 |
| 2400 | 2300 | 1560 | 960 |
| 2880 | 2780 | 3000 | **0** |

This assumes the supplier is paid its stated cost. Its profit peaks where the subsidy is zero, so "suppliers absorb the subsidy" is the wrong story: they absorb the buyers' surplus.

**3. Binding budgets break the truthfulness you are paying for.** The pivotal rule assumes buyers can pay what the rule charges. With private binding budgets, truthful and efficient rules generally fail (Dobzinski et al. 2012). Reading a job's value "from the bid" is also circular, because there is then no true value to misstate.

**4. Paper 1 already closes the gap.** Your handout reports that settling "at list prices" avoids the shortfall and keeps truth a best answer. It costs 0.93 % of surplus on the drawn rounds and 0.98 to 8.88 % in the application. A referee will ask why anyone would fund the gap.

### Your questions

#### 1. Is it worth a paper?

**Not as posed.** Theory already answers most of it:
- A lone supplier paid its stated cost overstates up to the limit.
- A rival disciplines it.
- An audit works when probability times penalty exceeds the gain.
- A cap binds.

You make buyers truthful through the payment rule, then pay suppliers whatever they state. The missing arm is a **truthful payment rule for suppliers**.

What could be new is whether LLM suppliers respond to the payment rule itself, and whether two of them compete or collude. Theory does not settle the second point.

#### 2. What did you miss?

**The three most threatening:**

1. **Groves & Loeb 1979**, "Incentives in a Divisionalized Firm", *Management Science* 25(3), doi:10.1287/mnsc.25.3.221. This is your setting: divisions, head office and truthful reporting. *Sure it exists.*
2. **Evans, Hannan, Krishnan & Moser 2001**, "Honesty in Managerial Reporting", *The Accounting Review* 76(4), doi:10.2308/accr.2001.76.4.537. People who reported to their firm gave up money to stay honest, so "less than theory predicts" is a 25-year-old finding for humans. *Sure.*
3. **Liu, Guo, Gan & Conitzer 2026**, arXiv 2610.19316. They design truthful procurement from LLM providers who can misreport unit costs. *Sure.*

**Also cite (sure unless marked):**

| Work | Identifier | Why |
|---|---|---|
| Moulin & Shenker 2001 | doi:10.1007/pl00004200 | Truthfulness against budget balance under falling costs |
| Dobzinski, Lavi & Nisan 2012 | doi:10.1016/j.geb.2011.08.003 | Budgets against truthfulness |
| Harris, Kriebel & Raviv 1982 | doi:10.1287/mnsc.28.6.604 | Resource allocation inside a firm |
| Antle & Eppen 1985 | doi:10.1287/mnsc.31.2.163 | Slack and rationing |
| Loeb & Magat 1979 | doi:10.1086/466949 | Truth from a lone supplier, at the price of the surplus |
| Baron & Myerson 1982 | doi:10.2307/1912769 | Unknown costs |
| Baron & Besanko 1984 | doi:10.2307/2555518 | Auditing stated costs |
| Laffont & Tirole 1986 | doi:10.1086/261392 | Observed costs |
| Shleifer 1985 | doi:10.2307/2555560 | Yardstick competition |
| Yan, Du & Jaques 2026 | arXiv 2612.34046 | LLM collusion in auctions; one message unlocks near-optimal collusion |
| Zhou et al. 2026 | arXiv 2610.33728 | Audits plus a pivot charge, tested on LLM agents |
| Erlei & Meub 2026 | arXiv 2603.08853 | LLM experts defraud under different market rules |

**Two unreviewed GitHub projects are close to your experiment:**
- `Zxch-Chen/llm-market-mechanisms` has LLM buyers and sellers with private values and costs. Misreporting was 0 of 408 under an honest prompt and 374 of 426 under a profit prompt.
- `takuto-yamamoto/budget-slack-llm` has an LLM manager padding a cost budget sent to headquarters.

#### 3. Is "agents absorb less" publishable?

**Not on its own.** The 0 % against 88 % above suggests you would mostly measure the prompt. In the budget project, 77 % of answers stopped at exactly the "95 %" range given in the prompt. Ozer et al. report 0.2 % to 22.3 % misreporting depending on the task.

To tell a real effect from an artefact:
- **Comprehension:** ask the model for the profit-maximising statement. If it cannot find it, low overstatement is incompetence, not honesty.
- **Slope, not level:** vary the gain from lying and measure the response.
- **Prompts as a sample:** use many wordings of neutral and profit goals, and report the variance between them.
- **Disguise:** pose the same payoffs without words like "cost", "audit" or "experiment".
- **Upper bound:** include a scripted best response and, ideally, a model tuned for profit. Miceli-Barone et al. 2026 (arXiv 2605.31445, sure) found that such tuning increased dishonesty.

A null is publishable if comprehension passes, an equivalence test supports it, and it holds across wordings and model families.

#### 4. Are the four means a contribution?

**They are four small experiments.** "None" is a baseline, not a means.
- **Keep competition.** It is the only arm whose outcome theory leaves open.
- **Cut audit.** The threshold is simple arithmetic, the response will follow the prompt, and Zhou et al. and Das et al. are already close.
- **Fold in the cap.** Paying a lone supplier a fixed outside price is already the truthful rule for one supplier.

Also price the rival's idle capacity. Setting it to nothing assumes the result.

#### 5. Does the firm setting survive?

**Barely.** Head office can read logs, invoices and payroll, and can replace the manager. Only staff effort and opportunity cost stay private, and your model contains neither.

An open market is worse, because nobody has a reason to cover the gap. **A public compute programme buying from independent providers is better.** It has a payer, outsiders with private costs, and a real cost of public money. Keep the firm as one paragraph of application.

#### 6. Smallest acceptable design, and where

**A 2×2 on the supplier side, with scripted truthful buyers:**

| | One supplier | Two suppliers |
|---|---|---|
| **Paid as stated** | baseline | competition |
| **Truthful payment** | fixed outside price | second-price rule |

- Draw costs and job values at random, and put an explicit cost on public money.
- Cross the design with neutral and profit prompts, and at least three model families.
- Use about 40 drawn markets as the unit of analysis, not single calls. That is 1,440 supplier calls per wording and repeat. Forty is my guess; run a power calculation from a pilot.
- Add one arm in which the two suppliers can exchange a message.
- Outcomes: firm or programme surplus, supplier rent, and payer cost.

**Venue: AAMAS**, with TMLR as the fallback. EC would want a theorem you do not have. An accounting or economics journal would probably want human subjects. I do not know the current deadlines.

#### 7. Package rather than paper?

**Yes, but "hard to measure" counts against the package too.** It only helps if the different runs fail differently. Kim et al. 2025, "Correlated Errors in Large Language Models" (arXiv 2506.07962, sure), is the work to face. The classic is Knight & Leveson 1986 on multiversion programming (*IEEE TSE*; sure from memory, identifier not confirmed).

Before release, plant known errors and report the catch rate, the false alarms and the reviewer time, against simply rerunning the same model. If it does not beat the rerun, do not ship it.

#### 8. The weakest point

**The plan asks what it costs to stop suppliers from lying before showing that the lie costs the payer anything it cares about.**

### What I would do next

1. Correct the example and add a real cost of lying.
2. Read Groves & Loeb and Evans et al. in full.
3. Pilot only the two-supplier column. If the agents simply undercut each other to cost, drop Paper 2 and give the result a paragraph in Paper 1.

Sources: [2610.19316](https://arxiv.org/abs/2610.19316), [2612.34046](https://arxiv.org/abs/2612.34046), [2610.33728](https://arxiv.org/abs/2610.33728), [2603.08853](https://arxiv.org/abs/2603.08853), [2605.31445](https://arxiv.org/abs/2605.31445), [2612.08897](https://arxiv.org/abs/2612.08897), [2604.25085](https://arxiv.org/abs/2604.25085), [2506.07962](https://arxiv.org/abs/2506.07962), [llm-market-mechanisms](https://github.com/Zxch-Chen/llm-market-mechanisms), [budget-slack-llm](https://github.com/takuto-yamamoto/budget-slack-llm)
