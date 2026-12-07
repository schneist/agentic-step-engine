<!-- Stand 2026-12-07. Bericht einer Literatursuche (Unterauftrag der ase-Sitzung) für das Ziel JAAMAS, O#71.
Von der Sitzung selbst an der Quelle geprüft: nur Titel, Autoren und Zusammenfassung von arXiv 2507.09083,
2609.36365, 2612.04366, 2610.22201 und 2609.40070 (Seite arxiv.org/abs). Alles Übrige, auch jede Zahl aus den
Volltexten, steht so im Bericht und ist von der Sitzung nicht nachgelesen; die Kennzeichnung je Eintrag
(FT, ABS, snippet, memory) stammt aus dem Bericht. Vor dem Zitieren am PDF prüfen. -->

# Literature search: LLM buyers in a capacity exchange (target JAAMAS)

Date of search: 2026-12-07. Research only; no repository was touched.

## 0. How to read this report

**Access.** From this session only `arxiv.org` could be read directly. Every other host I tried (dblp, ifaamas.org, ijcai.org, neurips.cc, iclr.cc, Semantic Scholar, OpenReview, SSRN, Crossref, OpenAlex, RePEc, NBER, Harvard pages, export.arxiv.org) was refused by the session's network policy. I did not try to get around that. Publisher sites were not attempted.

**Evidence labels used below.**

- **FT** = full text opened on arXiv (HTML). The text was read through the fetch tool, which answers questions against the page; long papers were read in parts, and the parts not read are named. Every number taken this way must be rechecked against the PDF before it is cited.
- **ABS** = arXiv abstract page opened; statements come from the abstract and the comments field only.
- **SNIP** = only a web-search snippet seen; nothing opened.
- **MEM** = from memory, unverified.

**Relation labels.** same finding / partial overlap / contradicts / background.

---

## A. LLMs as bidders or strategic agents in auctions and mechanisms

### A1. Shah, Zhu, Jiang, Wang, Dayi, Horton, Parkes: "LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders" (2025, v2 Sept 2026), arXiv preprint
- Link: https://arxiv.org/abs/2507.09083
- This is the paper you recalled as "language models as auction participants / synthetic laboratory". Its earlier title was "Learning from Synthetic Labs: Language Models as Auction Participants" (title seen in search results for v1; the arXiv page now shows the new title).
- Opened: **FT** (v2, both halves of the HTML; limitations section not seen).
- Finding: Five models bid in single-unit first-price, second-price, clock and common-value settings, with the rules and the objective "maximize your expected profit" in the prompt but no statement of the optimal strategy. In second-price sealed bid most deviating models *underbid* (GPT-4o: 30.7 % of bids within ±2 % of value; scaled mean absolute deviation 8.69 % GPT-4o, 9.72 % Claude 3.5 Haiku, 3.01 % Gemini 2.0 Flash, 0.20 % GPT-5-mini, 54.89 % Llama-3-8B); in first-price the non-reasoning models bid *above* the risk-neutral equilibrium (deviation about 24 to 28 %), the reasoning model is at equilibrium in both, the small model is far off in both. A 15-round repeated ablation with feedback (GPT-4o) shows "no statistical evidence of learning effects".
- Relation: **partial overlap, closest single work.** Same question (truthful under second-price, shading under first-price, model strength, feedback) but single-item auctions, no VCG beyond Vickrey, no multi-unit, no exchange, no pay-as-bid as a separate rule, and explicitly no efficiency-loss claim. Their non-reasoning models are clearly *not* truthful in second-price, which is in tension with your 664 of 666; their reasoning model matches it.

### A2. Zhu, Shah, Parkes: "Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents" (Sept 2026), arXiv preprint
- Link: https://arxiv.org/abs/2609.36365
- Opened: **FT** (first two parts of three; last ~6 500 characters not read).
- Finding: In sealed second-price auctions four older models underbid (mean signed deviation from −0.5 to −5.3 in dollars); an ascending-clock interface and a sentence explaining why truthful bidding is safe reduce the error. A frontier panel (GPT-5, GPT-5 mini, Gemini 2.5 Flash, Claude Sonnet 5) is close to truthful (pooled |bid − value| about $0.03), except that one model sometimes derives the first-price equilibrium for the wrong mechanism; GPT-4o applies the same shading script under first-, second- and third-price (bid/value 0.82, 0.88, 0.88).
- Relation: **partial overlap.** Supports "strong models are truthful under a second-price rule stated in plain words" and shows that weaker ones shade regardless of rule. Does not study pay-as-bid as a treatment, multi-unit settings, efficiency or repetition.

### A3. Mehta: "Equilibrium or Retrieval? Do LLM Agents Derive or Recall Game-Theoretic Equilibria, and What That Means for Mechanism Design" (2026), arXiv preprint
- Link: https://arxiv.org/abs/2612.04366 (the page shows a submission date of 26 Oct 2026, which does not match the 2612 identifier; I could not resolve this)
- Opened: **FT** (first 100 000 of 120 000 characters).
- Finding: Four models bid their value in a Vickrey auction in 100 % of standard-wording questions (138 of 138 each); with the game vocabulary removed two stay at 98 to 100 %, and under an "extreme" rewording two fall to 54 % and 45 %. A trap variant (winner pays twice the second bid) separates models that derive the answer from models that recall "bid your value".
- Relation: **partial overlap, and a threat to your interpretation.** It reproduces near-perfect truthfulness under second-price, and it raises the question a reviewer will ask about 664 of 666: derived from the payment rule, or recalled because the rule was recognised? Your pay-as-bid arm and the deficit-sharing arm are partial answers (behaviour changes with the rule), but a disguised or trap variant would be the direct control.

### A4. Albayaydh, Zhao: "Do LLM Agents Negotiate Rationally? A Mechanism-Design Framework for Verifiable Multi-Agent Interaction over A2A/MCP" (2026), arXiv, **withdrawn**
- Link: https://arxiv.org/abs/2608.14613
- Opened: **ABS**.
- Finding: The abstract reports single-item VCG-style auctions (N = 30 per model) in which one model bids its exact valuation in every trial and the other in 3.3 % of trials. The comments field says the authors withdrew the article "because fundamental errors were identified in the underlying dataset, rendering the main findings unreliable".
- Relation: **do not cite as evidence.** Mentioned only so that you are not surprised by it.

### A5. Lotfi, Ghrayeb: "Strategic Bidding in 6G Spectrum Auctions with Large Language Models" (2026), accepted at IEEE Transactions on Vehicular Technology per arXiv comments
- Link: https://arxiv.org/abs/2604.24156
- Opened: **FT**.
- Finding: One LLM bidder (gpt-5-mini) plays 20 repeated multi-unit VCG auctions with feedback against truthful and heuristic bidders; with refilled budgets it "closely matches" the truthful bidder, with a fixed budget it deviates and earns more. The prompt template shown does not describe the payment rule, and the paper reports winning frequency and utility, not the share of truthful bids.
- Relation: **partial overlap** (multi-unit VCG, repetition with feedback, LLM bidder). Weaker design than yours: one model, no pay-as-bid arm, no truthfulness count, rule not stated to the agent.
- Same group, **ABS** only: "Large Language Models as Bidding Agents in Repeated HetNet Auction" (WCNC 2026, https://arxiv.org/abs/2603.04455) and "Large Language Models as Strategic Bidding Agents in P2P Energy Trading Markets" (IECON 2026, https://arxiv.org/abs/2609.05462). The second is a repeated double auction in which LLM sellers push clearing prices above the Nash level without convergence. Background.

### A6. Fish, Gonczarowski, Shorrer: "Algorithmic Collusion by Large Language Models" (2024, v6 Aug 2026)
- Link: https://arxiv.org/abs/2404.00806. arXiv comments: "Accepted to EC 2026"; the text itself says a one-page abstract appeared in the proceedings of the 27th ACM EC. I could not check the ACM record.
- Opened: **FT** (parts 1 and 2 of 3, including Appendix A.6 on auctions).
- Finding: LLM pricing agents in a repeated oligopoly reach supracompetitive prices, and small wording changes in the prompt shift the level. In the auction appendix (two bidders, repeated first-price, 300 periods, feedback on the minimal winning bid) one prompt prefix leads to bids "well below their value" (mean profit 0.115 v), the other to bids at about full value (0.006 v); there is no second-price control.
- Relation: **partial overlap** on shading under a first-price rule with feedback, and a warning: the amount of shading is prompt-sensitive. Your "a third to a half of true worth" should be reported with the exact wording and, ideally, a wording variation.

### A7. Kesari, Kesari: "Exploitability of LLM Agents in Auctions" (NeurIPS 2026 listing)
- Link: https://neurips.cc/virtual/2026/168260 (not reachable from here)
- Opened: **SNIP**. No arXiv version found.
- Finding (snippet only): Five LLM agents face approximately incentive-compatible auctions; the agents did not reliably find the profitable deviations until the regret budget was raised roughly 60 times, so approximate-IC designs raised seller revenue by up to 25 %.
- Relation: **partial overlap, opposite angle.** They show LLMs stay near-truthful where a deviation would pay; you show they leave truth under a deficit-sharing rule where it does not pay. Worth reading in full before submission.

### A8. Khaleti et al.: "Budget, Readout or Reasoning? Where Small Reasoning Models Lose Value in Auction Bidding" (Nov 2026), arXiv preprint
- Link: https://arxiv.org/abs/2611.34068
- Opened: **FT**.
- Finding: Six open reasoning models (4B to 14B) choose a bid from a menu with given win probabilities under pay-your-bid pricing; wrong answers lean toward the *highest* bid and cost 7 to 17 % of attainable surplus at a 768-token cap. Within this size range there is no clear relation between size and loss.
- Relation: **partial overlap** on "pay-as-bid losses depend on the model" (your 17.6 % weakest), but a single-agent decision problem with win curves handed over, not a market, and the error goes the other way (overbidding, not under-statement).

### A9. Chen, Yuan, Ye, Majumder, Richardson: "Put Your Money Where Your Mouth Is: Evaluating Strategic Planning and Execution of LLM Agents in an Auction Arena" (2023, v4 2024), arXiv preprint
- Link: https://arxiv.org/abs/2310.05746. Exists as recalled. Publication venue not verified.
- Opened: **ABS**.
- Finding: AucArena simulates ascending multi-item auctions to benchmark planning and budget management; GPT-4-class agents manage budgets and goals but are sometimes beaten by simple heuristics.
- Relation: **background.** Not about truthfulness or payment rules.

### A10. Horton, Filippas, Manning: "Large Language Models as Simulated Economic Agents: What Can We Learn from Homo Silicus?" (2023, v2 Feb 2026), arXiv; NBER WP 31122 (SNIP)
- Link: https://arxiv.org/abs/2301.07543. Exists as recalled; v1 was by Horton alone (SNIP), v2 has three authors (ABS).
- Opened: **ABS**.
- Finding: Argues that LLMs can be used as simulated economic agents and reruns classic behavioural experiments with qualitatively similar results. No auctions.
- Relation: **background** (methodological anchor for LLMs as subjects).

### A11. Manning, Zhu, Horton: "Automated Social Science: Language Models as Scientist and Subjects" (2024), arXiv preprint
- Link: https://arxiv.org/abs/2404.11794
- Opened: **ABS**.
- Finding: An automated pipeline simulates, among others, an auction with LLM agents; "the in silico simulation results closely match the predictions of auction theory", while direct elicitation of clearing prices from the LLM is inaccurate.
- Relation: **background.**

### A12. Raman, Lundy, Amouyal, Levine, Leyton-Brown, Tennenholtz: "STEER: Assessing the Economic Rationality of Large Language Models" (ICML 2024)
- Link: https://arxiv.org/abs/2402.09552; PMLR v235 (SNIP).
- Opened: **ABS**; details on model size from SNIP.
- Finding: A benchmark of fine-grained elements of economic rationality over 14 models. Snippet only: performance correlates strongly with model size, and models below about 40B parameters did not reliably beat random guessing.
- Relation: **background** for your model-strength effect. Follow-up STEER-ME (arXiv 2502.13119) seen as SNIP only.

### A13. Dütting, Mirrokni, Paes Leme, Xu, Zuo: "Mechanism Design for Large Language Models" (WWW 2024, best paper per arXiv comments; IJCAI 2025 extended abstract per SNIP)
- Link: https://arxiv.org/abs/2310.10826. Exists as recalled.
- Opened: **ABS**.
- Finding: A token-by-token auction in which LLM-encoded advertisers influence generated text through single-dimensional bids; a monotonicity condition on aggregation yields a second-price rule. Theory plus demonstration; LLMs are not strategic bidders here.
- Relation: **background.** Often miscited as "LLMs in auctions"; it is mechanism design *for* LLM output. Same category, ABS only: Soumalias, Curry, Seuken, "Truthful Aggregation of LLMs with an Application to Online Advertising" (https://arxiv.org/abs/2405.05905); Sun et al., "Mechanism Design for LLM Fine-tuning with Multiple Reward Models" (NeurIPS 2025 per comments, https://arxiv.org/abs/2405.16276).

### A14. Other LLM-in-market studies (all **ABS** unless noted; background)
- Struski, Swistak, Okulska, Biecek, "Competitive Market Behavior of LLMs" (2026), https://arxiv.org/abs/2609.02580: LLM agents in a double auction converge more slowly than humans or not at all, so allocations are less efficient.
- Erdogan et al., "Who Should Know What? Empirical Information Design for Multi-Agent LLM Economies" (2026), https://arxiv.org/abs/2611.07667: ten frontier models; in double auctions full disclosure of valuations inflates price demands and lowers welfare (for example 97 % to 78 % for one model). Relevant because you disclose supplier offers to buyers.
- Agrawal et al., "Evaluating LLM Agent Collusion in Double Auctions" (2025), https://arxiv.org/abs/2507.01413: seller collusion in continuous double auctions depends on communication and model.
- Tolety, "Tacit Bidder-Side Collusion: Artificial Intelligence in Dynamic Auctions" (2025), https://arxiv.org/abs/2511.21802: LLM bidders in repeated Dutch auctions reach supracompetitive outcomes in small markets.
- Guo et al., "Economics Arena for Large Language Models" (2024), https://arxiv.org/abs/2401.01735: beauty contests and auctions; models are rational but short of Nash, GPT-4 converges faster with history.
- Shapira et al., "GLEE" (2024), https://arxiv.org/abs/2410.05254: two-player language-based economic games; outcome depends on model and market parameters.
- Fradkin, Krishnan, "MarketBench: Evaluating AI Agents as Market Participants" (2026), https://arxiv.org/abs/2604.23897: six LLMs are miscalibrated on their own success probability and token cost, so auctions built from self-reports diverge from the full-information allocation. Relevant to your supplier side if suppliers are ever LLMs.
- Ahmed et al., "Can LLM Agents Price Competitively?" (2026), https://arxiv.org/abs/2608.00102; Zheng et al., "Market-Bench" (2026), https://arxiv.org/abs/2604.05523; Yin, "InfoBid" (AAAI 2025 workshop), https://arxiv.org/abs/2503.22726; Li, Kim, Chen, "Behavioral Generative Agents for Power Dispatch and Auction" (2026), https://arxiv.org/abs/2603.08477.
- Two ICLR 2026 listings, **SNIP** only, no arXiv version found: "How LLMs Reshape Equilibrium: A Study of Human-AI Competition in Auctions" (LLMs deviate from equilibrium in common-value auctions, winner's curse) and "Do Language Models Deceive? Strategic Behavior and Emergent Deception in Multi-Agent Auctions".
- Banchio, Skrzypacz, "Artificial Intelligence and Auction Design" (2022), https://arxiv.org/abs/2202.05947, **ABS**: Q-learning bidders (not LLMs) collude tacitly in repeated first-price auctions and not in second-price. The non-LLM anchor for "first-price invites shading, second-price does not".

---

## B. Markets and auctions for compute, inference capacity, agent work

### B1. Harris, Prasad, Trockman, Haghtalab, Jordan: "Inference Auctions" (30 Sept 2026), arXiv preprint
- Link: https://arxiv.org/abs/2609.40070. Reachable.
- Opened: **FT** (first 100 000 of 135 000 characters).
- Finding: Users bid for earlier service on a single LLM inference worker; the allocation is the welfare-maximising schedule among cache-preserving depth-first orders, payments are VCG, and efficiency, dominant-strategy incentive compatibility and individual rationality are proved. Experiments use truthful bids and a budget-pacing autobidder (an algorithm, not an LLM); welfare rises 12 to 18.6 % over bid-blind ordering under i.i.d. values.
- Relation: **partial overlap on the mechanism, none on behaviour.** One-sided (only users bid, one provider), so payments are non-negative and no deficit arises; your exchange has bidding suppliers with quantity discounts, which is where the deficit comes from. They cite Krishna and Perry for revenue optimality of VCG among IC and IR efficient rules, which is the same family of result as your "pivot has the smallest deficit" statement. They do not test whether real agents bid truthfully; you do.

### B2. Elmachtoub, Kanoria, Tan: "Joint Service Depth and Priority Design in Queueing Systems" (23 Oct 2026), arXiv preprint
- Link: https://arxiv.org/abs/2610.33334. Reachable; this is the paper behind the identifier you gave.
- Opened: **ABS**.
- Finding: A single-server queue where the planner sets priority and service depth (reasoning effort) per customer type; with private delay sensitivity, incentive compatibility forces the impatient type to get a weakly shorter sojourn time, which can leave a welfare gap to the centralised optimum with two types and none with a continuum.
- Relation: **background.** It is a pricing-menu and queueing model, not an auction or exchange, but it is the natural reference for your "cost of waiting" on the buyer side.

### B3. Gemp, Trivedi, Fisch, Huot, Kaisers, Lapata, Cohen, Agarwal, Larson, Eisenstein: "Decentralized LLM Workflows via Sequential Auctions" (15 Oct 2026), arXiv preprint
- Link: https://arxiv.org/abs/2610.22201
- Opened: **FT** (first 100 000 of 105 000 characters).
- Finding: LLM workers bid for the right to transform a task state in a chain of auctions; bids come from a small trained network (Mirror Descent, Thompson Sampling, Bayes-optimal, PPO), not from the LLM's own reasoning. Second-price requires the platform to subsidise the gap between first and second bid ("theoretically unbounded platform subsidies"), a credit-conserving Vickrey variant avoids the subsidy but starves upstream agents, so the authors default to first-price with learned shading; truthful bidding is *imposed* in the Vickrey arms.
- Relation: **partial overlap, and the closest systems paper.** Same tension you analyse (truthful rule needs outside money, budget-balanced variant breaks something, first-price induces shading) in a different market form. Differences: their bidders are learning algorithms and truthfulness under Vickrey is assumed; you measure what LLMs do when they are only told the rule, and you give the deficit a Groves characterisation.

### B4. Velasco, Rontogiannis, Tsirtsis, Gomez-Rodriguez: "Test-Time Compute Games" (NeurIPS 2026 per arXiv comments)
- Link: https://arxiv.org/abs/2601.21839
- Opened: **ABS**.
- Finding: Providers have an incentive to inflate test-time compute; a reverse second-price auction in which providers bid price and expected quality removes it.
- Relation: **background** (supplier-side auction for inference; no LLM bidders).

### B5. LLM-agent coordination by auction (all **ABS**; background)
- Alazraki, Shen, Bachrach, Mathur, "Scaling Small Agents Through Strategy Auctions" (ICML 2026 per comments), https://arxiv.org/abs/2602.02751: agents bid with short plans; routing by a cost-value score cuts cost by 35 %.
- Zhou, Leonardis, Feng, "Agora" (Findings of EMNLP 2026 per comments), https://arxiv.org/abs/2607.09600: confidence-calibrated auction for routing reasoning steps.
- Liu et al., "IEMAS" (2026), https://arxiv.org/abs/2603.17302: VCG-based bipartite matching for routing among self-interested agents with cache affinity; simulation.
- Liu, Shang, Jin, "Diagon" (2026), https://arxiv.org/abs/2604.06688: testbed for agent labour markets with configurable rules.
- Tomasev et al., "Virtual Agent Economies" (2025), https://arxiv.org/abs/2509.10147; Yang, Wen, Wang, Zhang, "Agent Exchange" (2025), https://arxiv.org/abs/2507.03904; Chen et al., "Token Economics for LLM Agents" survey (2026), https://arxiv.org/abs/2605.09104: position and survey papers that call for auction-based allocation of agent resources without testing one.
- Huang, Marmolejo-Cossío, Lock, Parkes, "Accelerated Preference Elicitation with LLM-Based Proxies" (WINE 2025 per comments), https://arxiv.org/abs/2501.14625: LLM proxies elicit combinatorial-auction preferences in natural language. Relevant to "LLM acts for one buyer".

### B6. Classic anchors
- Wellman, "A Market-Oriented Programming Environment and its Application to Distributed Multicommodity Flow Problems", JAIR 1 (1993), 1–23, https://arxiv.org/abs/cs/9308102. **ABS.** Allocations are derived by computing the competitive equilibrium of an artificial economy (WALRAS). Agents are price takers by construction; no incentive analysis. Background. (IFAAMAS Influential Paper Award 2012: SNIP.)
- Smith, "The Contract Net Protocol: High-Level Communication and Control in a Distributed Problem Solver", IEEE Transactions on Computers, 1980. **MEM**; nothing opened. Announce, bid, award among cooperative nodes.
- Sandholm 1993 (TRACONET, marginal-cost contract net among self-interested agents); Waldspurger et al. 1992 (Spawn); Clearwater (ed.) 1996, "Market-Based Control"; Walsh and Wellman 1998 (market protocol for decentralised task allocation); Dias, Zlot, Kalra, Stentz 2006 (market-based multirobot coordination survey); Chevaleyre et al. 2006 (issues in multiagent resource allocation). All **MEM**, not opened, bibliographic details to be checked.
- Cloud auctions (truthful combinatorial double auctions for VM allocation, online auctions with competitive ratios, EC2 spot market analyses): **SNIP** only; I did not identify one canonical reference and give none.

---

## C. Combinatorial exchanges and the VCG deficit

Almost everything here sits behind hosts I could not reach. Labels are strict.

- **Myerson, Satterthwaite, "Efficient Mechanisms for Bilateral Trading", Journal of Economic Theory 1983.** **MEM.** No efficient, Bayesian incentive-compatible, interim individually rational, budget-balanced mechanism for bilateral trade. Background: the reason an exchange cannot have all four properties.
- **Green and Laffont 1977; Holmström 1979.** **MEM** (you name them yourself). On sufficiently rich (smoothly connected) domains, Groves mechanisms are the only efficient dominant-strategy mechanisms. Background for your characterisation. Check that your valuation domain (worth plus waiting cost, quantity discounts on the other side) satisfies Holmström's connectedness condition; a discrete type space would not.
- **Krishna, Perry, "Efficient Mechanism Design" (working paper 1998).** **SNIP** (snippet quotes the paper: the generalised VCG mechanism "maximizes the planner's expected revenue among all efficient mechanisms" that are incentive compatible and individually rational). **Overlap with your theory result:** "pivot has the smallest deficit among efficient, DSIC, IR rules" is the dominant-strategy counterpart of this statement and follows from the Groves characterisation plus IR. A reviewer is likely to call it known. I suggest presenting it as an application to the capacity exchange with a citation, not as a new theorem. Related, **ABS**: Prasad, Balcan, Sandholm, "Revenue-Optimal Efficient Mechanism Design with General Type Spaces" (2025), https://arxiv.org/abs/2505.13687.
- **Parkes, Kalagnanam, Eso, "Achieving Budget-Balance with Vickrey-Based Payment Schemes in Exchanges", IJCAI 2001, pp. 1161–1168** (IJCAI's own BibTeX says 1161–1167 according to a snippet). **SNIP**; from the snippet: proposes rules that distribute the available surplus so that payments stay close to Vickrey payments, among them a Threshold rule. **MEM**: the rules are budget balanced and individually rational, give up incentive compatibility, and Threshold minimises the maximal gain from deviation. **Relation: this is the theoretical parent of your deficit-sharing arm.** Your finding that LLM buyers leave truth under such a rule without gaining is, as far as I could find, an empirical test of that class with LLM agents that has not been reported; but I could not read the paper, so the exact rule you use should be compared with their Threshold, Small, Large, Fractional, Equal and Reverse rules by someone with access.
- **Redistribution of VCG payments (the surplus case, mirror image of your deficit).** Cavallo, "Optimal decision-making with minimal waste: Strategyproof redistribution of VCG payments", AAMAS 2006 (**SNIP**); Bailey 1997 (**SNIP**, mentioned in the same snippet); Guo and Conitzer, "Worst-case optimal redistribution of VCG payments", EC 2007 and Games and Economic Behavior 2009 (**SNIP**); Apt, Conitzer, Guo, Markakis, "Welfare Undominated Groves Mechanisms", WINE 2008, https://arxiv.org/abs/0810.2865 (**ABS**); Guo, Markakis, Apt, Conitzer, "Undominated Groves Mechanisms", JAIR, https://arxiv.org/abs/1203.1809 (**ABS**: "the Groves mechanisms are generally not budget balanced … payments may flow into or out of the system"). Lesson for your paper: redistribution keeps dominant strategies only when an agent's share does not depend on its own report. A deficit-sharing rule that depends on own reports loses truthfulness by construction, so your behavioural result is predicted in direction; what is empirical is that the agents find the deviation and that it does not pay.
- **Budget-balanced truthful double auctions that give up efficiency instead.** McAfee, "A dominant strategy double auction", JET 1992 (**SNIP**); Babaioff and Walsh, "Incentive-compatible, budget-balanced, yet highly efficient auctions for supply chain formation", EC 2003 and Decision Support Systems 2005 (**SNIP**); Segal-Halevi, Hassidim, Aumann, "MUDA: A Truthful Multi-Unit Double-Auction Mechanism", AAAI 2018, https://arxiv.org/abs/1712.06848 (**ABS**: truthful, strongly budget balanced, asymptotically efficient, but requires decreasing marginal returns). The last condition is exactly what quantity discounts violate, which is a good one-line motivation for your setting. Also Colini-Baldeschi et al., "Approximately Efficient Two-Sided Combinatorial Auctions", https://arxiv.org/abs/1611.05342 (title seen in an arXiv listing only).
- **VCG with non-convex costs (economies of scale).** Karaca, Sessa, Walton, Kamgarpour, "Designing Coalition-Proof Reverse Auctions over Continuous Goods", IEEE TAC 2019, https://arxiv.org/abs/1711.06774 (**ABS**: under VCG, coalition-proof outcomes need convex bids and polymatroid constraints); Karaca, Kamgarpour, "Core-Selecting Mechanisms in Electricity Markets", IEEE Transactions on Smart Grid 2020, https://arxiv.org/abs/1811.09646 (**ABS**: core-selecting rules exist with non-convex costs, are budget balanced, and only approximate truthfulness). Closest theory literature on VCG where suppliers have non-convex cost; from electricity markets, not compute.
- **Volume-discount procurement auctions.** A TUM paper by Bichler and co-authors on compact bid languages and core pricing (2014) and Goeree and Lien on core-selecting auctions appeared only as **SNIP**. Davenport and Kalagnanam (2002) on volume-discount procurement: **MEM**.
- **Not found:** a paper that states the buyer-side VCG deficit specifically for supplier quantity discounts in a compute exchange. I cannot say it does not exist; the searchable part of the literature from here was arXiv only.

---

## D. Fit with JAAMAS and AAMAS

- I could **not** search the AAMAS proceedings, the JAAMAS table of contents, dblp or the ACM library. What follows is from search snippets and arXiv comment fields only.
- **No JAAMAS article on LLM agents in auctions or mechanisms was found.** This is an absence in a weak search, not evidence of a gap. A snippet of the journal's scope lists automated negotiation, computational game theory and computational social choice, which covers the paper.
- AAMAS 2025 extended abstracts on LLM agents, **SNIP** only (ifaamas.org PDFs p2771, p2786, p2693, p2777): Vallinder and Hughes on cultural evolution of cooperation among LLM agents; Willis, Du, Leibo on whether systems of LLM agents cooperate; Nguyen et al. on social dilemmas; Vidler and Walsh on LLM-simulated clients in bond markets. None is about auctions or payment rules.
- AAMAS lineage for the theory side: Cavallo's redistribution paper is AAMAS 2006 (**SNIP**); Wellman's market-oriented programming paper holds the IFAAMAS Influential Paper Award (**SNIP**). These are the two anchors that tie the manuscript to the community.
- An arXiv search for papers whose comments mention AAMAS or JAAMAS and whose abstract concerns LLMs and auctions returned nothing relevant.
- Where the closest work actually appears: EC (A6), NeurIPS (A7, B4), ICML (A12, B5), WWW (A13), WINE (B5), IEEE communications venues (A5), and arXiv preprints from the Harvard group (A1, A2). An agents-venue paper that joins the mechanism theory with a behavioural LLM experiment would be the first of its kind that I could find, with the caveat above.

---

## Closing 1: closest works to the behavioural result, and what remains new

1. **Shah et al. (A1).** Single-item first- vs second-price, five models, no learning over 15 rounds. Non-reasoning models are not truthful in second-price; the reasoning model is.
2. **Zhu, Shah, Parkes (A2).** Frontier models are near-truthful in sealed second-price; weaker models shade under every rule.
3. **Mehta (A3).** 100 % truthful in a Vickrey auction in standard wording, less when the wording is disguised.
4. **Fish, Gonczarowski, Shorrer (A6).** Shading in repeated first-price auctions with feedback, strongly prompt-dependent.
5. **Gemp et al. (B3)** and **Harris et al. (B1)** for the market itself: VCG for inference capacity and the subsidy problem of second-price rules among LLM workers, both without LLMs choosing their own bids.

**Not new:** that capable LLMs bid truthfully under a second-price rule stated in words; that they shade under first-price; that weaker models deviate more; that pivot minimises the deficit among efficient, DSIC, IR rules (Krishna–Perry family).

**What I did not find elsewhere, and so appears to remain new:**
- a two-sided exchange (supplier bids with quantity discounts, buyer orders with worth and waiting cost) rather than a single-item auction;
- the within-design contrast of pivot against pay-as-bid with a truthfulness count and an *efficiency* loss tied to model strength (A1 explicitly declines efficiency claims; A8 has losses but no market);
- the deficit-sharing arm: LLM agents leave truthful reporting under a budget-balancing variant and do not gain from it (Parkes et al. give the theory; A7 gives the opposite case of unexploited profitable deviations);
- stability of truthful reporting under pivot across repeated rounds with feedback in a multi-unit setting (A1 found no drift for single-item; A5 has repetition but no truthfulness measure).

**Two points where existing work cuts against a strong reading:** A1 and A2 show that truthfulness under second-price is model- and wording-dependent, so 664 of 666 should be presented as a property of these three models and this wording; A3 suggests a recall-versus-derivation control.

## Closing 2: baselines reviewers would expect

Verification status is given per item; most are **MEM** because the sources were unreachable.

- **Central optimum with true values** (upper bound) and **random or first-come-first-served allocation** (lower bound). Standard; no citation needed.
- **Posted prices or fixed priority tiers**, which is what providers do today (B1 uses this as its foil; B2 analyses the menu version). FT/ABS.
- **Competitive-equilibrium or tâtonnement pricing** in the sense of market-oriented programming (Wellman 1993, ABS). With quantity discounts a linear-price equilibrium may not exist, which is itself worth one sentence.
- **Contract net** (Smith 1980, MEM) or its marginal-cost variant (Sandholm 1993, MEM): announce, bid, award without a payment rule that secures incentives.
- **Sequential single-item auctions and consensus-based bundle allocation** from multi-robot task allocation (Dias et al. 2006; Choi, Brunet, How 2009; both MEM).
- **Non-market coordination among LLM agents:** a central orchestrator or router that assigns work (the ReAct-style baseline in B3, FT; the routers in B5, ABS) and free negotiation in natural language between buyer agents.
- **Other payment rules on the same allocation:** uniform or clearing price, a trade-reduction rule that is truthful and budget balanced but inefficient (McAfee 1992, SNIP; MUDA, ABS), and a core-selecting rule (Karaca and Kamgarpour, ABS). The first two answer "why not give up a little efficiency instead of running a deficit?".
- **Non-LLM bidders in the same market:** a best-response or equilibrium bidder and a simple learner (Q-learning as in Banchio and Skrzypacz, ABS; bandit learners as in B3 and A5), so the LLM behaviour is placed between theory and simple learning.
- **Human benchmark from the experimental literature:** overbidding in second-price and shading in first-price auctions (Kagel and Levin, MEM; A1 reconstructs such benchmarks, FT). I did not search this literature separately.

## Closing 3: what I could not verify

- Anything on Springer, ACM, ScienceDirect, INFORMS, IJCAI, IFAAMAS, NeurIPS, ICLR, dblp, Semantic Scholar, OpenReview, SSRN, NBER, RePEc and author pages: not reachable. Hence no check of JAAMAS or AAMAS contents (section D is snippets only), and all classic sources in B6 and C are SNIP or MEM.
- Parkes, Kalagnanam, Eso 2001: not opened; the properties of the Threshold rule are from memory; page range differs between sources.
- Krishna and Perry: only a snippet of the 1998 working paper; published version and exact assumptions unchecked. Green–Laffont, Holmström, Myerson–Satterthwaite, Smith, Sandholm, Dias, Kagel–Levin: from memory.
- Kesari and Kesari (NeurIPS 2026) and the two ICLR 2026 listings: snippet only, no preprint located.
- The earlier title of A1 and Horton's single authorship of v1 of A10: from search results, not from the arXiv version history.
- Venue claims taken from arXiv comment fields (EC 2026, NeurIPS 2026, ICML 2026, WWW 2024, WINE 2025, EMNLP 2026, IEEE TVT, WCNC, IECON) were not checked against proceedings.
- The submission date of arXiv 2612.04366 (page says October 2026, identifier says December 2026).
- All numbers marked FT were extracted by the fetch tool from arXiv HTML, not read by eye in the PDF; in A1 the extraction itself was uncertain about some table cells. Unread parts: A1 limitations section; last 6 500 characters of A2; last 20 000 of A3; last 41 000 of A6; last 35 000 of B1; last 5 000 of B3.
- STEER and its size effect: abstract plus snippet; the "40B parameters" figure is snippet only.
- Whether a paper exists on the buyer-side VCG deficit under supplier volume discounts for compute: not found, search too narrow to conclude.
- Withdrawn paper A4 is listed for completeness and must not be cited as evidence.
