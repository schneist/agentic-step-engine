# Gutachten des Gemini-Advisors: tragfähigste These für einen Informatik-Artikel

**Modell:** `gemini-pro-orchestrator`, 1.1.2027, über `agy` im Plan-Modus mit `--sandbox`, neue Konversation `359dd2a8-2601-4e91-900f-60b09895ffa3`, leerer Ordner, keine Dateien. Die Anfrage ging wortgleich hinaus; angehängt war nur der Satz, die Antwort direkt als Text zu geben.

**Zum Lesen:** Die Kürzel M1 bis M5, R1, R2, E1 bis E3, P1 und A1 bis A6 stammen aus den zwei Anfragen des Nutzers, die hier nicht abgedruckt sind. Literaturmarken nach L#38, gelesen von Claude auf Harrysole: FT heißt hier in Teilen gelesen, META nur Titel und Autoren. Die Gutachten im Wortlaut tragen keine Marken; „sure it exists“ ist Geminis eigene Angabe.

## Nachprüfung durch Claude

### Neuheit von Kandidat A: so nicht haltbar

Gemini schreibt zum Vergleich kein Hinweis / Hinweis / Inhalt / fester Schritt „I know none“. Eine kurze Suche fand nahe Arbeiten, alle aus 2026:

| Arbeit | Was sie schon zeigt |
|---|---|
| OpenSkillEval, [arXiv 2605.23657 (FT)] | Agenten lesen eine bereitliegende Anweisung im Mittel nur in rund 48 % der Fälle, mit ausdrücklicher Aufforderung in 94 %; auch danach lassen sie Schritte aus oder widersprechen ihnen. |
| How Well Do Agentic Skills Work in the Wild, [arXiv 2604.04323 (FT)] | Erzwungenes gegen freiwilliges Laden auf SkillsBench: Claude 55.4 gegen 51.2 %, Qwen 41.2 gegen 31.6 %, Kimi 38.5 gegen 38.9 %; ohne Anweisung als Grundlinie. |
| Lost in Implicit Routing, [arXiv 2610.18522 (FT)] | Mit 1000 unpassenden Anweisungen daneben steigt der Anteil ohne jedes Laden von 9.3 auf 51.6 %; eine feste Vorauswahl hilft, kostet aber Zeit und Abdeckung. |
| Do Context Files Help Coding Agents?, [arXiv 2607.27250 (FT)] | Nichts / immer im Prompt / auf Abruf, zwei Agenten, 288 Läufe: kein messbarer Unterschied in der Richtigkeit. |
| Skill Blocks, [arXiv 2608.14943 (ABS)] | Vier Ladearten derselben Anweisung, Vergleich der Tokenkosten. |
| HANDBOOK.md, [arXiv 2607.25398 (ABS)] | Befolgung langer Regelwerke; Agenten melden auch Befolgung, die es nicht gab. |

„Erzwungen“ heißt in den ersten zwei Arbeiten: Der Agent wird angewiesen zu laden. Ein Schritt im Programm, der den Text immer einsetzt, ist das nicht.

**Was nach dieser Suche noch offen wirkt (Urteil):** der feste Programmschritt gegen den freiwilligen Abruf, gemessen daran, ob Fehler *still* oder *erkennbar* sind, an Datenbankfragen mit geprüften Antworten. Das ist eine Verfeinerung, kein neues Feld. Die Suche war kurz; „offen“ heißt nur, dass sie nichts fand.

### Neuheit von Kandidat B: der Grundeffekt ist belegt

Semantic Layers for Reliable LLM-Powered Data Analytics [arXiv 2604.25149 (FT)], Autoren vom Anbieter Cube: 100 Fragen, drei Modelle, mit und ohne 4 KB Markdown-Dokument zu Kennzahlen und Regeln, +17 bis +23 Prozentpunkte Richtigkeit. Die Arbeit benennt auch die stillen Fehler, weist ihre Rate aber ausdrücklich nicht getrennt aus und lässt die Zerlegung in stille und erkennbare Fehler offen. Das ist E1 und die erste Hälfte von E2. Ungefunden blieben: wachsendes Wissen über die Zeit, Bedeutungen gegen Vorgehen, Übertragung auf Fragen ohne eigene Regel (zweite Hälfte von E2).

### Neuheit von Kandidat C

Zur Entwicklung solcher Kontextdateien in Repositories gibt es Arbeiten [arXiv 2510.21413 (SNIP)], [arXiv 2511.12884 (SNIP)], [arXiv 2602.14690 (SNIP)], nur als Suchtreffer gesehen. Eine Arbeit über wiederkehrende, schon aufgeschriebene Lehren fand die Suche nicht.

### Fehler und Lücken im Gutachten

- **M3 falsch gedeutet.** Gemini liest 4 bis 5 gegen 11 von 20 als Wirkung der Zustellung. Die Vergleichsarme sahen aber die volle Ausgabe, die Warnung war dort also auch zugestellt. Der Unterschied kann an Hervorhebung, Länge oder Ablauf liegen. Exakter Test nach Fisher: 11 gegen 5 p = 0.105, 11 gegen 4 p = 0.048, gegen beide zusammen p = 0.019, ohne Korrektur für mehrere Vergleiche und ohne die Ballung nach Varianten.
- **„Lost in the Middle“ als direkte Parallele zu M3** ist nicht belegt: Über die Lage der Warnung in der Ausgabe steht im Material nichts.
- **Die drei Arme passen zu A, nicht zu B.** Wer sie wählt, gibt fünf Zeitpunkte, Menge und Art des Wissens auf und damit die Frage aus E2.
- **Annahmechancen** sind Geminis Urteil ohne Beleg und setzen die Neuheit voraus, die oben wackelt.

### Genannte Arbeiten

Alle genannten Arbeiten ließen sich als existierend belegen (Crossref, arXiv, PMLR, Open Library), auch die als „unsure“ markierten: Rainer und Hall 2002 (10.1016/s0164-1212(01)00122-4), Niazi u. a. 2005 (10.1016/j.jss.2003.10.017), Alves u. a. 2014 (10.1109/mtd.2014.9). Geprüft sind Titel und Autoren, nicht ob der Inhalt zu Geminis Beschreibung passt. Zu beachten:

- **Berkeley Function Calling Leaderboard:** Erstautor ist Patil, nicht Yan (PMLR 267, 2025).
- **Experience Factory:** Gefunden ist Basili und McGarry 1997 (10.1145/253228.253850); den von Gemini gemeinten Text von Basili, Caldiera und Rombach habe ich nicht gesondert belegt.
- **ToolBench** ist der Datensatz aus der Arbeit ToolLLM [arXiv 2307.16789 (META)]; **BIRD** heißt „Can LLM Already Serve as A Database Interface?“; **Agentless** erschien als „Demystifying LLM-Based Software Engineering Agents“ (10.1145/3715754); **GPTSwarm** steht auf arXiv als „Language Agents as Optimizable Graphs“ (2402.16823).

## Gutachten im Wortlaut

### Upfront Editorial Note

*(Editor judgment)* As it stands today, the existing material is **not** a publishable computer science journal article: the strongest stories (E1–E3) have no data, the clearest controlled test (P1) has not been run, M1 belongs to a separate finished draft in a different problem setting, and M3–M5 plus R1 are small, single-project observations. However, **once P1 is designed rigorously and run**, there is one genuinely strong, cohesive empirical paper here—if you prune the unrelated material and resist claiming more than the design can carry.

Throughout this review, every evaluative assessment is marked explicitly as *(Judgment)*, *(Referee judgment)*, or *(Editor judgment)*. Every named published work is tagged `[sure it exists]` or `[unsure]`, and gaps where I know of no matching published work are marked **"I know none."**

---

## 1. Strongest Single Claim: Three Candidates

*(Editor judgment)* **Candidate A is the strongest single claim** for a computer science journal because it directly unifies the best already-measured material (M2, M3, M5) with P1's cleanest causal manipulation (access mechanism), avoids relying on uncitable anecdotes (E1–E2), and targets a sharper, less saturated problem than general text-to-SQL accuracy. Candidate B is second (strong conceptually, but P1 carries the entire empirical load in a crowded field). Candidate C is third (compelling for empirical software engineering, but requires heavy manual auditing of R1 and R2 and faces severe reproducibility hurdles if the projects stay private).

### Candidate A (Strongest — Workflow Enforcement vs. Agent Discretion)
- **Claim (one sentence):** Enforcing mandatory instruction delivery through deterministic workflow steps reduces silent task failures compared with agent-initiated pointer retrieval, yet leaves substantial non-compliance even after delivery and incurs measurable cost and latency overhead relative to unconstrained agent loops.
- **What would have to be measured:**
  - Three-way outcome rates (**right**, **recognisably failed**, **silently wrong**) in P1 across the access arms (no pointer, pointer, inline content, fixed fetch step), using multiple models and repeated runs per question to quantify stochasticity.
  - A decomposed failure funnel separating: (a) whether the agent chose to fetch the instructions, (b) whether the instructions arrived intact in context without truncation or formatting loss, and (c) whether the model obeyed the instructions conditional on intact delivery (mirroring M3's drop from 0 of 20 to 4–5 of 20 to 11 of 20, and probing what drives variant spreads like 5, 4, 2, and 0 of 5).
  - Token cost, wall-clock latency, and tool-call counts on the **same** P1 workload (not only on M5's separate 9 small one-off tasks), so the reliability-versus-overhead trade-off is measured directly.
  - Comparison against an output-side deterministic validation baseline (e.g., programmatic sanity checks that would catch M4's `"nan"`).

### Candidate B (Silent Semantic Errors and Evolving Domain Knowledge in LLM Querying)
- **Claim (one sentence):** In LLM-based database querying, absent domain knowledge primarily converts errors into silently wrong outputs rather than recognisable failures, and incrementally curating declarative domain meanings reduces silent errors differently—including on questions not explicitly covered—than adding procedural rules alone.
- **What would have to be measured:**
  - Pre-registered, objectively operationalized scoring of **right**, **recognisably failed**, and **silently wrong** across the five reconstructed git dates, with independent verification and inter-rater reliability for any borderline "recognisable" cases.
  - Stratified question sets separating: (a) queries whose governing rule is explicitly present in the bundle at a given date, (b) out-of-bundle queries sharing schema or domain concepts (directly testing E2's transfer hypothesis), and (c) unaffected control queries (testing for regressions or over-refusal).
  - Matched-token-budget comparisons of knowledge **amount** versus knowledge **kind** (meanings vs. procedures vs. both), plus a matched-length irrelevant-text placebo arm.
  - Replication across multiple models and more than one database (at least one public schema alongside any reconstructed history).

### Candidate C (The Documentation-to-Execution Gap in Agentic Engineering Projects)
- **Claim (one sentence):** Recording domain rules and lessons learned in project repositories fails to prevent recurring silent errors in LLM-assisted workflows unless retrieval and enforcement are built into the execution process rather than left to model discretion.
- **What would have to be measured:**
  - Full manual auditing of all 143 lessons in R1 by multiple independent coders (replacing the word-pattern count of 44 of 143), measuring precision/recall of repetition classification and coding the root cause of each repetition (unwritten rule, unretrieved rule, truncated context, ignored rule, or human vs. agent error).
  - Longitudinal tracing across R2's two git histories linking the date each rule or lesson entered the repository to subsequent recurrence or elimination of the corresponding failure.
  - P1's controlled replay crossing the five historical git dates with access enforcement (pointer vs. inline vs. fixed step), isolating how much improvement comes from *authoring* documentation over time versus *enforcing* its delivery.
  - Multi-model evaluation and public release of anonymized or synthetic mirror artifacts so reviewers can verify the repository mining.

---

## 2. Nearest Published Work and What Would Be New

### Candidate A: Workflow Enforcement vs. Agent Discretion
- **Nearest published work:**
  - *Tool-use reliability:* **ReAct** (Yao et al.) `[sure it exists]`, **Toolformer** (Schick et al.) `[sure it exists]`, **Gorilla** (Patil et al.) `[sure it exists]`, **ToolBench** (Qin et al.) `[sure it exists]`, **Berkeley Function Calling Leaderboard** (Yan et al.) `[sure it exists]`, **Tau-bench** (Yao et al., evaluating policy/rule adherence and consistency across repeated tool-using trials) `[sure it exists]`, and **ToolSandbox** (Lu et al., evaluating implicit state dependencies and insufficient-information detection) `[sure it exists]`.
  - *Workflow engines for LLM agents:* **MetaGPT** (Hong et al., encoding standard operating procedures into multi-agent workflows) `[sure it exists]`, **AutoGen** (Wu et al.) `[sure it exists]`, **DSPy** (Khattab et al.) `[sure it exists]`, **LMQL** (Beurer-Kellner et al.) `[sure it exists]`, **AFlow** (Zhang et al.) `[sure it exists]`, **GPTSwarm** (Zhuge et al.) `[sure it exists]`, and **Agentless** (Xia et al., showing a fixed, non-agentic pipeline can rival autonomous agent loops on **SWE-bench**, Jimenez et al.) `[sure it exists]`.
  - *Retrieval and agent memory:* **RAG** (Lewis et al.) `[sure it exists]`, **Lost in the Middle** (Liu et al., context-position degradation directly paralleling M3's full-output drop) `[sure it exists]`, **Self-RAG** (Asai et al., deciding when to retrieve) `[sure it exists]`, and **MemGPT** (Packer et al., agent-initiated context paging) `[sure it exists]`.
  - *Text-to-SQL / process improvement / documentation debt:* Indirectly adjacent; for peer-reviewed studies directly contrasting no-pointer, agent-initiated pointer, inline prompt, and deterministic workflow fetch on silent-error rates and cost/latency on the same database tasks, **I know none**.
- **What would be new *(Referee judgment)*:** Most agent-workflow papers argue either for more autonomy (ReAct, MemGPT) or for fixed pipelines on aggregate success rates (Agentless, MetaGPT), while tool-use benchmarks (Tau-bench, ToolSandbox) test whether an agent follows rules inside a fixed loop. Decomposing **silent failure** across the exact four-level control spectrum (no pointer, voluntary pointer, inline content, deterministic fetch), quantifying both the **retrieval-discretion gap** and the **post-delivery adherence ceiling**, and measuring the **reliability-versus-cost/latency frontier** on the same tasks would be a genuinely novel empirical contribution.

### Candidate B: Silent Semantic Errors and Evolving Domain Knowledge in LLM Querying
- **Nearest published work:**
  - *Text-to-SQL with domain knowledge:* **Spider** (Yu et al.) `[sure it exists]`, **BIRD** (Li et al., explicitly introducing external domain-knowledge "evidence" for realistic databases) `[sure it exists]`, **EHRSQL** (Lee et al., focusing on reliability, abstention, and unanswerable clinical queries—very close to silent wrongness) `[sure it exists]`, **DIN-SQL** (Pourreza and Rafiei) `[sure it exists]`, **DAIL-SQL** (Gao et al.) `[sure it exists]`, **MAC-SQL** (Wang et al.) `[sure it exists]`, and **CHESS** (Talaei et al.) `[sure it exists]`.
  - *Retrieval and agent memory:* **RAG** (Lewis et al.) `[sure it exists]` and **Lost in the Middle** (Liu et al.) `[sure it exists]`.
  - *Documentation debt / process improvement / workflow engines / tool-use reliability:* Peripheral to Candidate B, though **Lethbridge, Singer, and Forward** on how software engineers use documentation `[sure it exists]` and **Aghajani et al.** on software documentation issues `[sure it exists]` provide conceptual framing. For published text-to-SQL studies that replay a real git history of evolving markdown knowledge bundles while separating **declarative meanings vs. procedural rules**, **silent wrongness vs. recognisable failure**, and **transfer to uncovered queries**, **I know none**.
- **What would be new *(Referee judgment)*:** Text-to-SQL benchmarks normally score binary execution accuracy and treat external knowledge as static per-question oracle hints (as in BIRD). Shifting the primary metric to the **three-way silent-wrongness split**, replacing oracle hints with **historically evolving repository bundles**, and experimentally separating **meanings vs. procedures** (plus testing transfer to uncovered queries) would be new—though *(Editor judgment)* the novelty will feel incremental to database reviewers unless tested across multiple schemas and compared against strong text-to-SQL pipelines.

### Candidate C: The Documentation-to-Execution Gap in Agentic Engineering Projects
- **Nearest published work:**
  - *Process improvement in software engineering:* **Experience Factory** (Basili, Caldiera, and Rombach, capturing and reusing organizational lessons) `[sure it exists]`, **Defect Prevention Process** (Mays et al., causal analysis of recurring defects) `[sure it exists]`, **Capability Maturity Model** (Paulk et al.) `[sure it exists]`, **Site Reliability Engineering** (Beyer et al., postmortems and preventing recurrence) `[sure it exists]`, and empirical studies of why Software Process Improvement initiatives stall (Rainer and Hall; Niazi et al.) `[unsure]`.
  - *Technical debt in documentation:* **Technical Debt** (Cunningham) `[sure it exists]`, **Managing Technical Debt** (Kruchten, Nord, and Ozkaya) `[sure it exists]`, **A Systematic Mapping Study on Technical Debt and Its Management** (Li, Avgeriou, and Liang) `[sure it exists]`, technical debt ontologies including documentation debt (Alves et al.) `[unsure]`, **iComment** (Tan et al., code-comment inconsistency) `[sure it exists]`, **Aghajani et al.** `[sure it exists]`, and **Lethbridge, Singer, and Forward** `[sure it exists]`.
  - *Agent memory & self-improvement:* **Reflexion** (Shinn et al., storing verbal lessons across trials) `[sure it exists]`, **Generative Agents** (Park et al.) `[sure it exists]`, **Voyager** (Wang et al.) `[sure it exists]`, and **ExpeL** (Zhao et al., extracting reusable lessons from trajectories) `[sure it exists]`.
  - *Workflow engines / tool-use reliability / text-to-SQL:* **MetaGPT** `[sure it exists]`, **Tau-bench** `[sure it exists]`, and **BIRD** `[sure it exists]` touch adjacent facets. For peer-reviewed empirical software engineering papers measuring **recurring documented lessons** in LLM-assisted projects and pairing that longitudinal history with a **causal replay** comparing passive documentation against structurally enforced retrieval, **I know none**.
- **What would be new *(Referee judgment)*:** Classic SE work shows *humans* ignore documentation and repeat lessons; agent-memory work (Reflexion, ExpeL) shows *agents* improve when lessons are injected into short synthetic benchmarks. Connecting the two—showing empirically that repository-level lessons still repeat in real engineering work and pinpointing *via controlled historical replay* where the failure sits (missing knowledge vs. unretrieved pointer vs. ignored instruction)—would be a distinctive, cross-disciplinary SE contribution.

---

## 3. What Is Already Well Known or Too Weak to Use

- **E1, E2, E3 (author experience, one case, no data, uncitable) — Too weak to use as evidence *(Editor judgment)*:** Unverifiable recollection cannot appear in Results or support any claim. Moreover, E1 ("SQL without domain knowledge looks plausible but is wrong") is already well known in text-to-SQL (it is a central premise of BIRD `[sure it exists]`), and E2's "uncovered queries also improved" is hopelessly confounded in hindsight (model changes, author skill drift, easier later queries, implicit overlap). *Permissible role:* A brief paragraph in the Introduction framing the practitioner observation that motivated P1—explicitly labeled as non-evidential motivation.
- **M1 (Article 1: compute auction with thirteen models) — Too disconnected and risks double-dipping *(Editor judgment)*:** First, it is already a finished draft ("Article 1"); presenting it as primary evidence here invites salami-slicing objections. Second, stateless strategic bidding with explicit numeric values does not generalize to repository workflows, retrieval, or silent analytical errors (and as noted, agents never estimated importance and each round stood alone). Third, the generic takeaway ("models differ in instruction-following—five mostly truthful vs. eight often not—and prompts change behavior") is already widely established. *Permissible role:* Cite Article 1 briefly in Related Work or Discussion once available; remove it from this paper's empirical core.
- **M2 (workflow engine design by itself) — Already well known *(Referee judgment)*:** Fixed-step scripts with LLM-filled gaps and human approval before running is a standard orchestration pattern, not a novel systems contribution. *Permissible role:* Treat M2 as experimental apparatus (an instantiation of deterministic-step enforcement), not as a claimed technical invention.
- **M3 (0 of 20, 5 of 20, 4 of 20, 11 of 20; variants 5, 4, 2, 0 of 5) — Partly trivial, currently too weak to stand alone *(Referee judgment)*:**
  - The **0 of 20** result when the engine truncated the warning is trivial: a model cannot report text that was deleted before reaching it. That is a software bug, not a research finding.
  - The contrast between **4–5 of 20** (full output) and **11 of 20** (guaranteed warning delivery), plus the **5, 4, 2, 0 of 5** spread across variants, *is* interesting—it shows delivery helps yet still fails completely on one variant—but one private workflow, one model, and 5 trials per variant is far too small and unreproducible to carry a journal claim on its own.
  - *Permissible role:* Supporting field observation illustrating the delivery-versus-adherence gap alongside a stronger, multi-model P1.
- **M4 (`"nan"` called clean across six successive versions) — Too weak as quantitative evidence *(Referee judgment)*:** Six successive versions of one bug in one project are dependent observations, not six independent trials, and it is already well known that LLMs can rubber-stamp malformed numerical output as "clean." *Permissible role:* A sharp qualitative vignette defining "silently wrong" and motivating deterministic output checks.
- **M5 (model tool loop solved all, cheaper in 7 of 9, faster in all 9 small one-off tasks) — Expected and too small on its own *(Referee judgment)*:** It is unsurprising that a staged workflow adds latency and cost overhead on small, easy one-off tasks where the unconstrained loop already succeeds. With only 9 small tasks, it cannot establish a general cost-reliability curve. *Permissible role:* An honest motivating counterweight; the actual cost/latency comparison must be re-run inside P1 on tasks where silent errors actually occur.
- **R1 (44 of 143 lessons self-described as repetitions by word pattern) — Too weak as currently measured *(Referee judgment)*:** Word-pattern counting has unknown precision and recall, lacks manual verification and inter-rater agreement, comes from one project, and conflates human lapses, agent lapses, missing retrieval, and ignored instructions. Also, the general fact that engineering teams repeat documented lessons is well known in SE. *Permissible role:* Usable only if manually audited and linked to R2; otherwise drop it.
- **R2 (full git history of two projects) — Raw data asset, not a finding *(Editor judgment)*:** Valuable only if processed into an auditable study or public/anonymized mirror; if kept completely closed, reviewers will discount claims derived from it.

---

## 4. Attacking P1

### A. Confounders
1. **Git date is confounded with bundle length, structure, and wording quality:** Across five historical dates, knowledge bundles do not only add domain facts—they also grow in token count, get reorganized, clarify ambiguous phrasing, and remove contradictions. An improvement across dates could reflect cleaner formatting or shorter/better structure rather than accumulated domain knowledge.
2. **Knowledge kind (meanings vs. procedures) is confounded with amount and question coverage:** Unless "meanings" and "procedures" bundles are matched in token length and in the proportion of test questions they directly cover, any difference between them can be an artifact of length or coverage rather than knowledge type.
3. **Access mode is confounded with context position, turn count, and prompt formatting:**
   - "Inline content" places instructions in the initial prompt, whereas "fixed step that always fetches it" injects them later as tool output (changing recency/salience in the context window).
   - "Pointer" adds extra tool-call turns and potential path/format friction relative to "inline" or "fixed step."
4. **Author hindsight and construction bias:** Because the author already experienced E1–E3, reconstructing the database, questions, and historical bundles risks unconsciously tailoring questions to the exact quirks documented at later dates (teaching to the test).
5. **Hidden overlap masquerading as E2-style transfer:** A query whose specific rule is absent from the bundle may still improve because other files clarify shared table semantics, join keys, or naming conventions. That is partial direct coverage, not abstract transfer.
6. **Pretraining contamination (if using public data) vs. idiosyncratic conventions (if using own data):** On public schemas, models may already know the domain semantics (flattening baseline errors); on bespoke schemas with non-standard rules, the bundle may look artificially essential simply because it overrides sensible pretrained defaults.
7. **Single fixed database and single model risk:** Any result on one fixed database (and especially if tested on one model, as in M3) can be dismissed as an idiosyncrasy of one schema's column naming or one model's instruction-following profile (M1 itself found 5 vs. 8 of 13 models behaved differently).
8. **Ambiguous boundary between "recognisably failed" and "silently wrong":** Syntax errors and explicit refusals are unambiguous, but outputs such as empty result sets, `"nan"`, duplicate rows, or implausible aggregates are "recognisably failed" to a domain expert yet "silently wrong" to a naive reader or LLM report writer (as in M4). Without a rigid, pre-registered operational rule, this boundary is a severe measurement confounder.

### B. Missing Arms and Controls
1. **No-knowledge / schema-only baseline:** Needed to establish the baseline silent-wrongness rate before any bundle or instruction exists.
2. **Matched-length placebo / distractor bundle:** Same token count as the real bundle (or inline instructions), filled with irrelevant domain text, to separate semantic content from context-length/attention dilution.
3. **Deterministic output-check arm (post-execution guard):** A critical missing baseline. A referee will ask: *why enforce input-side reading via a workflow engine instead of running deterministic post-checks on the SQL result (catching `"nan"`, row-count invariants, schema constraints)?*
4. **Prominent / nudged pointer arm:** Separates "the pointer failed because it was buried or vaguely worded" from "agents skip even a clearly highlighted optional pointer."
5. **Oracle minimal-snippet arm (gold single-rule injection):** Feeds *only* the exact rule needed for each query, separating retrieval/distraction failure from the model's inability to apply a rule even when handed cleanly.
6. **Negative-control questions (requiring no bundle rules):** Measures whether adding bundles, pointers, or fixed steps *breaks* queries that the model already got right.
7. **Multi-model and multi-trial replication:** Essential to test whether "seemingly at random" overlooking (E3) and variant collapse (M3's 0 of 5) are systematic across models or specific to one model.

### C. Ways P1 Could Show an Effect That Is Not There
1. **Strawman pointer design:** Writing a weak, buried, or ambiguous pointer makes the pointer arm fail artificially, manufacturing a spurious advantage for inline content or fixed-step fetching.
2. **Bundle-to-question overfitting (leakage):** Authoring questions with later git dates in mind guarantees a steep improvement curve across the five dates even if the bundles would not generalize to unseen realistic queries.
3. **Tool-plumbing artifacts:** Subtle differences in how the fetch tool formats, truncates, or wraps markdown compared with the inline arm can create fake performance gaps between access arms (exactly like M3's truncation bug).
4. **Pseudo-replication across clustered questions:** If several test questions depend on the same single tricky column or join definition, adding that one definition flips a whole cluster of questions at once, inflating apparent statistical significance.
5. **Multiple-testing / post-hoc slicing:** Crossing five dates, multiple amounts, two kinds, four access modes, and three outcome classes produces a large grid of cells; cherry-picking one striking contrast without pre-registration and multiple-testing correction will surface noise as signal.
6. **Post-hoc relabeling of "recognisably failed" vs. "silently wrong":** Reclassifying ambiguous outputs (empty tables, nulls, warnings buried in verbose explanations) after inspecting results can manufacture a drop in silent errors without improving true correctness.
7. **Context-length / position artifacts misattributed to "kind" or "date":** If procedural rules sit earlier or in longer prompts than declarative meanings, a **Lost in the Middle** `[sure it exists]` effect can masquerade as a conceptual difference between meanings and procedures.

### D. Which Three Arms to Keep If Only Three Were Affordable
*(Editor & referee judgment)* If only **three arms** are affordable, you must abandon trying to test five dates, knowledge kinds, and access modes simultaneously—trying to do all of them with three arms will confound everything. Hold the knowledge bundle fixed at one clean, verified version (and keep the question set fixed across multiple models and repeated trials), and spend all three arms on **Candidate A's core causal contrast**:

1. **Arm 1 — No-instruction baseline (schema/bundle without work instructions or pointer):** Establishes the baseline rate of right, recognisably failed, and silently wrong outputs, proving the instructions actually matter on this task.
2. **Arm 2 — Clean, prominent pointer (agent-initiated fetch):** Gives the agent a clearly stated, bug-free way to fetch the work instructions voluntarily. Measures *both* discretionary retrieval rate (how often the agent actually fetches) and conditional adherence when it does fetch.
3. **Arm 3 — Deterministic fixed fetch step:** Unconditionally fetches and injects the exact same work instructions before query generation, using identical text formatting to Arm 2's tool response. Measures the adherence ceiling when delivery is guaranteed, and cleanly isolates the **discretion gap** (Arm 2 vs. Arm 3) from the **instruction value** (Arm 1 vs. Arm 3).

*(Referee judgment — mandatory caveat on dropping the fourth access arm)* Cutting **inline content** leaves one obvious referee objection open: *"Why use a fixed workflow step instead of pasting the instructions directly into the system prompt?"* You can defend this three-arm choice **only** if the work instructions are task-specific or dynamically selected (so static inlining is impractical), or if you acknowledge that Arm 3 represents guaranteed delivery broadly rather than proving dynamic fetching beats static inlining.

---

## 5. What Can Be Learned from One Private Project, and What a Good Journal Requires in Addition

### What Can Legitimately Be Learned from One Private Project *(Referee judgment)*
Consistent with established case-study methodology (**Runeson and Höst** `[sure it exists]`; **Flyvbjerg**, *Five Misunderstandings About Case-Study Research* `[sure it exists]`):
- **Existence proofs and falsification of naive claims:** One real engineering project is enough to prove that serious failure modes occur outside synthetic benchmarks—for instance, that deterministic warning delivery still fails on some variants (M3: 0 of 5), that an LLM checker can certify `"nan"` as clean across six successive versions (M4), that staged workflows carry real cost/latency overhead on small tasks (M5: 7 of 9 cheaper, all 9 faster for the free loop), and that teams still report repeating documented lessons (R1: 44 of 143).
- **Failure taxonomies and causal hypotheses:** Observing real workflow failures can surface concrete mechanisms (truncation -> burial -> post-delivery non-adherence; silent wrongness vs. recognisable failure) and generate crisp hypotheses for controlled testing.
- **Ecological realism:** Demonstrates real operational constraints (human pre-approval, evolving git documentation, messy schemas) that toy evaluations miss.

### What Cannot Be Learned from One Private Project *(Referee judgment)*
- Generalizable prevalence, effect sizes, model rankings, or causal proof that one architectural choice dominates another across domains or teams.
- Any claim whose underlying evidence cannot be inspected or audited by referees.

### What a Good Computer Science Journal Would Require in Addition *(Editor judgment)*
1. **A public, reproducible empirical core (P1):** Full release of the database (or use of an open database plus a public synthetic mirror), verified question-answer pairs, knowledge bundles, prompts, tool specifications, raw trajectories, and automated scoring code. The private project should serve as motivating or corroborating industrial context—not as the sole pillar of quantitative claims.
2. **Multi-model and multi-schema/multi-task generalization:** Testing across several distinct model families/capability tiers (especially given M1's divergence across thirteen models) and more than one database or workflow domain, so results are not dismissed as an artifact of one model or one schema.
3. **Rigorous experimental statistics and pre-registered outcome definitions:** Multiple repeated runs per item to quantify stochasticity, statistical tests/confidence intervals that account for question clustering, pre-registered rules separating **recognisably failed** from **silently wrong**, and correction for multiple comparisons.
4. **Independent coding and anti-bias controls:** If R1/R2 or qualitative failure labels are included, a written codebook, multiple independent coders, and inter-rater agreement are mandatory; for P1, question authoring and answer verification should be decoupled from bundle/prompt tuning (ideally involving an independent reviewer or public question source).
5. **Measured trade-offs on the same workload:** Evaluating token cost, latency, and error rates (combining M5's question with P1's tasks) plus a deterministic post-check baseline (addressing M4), so the reader sees when workflow enforcement actually pays for itself.
6. **Clean evidentiary hygiene and explicit threats to validity:** Strictly separating controlled experimental findings (P1), audited archival data (R1/R2 if upgraded), small field measurements (M3–M5), and non-evidential motivation (E1–E3), accompanied by thorough construct, internal, external, and conclusion validity analysis.

---

## 6. Fitting Journals and Conferences

*(Editor judgment)* All acceptance-chance ratings below assume **P1 has been run cleanly with public artifacts and multiple models** and that E1–E3 and M1 are trimmed to proper non-evidential/citation roles. **Without** multi-model, public-artifact execution of P1, the chance at every peer-reviewed venue below drops to **low**.

### Journals

1. **Empirical Software Engineering (EMSE, Springer)**
   - **Fit:** *(Editor judgment)* Best overall journal fit for Candidate A or Candidate C (especially if R1/R2 are rigorously audited and paired with a clean, reproducible P1).
   - **Chance of acceptance:** **Medium** *(Judgment)*.
   - **Reason:** EMSE explicitly welcomes mixed-methods designs combining an in-depth industrial case with a controlled laboratory experiment, values honest negative/boundary results (M5, M3's 0-of-5 variant), and prioritizes methodological transparency over architectural hype.
   - **Most likely rejection objection:** Threats to internal validity and reproducibility—specifically, confounded git-history variables in P1, unvalidated word-pattern counting in R1, author-constructed benchmark bias, or inability to audit the private repositories in R2.

2. **Journal of Systems and Software (JSS, Elsevier) / Information and Software Technology (IST, Elsevier)**
   - **Fit:** Strong pragmatic journal fit for Candidate A (deterministic workflow enforcement vs. free tool loops, with silent-error and cost/latency trade-offs).
   - **Chance of acceptance:** **Medium** *(Judgment)*.
   - **Reason:** Receptive to practical software/agent engineering evaluations with concrete architectural lessons, even when the engine itself (M2) is a straightforward hybrid design rather than a radically new algorithm.
   - **Most likely rejection objection:** Incremental novelty over existing LLM workflow orchestration and RAG/tool-use literature, combined with overgeneralizing from one database and one private project.

3. **ACM Transactions on Software Engineering and Methodology (TOSEM)**
   - **Fit:** Good thematic fit for Candidate A or Candidate C if framed around reliability and process enforcement in LLM-assisted software engineering.
   - **Chance of acceptance:** **Low** with a single-database P1; **Medium** only if expanded to multiple schemas/workflows and multiple models *(Judgment)*.
   - **Reason:** TOSEM publishes leading empirical studies of LLM agents in SE, but imposes a very high bar for external validity, baseline breadth, and full artifact evaluation.
   - **Most likely rejection objection:** Insufficient generalization and missing baselines ("one private project, one fixed database, one bespoke engine; no comparison against strong existing frameworks or deterministic output validators").

4. **IEEE Transactions on Software Engineering (TSE)**
   - **Fit:** Possible fit for Candidate A or Candidate C only at high empirical scale.
   - **Chance of acceptance:** **Low** *(Judgment)*.
   - **Reason:** TSE expects broad multi-project empirical validation or substantial theoretical/methodological advances; a single private project plus a reconstructed single-database study will almost certainly be judged too narrow.
   - **Most likely rejection objection:** Narrow empirical scope and weak external validity ("cannot extrapolate general software engineering laws from one private project and one custom benchmark").

5. **IEEE Software** *(peer-reviewed practitioner magazine/journal)*
   - **Fit:** Strong fit if reframed as a concise, evidence-backed practitioner experience report on silent failures, `"nan"` blind spots, and when fixed workflow steps beat free agent loops.
   - **Chance of acceptance:** **Medium** *(Judgment)* (higher than research journals *only* if written for practitioners rather than as a dense experimental paper).
   - **Reason:** Values vivid, realistic industrial failure lessons backed by clean empirical checks (P1) and actionable engineering guidance.
   - **Most likely rejection objection:** Too academic/narrowly benchmarked in tone, or conversely, anecdotal claims (E1–E3, M4) not backed by sufficiently general practitioner evidence.

6. **VLDB Journal (VLDBJ) / ACM Transactions on Database Systems (TODS)**
   - **Fit:** Only relevant to Candidate B (text-to-SQL with domain knowledge), and a poor match unless P1 grows dramatically.
   - **Chance of acceptance:** **Low** *(Judgment)*.
   - **Reason:** Database journals expect novel query-synthesis algorithms or large multi-database evaluations comparable to BIRD `[sure it exists]` / Spider `[sure it exists]`, not one fixed database with markdown files.
   - **Most likely rejection objection:** Trivial benchmark scale ("one fixed database"), no novel database/text-to-SQL method, and missing comparisons with state-of-the-art text-to-SQL systems.

7. **Transactions of the Association for Computational Linguistics (TACL) / Journal of Artificial Intelligence Research (JAIR)**
   - **Fit:** Marginal fit for Candidate A or B unless reframed as a broad, multi-domain study of LLM instruction adherence and silent error calibration.
   - **Chance of acceptance:** **Low** *(Judgment)*.
   - **Reason:** Requires wide multi-domain benchmark coverage and deep model-level analysis against fast-moving tool-use and RAG baselines.
   - **Most likely rejection objection:** Small, domain-specific experimental scope and incremental novelty over known long-context (**Lost in the Middle** `[sure it exists]`) and tool-policy reliability (**Tau-bench** `[sure it exists]`) findings.

### Conferences

1. **ESEM (International Symposium on Empirical Software Engineering and Measurement)**
   - **Fit:** *(Editor judgment)* Best conference fit for Candidate A or Candidate C.
   - **Chance of acceptance:** **Medium** *(Judgment)*.
   - **Reason:** ESEM focuses directly on empirical methodology, controlled experiments, case-study triangulation, and honest reporting of limitations and trade-offs (M5).
   - **Most likely rejection objection:** Confounders in P1's design (bundle length vs. content vs. access mode) and small sample sizes in M3/M5.

2. **ICSE / FSE / ASE — Industry / Software Engineering in Practice (SEIP) Track (or NIER for early framing)**
   - **Fit:** Strong fit for the private-project-plus-P1 combination in SEIP; poor fit for the main Research Track without multi-project scale.
   - **Chance of acceptance:** **Medium** for SEIP/Industry (and NIER if scoped as an early problem/vision paper); **Low** for Main Research Track *(Judgment)*.
   - **Reason:** SEIP specifically rewards grounded industrial engineering lessons (M2–M5, R1) paired with disciplined empirical testing (P1).
   - **Most likely rejection objection:** For Main Track: insufficient novelty and external validity. For SEIP: unclear real-world deployment impact or blurring uncitable anecdote (E1–E3) with measured results.

3. **MSR (Mining Software Repositories)**
   - **Fit:** Relevant only to Candidate C (mining R1's 143 lessons and R2's two git histories).
   - **Chance of acceptance:** **Low** if R2 remains private; **Medium** only if R1 is rigorously coded and complemented by open/reproducible repositories *(Judgment)*.
   - **Reason:** MSR values longitudinal repository mining of documentation and process debt, but strongly enforces dataset openness and mining rigor.
   - **Most likely rejection objection:** Private, non-reproducible git histories (R2), tiny repository count (two projects), and unvalidated word-pattern counting (R1).

4. **ACL / EMNLP / NeurIPS (Datasets & Benchmarks) / ICLR**
   - **Fit:** Only viable if P1 is expanded into a multi-schema, multi-model public benchmark of silent errors and instruction enforcement.
   - **Chance of acceptance:** **Low** as currently planned *(Judgment)*.
   - **Reason:** Extremely high competition and expectation of broad, standardized benchmark scale rather than one database and one custom workflow engine.
   - **Most likely rejection objection:** Narrow benchmark diversity ("one fixed database, bespoke engine") and insufficient conceptual novelty beyond existing tool-use and RAG reliability studies.

5. **SIGMOD / VLDB (Research or Experiments, Analysis & Benchmarks Track)**
   - **Fit:** Relevant only to Candidate B.
   - **Chance of acceptance:** **Low** *(Judgment)*.
   - **Reason:** Even the Experiments & Analysis track expects systematic evaluation across multiple established database benchmarks and competing text-to-SQL systems.
   - **Most likely rejection objection:** Single-database evaluation with self-constructed questions and no comparison against established text-to-SQL systems (e.g., **DIN-SQL**, **MAC-SQL**, **CHESS** `[all sure it exists]`).

---

# Zweite Runde: eigene Argumentkette und Artikelfolge

**Anfrage:** 1.1.2027, gleiche Konversation und gleiches Modell wie oben. Der Text des Nutzers ging wortgleich hinaus; darunter stand, als Zusatz des Assistenten gekennzeichnet, was die Nachprüfung der ersten Runde ergab (N1 bis N3). Gemini konnte die dort genannten Arbeiten nicht selbst lesen und markiert sie deshalb als „unsure“; sie existieren und wurden von Claude auszugsweise gelesen.

## Nachprüfung durch Claude

### Übernehmen

- Der Schluss von Schritt 6 auf Artikel 1 folgt nicht. Die Kette wird ohne ihn besser.
- Zwei Linien statt einer: Zuteilung (A1, A2) und Zuverlässigkeit (A5, A6). A5 als Nächstes.
- Fester Ablauf tauscht streuende Fehler gegen gleichförmige. M3 (0 von 20) ist dafür das Beispiel.
- Ein Arm mit absichtlich falscher oder veralteter Regel in P1.

### Nicht oder nur eingeschränkt übernehmen

- **Schritt 4 „belegt“ ist zu viel.** Die 48 % aus [arXiv 2605.23657 (FT)] sind ein Mittel über verschiedene Aufgaben und Agenten. Das zeigt, dass Anweisungen oft ungelesen bleiben, nicht dass dieselbe Aufgabe von Lauf zu Lauf anders ausgeht. Dafür braucht P1 viele Wiederholungen derselben Frage.
- **[arXiv 2607.27250 (FT)] ist kein Gegenbeleg zu Schritt 3 und 5.** Dort scheiterten die Aufgaben laut Autoren an der Umsetzung, nicht an fehlendem Wissen. Wo kein Wissen fehlt, kann Wissen nichts verbessern.
- **[arXiv 2610.18522 (FT)] belegt keinen Schaden durch zu allgemeine Regeln.** Die Arbeit zeigt, dass bei vielen unpassenden Anweisungen weniger geladen wird.
- **M1 spricht nicht allgemein gegen eine Zuteilung nach gemeldeter Wichtigkeit.** Das falsche Melden hing am Modell und ließ sich durch Anweisungen ändern. Auch ein fester Anteil ist nicht „ungameable“: Man kann Arbeit als Pflege ausgeben, und jemand muss entscheiden, was im Anteil zuerst kommt.
- **A3 ganz zu streichen lässt Schritt 1 ohne Stütze** („nicht nach Wichtigkeit ordnen können“). Als Teilmessung in A5 oder A6 genügt es.
- **Der Versuch für A6 ist nicht der kleinste.** Und er hat eine Lücke, die Gemini nicht nennt: Wie viele Regeländerungen man einbaut, entscheidet weitgehend über das Ergebnis. Ohne Änderung gewinnt der eingefrorene Arm, mit vielen der gepflegte. Die Änderungsrate muss deshalb variiert oder aus einer echten Historie genommen werden.

### Was Gemini an Literatur übersehen hat

| Arbeit | Bedeutung |
|---|---|
| [Repenning und Sterman 2001 (FT)], „Nobody Ever Gets Credit for Fixing Problems that Never Happened“, California Management Review 43(4) | Schritt 6 in voller Form: Lieferdruck verdrängt Verbesserung, die Fähigkeit verfällt, der Druck steigt („capability trap“). |
| Franco u. a., [arXiv 1609.06868 (ABS)] | Simulation der Zuteilung auf Wartungsarten: zu wenig vorbeugende Wartung ist am Ende teurer. |
| Colla, [arXiv 2606.07859 (FT)] | Modell mit festem Anteil, Schwellenregel und kostenbasierter Zuteilung für technische Schulden. Nah an A4. |
| Library Drift, [arXiv 2605.19576 (ABS)], und Ratchet, [arXiv 2605.22148 (ABS)] | Sammlungen von Anweisungen, die Agenten selbst schreiben, verfallen ohne Pflege still; mit Pflegeregeln steigt die Lösungsrate von 0.258 auf 0.584. Sie berichten für SkillsBench +0.0 Punkte durch selbst geschriebene und +16.2 durch von Menschen geschriebene Anweisungen. Nah an A6. |
| SkillEvolBench, [arXiv 2605.24117 (ABS)] | Lernen in einer Phase, dann eingefrorener Einsatz: Gewinne sind instabil. Nah an A6 und zur Übertragung in Schritt 3. |
| More Memory, Worse Agents, [arXiv 2610.27406 (ABS)] | Fehler in gespeicherten Regeln pflanzen sich fort. Direkt zu Frage 7. |
| Configuration Smells in AGENTS.md Files, [arXiv 2606.15828 (ABS)] | Mängel in solchen Dateien sind verbreitet, darunter widersprüchliche Anweisungen. |

Nicht gefunden in kurzer Suche: ein Vergleich bei gleichem Gesamtaufwand, der menschliche Pflegearbeit mitzählt; ein Versuch mit absichtlich falscher Geschäftsregel bei Datenbankfragen, getrennt nach stillen und erkennbaren Fehlern. Zu fehlerhaften Hinweisen in BIRD gibt es aber Arbeiten (SEED, [arXiv 2506.07423 (SNIP)].

PoisonedRAG (Zou u. a.), von Gemini als „unsure“ markiert, existiert: [arXiv 2402.07867 (META)].

## Antwort im Wortlaut

### Upfront Comparison and Corrections from N1–N3

First, three corrections from your note materially change the landscape from my first reply:

- **N1 overturns my earlier "I know none" for Candidate A.** The voluntary-vs-forced instruction-loading space is already populated: `arXiv 2605.23657` (OpenSkillEval) `[unsure — supplied in N1, not independently verified]` reports voluntary reading in about 48% of cases, 94% when instructed to read, and skipped or contradicted steps even after reading; `arXiv 2604.04323` `[unsure]` tests forced (prompted) against voluntary loading with a no-instruction baseline; `arXiv 2610.18522` `[unsure]` shows agents increasingly load nothing as irrelevant files accumulate, with fixed preselection helping at a cost in time and coverage; and `arXiv 2607.27250` `[unsure]` compares no context, always-in-prompt, and read-on-demand for two coding agents and finds no measurable difference in correctness.
- **N2 narrows Candidate B.** `arXiv 2604.25149` `[unsure — supplied in N2, not independently verified]` already shows a 4 KB markdown file of business rules raising correct database answers by 17 to 23 percentage points across three models on 100 questions. Crucially, however, it leaves the **split between silent and explicit failures** to future work—and N1 notes that in the first two papers, "forced" means *telling the agent to load*, not a **program step inserting the text**.
- **N3 invalidates my earlier reading of M3's 5 and 4 of 20 vs. 11 of 20.** Because the two comparison arms saw the full output, the warning *was* delivered to them. Only 0 of 20 vs. 4–5 of 20 was delivery (the engine's own truncation bug); 4–5 of 20 vs. 11 of 20 is confounded among emphasis, shorter context, and staged procedure.

**Comparing your 7-step argument with my first answer *(Editor judgment)*:** My first answer treated your material as **one tight empirical CS paper** by cutting M1 and focusing on a single causal mechanism in P1. Your 7-step line instead attempts a **closed-loop grand argument** uniting two distinct research domains—**reliability and process engineering** (Steps 1–5, A5–A6) and **capacity allocation / mechanism design** (Steps 6–7, A1–A4). *(Referee judgment)* That loop looks elegant on a whiteboard, but as a logical chain it breaks sharply between Step 6 and Step 7, and N1–N3 have already hollowed out the novelty of Steps 3–5 unless you refocus tightly on what remains genuinely open.

---

## 1. Audit of the Seven Steps

- **Step 1 ("Agents produce more than a person can check or rank by importance.") — Plausible *(Referee judgment)*.**
  Widely true in high-volume deployments, but **unsupported by your own material** (in E1 a domain expert checked all numbers during development, and in M2 a person checks and approves every workflow program before it runs). It also conflates two different bottlenecks: checking correctness in full is expensive, whereas rough ranking/triage or automated pre-screening is far cheaper.
- **Step 2 ("Where domain knowledge is missing, results are wrong and look right.") — Plausible, overstated as a universal *(Referee judgment)*.**
  Externally supported in direction by **BIRD** (Li et al.) `[sure it exists]` and `arXiv 2604.25149` `[unsure]`, and illustrated qualitatively by M4 (`"nan"` called clean across six successive versions), but **not yet supported by your own data** (E1 has no data; P1 is unrun). As phrased ("results *are* wrong and look right"), it overclaims: missing knowledge produces a mix of lucky right answers, recognisable failures, and silently wrong outputs. Quantifying that exact **silent-vs-explicit split** (left open by N2) is what P1 actually needs to establish.
- **Step 3 ("Written knowledge repairs this and may help beyond the single case.") — Split verdict: first half externally supported (with caveats); second half unsupported / merely plausible *(Referee judgment)*.**
  The first half is supported in SQL by `arXiv 2604.25149` `[unsure]` (17 to 23 percentage points across three models on 100 questions), though *still* unverified for silent errors specifically and challenged in coding by `arXiv 2607.27250` `[unsure]` (no measurable correctness gain). The second half ("may help beyond the single case," from E2) has **zero** usable evidence and high risk of confounding (shared tables/columns, author skill drift); written rules can equally *harm* uncovered cases through over-generalization or bloat (`arXiv 2610.18522` `[unsure]`).
- **Step 4 ("Whether the agent uses that knowledge varies from run to run.") — Supported *(Referee judgment)*.**
  Supported externally by N1 (`arXiv 2605.23657` `[unsure]`: about 48% voluntary reading, 94% when told, with post-read skipping; `arXiv 2610.18522` `[unsure]`: loading drops as irrelevant files grow) and partially by M3. *Referee caveat:* M3's 5, 4, 2, and 0 of 5 across variants points as much to **systematic sensitivity to task variant** as to pure run-to-run randomness; your measurements have not cleanly separated stochastic variance from deterministic task-feature effects.
- **Step 5 ("Fixed workflows remove part of this variation.") — Plausible, NOT supported by your material *(Referee judgment)*.**
  After N3, M3 does **not** prove this: the engine first caused 0 of 20 by truncating, and the 11 of 20 vs. 4–5 of 20 gap is confounded by emphasis, length, and staging—while leaving huge variant variation (5, 4, 2, and 0 of 5). Externally, `arXiv 2610.18522` `[unsure]` supports fixed preselection (at a cost in time and coverage), whereas `arXiv 2607.27250` `[unsure]` finds no correctness gain from always-in-prompt over read-on-demand for two coding agents. Fixed steps can remove *retrieval-choice* variation, not *post-delivery adherence* variation.
- **Step 6 ("Maintaining knowledge and workflows never looks urgent and is left undone.") — Plausible, overstated ("never"), unsupported by your material *(Referee judgment)*.**
  Well-known in software engineering (**Technical Debt**, Cunningham `[sure it exists]`; **How Software Engineers Use Documentation**, Lethbridge, Singer, and Forward `[sure it exists]`; **Software Documentation Issues Unveiled**, Aghajani et al. `[sure it exists]`), yet "never" is false—when a silent error causes a major failure, maintenance immediately becomes urgent firefighting. Note also that R1 (44 of 143 repeated lessons) does *not* prove maintenance was left undone: the team *did* write 143 lessons, yet repeated them anyway, which points more to unused/un-enforced lessons (Steps 4–5) than unwritten ones.
- **Step 7 ("So the allocation of capacity must protect this work. This leads back to article 1.") — Wrong as a logical inference *(Referee judgment)*.**
  Protecting maintenance is a plausible policy goal, but the deduction "So ... leads back to article 1" (truthful reporting of given importance in a compute auction) is a non sequitur.

**Weakest link and whether the chain holds without it *(Referee judgment)*:**
- **Weakest link overall:** **Step 7** (the leap from maintenance neglect to agent-based allocation/A1). Among the technical engineering steps (1–5), **Step 5** is currently the weakest empirically (undercut by N3 and challenged by `arXiv 2607.27250` `[unsure]`), alongside the transfer half of **Step 3**.
- **Does the chain hold without Step 7?** **Yes—in fact, it becomes much stronger.** Steps 1–6 form a coherent, falsifiable software/AI engineering thesis without Step 7. Dropping Step 7 eliminates an unmotivated disciplinary jump into auction theory.
- **Does the chain hold without Step 5?** Only as a problem-diagnosis chain (Steps 1–4: silent errors happen, written rules help partially, agents skip them), not as an engineering solution chain—unless you replace Step 5 with deterministic output verification (checking results rather than forcing context loading).

---

## 2. Steps 6 and 7: Does Step 7 Follow, and What Would Prove a Market or Priority Rule Is Needed?

*(Referee judgment)* **Step 7 does not follow from Step 6.** Showing that important, non-urgent maintenance starves does **not** imply that agents must allocate capacity via markets, auctions, or priority bidding (A1).

**Simpler answers that solve Step 6 without markets or agent importance reporting *(Editor judgment)*:**
1. **Fixed capacity reservation (static maintenance quota):** Reserve a fixed share of engineering and compute capacity for maintaining knowledge bundles, workflows, and tests—the standard mechanism in technical-debt budgeting and **Site Reliability Engineering** (Beyer et al.) `[sure it exists]` error-budget policies.
2. **Event-triggered process gates:** Couple maintenance directly to production work (e.g., no defect or `"nan"` fix can close until the corresponding knowledge rule and regression check are updated).
3. **Deterministic scheduling primitives (aging / weighted fair queuing):** Classic OS scheduling prevents starvation of non-urgent work simply by escalating priority with wait time or guaranteeing a minimum service share—with zero reliance on agents estimating or reporting importance.
4. **Structural separation:** Put maintenance and production delivery in separate queues/budgets so they never compete in the same short-term triage step.

**What result would actually prove that a market or dynamic priority rule is needed instead of a fixed share? *(Referee judgment)*:**
You would have to prove **all three** conditions simultaneously:
1. **High, unpredictable variance in maintenance marginal value:** A fixed share either wastes large capacity during stable periods or fails catastrophically during sudden schema/domain drift.
2. **Decentralized private information:** Only local agents or divisions (A2) observe the true urgency/value of tasks and maintenance needs, while a central static rule cannot observe them cheaply.
3. **Net dominance after strategic and estimation losses:** The market or dynamic priority rule beats the *best-tuned* fixed share, aging rule, and event-triggered gate at equal total budget—**even after** paying for agent misreporting (M1 itself showed **eight of thirteen models often fail to report given figures truthfully**!), estimation error (A3), and mechanism overhead.

*(Editor judgment)* Notice the internal tension in your own programme: M1's finding that eight of thirteen models often misreport given values is actually strong evidence *against* trusting LLM agents in an allocation mechanism when a simple, ungameable fixed share or process gate is available.

---

## 3. How to Treat M5 and M3's Truncation Bug

*(Editor & referee judgment)* Both findings are **assets if treated honestly as regime boundaries and failure-mode shifts**, and fatal liabilities if swept under the rug or spun as victories for the engine.

- **Treating M5 (free tool loop solved all, cheaper in 7 of 9, faster in all 9 small one-off tasks):**
  - Present M5 upfront as a **boundary condition**, establishing a **two-regime engineering trade-off**: on small, one-off, easily checkable tasks, unconstrained agent loops win on cost and speed, and fixed workflows are net overhead. Fixed workflows can only be justified in a second regime—recurring tasks with high silent-error cost—and **only** if their error savings exceed setup, approval, and runtime overhead.
  - Do not leave M5 stranded on 9 toy tasks: measure cost and latency *inside* A5/P1 on the exact same tasks where silent errors occur, so the crossover point (or its absence) is observed directly.
- **Treating M3's truncation bug (0 of 20) and N3's correction (5 and 4 of 20 vs. 11 of 20):**
  - **Never** frame 0 of 20 -> 11 of 20 as evidence that the workflow engine beats free agents; the engine itself *created* the 0 of 20 failure.
  - Instead, frame M3's truncation as a **fundamental risk of deterministic workflows: variance-to-bias shift.** Unconstrained agents fail *stochastically* (missing the warning in some runs, catching it in 5 and 4 of 20), whereas a defect in a fixed workflow fails *systematically* across every run (0 of 20)—paralleling `arXiv 2610.18522` `[unsure]`, where fixed preselection trades off coverage.
  - In light of N3, present 5 and 4 of 20 vs. 11 of 20 strictly as an **uncontrolled field observation** suggesting that emphasis, shorter context, or staging may help—while highlighting the sobering ceiling that even after fixing truncation, compliance stopped at 11 of 20 and collapsed to **0 of 5** on one task variant.

---

## 4. One Article or a Programme? Contribution vs. Motivation

- **One article or a programme? *(Editor judgment)*:**
  It is a **programme of several articles—and in reality two distinct tracks**, not one monolithic paper:
  - **Track I (Governance & Allocation):** A1 (truthful reporting), A2 (company vs. divisions), and optionally A4 (starvation/allocation).
  - **Track II (Reliability & Continuous-Improvement Engineering):** A5 (silent errors, written knowledge, programmatic insertion) and A6 (continuous improvement vs. ad-hoc work at equal total effort).
  Attempting to put Steps 1–7 into one journal article will draw cross-disciplinary rejection: mechanism-design referees will view P1/SQL as an unrelated application, and SE/database referees will view A1/Step 7 as an unmotivated detour.
- **Which steps are motivation vs. real contribution? *(Referee judgment, updated for N1 and N2)*:**
  - **Only motivation:**
    - **Step 1** (agents outpace human checking) — standard framing.
    - **Step 6** (non-urgent maintenance is neglected) — classic SE background.
    - **Basic Step 3** (written business rules raise SQL accuracy) and **basic Step 4** (voluntary loading is ~48%, prompted is 94%, post-read skipping persists) — now already demonstrated by N1 and N2 (`arXiv 2605.23657`, `2604.04323`, `2604.25149` `[all unsure]`).
  - **Where the real, still-open contribution lies:**
    1. **Inside Steps 2–5 (A5):** Specifically (a) quantifying the **silent-wrong vs. recognisable-failure split** (left open by N2), (b) testing **programmatic/deterministic text insertion** vs. prompted loading vs. inline context vs. deterministic output checks (left open by N1, and directly resolving N3), and (c) testing **when knowledge is wrong or stale** (Question 7).
    2. **In A6 (the closed-loop economic test):** Measuring whether an engineering-like continuous-improvement process actually beats ad-hoc execution **at equal total effort including setup, human review, and maintenance**. *(Editor judgment)* Almost all LLM-agent evaluations ignore total maintenance and review cost; an honest, reproducible test of A6 would be the programme's most enduring contribution.

---

## 5. Smallest Honest Test of A6

*(Referee judgment)* A static one-shot benchmark cannot test A6, because continuous improvement has an upfront/ongoing cost that can only amortize over **repeated, evolving work**.

### Minimal Experimental Setup
- **Workload:** A **multi-period longitudinal stream** of realistic recurring analytical/SQL or engineering-check tasks on a public (or newly open-released) database, spanning several periods with **at least one realistic mid-stream schema or business-rule change** (so ongoing maintenance is genuinely tested, not just one-time setup).
- **Replication & blinding:** Run across multiple distinct models, with held-out tasks per period scored by an automated ground-truth oracle plus blinded verification for borderline cases, and with strict time-logged human protocols (or multiple operators randomized across arms so operator skill is not confounded with process).

### Definitions
- **"Equal total effort":** Every arm operates under the **exact same total effort budget** across all periods (and is also plotted across matched cumulative-effort checkpoints), explicitly accounting for **both** components:
  - *Human effort (full logged wall-clock time):* writing prompts, checking outputs, debugging errors, authoring/editing knowledge files, writing/approving workflow steps (M2), fixing workflow bugs (like M3), and running maintenance reviews.
  - *Machine effort:* total input/output tokens (including retries and workflow stages), tool runtime, and API/compute cost.
  - Report human time and compute cost **separately** (Pareto frontier) and **combined** via a pre-registered range of human-to-compute cost weights (sensitivity analysis, so results do not depend on one arbitrary hourly rate). Crucially, every unit of effort an ad-hoc arm saves by *not* maintaining workflows must actually be spent productively (on extra human checking, re-running, or completing more tasks).
- **"Better overall":** A pre-registered **net value** metric (always accompanied by disaggregated counts of **right**, **recognisably failed**, **silently wrong**, and **tasks completed**):
  - Right and accepted tasks earn positive value.
  - Recognisably failed / abstained tasks earn zero (or small rework cost), because they are caught before harm.
  - **Silently wrong tasks accepted as clean incur a negative penalty**, evaluated across a pre-registered sensitivity range (from mild to severe penalty) so readers can see exactly how costly silent errors must be before the process pays off.

### Minimal Comparison Arms
1. **Arm 1 — Ad-hoc Agent Loop:** Free tool loop, no persistent knowledge bundle or workflow engine; spends the entire budget directly on task execution and ad-hoc checking.
2. **Arm 2 — Ad-hoc + Automated Output Sanity Checks (Crucial Simple Baseline):** Free tool loop plus lightweight deterministic post-checks (catching `"nan"`, null/empty anomalies, range/schema invariants)—testing whether cheap output checking beats full process engineering.
3. **Arm 3 — Static Method (Upfront Engineering, No Ongoing Maintenance):** Spends initial budget building a knowledge bundle and fixed workflow, then freezes them and spends all remaining budget on running/checking tasks—isolating *continuous improvement* from *one-time upfront design*.
4. **Arm 4 — Continuous-Improvement Process (Allocate, Check, Learn):** Allocates part of the same total budget across periods to error review, knowledge updates, and workflow refinement.

### What Result Would Refute A6
- **Primary refutation:** At equal total effort over the full stream, **Arm 4 does not outperform Arm 1 or Arm 2** on net value (or only beats them under implausibly extreme silent-error penalties)—meaning maintenance, approval, and workflow overhead destroy more value than they save.
- **Refutation of continuous improvement specifically:** **Arm 4 fails to beat Arm 3 (Static Method)**—meaning initial documentation pays off, but ongoing maintenance does not repay its cost (or introduces bloat/regressions as in `arXiv 2610.18522` `[unsure]`).
- **Refutation via systematic failure:** Arm 4 lowers sporadic errors but suffers **correlated silent failures** from a stale rule or workflow defect (like M3's 0 of 20 or a bad markdown rule), yielding worse worst-case harm than ad-hoc runs.

---

## 6. Roadmap: Drop, Merge, Move, and What to Do Next

*(Editor judgment)*
- **A5 (P1 — written knowledge, access mode, silent errors): KEEP and RUN NEXT, but refocus sharply around N1–N3.**
  - *Why next?* It is the closest to data, uses your existing workflow/SQL setup, and is a prerequisite for A6.
  - *Required refocus:* Drop the framing already scooped by N1 and N2 ("do agents read markdown files?" and "does markdown raise SQL accuracy?"). Make A5 explicitly about: (a) the **silent-wrong vs. recognisable-failure split** (open per N2), (b) **programmatic workflow insertion** vs. prompted loading vs. inline context vs. deterministic output checks (open per N1, resolving N3), (c) **cost/latency on the same tasks** (absorbing M5), and (d) **wrong/stale knowledge amplification** (Question 7).
- **A3 ("can agents estimate importance themselves"): DROP as a standalone paper (or merge as a single baseline arm inside A4/A6).**
  - *Why?* "Estimating importance" without a concrete task utility function and real stakes is too ill-posed for a strong standalone CS journal article. If needed at all, test it as one priority estimator inside A4 or A6.
- **A4 ("how important-non-urgent work starves, and what protects it"): MOVE LATER—and either merge its allocation policies into A6 or keep it strictly in Track I (A1–A2).**
  - *Why?* Right now A4 risks reinventing classic scheduling/technical-debt results unless anchored in a concrete empirical workload where simple fixed quotas demonstrably fail (Question 2). Putting fixed-share maintenance vs. event-triggered maintenance vs. dynamic priority rules directly inside A6's longitudinal test gives A4 real empirical teeth.
- **A6 (capstone: allocate, check, learn at equal total effort): KEEP AS CAPSTONE, MOVE TO LAST.**
  - *Why?* It is potentially your highest-impact paper *(Editor judgment)*, but it cannot be designed or defended honestly until A5 validates the silent-error measurement protocol and shows when deterministic workflow steps actually beat simpler baselines.

---

## 7. Who Checks the Knowledge Itself?

*(Referee judgment)* This is a **make-or-break objection** that a critical referee will immediately raise—and it cuts straight to the heart of your thesis:

- **The core asymmetry (variance-to-bias amplification):** Unconstrained agents fail *inconsistently*; deterministic knowledge injection turns inconsistent errors into **consistent, repeatable behavior**. When a markdown rule is right, errors drop together. When a rule is **wrong, ambiguous, contradictory, or stale** after a schema change, deterministic enforcement causes *all* affected answers to become **silently wrong in the exact same confident way**—just as M3's engine truncation drove detection to **0 of 20** across every single run while the noisier full-output arms still caught **5 and 4 of 20**. This connects directly to documentation-inconsistency research (**iComment**, Tan et al. `[sure it exists]`; **Aghajani et al.** `[sure it exists]`) and knowledge-corruption risks in retrieval (**PoisonedRAG**, Zou et al. `[unsure]`).

**What the article MUST say:**
1. **Acknowledge the variance-to-bias trade-off explicitly:** Written knowledge and fixed workflows do not eliminate risk; they trade *high-variance model omissions* for *high-leverage systematic bias* if the knowledge base is wrong or drifts.
2. **Define the external verification boundary (who checks the knowledge):** The agent **cannot** be the primary judge of its own domain rules (that is circular). Knowledge verification must come from outside the model through: (a) **domain-expert ownership and review** (as in E1), (b) **executable specifications / golden test queries / data invariants** tied to each rule so schema or meaning drift fails loudly, and (c) **independent external reconciliation** (cross-checking aggregates against authoritative totals or downstream audits).
3. **Treat knowledge as production code in effort accounting:** Putting markdown rules into deterministic workflows makes those files production logic—requiring versioning, review, regression testing, and retirement—and **every bit of that verification effort must count inside A6's equal-total-effort budget**.

**What the article MUST measure:**
1. **A corrupted / stale-rule stress test in A5/P1 *(Editor judgment: high-value, low-cost addition)*:** Inject a controlled set of plausible-but-wrong (or outdated) rules into the bundle and measure whether programmatic workflow injection amplifies silent wrongness more severely than voluntary pointer loading or no-bundle baselines—and whether models ever detect or flag contradictions between a stale rule and the actual database schema/data.
2. **Drift-detection latency and blast radius in A6:** When a schema or business rule changes mid-stream, measure how many tasks become silently wrong before the process catches and corrects the stale rule.
3. **If R1/R2 are retained:** Audit whether any of the 143 lessons (and 44 repetitions) stemmed from *bad, conflicting, or outdated* earlier documentation rather than missing documentation.

---

## Three Decisions the Author Must Make

1. **Decision 1 — Programme architecture (one forced loop vs. two clean tracks):**
   *(Editor judgment)* Split the work cleanly into two independent tracks—governance/allocation (A1, A2) and reliability/process engineering (A5, A6)—and drop Step 7's claim that maintenance neglect leads back to agent compute auctions.

2. **Decision 2 — Scope of the next article (A5 / P1) after N1, N2, and N3:**
   *(Editor judgment)* Run A5 next on public, multi-model data, and refocus it away from the already-published loading-rate and accuracy-gain findings onto the open gaps: the silent-vs-recognisable failure split, programmatic workflow insertion versus prompted loading and deterministic output checks (with cost and latency on the same tasks), and a corrupted/stale-rule stress test.

3. **Decision 3 — Fate of A3 and A4 relative to A6:**
   *(Editor judgment)* Drop A3 as a standalone article and fold A4's maintenance-protection policies—explicitly benchmarked against a simple fixed maintenance share and event-triggered checks—into A6's equal-total-effort longitudinal experiment.

