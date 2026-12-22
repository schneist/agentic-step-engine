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

## Wichtigster Fund: Vergleich mit arXiv 2610.33728

Zhou, Zhang, Xu, Wu, „Strategic Calibration in LLM Multi-Agent Systems“ (24.10.2026). Stand seit dem 8.12. in
[literatur-jaamas-2.md](literatur-jaamas-2.md), fehlt im Entwurf. Text und Anhang gelesen, die Beweise nicht nachgerechnet.

| | Zhou et al. | Paper 1 |
|---|---|---|
| Frage | Wie baut man eine Regel, unter der Agenten ihre Zuversicht wahr melden? | Melden Modelle wahr, wenn die Regel es zur besten Antwort macht, und was kostet es, wenn nicht? |
| Gemeldet | eine Wahrscheinlichkeit in [0, 1] | Wert und Zeitkosten von Aufträgen |
| Bezugsgröße | die vorher erfragte Zuversicht des Modells („an agent-local proxy rather than observable truth“) | die vorgegebenen wahren Zahlen |
| Zuteilung | die 2 höchsten von 6 Meldungen | Räumung mit Aufträgen, Anbietern, Plätzen und Reihenfolge |
| Zahlung | Ausgleich, Prüfung in Stichproben, Pivot-Zahlung und Bewertungsregel (APSM) | Pivot-Zahlung allein, gegen pay-as-bid und Listenpreise |
| Modelle | 3 (Qwen3-8B, Qwen3-4B, DeepSeek-V4-Pro), gemischt | 14, je Runde Kopien eines Modells |
| Ohne Rechenhilfe gefragt | nur neutral, ohne Zahlung und mit unpassender Bewertungsregel; **nie mit Pivot-Zahlung** | alle drei Regeln und die Kontrollen |
| Mit Rechenhilfe | Tabelle mit dem erwarteten Nutzen jeder Meldung, dazu Zuversicht und Meldungen der anderen | keine |
| Pivot-Zahlung ohne Bewertungsregel | nur mit Optimierer | der Kern der Arbeit, mit Modellen |
| Ergebnis | ohne Zahlung Zuversicht +0.218 (95 % 0.196 bis 0.249); mit Tabelle Abweichung 0.014 (APSM), 0.007 (CPS, ohne Pivot), 0.325 (unpassende Regel) | fünf fast immer wahr, acht in 20.7 bis 68.9 % der gültigen Antworten der großen Runden |
| Maß des Schadens | Güte der Suche und Diagnose, vor allem im Optimierer | verlorener Überschuss mit Meldungen der Modelle |
| Unsicherheit | Intervalle, über Anfragen gezogen | für Tabelle 2 bis 4 offen |

Was das heißt:

1. Die Neuheit bleibt, enger: Dort hat kein Modell eine Pivot-Zahlung bekommen, deren Folgen es selbst ausrechnen musste.
   „Erste Arbeit mit Sprachmodellen unter einer Pivot-Zahlung“ wäre dagegen falsch.
2. Die Ergebnisse passen zusammen, sind aber nicht in Zahlen vergleichbar: Kostet die Meldung nichts, übertreiben Modelle
   (dort die Zuversicht, hier etwa sonnet und opus den Wert unter Listenpreisen).
3. Dort folgen die Modelle der Regel ohne Pivot-Zahlung genauer: gleiche Zuteilung in 92.5 gegen 85.5 % der Anfragen
   (Unterschied −7.0 Punkte, 95 % −12.5 bis −1.5). Beide Regeln machen die Wahrheit zur besten Antwort. Das stützt „die
   einfachere Regel wird besser befolgt“, nicht „schlechter als pay-as-bid“.
4. Lesart für unsere acht: Ihnen könnte das Ausrechnen fehlen. Dort halfen Tabelle und passende Regel zusammen; die Tabelle
   allein half nicht (0.325). Ob sie unseren acht hülfe, ist nicht gemessen: ein Arm mit Nutzentabelle, nach dieser Fassung.
5. Übernehmen: Intervalle, die abhängige Antworten zusammen ziehen (dort je Anfrage, hier je Runde), und ein Satz, dass
   unser „keine Zahlung beschrieben“ und der wirkungslose Satz Kontrollen sind, aber keine wiederholte neutrale Frage.

## Vergleich mit Gemp et al., arXiv 2610.22201

Ganz gelesen (28 Seiten, 15.10.2026). Der Entwurf nennt die Arbeit in einem Satz ohne den wichtigsten Unterschied.

| | Gemp et al. | Paper 1 |
|---|---|---|
| Frage | Trägt ein Markt mehrstufige Aufgaben, und bleibt er für die Agenten lohnend? | Melden Modelle wahr, wenn die Regel es lohnt, und was kostet es, wenn nicht? |
| Wer bietet | ein kleines trainiertes Netz je Agent; das Sprachmodell macht nur die Arbeit | das Sprachmodell, dem die Regel in Worten gesagt wird |
| Gehandelt | der Zwischenstand der Aufgabe, von Agent zu Agent | Läufe für den ganzen Auftrag eines Käufers |
| Wahre Gebote | bei den Zweitpreisregeln vorgegeben („we enforce truthful bidding“) | gemessen |
| Regeln | Erstpreis, Zweitpreis, Zweitpreis ohne Zuschuss (CCV) | Clarke-Pivot, pay-as-bid, Listenpreise |
| Dringlichkeit, Reihenfolge auf Maschinen, Rabatte | keine | Wartekosten, Frist, Plätze, Mengenrabatt in 40 der 80 großen Runden |
| Aufgaben | wirklich ausgeführt | dem Modell beschrieben, nicht ausgeführt |
| Maß | Erfolg, Kosten, Gewinne | wahre Meldungen, verlorener Überschuss |

Folge: Die Hauptaussage bleibt unberührt. „Workflows von Agenten in einer Auktion“ ist nicht neu.

## Verbundvorteil und Cache

Anlass: Nutzer 22.12.: gemeint ist der Cache der Modelle, der die Fehlerkorrektur und Folgeaufgaben, die auf dem letzten
Schritt aufbauen, billiger macht. Der Folgeschritt setzt den Kontext des vorigen fort; der Anbieter hält ihn im Cache und
berechnet ihn beim Lesen billiger. Zwei eigene Messungen treffen das:

1. Folgeaufgabe (Versuch 57, [Anhang E](anhang-e.md), E.3): Eine Sitzung, die nach der Reparatur über dasselbe Projekt berichtet, kostet 13.9 % (haiku), 17.6 % (sonnet) und 18.4 % (opus) weniger als eine, die danach über ein anderes berichtet, in 10 von 10 Läufen je Modell. [Einheit: Läufe; Nenner: 10 Läufe je Modell; Art: Befund; Vergleich: ungleich (Bericht über dasselbe gegen ein anderes Projekt, dasselbe Modell, dieselben Läufe; der Beginn jeder Sitzung lag bis auf 24 Sitzungen von haiku im Cache)]
2. Aufteilung dazu: 70 % (haiku), 62 % (sonnet) und 62 % (opus) des Unterschieds sind Tokens, die in den Cache geschrieben oder daraus gelesen werden, 30, 38 und 38 % sind Ausgabe (`verbund-cache-anteil.py`, aus gerundeten Beträgen). [Einheit: Anteil; Nenner: der Unterschied aus Aussage 1, Mittel über 10 Läufe je Modell; Art: Rechnung; Vergleich: ungleich (dieselben zwei Arme wie Aussage 1, Cache warm)]
3. Fehlerkorrektur in ase (M#67, `findings.md`): Ursache und Reparatur in einer Sitzung statt in einzelnen Aufrufen ohne Verlauf, mit genau einer nicht bestandenen Abnahme und Korrektur je Lauf: haiku 17.9 % billiger (9 von 10 Paaren, p = 0.0215), sonnet 27.3 % (8 von 10, p = 0.1094), opus 4.7 % (6 von 10, p = 0.7539). Getrennt vom Zufall ist nur haiku; der Anteil der Korrektur allein ist nicht gemessen. [Einheit: Läufe; Nenner: 10 Paare je Modell; Art: Befund; Vergleich: ungleich (Sitzung gegen Aufrufe ohne Verlauf, dasselbe Modell, abwechselnd; System-Prompt beider Arme im Cache)]
4. Der Vorteil hängt an der fortgesetzten Sitzung: Ein frischer Bericht nach der Reparatur, im selben Verzeichnis, kostet nur 10.3 % (haiku), 1.3 % (sonnet) und 1.8 % (opus) der ganzen Ersparnis weniger als ein Bericht allein, bei haiku mit Läufen, deren Cache kalt war (Tabelle E.15). [Einheit: Betrag; Nenner: 10 Läufe je Modell; Art: Rechnung; Vergleich: ungleich (Bericht nach der Reparatur gegen Bericht allein, dasselbe Modell, Cache bei haiku in 2 Läufen kalt)]
5. Der Cache trägt den größeren Teil des Verbundvorteils. Andere Lesart: Das Modell liest weniger neu ein und schreibt weniger, auch ohne Preisnachlass des Cache. Probe: nicht getrennt; es fehlt dieselbe Serie ohne Cache. Im Text: „a split of the bill, not a cause“. [Einheit: Läufe; Nenner: 10 Läufe je Modell; Art: Lesart; Vergleich: ungleich (dieselben zwei Arme wie Aussage 1, Cache warm)]

Was daraus folgt:

- **Verbindung zur Dringlichkeit (Überlegung, nicht gemessen).** Der Cache verfällt. Wer den Folgeschritt später oder bei
  einem anderen Anbieter ausführt, verliert den Vorteil. Warten kostet dann nicht nur den Käufer etwas, sondern macht
  auch die Arbeit teurer. In unserem Markt fehlt beides. Continuum (Li et al.) zeigt die technische Seite: Pausen
  zwischen den Schritten lassen den Cache verloren gehen, darum hält es ihn für eine begrenzte Zeit fest.
- Neu ist der Cache in einer Auktion nicht. Harris et al. planen so, dass gemeinsame Anfänge im Cache bleiben, mit
  VCG-Zahlungen; IEMAS rechnet den Cache mehrzügiger Gespräche in eine Zuordnung mit Clarke-Pivot-Zahlung ein. In beiden
  schreibt kein Sprachmodell das Gebot.
- Unser Markt kennt nur den Mengenrabatt. Ein Nachlass für den Folgeschritt beim selben Anbieter, der nach einer Zeit
  verfällt, wäre eine Änderung der Gebotssprache und des Lösers in auction; Aufwand nicht geprüft.
- **Entschieden (Nutzer 22.12.: „Ja, Cache nur als Motiv, verfallender Nachlass ins zweite Paper“):** In Paper 1 ist der
  Cache Motiv und Grenze, kein Ergebnis. Der verfallende Nachlass für Folgeschritte gehört in Paper 2. Die Änderung in
  auction und bezahlte Läufe dafür sind damit nicht freigegeben; sie fragen den Nutzer einzeln.

Vorschlag für Abschnitt 3 (englisch), nach dem Satz zum Mengenrabatt:

> *Why a discount.* An agent's next step often builds on its last one: it corrects a failed attempt, or reports on what it
> has just done. If it continues the same session, the provider still holds the earlier context in a cache and charges less
> for it; on agent sessions prompt caching has been measured to cut the bill by 41 to 80 % [Lumer et al., arXiv 2601.06007
> (FT)]. In our own sessions on three small repair tasks, one session that repairs a task and reports on it cost 38.4 to
> 42.4 % less than two sessions. Reporting on the project just repaired, rather than on another one, made the session 13.9
> to 18.4 % cheaper; 62 to 70 % of that difference is input written to or read from the cache and the rest is output, a split of the
> bill, not a cause (Appendix E). A quantity discount expresses what any two runs share. It does not express what a
> follow-up step gains from the step before it, nor that a cache is kept for a limited time only
> [Li et al., arXiv 2511.02230 (FT)]; our market leaves both out, and its discounts are drawn, not fitted to these sessions.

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

Statt des Satzes über Gemp et al., und direkt nach Harris et al.:

> Liu et al. [arXiv 2603.17302 (FT)] assign requests to agents with Clarke pivot payments and count what a warm cache
> saves; their bidding strategies are simulated. Gemp et al. [arXiv 2610.22201 (FT)] coordinate language-model workflows by
> sequential auctions. The bids come from small trained networks, not from the language models, and truthful bidding is
> imposed under the second-price rules; whether a language model told such a rule would follow it is the question we measure.

Neuer Absatz nach „Language models as bidders“:

> **Language models as economic agents.** STEER [Raman et al., arXiv 2402.09552 (FT)] scores 14 models on elements of
> economic rationality, among them the choice of an incentive-compatible mechanism. Chen et al. [arXiv 2305.12763 (FT)]
> find the budget choices of GPT largely consistent with utility maximisation, but markedly less so when prices are framed
> differently. When models negotiate with each other, the outcome moves with tactics such as pretended desperation
> [Bianchi et al., arXiv 2402.05863 (FT)], and stronger models sometimes lose to weaker ones [Davidson et al., arXiv
> 2401.04536 (FT)]. These studies ask whether a model chooses or bargains well; we ask whether it states given figures
> truly when the payment makes that a best answer.
>
> Nearest to our question, Zhou et al. [arXiv 2610.33728 (FT)] study agents that report a confidence which decides who is
> selected. Asked without help, the models inflate it. Given their reference confidence, the competing reports and a table
> of the expected utility of each possible report, they come close to the truth under two compensated scoring rules, one
> with a Clarke pivot charge and one without; the rule without the charge is followed slightly more exactly. The pivot
> charge without a score is evaluated with an optimiser only. Our agents state worth and urgency, are told the payment rule
> in words, and work out for themselves what it implies.

Neuheitsaussage (ersetzt den Satz mit dem TODO):

> To our knowledge, from a search of arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025 and the titles and abstracts of
> EC 2023 to 2025 (not EC 2026), no published work puts language-model agents under a free, a charged and a pivotal price of a statement of
> worth and urgency, with controls that make other statements best, and measures the efficiency lost.

„across ways of calling“ ist gestrichen: Modell und Weg sind nicht getrennt (Rahmen vom 22.12.).

Suche in den EC-Bänden (22.12., `knowledge/o71/ec-suche.py`, OpenAlex): 564 Arbeiten, 25 mit einem Wort zu Sprachmodellen
oder KI in Titel oder Zusammenfassung (2023: 160 und 1; 2024: 203 und 10; 2025: 201 und 14). Die 25 Titel sind gelesen,
dazu die Zusammenfassungen der 8 nächsten; keine davon beschreibt Sprachmodelle, die unter verschiedenen Zahlungsregeln
melden. Am nächsten: „Large Language Models as Simulated Economic Agents“ (2024, 10.1145/3670865.3673513), „Can LLMs
Mimic Human-Like Mental Accounting and Behavioral Biases?“ (2024, 10.1145/3670865.3673632) und „Latent Neural Coupling
of Risk and Time Preferences in LLMs“ (2025, 10.1145/3736252.3742588), alle zu wirtschaftlichem Verhalten ohne
Mechanismus. Eine Arbeit ohne eines der Suchwörter fände die Suche nicht. Der Band 2026 war in Crossref und OpenAlex
nicht zu finden; er steht darum im Satz als nicht durchsucht.

Nachtrag 22.12. für Abschnitt 2, weil das Informationsblatt nach Zeitschriften fragt (alle drei nur als Zusammenfassung gelesen, ABS; im Entwurf am 22.12. zu einem Absatz mit Scheffel et al. 2012 und Bichler et al. 2013 verbunden, der dort maßgeblich ist):

> People do not always play a dominant strategy either: in the laboratory, prices in second-price auctions persistently
> exceeded the predicted ones [Kagel, Harstad and Levin 1987 (ABS)]. Why they miss it has been studied as a property of the mechanism: Li [2017 (ABS)] calls a strategy
> obviously dominant if a cognitively limited agent can recognise it as such. For language-model agents, Qi et al. [2026
> (ABS)] design an incentive mechanism with reputation and test it in simulation.

- Kagel, J. H., Harstad, R. M., Levin, D. (1987). Information Impact and Allocation Rules in Auctions with Affiliated Private Values: A Laboratory Study. *Econometrica* 55(6), ab S. 1275. doi 10.2307/1913557.
- Li, S. (2017). Obviously Strategy-Proof Mechanisms. *American Economic Review* 107(11), 3257–3287. doi 10.1257/aer.20160425.
- Qi, M., Zhu, T., Zhang, L., Li, N., Tan, Y., Zhou, W. (2026). Toward Transparent and Incentive-Compatible Collaboration in Decentralized LLM Multi-Agent Systems: A Blockchain-Driven Approach. *IEEE Transactions on Network Science and Engineering* 13, 6706–6720. doi 10.1109/tnse.2026.3659486.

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
| Zhou et al., arXiv 2610.33728 | Tabelle 1 (ohne Hilfe), Tabelle 2 (mit Tabelle der Nutzen), Anhang „Tool-assisted LLM reporting“ (was das Modell sieht) und „RQ2“ („controlled mechanism analyses rather than evidence of unaided LLM behavior“) |
| Gemp et al. | Abschnitt 3.5: „The reinforcement learning process solely trains a lightweight MLP for each agent“; „For Vickrey and CCV, we enforce truthful bidding“ |
| Liu et al., arXiv 2603.17302 (IEMAS) | Zusammenfassung: „a VCG-based bipartite matching mechanism“, „explicitly leveraging KV cache-affinity“; Abschnitt 5.4: „We simulate four agent bidding“ strategies. In Teilen gelesen, Beweise nicht geprüft |
| Lumer et al. | Zusammenfassung: „prompt caching reduces API costs by 41-80%“, „over 500 agent sessions“ |
| Li et al., arXiv 2511.02230 (Continuum) | Zusammenfassung: „introducing pauses that prevent effective KV reuse across turns“, „When the TTL expires, the KV cache can be automatically evicted“. Anfang gelesen |



## Literaturliste

Bibliografische Daten von arXiv, Crossref oder OpenAlex, oder aus [literatur-jaamas-2.md](literatur-jaamas-2.md).

- Bianchi, F., Chia, P. J., Yuksekgonul, M., Tagliabue, J., Jurafsky, D., Zou, J. (2024). How Well Can LLMs Negotiate? NegotiationArena Platform and Analysis. arXiv 2402.05863.
- Chen, Y., Liu, T. X., Shan, Y., Zhong, S. (2023). The emergence of economic rationality of GPT. *PNAS* 120(51), e2316205120. doi 10.1073/pnas.2316205120 (gelesen als arXiv 2305.12763).
- Clarke, E. H. (1971). Multipart pricing of public goods. *Public Choice* 11(1), 17–33. doi 10.1007/bf01726210.
- Davidson, T. R., Veselovsky, V., Josifoski, M., Peyrard, M., Bosselut, A., Kosinski, M., West, R. (2024). Evaluating Language Model Agency through Negotiations. *ICLR 2024*. arXiv 2401.04536.
- Elmachtoub, A. N., Kanoria, Y., Tan, J. Y. (2026). Joint Service Depth and Priority Design in Queueing Systems. arXiv 2610.33334.
- Fradkin, A., Krishnan, R. (2026). MarketBench: Evaluating AI Agents as Market Participants. arXiv 2604.23897.
- Gemp, I., Trivedi, S., Fisch, A., Huot, F., Kaisers, M., Lapata, M., Cohen, W. W., Agarwal, A., Larson, K., Eisenstein, J. (2026). Decentralized LLM Workflows via Sequential Auctions. arXiv 2610.22201.
- Groves, T. (1973). Incentives in teams. *Econometrica* 41(4), 617 (letzte Seite weder in OpenAlex noch in Crossref; auf der Seite des Verlags nachzusehen). doi 10.2307/1914085.
- Harris, K., Prasad, S., Trockman, A., Haghtalab, N., Jordan, M. I. (2026). Inference Auctions. arXiv 2609.40070.
- Lai, K., Rasmusson, L., Adar, E., Sorkin, S., Zhang, L., Huberman, B. A. (2004). Tycoon: an Implementation of a Distributed, Market-based Resource Allocation System. arXiv cs/0412038.
- Li, H., He, R., Mang, Q., Zhang, Q., Mao, H., Chen, X., Zhou, H., Zhang, H., Cheung, A., Gonzalez, J., Stoica, I. (2026). Continuum: Efficient and Robust Multi-Turn LLM Agent Scheduling with KV Cache Time-to-Live. arXiv 2511.02230 (Fassung 7).
- Liu, H., Guo, C., Li, Y., Wang, M., Lou, J., Yuan, S., Zhou, H., Wu, C., Li, J. (2026). IEMAS: An Incentive-Efficiency Routing Framework for Open Agentic Web Ecosystems. arXiv 2603.17302.
- Liu, X., Li, H., Li, S., Fang, H., Xu, F., Shi, F., Evans, J. (2026). Markets, Not Planners: Decentralized Orchestration of LLM Agents with Private Information. arXiv 2608.23867.
- Lumer, E., Nizar, F., Jangiti, A., Frank, K., Gulati, A., Phadate, M., Subbiah, V. K. (2026). Don't Break the Cache: An Evaluation of Prompt Caching for Long-Horizon Agentic Tasks. arXiv 2601.06007.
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
- Zhou, R., Li, Z., Wu, C., Huang, Z. (2017). An Efficient Cloud Market Mechanism for Computing Jobs With Soft Deadlines. *IEEE/ACM Transactions on Networking* 25(2), 793–805. doi 10.1109/tnet.2016.2609844 (Heft vom April 2017 nach Crossref, online 2016; der Text verweist mit „2016“, anzugleichen).
- Zhu, K., Shah, A., Parkes, D. (2026). Engineering Simplicity: Simple Mechanism Interfaces Steer LLM Agents. arXiv 2609.36365.

## Entscheidungen des Nutzers, 22. Dezember

- **Hauptaussage angenommen:** „Eine Regel, die Wahrheit belohnt, macht Agenten nicht von selbst ehrlich. Bei 4 von 8 Modellen brachte eine einfachere Regel mehr, welche, hängt vom Modell ab.“ Im Text steht dabei, dass 3 der 8 bleiben, wenn alle 16 Vergleiche zugleich geprüft werden (auction 98414d9, `agents/intervalle.py`, Aussagen 1 und 2). Titel, Hauptaussage und Zusammenfassung gehen trotzdem zuerst an den unabhängigen Leser.
- **Repositories:** ase und auction sind gewollt öffentlich. Der Punkt „auction öffentlich machen“ ist damit erledigt.
- **KI-Nutzung:** Wortlaut angenommen (Abschnitt unten).
- **Finanzierung und Interessenkonflikte:** Nutzer: „Keine Finanzierung, selbst bezahlt, keine Interessenkonflikte“ (Text unten).
- **Offen beim Nutzer:** ob der Zusatz zur eigenen Prüfung zutrifft; wie die Angabe „selbst bezahlt“ zum Konto der Organisation passt.

## Erklärung zur KI-Nutzung (22. Dezember, Wortlaut vom Nutzer angenommen)

Angenommen ist der erste Text. Der Zusatz zur eigenen Prüfung ist nicht bestätigt und bleibt draußen, bis der Nutzer ihn ausdrücklich bestätigt; der Satz im Entwurf, der Autor habe jede Aussage und Zahl geprüft, entfällt mit dem neuen Text.

Springer verlangt die Offenlegung im Methodenteil ([S1]) und untersagt, Hypothesen, Auswertungen oder Schlüsse eines Modells als menschlich auszugeben ([S4]); Belege in [literatur-jaamas-3-bericht.md](literatur-jaamas-3-bericht.md), Abschnitt f. Der Text gehört daher in Abschnitt 5, am Ende nur ein Verweis. Der Satz im Entwurf nennt nur das Schreiben; Code, Auswertung und Literatursuche fehlen dort.

> **Use of language models in this work.** Apart from being the subjects of the experiments, language models assisted throughout the research. Using Claude Code, a coding assistant based on Anthropic's Claude models, the author had the market, the experiment scripts and the analyses programmed, literature searched and summarised, and the text of this article drafted. The assistant also proposed experiments, controls and interpretations of the results. Language models were further used to criticise drafts; these readings do not replace peer review. The author set the research question, decided which experiments to run and which claims to make, and approved the final text. The figures in the tables are computed by the published scripts from the stored answers. Three of the models studied (haiku, sonnet and opus) come from the provider of the assistant. No language model is an author; the author takes full responsibility for the content.

Nur wenn es bei der Einreichung zutrifft, vor dem letzten Satz:

> The author checked the statements and figures of the article against the scripts and the result files, and the cited passages against their sources.

Verweis am Ende: „**Use of language models.** See Section 5.“ Nicht vom unabhängigen Leser gelesen; der Entwurf ist nicht geändert.

## Finanzierung und Interessenkonflikte (22. Dezember, nach Angabe des Nutzers)

> **Funding.** This research received no external funding. The costs of the work were borne by the author.
>
> **Competing interests.** The author has no competing interests to declare that are relevant to the content of this article.

**Vor dem Einbau zu klären:** Laut Entwurf (Abschnitt 5) lief ein Teil der Versuche über das Konto einer Organisation. Hat sie diese Aufrufe bezahlt, stimmt der zweite Satz zur Finanzierung nicht; dann lautet er:

> The costs of the work were borne by the author, except for the calls made through an account provided by an organisation (Section 5), which had no role in the design, the analysis or the decision to publish.

Der letzte Halbsatz nur, wenn er zutrifft.
