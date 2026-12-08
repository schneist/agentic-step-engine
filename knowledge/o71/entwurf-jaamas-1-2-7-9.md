---
type: draft
title: "Entwurf JAAMAS, Zusammenfassung, Abschnitte 1, 2, 7 bis 9 und Erklärungen (englisch)"
status: draft
updated: 2026-12-08
topic: O#71
---

# Entwurf: Zusammenfassung, Abschnitte 1, 2, 7 bis 9, Erklärungen (8. Dezember)

Zweiter Teil des englischen Textentwurfs nach der [Gliederung](gliederung-jaamas.md); Abschnitte 3 bis 6 in [entwurf-jaamas-3-6.md](entwurf-jaamas-3-6.md). Geschrieben mit Claude Code (Sprachmodell); die Hilfe beim Schreiben ist offenzulegen (Erklärung am Ende). Zahlen aus `agents/README.md` in `schneist/auction` (Zweig `boerse`, d3a3744) und aus [theorie.md](theorie.md). Literatur nach den drei Berichten ([1](literatur-jaamas.md), [2](literatur-jaamas-2.md), [3](literatur-jaamas-3.md)); in Klammern hinter einer Quelle, wie weit sie gelesen ist, wo es nicht der Volltext ist: **ABS** Zusammenfassung, **META** nur bibliografische Daten, **SNIP** nur ein Suchtreffer. Bei arXiv-Quellen ohne Marke hat die Sitzung selbst nur Titel und Zusammenfassung gelesen; was darüber hinausgeht, stammt aus dem Lesen eines Helfers (Bericht 1, „FT“) und ist vor dem Zitieren am PDF zu prüfen. Die Marken kommen vor der Einreichung heraus; bis dahin darf keine Aussage über eine ABS- oder META-Quelle weiter gehen als das, was dort gelesen ist. Offene Stellen: **TODO**.

---

## Title (working)

*Paying for Displacement: Truthful LLM Agents in a Two-Sided Exchange for Agent Work*

## Abstract

Language-model agents of different owners increasingly compete for the same scarce compute, and each knows only its own worth and urgency. We study an exchange that coordinates them: suppliers post price functions with capacities, machines ("places") and quantity discounts; buyers submit workflows of stages with a worth and a cost of waiting; a clearing chooses orders, suppliers and the sequence on each machine to maximise the stated surplus. Under payment for displacement (the Clarke pivot), truthful statements are dominant, participation is voluntary and, without discounts, the exchange never runs a deficit; with discounts it can, and we show that no efficient, truthful rule with voluntary participation has a smaller deficit. The proofs are checked in Lean. We then let three language models state the orders of a buyer, told only the payment rule in words. Under the pivot rule they state their true orders in 1785 of 1785 cases on 80 rounds of up to 24 orders, and the exchange reaches the optimum. Under pay-as-bid they understate, and with the weakest model the exchange falls below a first-come-first-served queue at list prices (92.81 % against 96.24 % of the optimum). A model acting as central coordinator plans within 0.53 % of the optimum when given the true values, but cannot elicit them. The exchange's advantage lies in the incentive, not the computation.

[222 Wörter, gezählt; Grenze 150 bis 250.]

**Keywords:** mechanism design · combinatorial exchange · Vickrey–Clarke–Groves · budget balance · large language model agents · multi-agent coordination

---

## 1 Introduction

Agents built on language models increasingly act for different owners on shared infrastructure: a coding agent needs a repair and a report, another a review, and all of them need runs of the same few strong models, whose capacity is limited at any moment. Each owner knows what a finished run is worth to it and how much waiting costs it; nobody else does. The question of this paper is how to coordinate such agents so that the scarce capacity goes where it is worth most, when the information that decides this is private and stated by the agents themselves – and, increasingly, stated by language models acting on their owners' behalf. [**TODO**: one or two sources on scarcity and cost of agent compute; candidates in `literatur.md`, only abstracts read so far.]

Three answers suggest themselves. The first is what providers do today: a posted list price and a queue. It needs no statement of worth, but it serves whoever comes first, not whoever needs it most. The second is a central coordinator – increasingly itself a language model – that sees all requests and plans. It can compute a good plan, but only from what it is told. The third is a market: an auction in which the agents state their worths and a clearing rule decides. It can find the best allocation, if the agents state the truth, and whether they do depends on what the market makes them pay.

The three differ in two places: *computation* (who finds a good allocation) and *incentive* (who reveals the information needed for it). This paper separates the two. We build an exchange for agent work with two bidding sides, prove what its payment rules guarantee, and measure what language models do under them, against a queue, a contract net and a central model coordinator on the same rounds.

**Contributions.**

1. *Mechanism* (Section 3). A two-sided exchange for agent work. Suppliers bid price functions with quantity discounts, capacities and places in a bid language for such offers; buyers state workflows of stages with a worth and a cost of waiting or a deadline. The clearing chooses orders, a supplier for each stage and the sequence on each place, exactly.
2. *Guarantees and limit* (Section 4). Under payment for displacement (the Clarke pivot) truthful statements are dominant, participation is voluntary, and without discounts the exchange never runs a deficit. With discounts it can, and the pivot deficit is the least of any efficient, truthful rule with voluntary participation. Paying the suppliers their bids is assumed, and we show why: two strategic sides cannot have all properties at once, and pay-as-bid on the supplier side need not settle. Proofs are checked in Lean.
3. *Behaviour* (Sections 5, 6.1, 6.2). Three language models state the orders of a buyer, told only the payment rule in words. Under the pivot rule they state the truth (664 of 666 statements on small rounds, 1785 of 1785 on large ones); under pay-as-bid they do not (54 of 665 on small rounds). Truthfulness under pivot survives disguised wording. A trap that looks like the pivot rule but rewards understatement separates the models: the two stronger models work out the payment and understate, the weakest applies the known answer.
4. *Comparison on the same rounds* (Sections 6.3, 6.4). On 80 rounds with places and up to 24 orders: the pivot exchange reaches the optimum with every model; a central model given the true values reaches 99.47 to 99.72 %; a queue at list prices 96.24 %, a contract net 96.42 %; the exchange under pay-as-bid 92.81 % (haiku), 97.42 % (sonnet), 99.24 % (opus). Where the pivot deficit is unwelcome, clearing at list prices costs 0.44 % of the surplus and never runs a deficit.

The point of contributions 3 and 4 together is the title's: whether an exchange for agent work loses surplus depends on the payment rule, not on the solver. A central model plans almost as well as the solver, but has to ask for the values, and models state less wherever that pays. The pivot rule makes the true statement the best one, and with it the outcome no longer depends on which model acts for the buyer.

Section 2 places the work. Sections 3 and 4 give the model and the guarantees, Section 5 the experimental design, Section 6 the results. Section 7 discusses what follows for designing rules for language-model agents, Section 8 the limitations.

---

## 2 Related work

**Language models as bidders.** A growing literature lets language models bid in auctions with the rule stated in words. In single-item settings, models that deviate in sealed second-price auctions mostly underbid, while a reasoning model bids close to equilibrium in first- and second-price auctions [Shah et al., arXiv 2507.09083]; frontier models are close to truthful in second-price auctions, while weaker ones apply the same shading under every rule, and simpler interfaces reduce the error [Zhu, Shah, Parkes, arXiv 2609.36365]. Mehta [arXiv 2612.04366] finds near-perfect truthfulness in a Vickrey auction under standard wording, less under strong rewording, and uses a trap to separate models that derive the answer from models that recall it. Pricing agents built on language models reach supracompetitive prices, with the level sensitive to the prompt [Fish, Gonczarowski, Shorrer, arXiv 2404.00806]; naive action selection by language models in games can be exploited [Kempinski et al., AAMAS 2025 (ABS)]. Our setting differs in three ways: the agents act for buyers in a two-sided, multi-unit exchange with stages, places and costs of waiting; the same agents face a truthful and a non-truthful rule on the same rounds, so that we can measure the efficiency lost when they misstate; and we compare the exchange with non-market coordination, including a model as central planner. Our trap (Section 6.2) follows Mehta's idea of separating derivation from recall.

**Markets and auctions for compute and agent work.** Market-oriented programming derives allocations for computational agents from the competitive equilibrium of an artificial economy [Wellman 1993 (ABS)]; the contract net allocates tasks by announcement, bid and award [Smith 1980 (ABS)], with marginal-cost bids among self-interested agents [Sandholm 1993 (ABS)]. For inference capacity, Harris et al. [arXiv 2609.40070] let users bid for earlier service on a single inference worker with VCG payments; the market is one-sided, so no deficit arises, and bids are truthful or come from an autobidder. Pricing menus for latency [McDougall and Sankaralingam, arXiv 2609.40098] and priority with service depth in a queue [Elmachtoub, Kanoria, Tan, arXiv 2610.33334] address the same private urgency without an auction. Gemp et al. [arXiv 2610.22201] coordinate language-model workflows by sequential auctions among workers; second-price needs a platform subsidy, a budget-conserving variant starves upstream agents, and bids come from trained bidding networks, with truthfulness imposed in the Vickrey arms. Closest to our comparison with a central coordinator, "Markets, Not Planners" [Liu et al., arXiv 2608.23867 (ABS)] shows that a central language-model allocator is easily manipulated and proposes a labour market with VCG-style payments on the supplier side. Language models are also poorly calibrated on their own success probability and token use, so that auctions built from their self-reports diverge from the full-information allocation [Fradkin and Krishnan, arXiv 2604.23897]; this is one reason we keep the supplier side as posted prices. Scheduling with contiguous time slots and VCG payments [Anandanarayanan, Nath, Misra, AAMAS 2025 (ABS)] is the closest mechanism to our places; payment for the delay imposed on others goes back to priority queuing [Dolan 1978 (ABS)]. We add buyers with workflows of several stages and a worth that falls with waiting, suppliers with quantity discounts, and the deficit that follows from them.

**Exchanges, the VCG deficit and budget balance.** With strategic agents on both sides no mechanism is efficient, incentive-compatible, individually rational and free of subsidies [Myerson and Satterthwaite 1983, Corollary 1]; for trading networks the properties cannot all hold ex post [Osogami, Wasserkrug, Shamash, IJCAI 2023 (ABS)]. Among efficient, Bayesian incentive-compatible, interim individually rational mechanisms the VCG mechanism with basis at the most reluctant type maximises expected revenue [Krishna and Perry 1998]; every efficient dominant-strategy mechanism on a smoothly connected domain is a Groves mechanism [Green and Laffont 1977 (ABS); Holmström 1979 (ABS)]. Our Theorem 4 combines the latter with participation and applies it to the buyer side of the exchange. Rules that keep an exchange budget balanced by sharing the deficit while staying close to Vickrey payments [Parkes, Kalagnanam, Eso 2001 (ABS)] are the theoretical parent of our pivot-covered rule; strategyproof redistribution of a VCG surplus [Cavallo 2006 (ABS); Guo and Conitzer 2009 (META)] is the mirror case. Giving up efficiency instead of money is McAfee's trade reduction [McAfee 1992], extended to supply chains [Babaioff and Walsh 2005 (ABS of the EC 2003 version)] and to multi-unit double auctions under decreasing marginal returns [Segal-Halevi, Hassidim, Aumann 2018 (ABS)]; our pivot at list prices gives up efficiency in a setting with stages, discounts and places, where these rules do not apply as they stand. [**TODO**: check at the source whether MUDA's assumption excludes supplier quantity discounts.] That a duopoly with capacity constraints need not have a pure equilibrium in prices goes back to Edgeworth [Levitan and Shubik 1972].

To our knowledge – from a search of arXiv, the AAMAS proceedings 2023 to 2026 and IJCAI 2023 to 2025, not of the EC proceedings – no published work lets language models state buyer orders in an exchange under a truthful and a non-truthful payment rule and measures the efficiency lost against non-market coordination. [**TODO**: EC proceedings.]

---

## 7 Discussion

### 7.1 The edge lies in the incentive

Trials 41 and 42 run on the same rounds and separate the two places where coordination can fail. Given the true values, a central model plans within 0.28 to 0.53 % of the optimum on average; every one of its 240 plans is feasible. The computation is therefore not where an exchange earns its keep at this scale. What a central coordinator cannot do is learn the values: it has to ask, and the buyers' agents state less wherever that pays – under pay-as-bid 1581 of 1784 statements on the large rounds are not the buyer's own orders, and under the trap the stronger models understate even though the rule looks truthful. The pivot rule removes the reason to misstate. With it the exchange reaches the optimum whatever the model; without it, the surplus depends on how strategically the buyers' agents act, and in the most crowded setting the weakest model takes the exchange to 83.38 %, below the queue's 94.0 %.

This complements "Markets, Not Planners" [Liu et al.], which shows that a central language-model allocator can be manipulated by an inserted preference. Our central model is not attacked; it is given the truth and plans well. The argument for a market here is not that a model plans badly but that the values it needs are private, and only a rule under which the truth is the best answer makes them public.

### 7.2 Recognising or deriving, and what it means for rule design

Under the plain pivot rule all three models state the truth, and most answers name the rule (Section 6.2). Under a trap that looks like the pivot rule, the two stronger models work out the payment and understate; the weakest stays with the truth and loses. Two consequences for designing rules that language models will face:

- *A rule in which truth is dominant is robust to the model.* Whether the agent recognises the rule or derives the best answer, truth is right. This is not true of rules that are "nearly" truthful. Under pivot-covered, where deviating gains almost nothing (the best gains together 1.3 % of the surplus in trial 28), opus leaves its own orders in most statements (68 of 220 truthful), and with feedback sonnet does the same after the first period (Section 6.2). Approximate incentive compatibility is therefore a weak guarantee with agents that compute: they deviate for gains that are barely there, and the deviations are not free in general.
- *A rule in which truth is not dominant makes the outcome depend on the model.* Under pay-as-bid the exchange loses 7.19 % (haiku), 2.58 % (sonnet) and 0.76 % (opus) of the surplus. Here the weaker model does more damage although it misstates less: haiku states its own orders in 198 of 594 statements and on average 66.6 % of the true worth, against 29.6 % (sonnet) and 35.8 % (opus). We conjecture that its misstatements are less well aimed and drop orders that should be done; we have not tested this. [**TODO**: probe against the raw statements, e.g. orders dropped against orders done at true statements.]

Our models state the truth under a second-price-type rule more reliably than the non-reasoning models of Shah et al., who mostly underbid in sealed second-price auctions. The models, the setting (multi-unit orders, an explicit payment formula) and the wording differ, so this is no contradiction; it does mean that our truthfulness counts are a property of these three models and these questions, which is why we report the wording (Appendix B) and a disguised variant.

### 7.3 When an exchange pays

The exchange's gain over a queue at list prices is a few per cent, not a multiple: 2.8 % on the small rounds, 3.76 % on average on the large ones and 6.0 % with 8 to 12 buyers on one place. It grows with scarcity and with the number of orders that wait for each other. The other source of gain is the quantity discount: an exchange that sees all orders at once can bundle them at one supplier. In separate measurements (trial 31), running several orders in one session of a model's agent loop saved a fixed part of 43 % (sonnet) and 48 % (opus) of a single run. Bundling, however, requires waiting for orders to arrive. For a stream of orders of one class at one supplier, bundling pays exactly when the fixed part of a session exceeds the cost of waiting of one order over one arrival interval, and the best period follows the classical lot-size formula (Appendix A; we leave the dynamic exchange to future work).

### 7.4 Who bears the deficit

Under pivot with discounts somebody has to pay the difference, and Theorem 4 says no efficient, truthful rule with voluntary participation avoids it. The options measured here trade it differently: a subsidy (pivot), part of the incentive (pivot-covered), the incentive and some efficiency (pay-as-bid), or a little efficiency (pivot at list prices, 0.44 % on our rounds). Where the discount is large or orders are many, the deficit grows (up to 19.1 % of the supplier payments in trial 32), and so would the efficiency lost by clearing at list prices; which is cheaper depends on the depth of the discount and is not settled here. On the supplier side, a provider that grants the discount also gains from the bundling it enables; a provider-run exchange might therefore carry the deficit as the price of utilisation. [**TODO**: keep or drop; this is an argument, not a result.]

---

## 8 Limitations

- **One run per case on the large rounds.** Trials 41 and 42 have one run per round and model; the spread of the pay-as-bid figures is unknown. On the small rounds each case has three runs, but the statements come from 74 buyers, not from independent draws of rounds. The learning trial (36) is one run with one model.
- **Three models of one provider.** All behavioural results are for haiku, sonnet and opus of one provider, in one version each, called without tools and at default settings. Other providers, open models and reasoning settings may behave differently; Shah et al. find model-dependent truthfulness in second-price auctions.
- **Wording.** Most results use one wording per rule; trial 37 adds two disguised wordings for pivot only, trial 38 one trap of one size.
- **Drawn rounds.** Worths, costs of waiting, prices, durations and acceptance rates are drawn, not measured; the large rounds have up to 24 orders and two suppliers. The discount's size follows trial 28; the measured economy of scale of trial 31 was obtained on tasks of 16 to 33 s.
- **One clearing.** All orders are present at once; orders arriving over time, the clearing period and an exchange that clears repeatedly are outside the article.
- **Fixed supplier bids.** Suppliers post their bids and are paid them; their incentives are argued (Section 4.4), not measured.
- **Single deviations on a grid.** "No statement gains" under pivot is checked on a grid of statements, and the best gains under the trap are measured against the grid, which is a lower bound on the best deviation.
- **Balance under pivot with model statements** is not computed on the large rounds (it would need a clearing without each buyer at the stated orders of the others); since all statements under pivot were truthful there, it equals the balance at true statements.
- **Costs at list price.** Model calls are billed by the provider's list price as reported by its tool.
- **Theory.** Step (a) of Theorem 4 is taken from the literature and not formalised; the Lean proofs take the properties of the clearing as hypotheses.

---

## 9 Conclusion

An exchange for agent work can coordinate language-model agents of different owners better than a queue at list prices or a contract net, and as well as a perfectly informed planner – but only if its payment rule makes the truth the best statement. Under payment for displacement, three language models acting for buyers state their true orders without being told that this is best, also in disguised wording, and the exchange reaches the optimum on every round. Under pay-as-bid they understate, and how much surplus is lost depends on the model: with the weakest model the exchange falls below the queue. A central model given the true values plans almost optimally; its weakness is that it has to ask. The price of the truthful rule is a deficit when suppliers give quantity discounts, and no efficient, truthful rule with voluntary participation has a smaller one; clearing at list prices avoids it for less than half a per cent of the surplus on our rounds. Open are the supplier side with strategic suppliers, orders that arrive over time, and the behaviour of other models.

---

## Declarations

**Use of language models.** Language models are the subjects of the experiments; their use is described in Section 5.2 and the questions are given in Appendix B. The text of this article was drafted with the help of Claude Code, a coding assistant based on a language model, under the supervision of the author, who checked every statement and figure against the code and the result files. [**TODO**: wording as the author wants it; JAAMAS asks to document use in the methods section, Springer to disclose writing support.]

**Data availability.** The exchange, the experiment scripts, the rounds and the result files of every trial are in the repository `schneist/auction` (branch `boerse`, Apache 2.0), which will be made public with the submission [**TODO**: link and a tagged release; the raw model answers are kept outside the repository and would need to be published separately]. The Lean proofs are in the public repository `schneist/agentic-step-engine`, directory `knowledge/o71/lean` [**TODO**: tagged release].

**Funding, competing interests.** [**TODO**]

**Information sheet** (1 to 2 pages, required by JAAMAS). [**TODO**: answer the questions of the guidelines, section "Information Sheet".]

---

## Prüfvermerk

- Probe: Ein Skript hat alle 90 Zahlen ab der Zusammenfassung (ohne arXiv-Nummern) in `agents/README.md`, `theorie.md` und `entwurf-jaamas-3-6.md` gesucht; nicht gefunden wurden nur Jahreszahlen der Literatur, die Grenze 250 und die gerechneten Zahlen 3,76 und 1784 (unten).
- Gerechnet: 0,28 bis 0,53 % (100 minus 99,72 und 99,47); 3,76 % (100 minus 96,24); 0,44 % (100 minus 99,56); 7,19 / 2,58 / 0,76 % (100 minus 92,81 / 97,42 / 99,24); „0.53 %“ in der Zusammenfassung ist der größte dieser Abstände (sonnet).
- Gerechnet: 1581 von 1784 in 7.1 (Aussagen unter Zahlung des Gebots in Versuch 42: haiku 594, sonnet 595, opus 595, zusammen 1784; davon die eigenen Aufträge 198 + 1 + 4 = 203; 1784 − 203 = 1581).
- Nicht geprüft: alle mit ABS, META oder SNIP markierten Quellen über das Gelesene hinaus; ob MUDA Mengenrabatte ausschließt; die Erklärung in 7.2, warum haiku mehr Überschuss verliert (Vermutung).
