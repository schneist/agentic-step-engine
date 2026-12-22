---
type: draft
title: "Informationsblatt zu Paper 1 für JAAMAS (Vorschlag, englisch)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Informationsblatt für JAAMAS (Vorschlag der Review-Sitzung, 22. Dezember)

Pflicht bei der Einreichung, 1 bis 2 Seiten; unvollständige Blätter gehen ohne Begutachtung zurück ([literatur-jaamas-3-bericht.md](literatur-jaamas-3-bericht.md), Abschnitt a).

**Vor der Einreichung nötig:**

1. Die vier Fragen stehen im Wortlaut der Zeitschrift (vom Nutzer kopiert, 22.12.). Dazu gehören drei Vorgaben: „We are the first to have done X“ reicht nicht ohne die Bedeutung von X; Belege nur mit den wichtigsten Ergebnissen und ihren Folgen; verwandte Arbeiten möglichst mit Zeitschriften, „Don’t rely only on a conference proceedings“.
   Aus demselben Text, „Submission of a manuscript implies“: nicht vorher veröffentlicht, nirgends sonst eingereicht, und die Veröffentlichung ist gebilligt „by all co-authors, if any, as well as by the responsible authorities – tacitly or explicitly – at the institute where the work has been carried out“. Ob das hier eine Zustimmung braucht, klärt der Nutzer vor der Einreichung.
2. Das Blatt folgt der angenommenen Hauptaussage (22.12.) und wird nach Zusammenfassung und Einleitung noch einmal angeglichen. Die Aussagen gehen mit der Vorlage an den unabhängigen Leser.

---

**1. What is the main claim of the paper? Why is this an important contribution to the autonomous agents and multi-agent systems literature?**

A payment rule that makes the truth a best answer does not by itself make a language-model agent tell it. For 4 of the 8 models we called through a cloud API, a simpler payment rule left more surplus than the Clarke pivot, and which rule did depended on the model. With all 16 comparisons tested at once, this stays for 3 of the 8.

Multi-agent systems allocate tasks and resources by mechanisms whose guarantees rest on agents that give their best answer. Agents built on language models now take that place, and they read the rule as text. The paper measures what the guarantee is worth then, and gives a designer a way to test an agent before relying on it.

**2. What is the evidence you provide to support your claim? Be precise.**

- *The market.* Buyers state the worth and the urgency of their orders in a compute market with two suppliers; the clearing is solved exactly and checked by a second routine. Each agent is told its buyer's true figures and one of three payment rules in plain words: list prices, pay-as-bid, or the Clarke pivot.
- *The comparison.* 80 large rounds with 595 buyers. The surplus under the pivot rule is compared with that under each simpler rule for the same model on the same rounds, with 95 % intervals. Above zero: qwen3-235b and gemma3-27b under both simpler rules, mistral-large-3 under pay-as-bid, glm-5 under list prices.
- *The other direction.* For 3 of the 8, list prices left less surplus than the pivot rule. For the four models we called through their providers' tools on these rounds, the pivot rule left the most of the three, in one run.
- *Controls.* Payments that make other statements best (twice and half the pivot payment, 100 more and 100 less for each order), an inert sentence, and a question that describes no payment, on 74 buyers of 30 small rounds. A corollary in Appendix A shows what is best under each.
- *Limits.* The model and the way it is called vary together, so the paper does not say which of the two carries the difference between the groups. The rounds are drawn, not measured, and every round is played by copies of one model.

**3. What papers by other authors make the most closely related contributions, and how is your paper related to them?**

*In journals:*

- *Kagel, Harstad and Levin (1987), Information impact and allocation rules in auctions with affiliated private values: a laboratory study, Econometrica 55(6), from p. 1275.* In the laboratory the dominant strategy did not describe people's bids in second-price auctions well: prices persistently exceeded the predicted ones. We ask the corresponding question of language-model agents, in a market with urgency and scheduling, and add controls for why a statement is true.
- *Chen, Liu, Shan and Zhong (2023), The emergence of economic rationality of GPT, PNAS 120(51), e2316205120.* GPT's budget choices are largely consistent with utility maximisation, but sensitive to how the choice is worded. We ask the next question for mechanism design: whether a model states given figures truly when the payment makes that a best answer.
- *Li (2017), Obviously strategy-proof mechanisms, American Economic Review 107(11), 3257–3287.* It characterises the mechanisms whose dominant strategy a cognitively limited agent can recognise. We measure how often language models give the dominant answer under a rule that is stated in words, and what the market loses when they do not.
- *R. Zhou, Li, Wu and Huang (2017), An efficient cloud market mechanism for computing jobs with soft deadlines, IEEE/ACM Transactions on Networking 25(2), 793–805.* Users bid a worth, a preferred finish time and a penalty for lateness in a truthful online auction. Our orders are close to theirs; our question is whether a language model that writes the bid follows the truthful rule.
- *Qi et al. (2026), Toward transparent and incentive-compatible collaboration in decentralized LLM multi-agent systems, IEEE Transactions on Network Science and Engineering 13, 6706–6720.* It designs an incentive mechanism with reputation for language-model agents and tests it in simulations with GPT-4-based agents. We take a known rule with a proved guarantee and measure whether agents give the answer the guarantee is about.

*Recent preprints:*

- *Zhou, Zhang, Xu and Wu (2026), arXiv 2610.33728.* Agents report a confidence that decides who is selected, scored with and without a pivot charge, and are given a table of the expected utility of each report. Our agents state worth and urgency, are told the rule in words, and work out for themselves what it implies; we measure what misstatements cost the market.
- *Gemp et al. (2026), arXiv 2610.22201.* Language-model workflows are coordinated by sequential auctions, with a small trained network placing the bids and truthful bidding enforced under the Vickrey rule. We measure what the language model itself states when nothing enforces the truth.
- *Shah et al. (2025), arXiv 2507.09083, and Zhu, Shah and Parkes (2026), arXiv 2609.36365.* These study how language-model bidders behave under different auction mechanisms and interfaces. We study a market with several orders, urgency and shared capacity, and add controls that separate working out the rule from returning the given figures.

**4. Have you published parts of your paper before, for instance in a conference?**

No. The market program, the raw answers and the working notes are in public repositories.

---

## Herkunft

| Aussage | Quelle |
|---|---|
| 4 von 8, 3 von 8, 3 von 8 bei Listenpreisen, vier Modelle der Werkzeuge | auction 98414d9, `agents/README.md`, `agents/intervalle.py`, Aussagen 1 bis 4 |
| 80 Runden, 595 Käufer; 74 Käufer, 30 Runden; Kontrollen | [entwurf-paper1.md](entwurf-paper1.md), Abschnitte 4, 5 und 8 |
| Kagel et al. | [literatur-jaamas-3.md](literatur-jaamas-3.md), Nachtrag 12.12. (ABS); fehlt ebenfalls im Entwurf |
| Chen et al., Li, R. Zhou et al., Qi et al. | Daten und Zusammenfassungen aus OpenAlex und Crossref, 22.12.; Li und Qi et al. nur die Zusammenfassung (ABS). Beide stehen noch nicht im Entwurf und sollten vor der Einreichung ganz gelesen werden |
| J. Zhou et al., Gemp et al. (FT) | [abschnitt2-paper1.md](abschnitt2-paper1.md), Belege |
| Antwort 4: noch nichts veröffentlicht | Nutzer, 22.12.; ein späterer Vorabdruck auf arXiv wäre dort zu nennen |
| Shah et al., Zhu et al. | [entwurf-paper1.md](entwurf-paper1.md), Abschnitt 2; hier nicht neu gelesen |
