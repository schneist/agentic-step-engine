---
type: draft
title: "Zuarbeit zu Paper 1: fehlende Teile von Abschnitt 2 und Literaturliste"
status: draft
updated: 2026-12-22
topic: O#71
---

# Zuarbeit zu Paper 1: Abschnitt 2 und Literaturliste (22. Dezember)

Von der Review-Sitzung, für die auction-Sitzung, die den Entwurf ändert. Ersetzt die zwei TODO in Abschnitt 2 von
[entwurf-paper1.md](entwurf-paper1.md). Vom unabhängigen Leser nicht gelesen.
Suche am 22.12. über arXiv und OpenAlex; FT heißt: PDF von arXiv, die einschlägigen Teile gelesen, nicht jede Seite.
Nicht gesucht: die Bände der EC. Darum ist die Neuheitsaussage unten enger gefasst.

## Wichtigster Fund

Zhou et al. (arXiv 2610.33728, 24.10.2026) stand seit dem 8.12. in [literatur-jaamas-2.md](literatur-jaamas-2.md), fehlt
aber im Entwurf. Dort tragen Sprachmodell-Agenten eine Clarke-Pivot-Zahlung. Unterschiede, am Text gelesen: Gemeldet
wird eine Zuversicht, nicht Wert und Dringlichkeit; die Zahlung ist mit Ausgleich, Stichproben und einer Bewertungsregel
verbunden; unter ihr melden die Modelle mit einem Werkzeug, das den Nutzen je Meldung ausrechnet. Die Pivot-Zahlung
ohne Bewertungsregel („Pivot-only“) rechnet dort ein Optimierer, nach den gelesenen Teilen kein Modell. Ein Gutachter wird danach fragen.

## Trifft die Hauptaussage: arXiv 2608.14613

Albayaydh und Zhao, „Do LLM Agents Negotiate Rationally?“ (Juli 2026). Die Zusammenfassung schließt: „mechanism-level
incentive compatibility does not automatically transfer to LLM-agent behavior“. Das ist die erste Hälfte des Rahmens vom
22.12. Fassung 1 am PDF in Teilen gelesen: eine versiegelte Zweitpreisauktion um ein Gut, drei Bieter, zwei Modelle
(llama-4-scout, llama-3.1-8b-instant), 30 Läufe je Modell; eines bietet immer genau den Wert, das andere in 3.3 % der
Läufe. **Von den Autoren am 23.11.2026
zurückgezogen**: „fundamental errors were identified in the underlying dataset, rendering the main findings unreliable“.
Als Beleg taugt die Arbeit darum nicht. Sie berichtet auch einen Fehler beim Einlesen der Gebote (erste statt letzte Zahl
der Antwort), verwandt mit dem in unseren Versuchen.

Folgen: (1) Die erste Hälfte ist auch ohne diese Arbeit nicht allein neu: Shah et al. und Zhu et al. (schon im Entwurf)
zeigen Abweichungen in Zweitpreisauktionen. (2) Das Eigene liegt in Dringlichkeit neben dem Wert, den Kontrollen, die
eine andere Meldung zur besten machen, und dem Verlust an Überschuss je Regel, also der zweiten Hälfte („can do worse“).
Sie muss die gepaarten Intervalle bestehen. (3) Ob und wie eine zurückgezogene Arbeit genannt wird, entscheidet der
Nutzer; Vorschlag: nicht zitieren, vor der Einreichung nachsehen, ob es eine neue Fassung gibt.

## Text für Abschnitt 2 (englisch)

Nach dem Satz über die klassischen Formen:

> Markets have also been proposed for shared clusters and grids. Wolski et al. [2001 (ABS)] compare commodities markets
> and auctions for grid resources in simulation; Tycoon [Lai et al., arXiv cs/0412038 (FT)] lets users bid from a limited
> budget of credits, so that they can state how much a job is worth to them; Themis [Mahajan et al., arXiv 1907.01484 (FT)]
> auctions GPUs among training jobs with a mechanism that gives truthful bids an incentive, for the sake of fair finish
> times. Closest to our orders, Zhou et al. [2016 (ABS)] let a cloud user bid a worth, a preferred finish time and a
> penalty for finishing late, in a truthful online auction. In none of them does a language model write the bid.

Neuer Absatz nach „Language models as bidders“:

> **Language models as economic agents.** STEER [Raman et al., arXiv 2402.09552 (FT)] scores 14 models on elements of
> economic rationality, among them the choice of an incentive-compatible mechanism. Chen et al. [arXiv 2305.12763 (FT)]
> find the budget choices of GPT largely consistent with utility maximisation, but markedly less so when prices are framed
> differently. When models negotiate with each other, the outcome moves with tactics such as pretended desperation
> [Bianchi et al., arXiv 2402.05863 (FT)], and stronger models sometimes lose to weaker ones [Davidson et al., arXiv
> 2401.04536 (FT)]. These studies ask whether a model chooses or bargains well; we ask whether it states given figures
> truly when the payment makes that a best answer.
>
> Nearest to our question, Zhou et al. [arXiv 2610.33728 (FT)] charge language-model agents a Clarke pivot payment for the
> confidence they report, together with a compensation and a proper score. Without help the models inflate their
> confidence when it decides who is selected; with a tool that returns the expected utility of each possible report, the
> distortion nearly vanishes. Our agents state worth and urgency, are told the payment rule in words, and get no such tool.

Neuheitsaussage (ersetzt den Satz mit dem TODO):

> To our knowledge, from a search of arXiv, AAMAS 2023 to 2026 and IJCAI 2023 to 2025 that did not cover the EC
> proceedings, no published work puts language-model agents under a free, a charged and a pivotal price of a statement of
> worth and urgency, with controls that make other statements best, and measures the efficiency lost.

„across ways of calling“ ist gestrichen: Modell und Weg sind nicht getrennt (Rahmen vom 22.12.).

## Belege

| Aussage | Stelle in der Quelle |
|---|---|
| Tycoon, Anreiz | „To give users an incentive to truthfully reveal how much they value resources, users use a limited budget of credits to bid“. Die Quelle behauptet den Anreiz, sie beweist ihn an der gelesenen Stelle nicht; der Text sagt darum nur „so that they can state“. |
| Themis, Anreiz | „we use a partial allocation auction that incentivizes truth telling“ |
| Wolski et al. | Zusammenfassung (OpenAlex): „compare both market strategies in terms of price stability, market equilibrium, consumer efficiency, and producer efficiency“; „hypothetical resource consumers“ |
| Zhou et al. 2016 | Zusammenfassung (OpenAlex): „a utility“, „a soft deadline“, „a penalty function that characterizes the cost of violating the deadline“, „provides truthfulness guarantee“ |
| STEER | Zusammenfassung: „14 different LLMs“; Element 4.3.a „Dominant Strategy Incentive Compatibility“ |
| Chen et al. | Einleitung: „the level of rationality drops significantly when we employ a different price framing“ |
| Bianchi et al. | Zusammenfassung: „by pretending to be desolate and desperate, LLMs can improve their payoffs by 20%“ |
| Davidson et al. | Zusammenfassung: „even the most powerful models sometimes ‚lose‘ to weaker opponents“ |
| Zhou et al., arXiv 2610.33728 | Tabelle 1 (ohne Werkzeug, „Selection-only“: Zuversicht +0.218) und Tabelle 2 (mit Werkzeug: RefDev 0.325 unter „Matched-Brier“, 0.014 unter der Regel mit Pivot, 0.007 unter einer Regel ohne Pivot). Der Rückgang ist also nicht der Pivot-Zahlung zuzuschreiben. |

Nur bemerkt, nicht im Text: arXiv 2603.17302 (IEMAS, VCG-Zuordnung von Anfragen, Anfang gelesen).

## Literaturliste

Bibliografische Daten von arXiv, Crossref oder OpenAlex, oder aus [literatur-jaamas-2.md](literatur-jaamas-2.md).

- Bianchi, F., Chia, P. J., Yuksekgonul, M., Tagliabue, J., Jurafsky, D., Zou, J. (2024). How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis. arXiv 2402.05863.
- Chen, Y., Liu, T. X., Shan, Y., Zhong, S. (2023). The Emergence of Economic Rationality of GPT. arXiv 2305.12763.
- Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. doi 10.1007/bf01726210.
- Davidson, T. R., Veselovsky, V., Josifoski, M., Peyrard, M., Bosselut, A., Kosinski, M., West, R. (2024). Evaluating Language Model Agency through Negotiations. *ICLR 2024*. arXiv 2401.04536.
- Elmachtoub, A. N., Kanoria, Y., Tan, J. Y. (2026). Joint Service Depth and Priority Design in Queueing Systems. arXiv 2610.33334.
- Fradkin, A., Krishnan, R. (2026). MarketBench: Evaluating AI Agents as Market Participants. arXiv 2604.23897.
- Gemp, I., Trivedi, S., Fisch, A., Huot, F., Kaisers, M., Lapata, M., Cohen, W. W., Agarwal, A., Larson, K., Eisenstein, J. (2026). Decentralized LLM Workflows via Sequential Auctions. arXiv 2610.22201.
- Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617– (letzte Seite **TODO**, in OpenAlex nicht angegeben). doi 10.2307/1914085.
- Harris, K., Prasad, S., Trockman, A., Haghtalab, N., Jordan, M. I. (2026). Inference Auctions. arXiv 2609.40070.
- Lai, K., Rasmusson, L., Adar, E., Sorkin, S., Zhang, L., Huberman, B. A. (2004). Tycoon: an Implementation of a Distributed, Market-based Resource Allocation System. arXiv cs/0412038.
- Liu, X., Li, H., Li, S., Fang, H., Xu, F., Shi, F., Evans, J. (2026). Markets, Not Planners: Decentralized Orchestration of LLM Agents with Private Information. arXiv 2608.23867.
- Mahajan, K., Balasubramanian, A., Singhvi, A., Venkataraman, S., Akella, A., Phanishayee, A., Chawla, S. (2019). Themis: Fair and Efficient GPU Cluster Scheduling. arXiv 1907.01484.
- McDougall, I., Sankaralingam, K. (2026). Pricing Time, Not Just Tokens: Latency-Aware Mechanism Design for LLM Inference. arXiv 2609.40098 (nach Angabe der Autoren in den Proceedings der EC'26; dort nicht nachgesehen).
- Mehta, M. (2026). Equilibrium or Retrieval? Do LLM Agents Derive or Recall Game-Theoretic Equilibria, and What That Means for Mechanism Design. arXiv 2612.04366.
- Myerson, R. B., Satterthwaite, M. A. (1983). Efficient mechanisms for bilateral trading. *Journal of Economic Theory* 29(2), 265–281. doi 10.1016/0022-0531(83)90048-0.
- Raman, N., Lundy, T., Amouyal, S., Levine, Y., Leyton-Brown, K., Tennenholtz, M. (2024). STEER: Assessing the Economic Rationality of Large Language Models. arXiv 2402.09552.
- Sandholm, T. (1993). An implementation of the contract net protocol based on marginal cost calculations. *Proc. AAAI-93*, 256–262.
- Shah, A., Zhu, K., Jiang, Y., Wang, J. G., Dayi, A. K., Horton, J. J., Parkes, D. C. (2025). LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders. arXiv 2507.09083.
- Smith, R. G. (1980). The contract net protocol: high-level communication and control in a distributed problem solver. *IEEE Transactions on Computers* C-29(12), 1104–1113. doi 10.1109/tc.1980.1675516.
- Vickrey, W. (1961). Counterspeculation, auctions, and competitive sealed tenders. *Journal of Finance* 16(1), 8–37. doi 10.1111/j.1540-6261.1961.tb02789.x.
- Wellman, M. P. (1993). A market-oriented programming environment and its application to distributed multicommodity flow problems. *Journal of Artificial Intelligence Research* 1, 1–23. doi 10.1613/jair.2.
- Wolski, R., Plank, J. S., Brevik, J., Bryan, T. (2001). Analyzing Market-Based Resource Allocation Strategies for the Computational Grid. *International Journal of High Performance Computing Applications* 15(3), 258–281. doi 10.1177/109434200101500305.
- Zhou, J., Zhang, Z., Xu, X., Wu, J. (2026). Strategic Calibration in LLM Multi-Agent Systems: Audited Pivot Scoring for Truthful Elicitation. arXiv 2610.33728.
- Zhou, R., Li, Z., Wu, C., Huang, Z. (2016). An Efficient Cloud Market Mechanism for Computing Jobs With Soft Deadlines. *IEEE/ACM Transactions on Networking* 25(2), 793–805. doi 10.1109/tnet.2016.2609844 (online 2016; Jahr des Bands **TODO**).
- Zhu, K., Shah, A., Parkes, D. (2026). Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents. arXiv 2609.36365.
