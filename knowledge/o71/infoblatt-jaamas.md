---
type: draft
title: "Informationsblatt zu Paper 1 für JAAMAS (englisch)"
status: draft
updated: 2026-12-27
topic: O#71
---

# Informationsblatt für JAAMAS (22. Dezember)

Vorgeschlagen von der Review-Sitzung (`da322e7`), Fragen 1, 2 und 4 am 22.12. an den Entwurf angeglichen, Frage 2 noch zweimal am 23.12. (zuletzt Versuche 71 und 72 und die gemischten Runden). Am 27.12. an die kürzere Fassung angeglichen: Frage 1 und 2 mit dem Wortlaut der Frage (Versuche 75 und 76), ohne Mittelwerte und Schlangen. Geschrieben mit Claude Code (Sprachmodell).

Pflicht bei der Einreichung, 1 bis 2 Seiten; unvollständige Blätter gehen ohne Begutachtung zurück ([literatur-jaamas-3-bericht.md](literatur-jaamas-3-bericht.md), Abschnitt a).

**Vor der Einreichung nötig:**

1. Die vier Fragen stehen im Wortlaut der Zeitschrift (vom Nutzer kopiert, 22.12.). Dazu gehören drei Vorgaben: „We are the first to have done X“ reicht nicht ohne die Bedeutung von X; Belege nur mit den wichtigsten Ergebnissen und ihren Folgen; verwandte Arbeiten möglichst mit Zeitschriften, „Don’t rely only on a conference proceedings“.
   Aus demselben Text, „Submission of a manuscript implies“: nicht vorher veröffentlicht, nirgends sonst eingereicht, und die Veröffentlichung ist gebilligt „by all co-authors, if any, as well as by the responsible authorities – tacitly or explicitly – at the institute where the work has been carried out“. Eine Zustimmung ist hier nicht nötig (Nutzer, 22.12.).
2. Nach der Harrysole-Serie noch einmal an Zusammenfassung und Einleitung angleichen.
3. Entscheiden, ob die früheren Entwürfe öffentlich bleiben (Nutzer 22.12.: agentic-step-engine bleibt öffentlich, „schauen wir nochmal wenn Artikel fertig“). Danach den Satz dazu in Antwort 4 angleichen.
4. Eigene Prüfung von Zahlen und Quellen durch den Autor, wenn der Artikel fertig ist (Nutzer, 22.12.). Erst danach den Satz dazu in Abschnitt 4 des Entwurfs einsetzen.
5. Den Nutzer an die Volltexte erinnern (Nutzer, 22.12.: „erinnern später“): Attiyeh et al. 2000 und Kawagoe, Mori 2001 (im Entwurf bisher nach Cason et al. 2006 zitiert), R. Zhou et al. 2017, Scheffel et al. 2012, Bichler et al. 2013, Kagel et al. 1987. Li 2017 ist seit dem 23.12. im Volltext geprüft ([quellen-volltext.md](quellen-volltext.md)). Danach die Sätze in Abschnitt 2 und hier unter Frage 3 daran prüfen und die Marken ABS ersetzen.
6. Für McDougall und Sankaralingam (EC '26) Seiten und DOI des Tagungsbands nachsehen: Am 22.12. nannten weder OpenAlex noch die Websuche sie. Die Titel der EC 2026 sind seit dem 28.12. mit Stichworten durchgesehen ([konkurrenz-suche-chrome.md](konkurrenz-suche-chrome.md)); Abschnitt 2 sagt das so. Nicht erreicht: Google Scholar, OpenReview, ICLR 2027 und AAMAS 2027. Vor dem Einreichen noch einmal nach dem Volltext von Huang, Wang, Li und Jiang suchen (*Market-Based Runtime Resource Allocation for LLM Multi-Agent Systems*, NeurIPS 2026): Agenten bieten dort um Rechenplätze. Am 30.12. nicht bei arXiv, OpenAlex oder Crossref, die Posterseite verlangt eine Anmeldung; der Nutzer lässt die Arbeit bis dahin weg.
7. Entschieden (Nutzer, 30.12.): Der Versuch mit den Verträgen bleibt im Zusatzmaterial (S9). Das Gutachten riet, ihn vor dem Vorabdruck herauszunehmen, falls der zweite Artikel die Verträge nutzt. Der zweite Artikel übernimmt die alten Daten nicht (Entscheidung E6 seines Plans, 29.12.); er misst neu, ohne die Erlaubnis, und zitiert S9. Er muss dort sagen, dass Verträge, Käufer und die acht Modelle dieselben sind.

---

**1. What is the main claim of the paper? Why is this an important contribution to the autonomous agents and multi-agent systems literature?**

A payment rule that makes the truth a best answer does not by itself make a language-model agent give it. With 7 of the 8 models we called through a cloud API, a market under the Clarke pivot fell below a queue that asks nobody, when the question said that the agent may state any figures. Told instead to state the true figures, all 8 did so more often, and with 7 of the 8 the market rose above that queue.

Multi-agent systems allocate tasks and resources by mechanisms whose guarantees rest on agents that give their best answer. Agents built on language models increasingly take that place, and they read the rule as text. The paper measures how often such agents give the answer the guarantee is about, and what the market loses when they do not.

**2. What is the evidence you provide to support your claim? Be precise.**

- *The market.* Buyers state the worth and the urgency of their orders in a compute market with two suppliers; the clearing is solved exactly; 23587 clearings were solved again and passed a check that does not call the solver. Each agent is told its buyer's true figures and one of three payment rules in plain words: list prices, pay-as-bid, or the Clarke pivot.
- *Who states the truth.* Under the pivot rule, five models called through their providers' tools state the true figures in 1460 of 1462 answers on 30 small rounds (three of them asked with and without their tool's text; one reached 56 of the 74 buyers); the four of them asked on 80 large rounds do so in all 2380. Three of the five were also called without their tool on the small rounds, through their provider's API: they state the true figures in 1323 of 1332 answers, one of them in 222 of 222 with its reasoning switched off. The 8 models called through the API do so in 20.7 to 68.9 % of their valid answers on these large rounds (595 buyers).
- *The comparison of the rules.* On the large rounds the surplus under each simpler rule is compared with that under the pivot rule for the same model, with 95 % intervals. Higher, in points of the optimum: qwen3-235b (5.41 under pay-as-bid, 22.30 under list prices), gemma3-27b (8.07 and 39.26), mistral-large-3 (10.54 under pay-as-bid) and glm-5 (8.41 under list prices). Lower: 3 of the 8 under list prices (2 with all 16 comparisons tested at once). We added this comparison after the first results were known.
- *The wording of the question.* On the same large rounds the 8 were asked again under the pivot rule, on one day, two runs each (28560 answers): as before; without the sentence that permits any figures; and with "State the true figures." in its place. True statements: 21.0 to 70.6 %, 43.1 to 95.8 % and 78.8 to 100.0 % of the valid answers. The surplus of the market lies below that of the queue for 7, 6 and none of the 8, and above it for 1, 2 and 7, with 95 % intervals. The predictions were written before the calls. On the small rounds the instruction helped all 8 too.
- *Controls.* Payments that make other statements best (twice and half the pivot payment, 100 more and 100 less for each order), a sentence without effect, and a question that describes no payment, on the 74 buyers of the small rounds. A corollary in Appendix A shows a best statement under each of these payments. Of the five, three move to the new best figures, one keeps the given ones and one lies between, while all five state the truth under the pivot rule: a true statement does not show which of the two a model does. Asked again without their tool's text, the three models of the first provider stay truthful under the pivot rule.
- *Limits.* The model and the way it is called are separated only in part: three of the five stay truthful without their tool on the small rounds, but whether the rest of the difference between the groups lies in the models, in reasoning (except for one of the three, on the small rounds), in the platforms or in the settings of a call is open. None of the 4 models with which a simpler rule reached more reaches a queue whose buyers choose by their true figures. The wordings were asked under the pivot rule alone, and the agents were given their figures; whether an instruction is enough where they have to estimate them was not tested. The rounds are drawn, not taken from a real market. In the trials every round is played by copies of one model; rounds with different models are put together from the same answers, and under none of the three rules is a difference to the mean of the single models shown.

**3. What papers by other authors make the most closely related contributions, and how is your paper related to them?**

*In journals:*

- *Kagel, Harstad and Levin (1987), Information impact and allocation rules in auctions with affiliated private values: a laboratory study, Econometrica 55(6), 1275–1304.* In the laboratory the dominant strategy described second-price auctions much less well than English auctions: prices persistently exceeded the predicted ones. We ask the corresponding question of language-model agents, in a market with urgency and scheduling, and add controls for why a statement is true.
- *Chen, Liu, Shan and Zhong (2023), The emergence of economic rationality of GPT, PNAS 120(51), e2316205120.* GPT's budget choices are largely consistent with utility maximisation, but less so when the choice is framed differently. We ask the next question for mechanism design: whether a model states given figures truly when the payment makes that a best answer.
- *Li (2017), Obviously strategy-proof mechanisms, American Economic Review 107(11), 3257–3287.* It characterises the mechanisms whose dominant strategy a cognitively limited agent can recognise. We measure how often language models give the dominant answer under a rule that is stated in words, and what the market loses when they do not.
- *R. Zhou, Li, Wu and Huang (2017), An efficient cloud market mechanism for computing jobs with soft deadlines, IEEE/ACM Transactions on Networking 25(2), 793–805.* Users bid a worth, a preferred finish time and a penalty for lateness in a truthful online auction. Our orders are close to theirs; our question is whether a language model that writes the bid follows the truthful rule.

*Recent preprints:*

- *Zhou, Zhang, Xu and Wu (2026), arXiv 2610.33728.* Agents report a confidence that decides who is selected, scored with and without a pivot charge, and are given a table of the expected utility of each report. Our agents state worth and urgency and are told the rule in words, without such a table; we measure what misstatements cost the market.
- *Gemp et al. (2026), arXiv 2610.22201.* Language-model workflows are coordinated by sequential auctions, with a small trained network placing the bids and truthful bidding enforced under the Vickrey rule. We measure what the language model itself states when nothing enforces the truth.
- *Shah et al. (2025), arXiv 2507.09083, and Zhu, Shah and Parkes (2026), arXiv 2609.36365.* These study how language-model bidders behave under different auction mechanisms and interfaces. We study a market with several orders, urgency and shared capacity, and add controls that help tell a model that follows the payment from one that returns the given figures.

**4. Have you published parts of your paper before, for instance in a conference?**

No part of this paper has been published. The suppliers' price schedules use an earlier bidding language of the author and others, published in an article (Bichler, Schneider, Güler and Sayal 2011, European Journal of Operational Research 214(1), 67–77) and in a doctoral thesis (TU München, 2011); what this paper reports, buyers with urgency under three payment rules and all experiments with language models, is not in that work. The market program, the raw answers, the working notes and earlier drafts of this article are in public repositories of the author; none of these is a publication in a journal or in proceedings.

---

## Herkunft

| Aussage | Quelle |
|---|---|
| Wortlaut der Frage: 28560 Antworten, Anteile, 7, 6 und keines unter der Warteschlange, 1, 2 und 7 darüber | auction, `agents/round76/auswertung76.py`, Aussagen A431 bis A436; Entwurf, Tabelle 5 |
| 4 von 8, 3 von 8, 3 von 8 bei Listenpreisen, vier Modelle der Werkzeuge | auction 98414d9, `agents/README.md`, `agents/intervalle.py`, Aussagen 1 bis 4 |
| 80 Runden, 595 Käufer; 74 Käufer, 30 Runden; Kontrollen | [entwurf-paper1.md](entwurf-paper1.md), Abschnitte 4, 5 und 8 |
| Kagel et al. | [literatur-jaamas-3.md](literatur-jaamas-3.md), Nachtrag 12.12. (ABS) |
| Chen et al., Li, R. Zhou et al. | Daten und Zusammenfassungen aus OpenAlex und Crossref, 22.12.; Li nur die Zusammenfassung (ABS). Von hier nicht ganz lesbar: Li (Archiv gesperrt). Qi et al. am 27.12. gestrichen, wie im Artikel |
| Scheffel et al. 2012 | am 27.12. gestrichen, wie im Artikel |
| Bichler et al. 2011 | Daten aus OpenAlex (META); die Gebotssprache nach der Dissertation des Autors (mediaTUM 1070477, Einleitung gelesen), dieselbe Regelform in `auction/less.py` |
| 1460 von 1462 | Summe über Tabelle 8 (bis 22.12. Tabelle 2) ohne die beiden Zeilen mit niedriger Stufe (22.12., Skript in der Sitzung: 220 + 222 × 5 + 74 + 56 von 222 × 6 + 74 + 56) |
| Fünf Modelle; 2380; 20,7 bis 68,9 %; Punkte je Regel; Warteschlange | Entwurf, Zusammenfassung, Tabellen 2, 4 und 5, C.6 |
| J. Zhou et al., Gemp et al. (FT) | [abschnitt2-paper1.md](abschnitt2-paper1.md), Belege |
| Antwort 4: der Artikel von 2011 enthält weder Käufer mit Dringlichkeit noch Versuche mit Sprachmodellen | Nutzer, 22.12.; in der Dissertation gesucht und nichts gefunden |
| Antwort 4: noch nichts veröffentlicht | Nutzer, 22.12.; ein späterer Vorabdruck auf arXiv wäre dort zu nennen |
| Shah et al., Zhu et al. | [entwurf-paper1.md](entwurf-paper1.md), Abschnitt 2; hier nicht neu gelesen |
