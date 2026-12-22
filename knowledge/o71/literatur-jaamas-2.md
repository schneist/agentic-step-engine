---
type: source-review
title: "Literatur für JAAMAS, zweite Suche: Klassiker, Tagungsbände AAMAS und IJCAI, OpenAlex, Autorenhinweise"
status: draft
updated: 2026-12-08
topic: O#71
---

Bericht eines Helfers dieser Sitzung vom 8.12. (Bash und curl über Crossref, OpenAlex, arXiv-API, ifaamas.org; dblp mit Bot-Abwehr nicht genutzt; ijcai.org, Springer und ScienceDirect nicht erreichbar). Kennzeichnung je Eintrag: META nur Metadaten, ABS Zusammenfassung gelesen, FT Volltext, NOT FOUND. Kein Klassiker im Volltext gelesen.

**Selbst nachgeprüft (8.12.):** arXiv 2608.23867 „Markets, Not Planners“ besteht, die Zusammenfassung sagt, ein zentraler LLM-Zuteiler sei leicht zu manipulieren, und führt eine VCG-artige Zahlung ein (arXiv-API); Krishna und Perry „Efficient Mechanism Design“ hat bei OpenAlex nur den SSRN-Eintrag von 1997 ohne Zusammenfassung (die im Bericht zitierte Zusammenfassung stammt nicht von OpenAlex und ist von mir nicht nachgelesen); Levitan und Shubik „Price Duopoly and Capacity Constraints“, International Economic Review 1972, DOI 10.2307/2525908 (Crossref); Osogami u. a. „Learning Efficient Truthful Mechanisms for Trading Networks“, IJCAI 2023, besteht (OpenAlex; die Aussage zur Unmöglichkeit nicht nachgelesen). Alles andere ist ungeprüft wie gekennzeichnet.

# Literature check for the JAAMAS article (two-sided exchange for agent work)

Accessed 2026-12-08 from this container with curl only. Sources: api.crossref.org, api.openalex.org, export.arxiv.org, www.ifaamas.org.
Labels: **META** = bibliographic metadata only; **ABS** = abstract read; **FT** = full text read; **NOT FOUND**.
Where a label says ABS, the abstract came from OpenAlex (`abstract_inverted_index`), Crossref (`abstract`), the arXiv API, or page 1 of the IFAAMAS PDF. Quotes are verbatim from those sources.
Page ranges: Crossref and OpenAlex often give only the first page for JSTOR-era articles. In that case only the first page is given below, and the end page is **not verified**.

Access limits that affect the whole report:
- **link.springer.com** and every www.springer.com page tried redirect to `idp.springer.com`. The proxy refuses that host (HTTP 403). As a result, no Springer abstract and none of the JAAMAS guidelines could be read.
- **www.ijcai.org** returns 301 to `ijcai.org`, which the proxy refuses. The IJCAI proceedings were therefore listed through Crossref (DOI prefix 10.24963) and OpenAlex instead.
- **www.sciencedirect.com** answered with a captcha ("Are you a robot"), recorded as not accessible. No attempt was made to get around it.
- dblp was not used, as instructed.

---

## 1. Classics at the source

| # | Reference (verified fields) | DOI | Label | Statement check |
|---|---|---|---|---|
| 1 | Myerson, R. B., Satterthwaite, M. A. (1983). Efficient mechanisms for bilateral trading. *Journal of Economic Theory* 29(2), 265–281. | 10.1016/0022-0531(83)90048-0 | **META** | **Not verified at the source.** No abstract in Crossref or OpenAlex, and ScienceDirect showed a captcha. Secondary support (ABS): Babaioff & Walsh (EC'03) write "with twosided negotiation it is impossible to simultaneously achieve perfect efficiency, budget balance, and individual rationality with incentive compatibility" (#8). Parkes et al. (2001) write "it is well-known that it is impossible for an exchange, with multiple buyers and sellers, to be efficient and budget-balanced" (#10). Archbold et al. (AAMAS'23, Sec. 2) study "how much subsidy, if any, is needed to guarantee NOM, efficiency, and individual rationality" in bilateral trade. |
| 2 | Krishna, V., Perry, M. *Efficient Mechanism Design*. Working paper. The SSRN record is dated **1997** (Crossref "posted" 1997). | 10.2139/ssrn.64934 | **ABS** | The abstract supports the claim: "a generalization of the well-known Vickrey-Clarke-Groves mechanism maximizes the planner's 'revenue' among all efficient mechanisms ... We also illustrate how the main result may be used to analyze the possibility of allocating both private and public goods efficiently when budget balance considerations are important." Caveats: (a) The abstract does not say whether incentive compatibility is Bayesian or dominant-strategy, and it does not state the participation (IR) notion. The full text could not be read. (b) **No published journal version was found** in Crossref or OpenAlex. The "1998" date was not verified. (c) A related textbook source exists: Krishna, *Auction Theory*, chapter "Mechanism Design" (Academic Press, 2nd ed. 2010, pp. 61–83, DOI 10.1016/b978-0-12-374507-1.00026-1; 1st ed. 2003, pp. 61–82). That is **META** only, and its content was not checked. (d) A newer generalisation, Prasad, Balcan & Sandholm (2025), arXiv 2505.13687 (**ABS**, preprint), derives "the revenue-optimal efficient (welfare-maximizing) mechanism" for general type spaces and notes that "Prior work has only dealt with connected type spaces". |
| 2b | Williams, S. R. (1999). A characterization of efficient, Bayesian incentive compatible mechanisms. *Economic Theory* 14(1), 155–180. (Added as a possible second source for the same claim.) | 10.1007/s001990050286 | **META** | Content not verified. |
| 3 | Green, J., Laffont, J.-J. (1977). Characterization of satisfactory mechanisms for the revelation of preferences for public goods. *Econometrica* 45(2), 427–(end not verified). | 10.2307/1911219 | **ABS** | Supports the claim: "Social decision mechanisms that admit dominant strategies and result in Pareto optima are characterized by the class of mechanisms proposed by Groves." |
| 4 | Holmström, B. (1979). Groves' scheme on restricted domains. *Econometrica* 47(5), 1137–(end not verified). | 10.2307/1911954 | **ABS** | Supports the claim, including the domain condition: "Groves' scheme is unique on restricted domains which are smoothly connected, in particular convex domains ... uniqueness may be lost if the domain is not smoothly connected." |
| 5 | Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. *Journal of Finance* 16(1), 8–37. | 10.1111/j.1540-6261.1961.tb02789.x | **META** | Bibliographic data only, as requested. |
| 6 | Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. | 10.1007/bf01726210 | **META** | Bibliographic data only. |
| 7 | Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617–(end not verified). | 10.2307/1914085 | **ABS** | Bibliographic data only (the abstract was also read). |
| 8 | McAfee, R. P. (1992). A dominant strategy double auction. *Journal of Economic Theory* 56(2), 434–450. | 10.1016/0022-0531(92)90091-u | **META** | No abstract was reachable. Secondary support from the MUDA abstract (ABS): "McAfee (1992) presented a truthful mechanism for double auctions, attaining asymptotically-optimal gain-from-trade without any prior information on the valuations of the traders ... single-parametric agents". The **trade-reduction mechanism itself is not verified** from the source. |
| 9 | Babaioff, M., Walsh, W. E. (2005). Incentive-compatible, budget-balanced, yet highly efficient auctions for supply chain formation. *Decision Support Systems* 39(1), 123–149. Crossref issue date 2005-03; OpenAlex gives 2004, probably the online date. | 10.1016/j.dss.2004.08.008 | **META** (journal) | The conference version, Babaioff & Walsh, *Proc. 4th ACM EC* (2003), pp. 64–75, DOI 10.1145/779928.779937, is **ABS**. The abstract says the auctions "explicitly discard profitable trades, thus giving up perfect efficiency to maintain budget balance and individual rationality" and use "a novel payment rule analogous to Vickrey-Clarke-Groves payments". A later chapter, "Incentive Compatible Supply Chain Auctions" (2006, Studies in Computational Intelligence, pp. 315–350, DOI 10.1007/978-3-540-33876-5_12), is **META**. |
| 10 | Segal-Halevi, E., Hassidim, A., Aumann, Y. (2018). MUDA: A truthful multi-unit double-auction mechanism. *Proc. AAAI* 32(1). | 10.1609/aaai.v32i1.11450 | **ABS** | "prior-free, ex-post individually-rational, dominant-strategy truthful and strongly-budget-balanced. Its gain-from-trade approaches the optimum when the market size is sufficiently large." The same authors also have: SBBA (SAGT 2016, LNCS, pp. 260–272, DOI 10.1007/978-3-662-53354-3_21, **META**) and "Double Auctions in Markets for Multiple Kinds of Goods" (IJCAI 2018, pp. 489–497, DOI 10.24963/ijcai.2018/68, **META**). |
| 11 | Parkes, D. C., Kalagnanam, J., Eso, M. (2001). Achieving budget-balance with Vickrey-based payment schemes in exchanges. | none (OpenAlex W2124778735; Harvard DASH) | **ABS** | "it is well-known that it is impossible for an exchange, with multiple buyers and sellers, to be efficient and budget-balanced ... A market-maker in an efficient exchange must make more payments than it collects. We enforce budget-balance as a hard constraint, and explore payment rules to distribute surplus ... to minimize distance to Vickrey payments ... a simple Threshold scheme". **The venue (IJCAI 2001) and page numbers are not verified.** OpenAlex lists only DASH and CiteSeerX, and ijcai.org was not reachable. |
| 12 | Cavallo, R. (2006). Optimal decision-making with minimal waste: strategyproof redistribution of VCG payments. *Proc. AAMAS 2006*, pp. 882–889. | 10.1145/1160633.1160790 | **ABS** | "strategyproof, ex post individual rational, no-deficit, and leads to an efficient outcome; we prove that among all mechanisms with these qualities and an anonymity property it is optimally balanced". Related: Guo & Conitzer (2009), *GEB* 67(1), 69–98, DOI 10.1016/j.geb.2008.06.007 (**META**); Guo (2021), JAAMAS 35(2), art. 40, DOI 10.1007/s10458-021-09526-6 (**META**). |
| 13 | Smith, R. G. (1980). The contract net protocol: high-level communication and control in a distributed problem solver. *IEEE Trans. Computers* C-29(12), 1104–1113. | 10.1109/tc.1980.1675516 | **ABS** | "Task distribution is affected by a negotiation process, a discussion carried on between nodes with tasks to be executed and nodes that may be able to execute those tasks." |
| 14 | Sandholm, T. (1993). An implementation of the contract net protocol based on marginal cost calculations. *Proc. AAAI-93*, pp. 256–262 (OpenAlex). | none | **ABS** | "formalization of the bidding and awarding decision process ... based on marginal cost calculations ... TRACONET ... vehicle routing". |
| 15 | Wellman, M. P. (1993). A market-oriented programming environment and its application to distributed multicommodity flow problems. *JAIR* 1, 1–23. | 10.1613/jair.2 | **ABS** | "we derive the activities and resource allocations for a set of computational agents by computing the competitive equilibrium of an artificial economy. WALRAS ..." The open PDF is on jair.org, which was not tried because it is not on the list of reachable hosts. |
| 16 | Maskin, E., Tirole, J. (1988). A theory of dynamic oligopoly, II: Price competition, kinked demand curves, and Edgeworth cycles. *Econometrica* 56(3), 571–(end not verified). | 10.2307/1911701 | **ABS** | "game theoretic foundations for the classic kinked demand curve equilibrium and Edgeworth cycle ... firms take turns choosing prices ... There are multiple MPE's, consisting of both kinked demand curve equilibria and Edgeworth cycles." **Caution:** in this model the cycle comes from alternating price moves. Capacity appears only as a possible extension: "how the model can be enriched to provide explanations for excess capacity". For cycles *caused by capacity constraints*, cite Edgeworth and Levitan–Shubik (next two rows). |
| 17 | Edgeworth, F. Y. "The pure theory of monopoly" (1897). Citable reprint: *The Foundations of Price Theory*, Vol. 3, Routledge 2024, pp. 271–304. | 10.4324/9781003547976-9 | **META** | The original *Papers Relating to Political Economy* (Macmillan, 1925, 3 vols.) exists according to 1925 reviews (Economica DOI 10.2307/2547849; QJE DOI 10.2307/1885820; JRSS DOI 10.2307/2341555). **Which volume and which pages hold "The pure theory of monopoly" were not verified.** |
| 17b | Levitan, R., Shubik, M. (1972). Price duopoly and capacity constraints. *International Economic Review* 13(1), 111–(end not verified). | 10.2307/2525908 | **ABS** | "firms compete with price as the strategic variable and ... are limited by capacity constraints ... Such a market, as Edgeworth showed, does not in general have an equilibrium. ... equilibrium in mixed strategies." This is the most direct checked support for "capacity-constrained price competition has no pure equilibrium (Edgeworth)". Also found: Kreps & Scheinkman (1983), *Bell J. Econ.* 14(2), 326–, DOI 10.2307/3003636 (**META**). |
| 18 | Dolan, R. J. (1978). Incentive mechanisms for priority queuing problems. *Bell Journal of Economics* 9(2), 421–(end not verified). | 10.2307/3003591 | **ABS** | "setting the priority price for service equal to the marginal delay cost imposed on others structures a situation such that a user maximizes his individual welfare revealing his true delay cost." This is a direct antecedent of payment for displacement with waiting costs. |
| 19 | Suijs, J. (1996). On incentive compatibility and budget balancedness in public decision making. *Economic Design* 2(1), 193–209. OpenAlex names the journal *Review of Economic Design*. | 10.1007/bf02499133 | **META** | The abstract was not reachable (Springer blocked; the open-access copy is on a Tilburg repository host outside the allowed list). The sequencing content is **not verified**. |
| 20 | Mitra, M. (2002). Achieving the first best in sequencing problems. *Review of Economic Design* 7(1), 75–91. | 10.1007/s100580200071 | **META** | Abstract not reachable (open-access copy on econstor.eu, not in the allowed list). Content **not verified**. |

---

## 2. Proceedings (AAMAS 2023–2026, IJCAI 2023–2025)

**Coverage.** The tables of contents (`forms/contents.htm`) were read for AAMAS 2023, 2024, 2025 and **2026** (online). They contain 528, 460, 479 and 641 parsed paper entries respectively. Titles were filtered by keyword, and the abstract of each listed paper was read from page 1 of its IFAAMAS PDF, or from OpenAlex where marked.

IJCAI could not be reached directly. Instead, all Crossref DOIs with prefix 10.24963 for 2023–2025 were listed: 3,419 IJCAI DOIs (847 for 2023, 1,281 for 2024, 1,282 for 2025). Titles were filtered, and abstracts were taken from OpenAlex.

**Metadata anomaly:** several IJCAI DOIs exist under both 2024/NNNN and 2025/NNNN with the same title and pages, for example 1210, 1184, 1115 and 1175. OpenAlex points the open PDF of 1210 to `ijcai.org/proceedings/2025/1210.pdf`. The 2025 DOI is therefore probably the correct one, but this is **not verified**.

**Overall finding:** no AAMAS or IJCAI paper from 2023–2026 was found that studies LLM agents reporting into a VCG/pivot mechanism versus pay-as-bid, or a two-sided exchange with quantity discounts. The closest related work is listed below and in the OpenAlex sweep in Section 3.

### 2a. LLM or language-model agents in auctions, markets, mechanism design or negotiation

1. **Kempinski, Gemp, Larson, Lanctot, Bachrach, Kachman.** Game of Thoughts: Iterative Reasoning in Game-Theoretic Domains with Large Language Models. AAMAS 2025. https://www.ifaamas.org/Proceedings/aamas2025/pdfs/p1088.pdf **ABS**. The abstract says "naively allowing LLMs to select actions in games can lead to sub-optimal and easily exploitable strategies". The authors propose self-play refinement and test it in "several prominent resource allocation and auction settings". Relation: LLM bidding behaviour. In contrast, our article reports truthful reports under pivot without any such scaffolding.
2. **Danassis, Goel.** Can Vibe Coding Beat Graduate CS Students? An LLM vs. Human Coding Tournament on Market-driven Strategic Planning. AAMAS 2026, DOI 10.65109/seot8410 (OpenAlex). https://www.ifaamas.org/Proceedings/aamas2026/pdfs/SEOT8410.pdf **ABS**. This is a benchmark that "couples competitive auctions with capacity-constrained routing". The abstract reports "the majority of LLM-coded agents (33 out of 40) are beaten by very simple baselines". Relation: LLMs in auctions with capacity; there the LLMs write code rather than bid directly.
3. **Vidler, Walsh.** Shifting Power: Leveraging LLMs to Simulate Human Aversion in ABMs of Bilateral Financial Exchanges, A bond market study. AAMAS 2025. .../aamas2025/pdfs/p2777.pdf **ABS**. LLM-augmented agent-based model of bilateral markets. The abstract says "even slight trade aversion encoded within the LLM leads to a complete cessation of trading activity". Relation: LLM traders in a bilateral market.
4. **Chen, Shi, Yang, Fang, Du.** Hierarchical Multi-Agent Framework for Dynamic Macroeconomic Modelling Using Large Language Models. AAMAS 2025. .../aamas2025/pdfs/p2460.pdf **ABS**. Uses "LLM economic agents and an LLM planner capable of formulating policies". Relation: an LLM acting as a central planner, comparable to our central-planner baseline.
5. **Jiang et al.** LLM-based Agents in Supply Chain Games: The Role of Incomplete Information and Model Heterogeneity. AAMAS 2026. .../aamas2026/pdfs/UYIA3362.pdf **ABS**. "partial information sharing can generate system level benefits comparable to those achieved under full transparency". The abstract also reports model-dependent stability. Relation: heterogeneous LLMs as strategic firms.
6. **Luo, Schoepflin, Wang.** Algorithmic Collusion at Test Time: A Meta-game Design and Evaluation. AAMAS 2026, DOI 10.65109/svwg7670. **ABS** (via OpenAlex). Evaluates "reinforcement-learning, UCB, and LLM-based strategies in repeated pricing games". Relation: supplier-side price dynamics with LLMs, compare our Edgeworth-cycle argument.
7. **Krishna, South.** Beyond Vibe Decision Theory: Asymmetric Manipulation Vulnerabilities in LLM Multi-Agent Coordination. AAMAS 2026, DOI 10.65109/cslo7280. **ABS** (via OpenAlex; the PDF is image-only). Framing and advice shift LLM play "by up to 52 percentage points" in Public Goods games. Relation: sensitivity of LLM reports to prompt framing, a threat to validity for our buyer experiments.
8. **Sudhir, Tran-Thanh.** Market-based Architectures in RL and Beyond. AAMAS 2025. .../aamas2025/pdfs/p2880.pdf **ABS**. Argues for "market-based agents" and lists "novel ways that market algorithms may be applied in conjunction with Large Language Models". Relation: markets as an architecture for coordinating agents (position-level).
9. **Dütting, Mirrokni, Paes Leme, Xu, Zuo.** Mechanism Design for Large Language Models (Extended Abstract). IJCAI, DOI 10.24963/ijcai.2025/1210 (duplicate record 2024/1210; see the anomaly above), pp. 10885–10890. **ABS**. A "token-by-token" auction in which "LLM agents influence content creation through single dimensional bids". Here the LLM is the object being auctioned; it does not bid. According to the arXiv comment the original is a WWW'24 Best Paper (arXiv 2310.10826, **META**).
10. **Sun, Wu, Cheng, Chu.** Game Theory Meets Large Language Models: A Systematic Survey. IJCAI, DOI 10.24963/ijcai.2024/1184 (also 2025/1184). **ABS**. Survey of game-based benchmarks for LLMs. Relation: positioning.

### 2b. Auctions and markets for compute, services or task allocation; scheduling with payments

11. **Anandanarayanan, Nath, Misra.** Truthful and Welfare-maximizing Resource Scheduling with Application to Electric Vehicles. AAMAS 2025. .../aamas2025/pdfs/p124.pdf **ABS**. Valuations depend on "contiguous time slots at a given outlet". Welfare maximisation is NP-hard for monotone valuations, but "for single-minded valuations ... in P. This allows us to use standard mechanisms like VCG". Relation: very close to our "places with sequential stages plus VCG".
12. **Farhadi, Chli, Jennings.** Budget-Feasible Mechanism Design for Cost-Benefit Optimization in Gradual Service Procurement. AAMAS 2023. .../aamas2023/pdfs/p2706.pdf **ABS**. "a software agent procures multiple services from self-interested providers with private costs ... truthful budget-feasible procurement mechanisms". Relation: the procurement (supplier) side of agent work.
13. **Zhao, Zhang, Liu, Khoussainov.** Equity by Design in Task Allocation: Reverse Auctions with Group and Individual Fairness. AAMAS 2026. .../aamas2026/pdfs/CCDY4126.pdf **ABS**. "GIFTA ... truthful in expectation, individually rational, budget-feasible". Relation: reverse-auction task allocation.
14. **Georgara, Deshmukh, Ramchurn.** GreenLine: A Delay-tolerant Mechanism Design for Grid Capacity Allocation. AAMAS 2026. .../aamas2026/pdfs/NORV5629.pdf **ABS**. An auction for capacity allocation that addresses "installation delays" and studies "incentive compatibility, individual rationality and economical efficiency". Relation: capacity plus delay in mechanism design.
15. **Buermann, Gerding, Marchioni, Rastegari.** The Maritime Shipping Competition (MSC) 2025. AAMAS 2026. .../aamas2026/pdfs/YCVT1762.pdf **ABS**. Agents bid "for cargoes in sequential reverse auctions and scheduling transportation under uncertainty". Relation: a bidding-plus-scheduling benchmark.
16. **Lee, Bullinger, Abate, Wooldridge.** Fair Coordination in Strategic Scheduling. AAMAS 2026. .../aamas2026/pdfs/BOCM2167.pdf **ABS**. Strategic jobs on identical machines, with credibility (Nash), equality and envy-freeness. There are no payments. Relation: the strategic machine-scheduling side.
17. **Zhang, Zhang, Zhao.** Task Allocation on Networks with Execution Uncertainty (Extended Abstract). IJCAI 2023, DOI 10.24963/ijcai.2023/729. **ABS**. Dominant-strategy truthful task allocation.

### 2c. Exchanges, budget balance, VCG deficit or redistribution

18. **Osogami, Wasserkrug, Shamash.** Learning Efficient Truthful Mechanisms for Trading Networks. IJCAI 2023, DOI 10.24963/ijcai.2023/319. **ABS**. "Unlike combinatorial auctions, there may not exist mechanisms that simultaneously satisfy these properties [efficiency, WBB, IR] ex post for trading networks". WBB and IR are relaxed to ex ante and interim. Relation: our supplier-side impossibility and the deficit of pivot in multi-sided settings.
19. **Archbold, de Keijzer, Ventre.** Non-Obvious Manipulability for Single-Parameter Agents and Bilateral Trade. AAMAS 2023. .../aamas2023/pdfs/p2107.pdf **ABS**. "how much subsidy, if any, is needed to guarantee NOM, efficiency, and individual rationality ... no finite subsidy suffices if agents look only at best-case extremes". Relation: relaxing Myerson–Satterthwaite with weaker incentive notions.
20. **Damle, Padala, Gujar.** Designing Redistribution Mechanisms for Reducing Transaction Fees in Blockchains. AAMAS 2024. .../aamas2024/pdfs/p416.pdf **ABS**. "redistributing VCG payments ... as rebates"; impossibility when the miner is strategic. Relation: the deficit-sharing and redistribution variant.
21. **Gu, Zhang, Zhao, Zhao.** A Redistribution Framework for Diffusion Auctions. AAMAS 2023. .../aamas2023/pdfs/p1370.pdf **ABS**. Redistributes revenue "without affecting the truthfulness". Relation: Cavallo-style redistribution.
22. **Manvi, Chandlekar, Subramanian.** Optimizing Prosumer Policies in Periodic Double Auctions Inspired by Equilibrium Analysis. IJCAI 2024, DOI 10.24963/ijcai.2024/325. **ABS**. Bidding policies in PowerTAC periodic double auctions. Relation: strategic bidding in double auctions (peripheral).

---

## 3. OpenAlex sweep 2025–2026

Queries (OpenAlex, `publication_year:2025-2026`):
- (a) `title_and_abstract.search` = ("large language model(s)" OR LLM(s)) AND (auction(s) OR "mechanism design" OR VCG OR "double auction" OR "incentive compatible" OR strategyproof): 180 articles or conference papers and 178 preprints.
- (b) the same LLM terms AND (negotiation OR bargaining OR collusion OR "economic agents" OR …): 584 and 475 hits.
- (c) the EC source (S4363608973) with LLM or AI-agent terms.

Results were filtered by title. Venue data comes from OpenAlex `locations`; "accepted to X" from an arXiv comment is marked as such and is **not verified** in the proceedings. Some Zenodo records in the results contained irrelevant or odd text and were ignored. EC'26 papers do not yet appear under the EC source in OpenAlex.

### 3a. Peer-reviewed venues (OpenAlex venue given)

| Year | Title | Authors | Venue | DOI | Label | Relation |
|---|---|---|---|---|---|---|
| 2026 | Cost-Effective Communication: An Auction-based Method for Language Agent Interaction | Fan, Zhang, Cai et al. | AAAI 40(35), 29412–29420 | 10.1609/aaai.v40i35.40182 | ABS | Agents "bid for the opportunity to speak", with communication treated as a scarce resource. |
| 2026 | Agora: Enhancing LLM Agent Reasoning Via Auction-Based Task Allocation | Zhou, Leonardis, Feng | Findings of EMNLP 2026, 26189–26201 | 10.18653/2026.findings-emnlp.1237 | ABS | A "confidence-calibrated auction" allocates reasoning steps to expert models and tools. |
| 2026 | Internet of Agentic AI: Incentive-Compatible Distributed Teaming and Workflow | Yang, Zhu | WiOpt 2026, 1–8 | 10.23919/wiopt71098.2026.11568240 | ABS | An "incentive-compatible workflow-coalition feasibility framework". Closest in spirit to workflows of agent stages. |
| 2026 | Market-Bench: Benchmarking LLMs on Economic and Trade Competition | Zheng, Duan, Zhang et al. | ACL 2026 (long) | 10.18653/v1/2026.acl-long.1853 | META | Benchmark. |
| 2026 | Position Auctions in AI-Generated Content | Balseiro, Bhawalkar, Deng et al. | WWW 2026 | 10.1145/3774904.3792472 | META | LLM advertising. |
| 2026 | Truthful Reverse Auctions for Adaptive Selection via Contextual Multi-Armed Bandits | Patra, Damle, Padala, Gujar | AAMAS 2026 | 10.65109/mbrq7564 | META | Truthful reverse auction (not LLM-specific). |
| 2026 | Algorithmic Collusion at Test Time | Luo, Schoepflin, Wang | AAMAS 2026 | 10.65109/svwg7670 | ABS | See Section 2, item 6. |
| 2026 | Can Vibe Coding Beat Graduate CS Students? | Danassis, Goel | AAMAS 2026 | 10.65109/seot8410 | ABS | See Section 2, item 2. |
| 2026 | Incentivizing and Orchestrating Cloud-Edge LLM Speculative Decoding via Auctions | Ji, Jiao, Tang et al. | IEEE ICDCS 2026 | 10.1109/2575-8411.2026.00047 | META | Auctions for LLM compute. |
| 2026 | Discovering Differences in Strategic Behavior Between Humans and LLMs | Wang, Kasenberg, Stachenfeld et al. | ICML 2026 (OpenAlex) | 10.48550/arxiv.2602.10324 | META | LLM vs. human strategy. |
| 2025 | Truthful Aggregation of LLMs with an Application to Online Advertising | Soumalias, Curry, Seuken | NeurIPS 2025 | 10.52202/085713-4862 | META | Truthful mechanism over LLM outputs. |
| 2025 | Mechanism Design for LLM Fine-tuning with Multiple Reward Models | Sun, Chen, Wang et al. | NeurIPS 2025 | 10.52202/085713-5338 | META | Mechanism design applied to LLM training. |
| 2025 | The Economics of Large Language Models: Token Allocation, Fine-Tuning, and Optimal Pricing | Bergemann, Bonatti, Smolin | ACM EC 2025 | 10.1145/3736252.3742625 | META | Pricing of LLM compute. |
| 2025 | FishBargain: An LLM-Empowered Bargaining Agent for Online Fleamarket Platform Sellers | Kong, Yan, Chen et al. | WWW 2025 (companion) | 10.1145/3701716.3715176 | META | LLM bargaining. |
| 2025 | Talking terms: Agent information in LLM supply chain bargaining | Kirshner, Pan, Wu et al. | *Decision Sciences* | 10.1111/deci.70010 | META | LLM supply-chain bargaining. |
| 2025 | Too Much Information? Investigating Information Disclosure in Auction Systems with LLM Simulations | Yin | CHI EA 2025 | 10.1145/3706599.3720022 | META | LLM bidders in auctions. |
| 2025 | LaMP-Val: LLMs Empower Personalized Valuation in Auction | Sun, Zhang, Jiang et al. | Findings of EMNLP 2025 | 10.18653/v1/2025.findings-emnlp.31 | META | LLM valuation in auctions. |
| 2025 | Strategizing with AI: Insights from a beauty contest experiment | Alekseenko, Dagaev, Paklina et al. | *J. Econ. Behav. & Org.* | 10.1016/j.jebo.2025.107330 | META | LLM strategic behaviour. |
| 2025 | Mechanism Design for Large Language Models (Ext. Abstract) | Dütting et al. | IJCAI 2025 | 10.24963/ijcai.2025/1210 | ABS | See Section 2, item 9. |
| 2026 | Mechanism design meets large language models: Foundations and frontiers | Chen, Zhu, Li et al. | *Statistical Learning and Data Science* (review) | 10.1016/j.slads.2026.100033 | META | Survey. |
| 2026 | Strategic Bidding in 6G Spectrum Auctions With LLMs | Lotfi, Ghrayeb | IEEE Trans. Veh. Tech. | 10.1109/tvt.2026.3688756 | META | LLM bidders. |

The search found no JAAMAS or *Games and Economic Behavior* paper from 2025–2026 on LLMs in auctions or mechanism design. Related JAAMAS papers on mechanism design were found (META): Chan, Lin, Wang (2026), Strategyproof facility location with prediction, DOI 10.1007/s10458-026-09750-y; Chen, Li (2025), Information elicitation mechanisms for Bayesian auctions, DOI 10.1007/s10458-025-09718-4; Guo (2021), VCG redistribution, DOI 10.1007/s10458-021-09526-6.

### 3b. Preprint-only (arXiv), most relevant first; ABS via arXiv API

| arXiv | Title (authors) | Label | Relation / note |
|---|---|---|---|
| 2608.23867 (Aug 2026, "Working paper") | Markets, Not Planners: Decentralized Orchestration of LLM Agents with Private Information (Liu, Li, Li, Fang, Xu et al.) | ABS | **The closest competitor.** A "repeated labor market in which agents bid on tasks using their private costs", "a VCG-style payment rule". A "single inserted preference nearly doubles a favored agent's task share under a centralized LLM allocator". The paper outperforms "centralized-orchestration" baselines. Contrast: one-sided, a supplier market only; it has no buyer workflows with worth and waiting cost, no quantity discounts and no deficit analysis. |
| 2610.22201 (Oct 2026) | Decentralized LLM Workflows via Sequential Auctions (Gemp, Trivedi, Fisch, Huot, Kaisers et al.) | ABS | Multi-step tasks in a market of self-interested agents. Agents "learn to strategically shade bids" under 1st-price, 2nd-price and "Credit-Conserving Vickrey". Directly relevant to shading versus truthfulness. |
| 2507.09083 (Jul 2025) | LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders (Shah, Zhu, Jiang, Wang, Dayi et al.) | ABS | Tests GPT-4o, **Claude 3.5 Haiku** and Gemini 2.0 Flash: "most models that deviate underbid" in second-price auctions; "The reasoning model bids almost at equilibrium". Directly comparable to our haiku/sonnet/opus results. Not found in OpenAlex with a venue. |
| 2609.40070 (Sep 2026) | Inference Auctions (Harris, Prasad, Trockman, Haghtalab, Jordan) | ABS | Users "bid for faster service", with "prices that incentivize truthful bidding". Compute with delay cost. |
| 2609.40098 (Sep 2026) | Pricing Time, Not Just Tokens: Latency-Aware Mechanism Design for LLM Inference (McDougall, Sankaralingam) | ABS | Buyers with "willingness-to-pay, task volume, and time preference". The arXiv comment says it appears in **EC'26** (not verified in the proceedings). |
| 2404.00806 (2024; v6) | Algorithmic Collusion by Large Language Models (Fish, Gonczarowski, Shorrer) | ABS | LLM pricing agents "reach supracompetitive prices"; "Our results extend to auction settings". The arXiv comment says "Accepted to EC 2026" (not verified). Relevant to supplier-side price dynamics. |
| 2604.23897 (Apr 2026) | MarketBench: Evaluating AI Agents as Market Participants (Fradkin, Krishnan) | ABS | LLMs "are miscalibrated on both success probability and token usage, and auctions built from these self-reports diverge from a full-information allocation". Relevant: an LLM must know its own value and cost before it can report truthfully. |
| 2507.01413 (Jul 2025) | Evaluating LLM Agent Collusion in Double Auctions (Agrawal, Teo, Vazquez et al.) | ABS | LLM sellers in continuous double auctions; "direct seller communication increases collusive tendencies". |
| 2507.03904 (Jul 2025) | Agent Exchange: Shaping the Future of AI Agent Economics (Yang, Wen, Wang, Zhang) | ABS | A vision paper proposing an "auction platform" for agent markets, with no mechanism analysis. |
| 2610.33728 (Oct 2026) | Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation (Zhou, Zhang, Xu, Wu) | ABS | "charges the Clarke pivot externality"; reports that "LLM agents inflate confidence under Top-K incentives". |
| 2505.13687 (May 2025) | Revenue-Optimal Efficient Mechanism Design with General Type Spaces (Prasad, Balcan, Sandholm) | ABS | Generalises the Krishna–Perry line of work (see row 2 in Section 1). |
| 2502.12203 (Feb 2025) | An Interpretable Automated Mechanism Design Framework with LLMs (Liu, Guo, Conitzer) | ABS | LLMs generate mechanisms, a different role from ours. |
| 2507.15815 | LLM Economist (Karten et al.) | META | LLM agents in mechanism-design simulations. |
| 2608.12371 | Multi-Agent Scheduling with LLM-Assisted Contract Net Negotiation for Stream Processing in MEC (Lajili, Brahmi) | META | Contract net combined with LLMs. |

---

## 4. JAAMAS author guidelines

**Not accessible.** All of the following redirected to `https://idp.springer.com/authorize?...`, which the proxy refuses (HTTP 403, "no rule ... allows this host"):

- https://link.springer.com/journal/10458/submission-guidelines
- https://www.springer.com/journal/10458/submission-guidelines
- https://link.springer.com/journal/10458
- https://link.springer.com/journal/10458/aims-and-scope
- Springer's general AI policy page: https://www.springer.com/gp/editorial-policies/artificial-intelligence--ai-/25428500, which redirects to link.springer.com/brands/springer/journal-policies
- The self-archiving and LaTeX pages, which redirect to support.springernature.com and www.springernature.com (both outside the allowed list).

As a result, **none** of the following could be quoted from the guidelines: page or word limit, LaTeX template, arXiv preprint policy, review model, or the statement on LLM use.

Indirect data, not from Springer's guidelines (**META**):
- OpenAlex source S5405189 (JAAMAS, ISSN 1387-2532 / 1573-7454, host "Springer Science+Business Media") reports `is_oa: false`, `is_in_doaj: false`, and `apc_prices`: 3290 USD / 2690 EUR / 2390 GBP. This is OpenAlex's APC figure, probably the Open Choice (hybrid) fee. **Not verified at Springer.**
- OpenAlex `counts_by_year`: 2025 had 39 works, 31 of them open access; 2026 had 53 works, 44 open access.

**This must be checked manually in a browser before submission.**

---

## What could not be verified

- **Myerson–Satterthwaite (1983):** the statement itself was not checked at the source (no abstract; ScienceDirect captcha). Only secondary abstracts support it (Babaioff–Walsh 2003; Parkes et al. 2001).
- **Krishna & Perry:** no journal publication was found; the only record is SSRN, dated 1997, not 1998. The abstract does not state the incentive-compatibility notion (Bayesian or dominant-strategy) or the participation (IR) notion, so its use as "smallest deficit among efficient, DSIC, IR rules" needs the full text. One argument, not checked against the paper: a revenue-maximising result over a weaker incentive constraint still bounds the deficit. Revenue equivalence also requires connected or convex type spaces (compare Holmström; Prasad et al. 2025).
- **McAfee (1992):** the trade-reduction rule was not checked at the source (no abstract).
- **Suijs (1996) and Mitra (2002):** content not verified (abstracts behind Springer; open-access copies on hosts outside the allowed list). Suijs's journal name differs between Crossref ("Economic Design") and OpenAlex ("Review of Economic Design").
- **Parkes, Kalagnanam & Eso (2001):** the venue (IJCAI-01) and pages were not verified.
- **Edgeworth:** the volume and pages of "The pure theory of monopoly" in *Papers Relating to Political Economy* (1925) were not verified.
- **End pages** of the JSTOR-era articles were not in the metadata (Green–Laffont, Holmström, Groves, Maskin–Tirole, Dolan, Levitan–Shubik, Kreps–Scheinkman).
- **IJCAI:** the proceedings web site was not reachable. Crossref contains duplicated 2024/2025 DOIs for the same papers, and which DOI is correct is not verified.
- **AAMAS 2026:** the PDF of CSLO7280 is image-only; its abstract was taken from OpenAlex.
- **"Accepted to EC 2026"** for Fish et al. and McDougall & Sankaralingam comes only from arXiv comments.
- **JAAMAS guidelines:** none of them could be read (see Section 4).
- **No FT label anywhere:** no full text of any classic could be read from the allowed hosts.

## Suggested citations for the article

| Claim in the article | Source(s) | Label |
|---|---|---|
| Pivot/VCG payments (payment for displacement) | Vickrey 1961; Clarke 1971; Groves 1973 | META / META / ABS |
| Every efficient dominant-strategy IC rule is a Groves rule, on smoothly connected or convex domains | Green & Laffont 1977; Holmström 1979 | ABS / ABS |
| Pivot is truthful and IR, and has no deficit with additive prices | Clarke 1971 (META). Cavallo's 2006 abstract (ABS) says only that VCG "require[s] significant transfer payments from agents to the center" and that *his* redistribution mechanism is no-deficit. **No source in the fetched material states the no-deficit property for additive prices**; prove it in the paper. | META / ABS |
| With discounts, efficient exchanges can run a deficit (the market maker pays out more than it collects) | Parkes, Kalagnanam & Eso 2001 | ABS |
| Pivot has the smallest deficit (largest revenue) among efficient, IC, IR rules | Krishna & Perry (SSRN 1997); possibly Williams 1999; Prasad, Balcan & Sandholm 2025 (preprint) | ABS / META / ABS |
| Two strategic sides: efficiency, IC, IR and budget balance cannot all hold | Myerson & Satterthwaite 1983 (META); stated in Babaioff & Walsh 2003/2005 (ABS); Osogami et al. IJCAI 2023 for trading networks (ABS) | META / ABS / ABS |
| Giving up a little efficiency to avoid a deficit (compare pivot at list prices) | McAfee 1992 (META); Babaioff & Walsh 2005 (ABS via EC'03); Segal-Halevi et al. 2018 MUDA (ABS) | META / ABS / ABS |
| Deficit sharing and redistribution variants | Cavallo 2006; Guo & Conitzer 2009; Damle et al. AAMAS 2024 | ABS / META / ABS |
| Edgeworth cycles and no pure equilibrium under capacity-constrained price competition (supplier-side pay-as-bid counterexample) | Edgeworth 1897 (reprint 2024); Levitan & Shubik 1972; Maskin & Tirole 1988 (alternating moves) | META / ABS / ABS |
| Waiting or delay costs with marginal-externality (VCG-type) priority prices | Dolan 1978; Suijs 1996; Mitra 2002 | ABS / META / META |
| Contract-net baseline | Smith 1980; Sandholm 1993 | ABS / ABS |
| Market-oriented programming and computational markets | Wellman 1993 | ABS |
| Scheduling with contiguous slots on outlets plus VCG | Anandanarayanan, Nath, Misra, AAMAS 2025 | ABS |
| LLMs as bidders: behaviour under second-price vs. first-price | Shah et al. 2025 (preprint, includes Claude 3.5 Haiku); Kempinski et al. AAMAS 2025. Not Gemp et al. 2026 (arXiv 2610.22201): there small trained networks bid, not the LLMs (corrected 2026-12-22 after reading the full text) | ABS / ABS |
| LLM agents must know their own costs and values to report truthfully | Fradkin & Krishnan 2026 MarketBench (preprint) | ABS |
| Central LLM planner vs. market | Liu et al. 2026, "Markets, Not Planners" (preprint). Chen et al. AAMAS 2025 is related only loosely: its LLM planner sets macroeconomic policy and does not allocate tasks. | ABS / ABS |
| LLM price dynamics and collusion on the supplier side | Fish, Gonczarowski & Shorrer (arXiv; "Accepted to EC 2026" per comment); Agrawal et al. 2025 (preprint); Luo et al. AAMAS 2026 | ABS / ABS / ABS |
| Compute or inference markets with delay preferences | Harris et al. 2026 "Inference Auctions" (preprint); McDougall & Sankaralingam (EC'26 per arXiv comment) | ABS / ABS |

Review these entries before relying on them in the manuscript. Every label above reflects only what was fetched on 2026-12-08.
