# Arbeiten aus Frage 9 des Gutachtens vom 27.12. und Probe des Neuheitssatzes

Anlass: `GEMINI_REVIEW_O71_20261227.md`, Frage 9; Nutzer am 27.12.: „Ja, schlag die Arbeiten aus dem Gutachten nach“.
Abgerufen am 27.12. über api.openalex.org, api.crossref.org und arxiv.org. Marken wie bisher (FT, ABS, META, SNIP, SEK).
Eingesetzt am 27.12. nach dem „Ja“ des Nutzers; die Sätze unten sind die Vorschläge davor, der Artikel weicht nach dem Lesen davon ab ([Bericht](gegenpruefung-jaamas-v4.md), dreiundzwanzigstes Lesen).

## Die 11 genannten Arbeiten

Alle 11 gibt es. Bei Pycia und Troyan heißt der Titel „A Theory of Simplicity in Games and Mechanism Design“.

| Arbeit | Fundstelle | Marke | Vorschlag |
|---|---|---|---|
| Porter 2004, Mechanism design for online real-time scheduling | EC 2004, 61–70, doi 10.1145/988772.988783 | ABS | aufnehmen: Aufträge mit Wert und Frist, die ein Agent falsch angeben kann, und eine Zahlung je Agent |
| Hajiaghayi et al. 2005, Online auctions with re-usable goods | EC 2005, 165–174, doi 10.1145/1064009.1064027 | ABS | aufnehmen: wiederverwendbare Kapazität wie Rechenzeit; wahre Angabe von Wert, Ankunft und Abgang ist dominante Strategie. Crossref und OpenAlex nennen nur den ersten Autor; die Mitautoren nach dem Eintrag der Harvard-Bibliothek und der Seite von Parkes (SNIP) |
| Wellman, Walsh, Wurman, MacKie-Mason 2001, Auction Protocols for Decentralized Scheduling | GEB 35(1–2), 271–303, doi 10.1006/game.2000.0822 | META (Zusammenfassung nur SNIP) | aufnehmen, nur als Nennung neben Wellman 1993 |
| Fish, Gonczarowski, Shorrer 2024, Algorithmic Collusion by Large Language Models | arXiv 2404.00806 | FT (Anhang A.6; früher Teile 1 und 2) | aufnehmen: Der Wortlaut des Prompts entscheidet, ob Modelle in Erstpreisauktionen weit unter ihrem Wert bieten |
| Pycia, Troyan 2023 | Econometrica 91(4), 1495–1526, doi 10.3982/ecta16310 | ABS | weglassen: Li 2017 trägt denselben Punkt |
| Nisan, Ronen 2001, Algorithmic Mechanism Design | GEB 35(1–2), 166–196, doi 10.1006/game.1999.0790 | META | weglassen: Bei uns nennen die Käufer Zahlen, die Anbieter sind nicht strategisch |
| Manning, Zhu, Horton 2024, Automated Social Science | arXiv 2404.11794 | FT (Abschnitte 3.4 und 4.1) | weglassen: offene aufsteigende Auktion mit Budgets, keine Angabe unter einer Zahlungsregel |
| Horton, Filippas, Manning 2023, Homo Silicus | arXiv 2301.07543 | ABS | weglassen: Modelle als Ersatz für Menschen ist nicht unsere Frage |
| Ausubel, Milgrom 2002, Ascending Auctions with Package Bidding | doi 10.2202/1534-5955.1019 | ABS | weglassen: keine aufsteigende Auktion bei uns, die Arbeit von 2005 ist zitiert |
| Parkes, Ungar 2000, Iterative Combinatorial Auctions | AAAI 2000, 74–81 (Ort nicht am Original geprüft) | ABS | weglassen, gleicher Grund |
| Nisan, Roughgarden, Tardos, Vazirani 2007, Algorithmic Game Theory | doi 10.1017/cbo9780511800481 | META | weglassen: Lehrbuch; bei Aussage 1 steht schon, dass wir das bekannte Argument nur anwenden |

## Zusätzlich gefunden

| Arbeit | Marke | Vorschlag |
|---|---|---|
| Lotfi, Ghrayeb 2026, Strategic Bidding in 6G Spectrum Auctions with Large Language Models, arXiv 2604.24156 | FT | aufnehmen: ein Modell (gpt-5-mini) in wiederholten Auktionen mit VCG-Zahlungen; berichtet Gewinnhäufigkeit und Nutzen, nicht den Anteil wahrer Gebote; die gezeigte Vorlage des Prompts nennt die Zahlungsregel nicht |
| Yan, Du, Jaques 2026, The Accidental AI Cartel, arXiv 2612.34046 (eingereicht 21.12.2026, „Published as a conference paper at ICLR 2027“) | FT (Abschnitte 1 bis 3.2 und 5.1, Tabelle 2) | aufnehmen: 2 Bieter, 50 Runden, Wechsel von Erstpreis zu Zweitpreis; „gemini still yields collusive outcomes often“, auch wenn die Regel genannt ist. Tabelle 2, Regel genannt: 0.996, 0.411 ± 0.667 und 1.000; der mittlere Wert ist sehr unsicher |
| Albayaydh, Zhao 2026, arXiv 2608.14613 | FT in Teilen (früher), heute ABS | nicht zitieren: von den Autoren am 23.11.2026 zurückgezogen; weiter keine neue Fassung |
| BLAST, arXiv 2604.12127 | FT in Teilen | weglassen: Der Aufbau „enforces“ wahres Bieten in der Zweitpreisauktion; gemessen wird also nicht, ob das Modell es von selbst tut |
| Lovén et al., arXiv 2603.05614 | ABS | weglassen: VCG für Dienste von Agenten, aber kein Modell, das eine Angabe wählt, in der Zusammenfassung |

## Neuheitssatz

Er hält nach dieser Suche. Gesucht: 11 Abfragen über die Zusammenfassungen auf arXiv (166 verschiedene Arbeiten, Titel
durchgesehen), 9 Abfragen über Titel und Zusammenfassungen bei OpenAlex ab 2024 (87 Titel aus passenden Zeitschriften und
Tagungen durchgesehen, darunter NeurIPS, ICML, ICLR, AAAI). Keine der gelesenen Arbeiten hat Wert und Zeitkosten als
Angabe, die drei Regeln, Kontrollen mit anderer bester Angabe und den Verlust an Effizienz zugleich.

Grenzen: OpenAlex gab bei „auction“ 200 von 247, bei „mechanism design“ 200 von 257 und bei „truthful“ 200 von 1041
Treffern zurück; dblp antwortete nicht. Die Programme von NeurIPS, ICML, ICLR, AAAI, JAAMAS und EC 2026 sind damit nicht
vollständig durchgesehen. Der Satz nennt sie deshalb weiter nicht.

## Vorgeschlagene Sätze (englisch, für Abschnitt 2)

<!-- neu -->
1. Nach dem Satz zu Mehta: Two studies change the payment rule in repeated auctions. Lotfi and Ghrayeb [arXiv 2604.24156 (FT)] let one model bid under VCG payments and report wins and utility, not how often its bids are true. Yan, Du and Jaques [arXiv 2612.34046 (FT)] let two bidders move from a first-price to a second-price rule; one of three models still often ends below the competitive price. In repeated first-price auctions, the wording of the prompt decides whether models bid well below their value or close to it [Fish, Gonczarowski and Shorrer, arXiv 2404.00806 (FT)].
2. Bei Wellman 1993: auctions for decentralized scheduling [Wellman et al. 2001 (META)]
3. Vor dem Satz zu R. Zhou et al.: Mechanisms for jobs whose owners may misstate a value and a deadline [Porter 2004 (ABS)], or a value and the times of arrival and departure [Hajiaghayi et al. 2005 (ABS)], are two decades old.
<!-- ende -->

Dafür entfallen:

<!-- weg -->
- Qi et al. [2026 (FT)] design an incentive mechanism with reputation for language-model agents and test it in simulation.
- When models negotiate with each other, the outcome moves with tactics such as pretended desperation [Bianchi et al., arXiv 2402.05863 (FT)], and stronger models sometimes lose to weaker ones [Davidson et al., arXiv 2401.04536 (FT)].
<!-- ende -->
