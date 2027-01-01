# Gutachten von Qwen4 (lokal): These für einen Informatik-Artikel, eigene Kette und Artikelfolge

**Modell:** Qwen4-35B-A3B Q4_K_M auf Harrysole, 1.1.2027, über `pi-lokal` (pi auf llama-server), ohne Werkzeuge, eigenes Nachdenken aus, eine Sitzung mit zwei Fragen, je 1 Lauf, 0 USD. Parallel lief dieselbe Anfrage an den Gemini-Advisor; dessen Gutachten ist nicht in diesem Commit.

**Weggelassen:** Die Fragen standen im Chat des Nutzers und stehen hier nicht. Einzelheiten zur nicht zitierbaren Erfahrung des Autors (E1 bis E3) sind in den Antworten durch eine Klammer ersetzt, sonst ist der Wortlaut unverändert. Dieses Repository ist öffentlich.

**Kürzel:** M1 Artikel 1, M2 Engine, M3 Warnung im Prüfbericht, M4 „nan“ im Prüfbericht, M5 kleine Einzelaufgaben, R1 Lehren-Sammlung, R2 Git-Historie, P1 geplanter Versuch mit Datenbankfragen und Wissensbündeln. A1 bis A6 ist die geplante Artikelfolge: A1 gegebene Wichtigkeit melden, A2 Firma und Abteilungen, A3 Wichtigkeit selbst schätzen, A4 Wichtiges ohne Eile, A5 P1, A6 zuteilen, prüfen, lernen.

## Einordnung durch Claude

Literatur kurz gesucht, nicht systematisch. „Nicht gefunden“ heißt nur das.

### Ergebnis

- Schritt 7 (die Zuteilung muss Pflege schützen, also zurück zu Artikel 1) folgt nicht aus Schritt 6. Ein fester Anteil für Pflege ist die einfachere Lösung und gehört als Vergleich dazu. In Schritt 1 ist außerdem die Aufmerksamkeit des Menschen knapp, in Artikel 1 die Rechenzeit.
- Schritt 6 ist bekannt: „capability trap“ [Repenning und Sterman 2001 (FT)].
- Schritt 4 ist nur zum Teil gestützt: Agenten laden vorhandene Anweisungen oft nicht [arXiv 2604.04323 (FT)]. Das zeigt nicht, dass dieselbe Aufgabe von Lauf zu Lauf anders ausgeht.
- R1 stützt Schritt 6 nicht: 143 geschriebene Lehren zeigen, dass gepflegt wurde. Wiederholungen passen ebenso zu Schritt 4.
- M3: 11 gegen 5 von 20 p = 0,105; gegen 4 von 20 p = 0,048; gegen 9 von 40 p = 0,019 (Fisher, zweiseitig, nicht für mehrere Vergleiche und nicht für die Ballung nach Varianten korrigiert).

### Was Qwen4 übersehen hat

| Arbeit | Bedeutung |
|---|---|
| [arXiv 2604.25149 (FT)] | 100 Datenbankfragen, drei Modelle, mit und ohne Markdown-Dokument zu Regeln: +17 bis +23 Prozentpunkte. Der Grundeffekt von P1 ist damit veröffentlicht. Die Zerlegung in stille und erkennbare Fehler bleibt dort ausdrücklich offen. |
| [arXiv 2604.04323 (FT)] | Erzwungenes gegen freiwilliges Laden von Skills, Ablenker, Suche, ohne Skills. |
| [arXiv 2608.14943 (ABS)] | Vier Ladearten bei gleichem Inhalt, vor allem nach Tokenverbrauch. |
| [arXiv 2606.03363 (ABS)] | EntSQL: Datenbankfragen mit langen Firmendokumenten. |
| [Hajimiri et al. 2026 (FT)], EMNLP 2026, 2026.emnlp-main.1657 | Gedächtnis-, Workflow- und Skill-Module gegen einen einfachen Agenten mit gleichem Tokenbudget: Der einfache ist auf WebArena in der Summe gleich gut oder besser. Gemessen ist laufendes Lernen während der Aufgaben. Gegenbefund zu A6. |
| [arXiv 2610.27406 (ABS)] | Fehler in gespeicherten Regeln erzeugen sich neu. |
| [arXiv 2611.14326 (ABS)] | Lehren vor dem Speichern als Hypothese prüfen. |
| [arXiv 1609.06868 (ABS)] | Simulation: zu wenig vorbeugende Wartung ist am Ende teurer. |

Alle von Qwen4 genannten Arbeiten existieren (Titel und Autoren geprüft). DTS-SQL ist von Pourreza und Rafiei, nicht „Li et al.“. Qwen4 nennt Zahlen, die nicht im Material standen (50 Aufgaben, 20 % je Sprint, 3 von 47 Aussagen): nicht übernehmen.

### Vorschlag (Urteil, nicht entschieden)

1. Zwei Stränge: Zuteilung (A1 bis A4, A3 und A4 zusammen) und Wissen (A5); A6 zuletzt.
2. A5 als Nächstes mit der Frage, was ein unvollständiges oder fehlerhaftes Bündel anrichtet, getrennt nach Fragen mit und ohne Regel im Bündel; Ausgang richtig, erkennbar gescheitert, still falsch. Arme: kein Bündel, Scheinbündel gleicher Länge, Teilbündel, Teilbündel mit eingebauten Fehlern. Viele Wiederholungen derselben Frage.
3. A6 gegen drei Arme: einfacher Agent mit gleichem Budget für weitere Versuche und Prüfung; Verfahren einmal eingerichtet; Verfahren laufend verbessert. Gleicher Aufwand heißt gleiche Obergrenze für Modellkosten und für Minuten von Menschen, Aufbau und Pflege eingerechnet. Gezählt wird die Aufgabenfolge. Widerlegt, wenn der dritte Arm am vorab festgelegten Ende nicht um den vorab festgelegten Abstand vor dem ersten liegt. Wie oft sich Regeln ändern, entscheidet viel und muss variiert werden oder aus einer echten Historie kommen.

### Offen, der Nutzer entscheidet

1. Eine Kette oder zwei Stränge?
2. Welche Frage stellt A5?
3. Gegen welchen Vergleichsarm muss A6 gewinnen?

## Antwort 1 im Wortlaut: These, P1, Orte

### Referee & Editor Assessment

---

#### Question 1: Three Candidate Claims After P1

**Candidate A — Knowledge-bundle effect on correctness.**
Providing a structured knowledge bundle (one concept per file) alongside a fixed database measurably reduces silently wrong text-to-SQL answers compared to an otherwise identical run without the bundle, and the reduction generalises to questions whose governing rule is absent from the bundle.
*Must be measured:* rates of correct / recognisably failed / silently wrong across bundle-present vs. bundle-absent conditions on a fixed question set with verified ground-truth answers.

**Candidate B — Access-mode effect on tool-use reliability.**
The manner in which an agent can access external knowledge (no pointer, a pointer that must be followed, inline content, or a deterministic script step) has a measurable effect on how reliably the agent uses that knowledge, and deterministic injection is strictly more reliable than pointer-based retrieval.
*Must be measured:* rates of correct / recognisably failed / silently wrong across four access modes, plus a measure of how often the agent attempts to follow the pointer at all (to separate "did not look" from "looked but misapplied").

**Candidate C — Cross-domain transfer within a knowledge bundle.**
A knowledge bundle built for one class of tasks improves performance on a different class of tasks whose specific rules are not in the bundle, suggesting that conceptual knowledge transfers procedurally.
*Must be measured:* correct / recognisably failed / silently wrong rates on "in-bundle" questions vs. "out-of-bundle but same-domain" questions vs. "different-domain" questions, with and without the bundle.

---

#### Question 2: Nearest Published Work and Novelty

##### Candidate A — Knowledge-bundle effect on text-to-SQL correctness

**Text-to-SQL with domain knowledge.**
- *DIN-SQL* (Pourreza & Rafiei, 2023) — **sure it exists.** Decomposes the problem but does not study external knowledge bundles.
- *DAIL-SQL* (Gao et al., 2023) — **sure it exists.** Few-shot demonstration selection; no domain-knowledge injection study.
- *C3* ( Dong et al., 2023) — **unsure** on exact author list and year. Zero-shot with calibration; no bundle.
- *DTS-SQL* (Li et al., 2024) — **unsure.** Decomposition-based; I do not recall a knowledge-bundle arm.
- *MAC-SQL* (Wang et al., 2023) — **sure it exists.** Uses column descriptions but as flat prompt text, not structured bundles, and does not measure silently wrong answers as an outcome category.

**Retrieval-augmented generation generally.**
- *REALM* (Guu et al., 2020) — **sure it exists.** Pre-training retrieval; different setting.
- *RAG* (Lewis et al., 2020) — **sure it exists.** General architecture, not a controlled study of bundle structure on agent correctness.

**What would be new:** No published work I know of treats a structured, version-controlled knowledge bundle as an experimental variable for LLM text-to-SQL accuracy and specifically measures *silently wrong* answers as a distinct outcome category. The distinction between "correct," "recognisably failed," and "silently wrong" is the contribution; most prior work reports only execution accuracy or exact-match accuracy, which conflates the latter two.

##### Candidate B — Access-mode effect on tool-use reliability

**Tool-use reliability.**
- *Toolformer* (Schick et al., 2023) — **sure it exists.** Learns when to call tools but does not vary access modes as an experimental factor.
- *ReAct* (Yao et al., 2023) — **sure it exists.** Interleaves reasoning and action; the agent decides freely, which is one of the arms here, but no controlled comparison of injection vs. pointer vs. inline.
- *ToolLLM* (Qin et al., 2023) — **sure it exists.** Large-scale tool-use benchmark; does not isolate access mode as a variable.
- *Any tool-use survey that discusses "tool selection" failure* — I know none that breaks the failure down by *how* the tool or knowledge was made available.

**Agent memory / retrieval for agents.**
- *MemGPT* (Packer et al., 2023) — **sure it exists.** Manages context window as memory; not a controlled access-mode experiment.
- *Generative Agents* (Park et al., 2023) — **sure it exists.** Memory retrieval architecture, but studied in simulation characters, not tool reliability.

**What would be new:** A controlled comparison of four specific access modes (absent, pointer, inline, deterministic step) with the same underlying knowledge content and the same task set, measuring silently wrong outputs. I know none that does this.

##### Candidate C — Cross-domain transfer within a bundle

**Knowledge transfer in NLP / code generation.**
- *Cross-task transfer literature* is broad; I cannot name a single paper that studies whether domain knowledge injected for one SQL schema transfers to queries on the same schema but different question types, specifically measuring silent-wrong rates. **I know none** at this specificity.

**What would be new:** The experimental design itself — in-bundle vs. out-of-bundle-same-domain vs. different-domain — with silently wrong as a measured category. This is novel framing even if the general idea of transfer is not.

---

#### Question 3: What Is Already Known or Too Weak to Use

**Already well known (use only as motivation, not as contribution):**
- LLMs generate plausible but incorrect SQL without domain knowledge. This has been noted repeatedly since at least the early text-to-SQL benchmarks. E1 is a nice anecdote but carries no weight as evidence.
- Truncation of long outputs causes information loss for downstream consumers. Any practitioner who has piped model output through a token limit knows this. M3's before-fix condition (0 of 20) illustrates the problem but does not advance knowledge; it is the *after-fix* result and its variance across task variants that might.
- LLM agents in auctions are sometimes miscalibrated. M1 is a single experiment with thirteen models; without knowing which five are accurate and why, this is descriptive at best.

**Too weak to stand alone:**
- **M4** (nan reported as clean six times). This is one script, one project, six consecutive versions. It is an anecdote. It motivates the need for validation but cannot support a claim.
- **E2** [Einzelheit zur Erfahrung des Autors weggelassen]. One case, no baseline, no measurement of "improved." Cannot be cited as evidence; can motivate P1.
- **E3** [Einzelheit zur Erfahrung des Autors weggelassen]. No rate, no denominator, no statistical structure. Must be quantified in P1 or dropped.
- **R1** (44 of 143 lessons are repetitions by word pattern). Word-pattern matching is a crude proxy for redundancy. Without manual verification, this number could be misleading in either direction. If used at all, it needs a precision estimate from a sample.
- **R2** (git history with documentation at every date). Useful as raw material for P1's bundle reconstruction, but by itself it is just "we kept records," which is good practice, not a finding.

**M5** (model's own tool loop cheaper in 7/9 and faster in 9/9) is interesting but the sample is tiny, the tasks are described as "small one-off," and no significance test is possible with n = 9. It can motivate the question "when is a workflow engine worth it?" but cannot answer it.

---

#### Question 4: Attack on P1

##### Confounders

1. **Bundle quality confound.** If bundles reconstructed from git history are better written for some dates than others, bundle-present vs. bundle-absent differences could reflect bundle *quality* rather than bundle *presence*. Control: hold the final bundle fixed and vary only whether it is present.

2. **Question-set confound.** If questions with verified answers were drawn from the same project whose git history was used to build bundles, the bundle may contain near-duplicates of the question rules. This would inflate the bundle effect artificially. Control: split questions into "rule present in bundle" and "rule absent from bundle" *before* running, and report separately (this is already planned but must be enforced).

3. **Silently-wrong detection.** The hardest outcome to measure. Who decides an answer is silently wrong? If the ground truth is known (verified answers), this is fine. But if some errors are subtle enough that even a careful human checker misses them, the "silently wrong" rate is underestimated and the "correct" rate is inflated. Control: double-annotate a sample; report inter-annotator agreement.

4. **Model version drift.** If P1 runs across weeks or months, model API updates could confound results. Control: pin model version or run all conditions within a short window.

5. **Prompt sensitivity.** M1 showed that instructions change agent behaviour dramatically. If the prompt differs even slightly between bundle-present and bundle-absent arms (e.g., because the bundle text is inserted into the prompt), the insertion itself could alter performance through attention allocation, not through content. Control: add a "sham bundle" arm with irrelevant but similarly structured content of the same length.

##### Missing Arms

- **Human-expert baseline.** What accuracy does a human SQL writer achieve on the same questions with and without the same knowledge bundle? Without this, you cannot say whether the bundle closes the gap or merely narrows it partially.
- **No-bundle-with-schema-description baseline.** Many text-to-SQL systems already receive column descriptions. The comparison should be against "standard schema description" not against "nothing."
- **Retrieval-augmented baseline.** Instead of a fixed bundle, retrieve relevant knowledge from the full git history at query time. This is what a practitioner would actually build and is the natural alternative to a static bundle.

##### Ways It Could Show an Effect That Is Not There

- If the bundle is inserted into the prompt, the *length* alone could change behaviour (more context → more careful generation, or more context → distraction). The sham-bundle arm addresses this but must be matched on token count and structure.
- If "recognisably failed" includes syntax errors that a longer prompt happens to reduce (because the model sees more examples of correct SQL in the bundle), the effect is not about domain knowledge but about few-shot learning from code examples. The bundle would need to be analysed for whether it contains SQL-like text and, if so, whether stripping it changes the result.
- Regression to the mean across dates: if bundles are reconstructed from five git dates, performance might improve simply because later bundles are more complete (the project matured), not because of any property of bundling per se.

##### Three Arms I Would Keep If Only Three Were Affordable

1. **No bundle** (baseline with standard schema description only).
2. **Full bundle, deterministic injection** (all content always present in context; tests the ceiling effect and gives the upper bound on bundle benefit).
3. **Pointer-based access** (the agent must choose to retrieve; this is the realistic arm that matches E3 [Einzelheit zur Erfahrung des Autors weggelassen] and is the most practically interesting comparison).

These three give: does the bundle help at all? (1 vs. 2), and does reliable access matter? (2 vs. 3). The "inline content" and "no pointer" arms are less informative given these two contrasts.

---

#### Question 5: What One Private Project Can Teach, and What a Journal Would Require

**What one private project can teach:**
- It can generate hypotheses with ecological validity that purely academic settings miss. M3 (truncation causing missed warnings) and M4 (nan passing as clean) are the kind of findings that only emerge from real deployment friction.
- It can demonstrate that a problem class exists and matters to practitioners. This is motivation, not evidence.
- The git history (R2) and lesson log (R1) provide raw material for constructing realistic experimental conditions in P1.

**What a good journal would require in addition:**
- **Replication on at least one public dataset or second project.** One private project cannot be independently verified. Reviewers will ask for it, and they are right to.
- **Quantitative baselines.** Every anecdote (E1–E3, M3–M5) needs a number with a denominator and ideally a confidence interval or at minimum a range.
- **Threats-to-validity section** that explicitly addresses: single-project bias, private-data non-reproducibility, model-version dependence, prompt sensitivity.
- **Ablation studies.** P1 must isolate *why* an intervention works, not just *that* it works. The sham-bundle arm and the access-mode comparison serve this role.
- **Inter-rater reliability** for the "silently wrong" classification if human annotation is involved.

---

#### Question 6: Venues

| Venue | Type | Chance of Acceptance | Reason | Most Likely Objection Causing Rejection |
|-------|------|---------------------|--------|----------------------------------------|
| **EMNLP** (main conference) | Conference | **Medium** | Strong fit for NLP + text-to-SQL + empirical evaluation. Reviewers expect controlled experiments and ablations, which P1 provides. | "Limited novelty beyond prompt engineering" if the bundle is framed as just another form of context injection rather than a structured knowledge representation. |
| **ACL** (main conference) | Conference | **Low–Medium** | Higher bar for novelty. The access-mode comparison (Candidate B) is more likely to pass than Candidate A alone. | "This is an engineering contribution, not a scientific one" — the paper must articulate a general principle about knowledge access, not just report that bundles help. |
| **NeurIPS / ICML (Datasets & Benchmarks track)** | Conference | **Medium** | If P1 produces a reusable benchmark (fixed DB, verified answers, versioned bundles), this track values the artefact. | "The dataset is too small or too specific to one domain" — would need enough questions and schemas to be useful to others. |
| **ICSE** (International Conference on Software Engineering) | Conference | **Medium–High** | Strong fit for the workflow-engine, process-improvement, and technical-debt angles (M2–M4, R1). SE reviewers value lessons from real projects. | "Single case study with no replication" — ICSE accepts case studies but expects rigorous qualitative methodology (e.g., grounded theory coding of R1's 143 lessons) in addition to quantitative results. |
| **IEEE Transactions on Software Engineering (TSE)** | Journal | **Low–Medium** | Would need a much more complete story: P1 + replication + longitudinal analysis of R2. The private-project material alone is insufficient for TSE. | "Insufficient scope and generalisability" — TSE expects contributions that the broader SE community can reuse. |
| **Journal of Machine Learning Research (JMLR)** | Journal | **Low** | JMLR demands theoretical depth or very broad empirical contribution. A single-domain study with practical focus is a poor fit. | "Lack of theoretical insight or generality." |
| **CHI** (Human Factors in Computing Systems) | Conference | **Low–Medium** | Could fit if framed around human oversight of agent workflows (M2's approval step, M4's missed nan). But CHI expects a user study. | "No user study" — the material describes system behaviour, not human interaction with the system. |
| **AAAI** | Conference | **Medium** | Broad AI venue; applied NLP + agents papers are accepted. Less demanding on novelty than ACL main track. | "Incremental over existing text-to-SQL pipelines" — must position the access-mode and silently-wrong contributions clearly. |

##### Editor's Overall Recommendation

The strongest paper in this material is one that combines **Candidate B** (access mode as an experimental variable) with the **silently-wrong outcome category** as a methodological contribution, uses P1 as the controlled experiment, and frames M3/M4 as motivating anecdotes from practice. Target **EMNLP main conference** as first choice. If P1 also produces a reusable benchmark, consider **NeurIPS Datasets & Benchmarks** as a parallel submission path (check dual-submission policies). The private-project material (M2–M4, R1) is better suited to a separate SE venue such as **ICSE** if the author wants to publish the workflow-engine lessons independently.

Do not submit with only the current measured material and no P1 results. The anecdotes are compelling but insufficient for any reputable venue.

## Antwort 2 im Wortlaut: Kette und Artikelfolge

### Referee and Editor Assessment of the Author's Line of Argument

#### 1. Support for Each Step

**Step 1: "Agents produce more than a person can check or rank by importance."**
*Status: Plausible but unsupported by material.* No measurement in M1–M5 establishes this. It is an assertion about scale that the author likely believes from experience, but nothing here demonstrates it. To support it, you would need to show output volume exceeding review capacity, or show that importance rankings change as volume grows. Without this, the step is motivational framing, not a finding.

**Step 2: "Where domain knowledge is missing, results are wrong and look right."**
*Status: Plausible, weakly supported by E1.* E1 is one anecdote with no denominator. M4 (nan reported as clean six times) is closer to evidence but still one script in one project. The claim is almost certainly true in general—this is well known in text-to-SQL literature—but the material does not establish *how often* this happens or under what conditions. To support it, you need P1's measurement of silently-wrong rates with and without knowledge bundles.

**Step 3: "Written knowledge repairs this and may help beyond the single case."**
*Status: Plausible, very weakly supported by E2.* E2 is one case, no baseline, no measurement of "improved." The generalisation claim ("may help beyond the single case") is explicitly hedged, which is honest, but the material provides zero evidence for transfer. P1 would test this; until then, this step is hypothesis only.

**Step 4: "Whether the agent uses that knowledge varies from run to run."**
*Status: Plausible, weakly supported by E3.* E3 [Einzelheit zur Erfahrung des Autors weggelassen] gives no rate, no denominator, no measurement. M1 shows prompt sensitivity (instructions change behaviour), which is consistent with variability, but does not measure within-agent across-run variance on a fixed task. To support this, you need repeated runs with the same knowledge available and a count of how often it was used.

**Step 5: "Fixed workflows remove part of this variation."**
*Status: Plausible, contradicted by M3's own history.* The engine was *supposed* to reduce variation by making steps deterministic. But M3 shows the engine initially *lost* a warning entirely (0 of 20 named it), which is a different failure mode than the variability in E3. After fixing the engine so the warning always reached the model, performance improved (11 of 20) but still varied by task variant (5, 4, 2, 0 of 5). So the engine reduced *some* variation (E3 [Einzelheit zur Erfahrung des Autors weggelassen]) but introduced new failure points (truncation) and did not eliminate variance. The step is half-true: workflows remove *certain kinds* of variation (whether to look something up) but can introduce *other* kinds (what reaches the model).

**Step 6: "Maintaining knowledge and workflows never looks urgent and is left undone."**
*Status: Plausible, supported by R1.* The lesson log shows 44 of 143 lessons are repetitions (by word pattern), which suggests people re-learn or re-document the same things. This is consistent with maintenance being deprioritised. But the word-pattern count is crude; without verification, it could overcount (different phrasings of the same lesson) or undercount (same root cause described in genuinely different ways). The step is plausible and has weak support.

**Step 7: "So the allocation of capacity must protect this work."**
*Status: Non sequitur.* This does not follow from steps 1–6. If maintenance work is important but never urgent, there are many solutions: fixed time allocation (e.g., 20% of sprint for tech debt), automated testing that forces updates, external deadlines, or simply accepting the risk. The argument jumps to "allocation must protect this" without showing why a *market* or *priority rule* is needed rather than any other mechanism. Article 1 (M1) is about auction mechanisms and truthful reporting; the connection is unclear unless the author means that agents should *bid* for maintenance work, but nothing in M1 addresses that.

##### Weakest Link

**Step 7 is the weakest link.** It does not follow from the previous steps. Steps 1–6 describe a problem (knowledge decays, agents are unreliable without it, workflows help but need maintenance). Step 7 jumps to a specific solution (capacity allocation must protect this work) without ruling out simpler solutions or showing why the auction framework from Article 1 is the right lens.

**Does the chain hold without step 7?** Yes, partially. Steps 1–6 form a coherent problem statement: agents produce volume that exceeds review capacity, they fail silently without domain knowledge, written knowledge helps but access is unreliable, workflows reduce some variation but introduce new failure points, and maintaining both requires ongoing effort that gets deprioritised. This is a valid motivation for research. But it does not motivate a *specific* mechanism (auctions, priority rules) any more than it motivates fixed reserves, automation, or other solutions.

---

#### 2. Steps 6 and 7: Does the Last Step Follow?

**No, it does not follow uniquely.** The observation that important-but-never-urgent work gets starved is well known in software engineering (technical debt literature, e.g., Kruchten et al., 2012 — **sure it exists**; this is a classic). But the solution space includes:
- **Fixed capacity reserves:** "20% of every sprint goes to maintenance." No market or priority rule needed.
- **Automated enforcement:** Tests fail if documentation is stale; CI blocks merges without updates. The urgency becomes *real* because the build breaks.
- **External deadlines:** Regulatory compliance, customer contracts, or audit schedules force maintenance on a timeline.
- **Accepting the risk:** Sometimes maintenance is genuinely optional and should be deferred until it causes a failure.

**What result would show that a market or priority rule is needed?** You would need to demonstrate that:
1. Fixed reserves fail (e.g., people always find a way to use their 20% for feature work, or the reserve is too small to matter).
2. Automated enforcement is infeasible (e.g., you cannot write a test for "is this documentation useful?").
3. The *allocation* of maintenance work across tasks is the bottleneck, not the *amount* of work. This would require showing that if agents or people could bid for maintenance time based on expected value, the total quality would improve compared to an even split or first-come-first-served policy.

None of this is in the material. The jump from "maintenance starves" to "we need an auction mechanism" requires evidence that simpler mechanisms fail and that agents can truthfully report the importance of maintenance work (which M1 does not test; M1 tests whether agents report *given* importance truthfully, not whether they can estimate it themselves).

---

#### 3. How Should the Article Treat M5 and M3's Engine Failure?

**M5 (tool loop cheaper in 7/9, faster in 9/9 for small one-off tasks):** This is a direct counterexample to the claim that workflows are always better. The honest treatment is:
- Acknowledge that workflow engines have overhead (staging, approval, validation) that is not worth it for simple tasks.
- Frame the contribution as "when does the engine pay off?" rather than "engines are good."
- Use M5 to define a boundary condition: workflows help when tasks are complex, repeated, or require knowledge that would otherwise be overlooked (M3), but hurt when tasks are trivial and fast (M5).

**M3's initial engine failure (0 of 20 named the warning):** This shows that the engine itself is a piece of software that can have bugs. The honest treatment is:
- Report it as part of the development history, not hide it.
- Use it to motivate the need for *testing the workflow*, not just the output. If the engine truncates long outputs, you need a test that checks whether critical information survives.
- Frame this as "workflows are not magic; they shift the failure mode from 'agent forgets' to 'pipeline drops data,' which requires different debugging."

**Both should be treated as evidence of trade-offs, not as problems to bury.** A paper that only reports the engine's successes (11 of 20 after fix) and hides the failures (0 of 20 before fix, 7/9 worse on small tasks) will be seen as biased by reviewers.

---

#### 4. Is This One Article or a Programme? Which Step Is the Real Contribution?

**This is a programme of several articles, not one.** The material supports at most two publishable papers right now (A1 and A5), and A6 would require significant new work. Here is why:

- **Steps 1–2 are motivation,** not contribution. They set up the problem but do not advance knowledge.
- **Step 3 is a hypothesis** that P1 would test. It is not yet a finding.
- **Step 4 is a phenomenon** (variability in knowledge use) that needs measurement. E3 suggests it exists, but without quantification, it is anecdote.
- **Step 5 is partially supported** by M3 but contradicted by M5 and the engine's own bug. This needs careful framing as a trade-off, not a clean result.
- **Steps 6–7 are speculative.** The connection to Article 1 (auctions) is unclear and unsupported by the material.

**The real contribution is Step 3 + Step 4 combined:** "Written knowledge reduces silent errors, but whether agents use it varies, and the access mechanism matters." This is what P1 would test, and it is novel enough for a good venue (as I argued in my previous answer). Everything else is context.

**A6 ("allocate, check, learn") is too broad.** It tries to combine process improvement, knowledge management, and capacity allocation into one paper. Unless the author has data showing that *continuous improvement of the method* (R1's lessons, R2's git history) leads to better outcomes than a static approach, this will read as a position paper, not an empirical contribution. And even then, "better overall" needs a definition and measurement that the material does not provide.

---

#### 5. Smallest Honest Test of A6's Claim

**Claim (as I understand it):** An engineering-like process with continuous improvement of the method (documented lessons, version-controlled workflows, iterative refinement) completes work better overall than the same work without it, at equal total effort including maintenance time.

**Definition of "better":** You need a primary metric. Candidates:
- Correctness rate (fraction of outputs that are right).
- Silent-error rate (fraction that are wrong and not caught).
- Time-to-completion for a fixed set of tasks.
- Human review effort required (hours spent checking agent output).

I recommend **silent-error rate** as primary, because it is the failure mode that motivates the whole argument (steps 2–3), and it is the hardest to detect without process controls. Secondary: total time including maintenance.

**Definition of "equal total effort":** Measure wall-clock time or person-hours spent on the task *plus* time spent maintaining the process (writing lessons, updating workflows, reviewing documentation). If the process arm spends 10 hours on tasks and 5 hours on maintenance, that is 15 hours total. The no-process arm must also spend 15 hours (or you normalise by hour).

**Comparison arms:**
1. **No process:** Agent completes tasks with no documented lessons, no versioned workflows, no iterative refinement of the method. Measure silent-error rate and total time.
2. **Process without improvement:** Agent completes tasks with initial documentation and workflow setup, but no updates over time (simulating a team that sets up process once and never revisits it).
3. **Process with continuous improvement:** Agent completes tasks with documented lessons, versioned workflows, and active maintenance (e.g., weekly review of failures, updating knowledge bundles when new errors are found).

**What would refute the claim?**
- If arm 1 (no process) has a *lower* silent-error rate than arm 3 (process with improvement), the claim is false.
- If arm 3 requires significantly more total time than arm 1 to achieve the same or worse silent-error rate, the claim is false (the process costs too much).
- If arm 2 (static process) performs as well as arm 3 (continuous improvement), then the "continuous improvement" part of the claim is unsupported; a one-time setup is enough.

**Smallest version:** Run arms 1 and 3 on 50 tasks with verified answers, measure silent-error rate and total time (including maintenance logged by participants). If arm 3 does not have a significantly lower silent-error rate at equal or less total time, the claim fails. This is feasible in weeks, not months.

---

#### 6. Which of A3–A6 to Drop, Merge, or Move? Which Next?

**A3 (can agents estimate importance themselves):** **Drop for now.** M1 explicitly says "agents never had to estimate importance," so this is a new experiment with no preliminary data. It is interesting but disconnected from the rest of the programme unless you can show that estimation errors cause real problems in practice. Without evidence that agents *misestimate* importance in ways that matter, this is speculative.

**A4 (how important-but-never-urgent work starves):** **Merge into A6 or drop.** This is a general software-engineering problem (technical debt) that has been studied for decades. Unless the author has novel data showing that *agent workflows* create a new kind of starvation (e.g., knowledge bundles decay faster than code), this adds little. If kept, it should be a section in A6, not a standalone paper.

**A5 (does written knowledge reduce silent errors):** **Keep and prioritise.** This is the strongest empirical contribution, directly testable by P1, and addresses the core problem (steps 2–3). It has a clear audience (NLP, software engineering, AI reliability) and a clear method (controlled experiment with verified answers).

**A6 (allocate, check, learn):** **Too ambitious for now.** The claim requires data that does not exist yet (arm 3 from my previous answer). If the author wants to pursue this, they should run the smallest test I described (arms 1 vs. 3 on 50 tasks) and see if the effect is real before committing to a full paper. Otherwise, it risks being a position paper with anecdotal support.

**Which next?** **A5 first.** It is the most publishable, has the clearest path to results (P1 is already planned), and provides the empirical foundation for any larger claims about process improvement. A6 can follow if A5 shows a strong effect and the author wants to explore *why* the process helps (is it the knowledge? the workflow? the documentation?).

---

#### 7. Who Checks the Knowledge Itself?

**This is a critical gap.** If the knowledge bundle contains an error, every answer that relies on it will be silently wrong in the same way. The material does not address this:
- E2 [Einzelheit zur Erfahrung des Autors weggelassen], but who verified the bundle itself?
- R1's lesson log has 143 entries; were they all correct? If one lesson is wrong, it could propagate into workflows and documentation.
- P1 reconstructs bundles from git history; if the git history contains incorrect assumptions (e.g., a developer misunderstood a business rule), the bundle will encode that error.

**What must the article say or measure?**
1. **Acknowledge the problem explicitly.** Add a section on "knowledge validation" that discusses how errors in the bundle affect downstream outputs.
2. **Measure bundle accuracy independently.** Before running P1, have a domain expert verify that every statement in the reconstructed bundles is correct. Report the error rate (e.g., "we found 3 incorrect statements in 47 total, all fixed before experiments").
3. **Test robustness to bundle errors.** In a small ablation, inject one known error into the bundle and measure how many outputs become silently wrong. This shows whether the agent catches contradictions or propagates errors blindly.
4. **Discuss detection mechanisms.** If the knowledge is wrong, how would you find out? Possible answers: cross-check against multiple sources, automated consistency tests, periodic expert review, or user feedback loops. The article should say which of these were used in the private project and which are needed in general.

**Without this, the paper has a hidden assumption:** that the knowledge is correct. If reviewers spot this gap (and they will), it undermines confidence in all results. Better to address it head-on than hope no one asks.

---

#### The Three Decisions the Author Has to Make

**Decision 1: Do you have time and resources to run P1 as planned, or do you need to scale it down?**
*Recommendation:* Run a minimal version first (one database, 50 questions, two arms: bundle-present vs. bundle-absent) before committing to the full design with four access modes and five git dates. If the minimal test shows no effect, you have saved months of work; if it shows an effect, you can expand with confidence.

**Decision 2: Do you frame this as an NLP paper (text-to-SQL, knowledge injection) or a software-engineering paper (process improvement, technical debt)?**
*Recommendation:* Frame A5 as NLP (target EMNLP or ACL) because the controlled experiment and silent-error metric fit that community's standards. Keep the SE framing for A6 only if you can show quantitative evidence that continuous improvement beats static process; otherwise, the SE angle is too vague for a top venue.

**Decision 3: Do you publish the private-project material (M2–M4, R1) as a case study, or hold it until P1 provides controlled evidence?**
*Recommendation:* Hold it. One case study with anecdotal support will not pass review at a good venue unless the methodology is extremely rigorous (grounded theory coding, triangulation, member checking). Use the material to motivate P1, but do not submit it as standalone evidence until you have replication or controlled results.
