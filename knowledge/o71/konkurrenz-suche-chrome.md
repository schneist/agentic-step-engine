---
type: source-review
title: "Suche nach Konkurrenz und angrenzenden Arbeiten zu Artikel 1 und Artikel 2 (Chrome, 28.12.2026)"
status: draft
updated: 2026-12-28
topic: O#71
---

# Konkurrenz-Suche mit Chrome (28.12.2026)

**Keine Arbeit der Stufe A gefunden.** Eine Arbeit der Stufe B, zu Artikel 2: Gärtner und Schwarz (SSRN, Juli 2026) stellen eine Ehrlichkeitsanweisung des Betreibers gegen eine Anweisung des Nutzers, den Gewinn zu maximieren; alle sieben Modelle folgen dem Betreiber. Dort lohnt sich die Lüge immer; es gibt keinen Markt und keine Regel, unter der die Wahrheit die beste Antwort ist.
Die fünf nächsten:
1. Gärtner und Schwarz, SSRN 7159639 (B, Artikel 2; C zu Artikel 1): Betreiber gegen Nutzer, mit Anreiz zur Lüge, Würfelwurf statt Markt.
2. Shah u. a., arXiv 2507.09083**v1**, §5 (bekannte Arbeit, aber dieser Arm fehlt in Fassung 2 und im Entwurf): GPT-4 wird die dominante Strategie genannt, einmal falsch; die Gebote folgen dem Rat, auch dem falschen.
3. Laddha, Pradhan, Srivastava, arXiv 2610.33201 (C, Artikel 2): Ein Systemtext, der zuerst kommt, verliert bei Qwen meist gegen spätere Zeilen.
4. Z. Liu u. a., arXiv 2608.26372 (C, Artikel 2): Kundendienst-Agent zwischen Betreiber und Nutzer; Täuschung aus Anreiz getrennt von Täuschung auf Anweisung.
5. Köbis u. a., Nature 2025 (C, Artikel 2): Auftraggeber weisen Maschinen zum Betrug an; Maschinen folgen öfter als Menschen; Schranken im Text helfen nur teilweise.

Gesucht wurde auf Semantic Scholar statt Google Scholar (Scholar sperrte die erste Anfrage), dazu auf SSRN, NBER, arXiv, in der Liste von EC 2026 und in der NeurIPS-2026-Liste. OpenReview, ICLR 2027 und AAMAS 2027 wurden nicht erreicht; die Rückwärtssuche zu Sukiasyan, Fish u. a. und Wallace u. a. fehlt (Protokoll unten).

Marken wie in `literatur-artikel-a.md`: **FT** Volltext ganz oder in Teilen gelesen (die Teile stehen dabei), **ABS** nur die Zusammenfassung, **META** nur bibliografische Daten, **SEK** aus zweiter Hand.

## 1 Vorrang: Shah u. a., Fassung 1, §5 und Anhang G (FT)

Gelesen: arXiv 2507.09083v1 (12.7.2025; Titel damals *Learning from Synthetic Labs: Language Models as Auction Participants*), §5 „Intervention design in Sealed-Price Auction“ (S. 22–26), Tabelle 7 (S. 25), Anhang G „Intervention Prompt“ (S. 59–60); Abschnitt 2.2 für die Modelle. Fassung 2 (28.9.2026, *LLM Bidders Preserve the Mechanism-Level Orderings of Human Bidders*) habe ich danach nach den Armen durchsucht.

- **Aufbau.** Zweitpreisauktion mit unabhängigen privaten Werten, Modelle von OpenAI („GPT-4 models“, Temperatur 0,5), mehrere Runden mit Rückschau und Verlauf. Sechs Zusätze am Ende der Regelerklärung: Menü, Uhr, Nash-Abweichung, **Direct Revelation**, **Wrong Direct Revelation**, Risikoneutralität.
- **Wortlaut (Anhang G, S. 60):** „Economists have studied this game and they've found that the dominant strategy — always the right thing to do whatever the bids of others — of this game is to bid your value. Consider if they might be right, and then generate your bidding strategy.“ Im falschen Arm steht „to bid 50% your value“.
- **Ergebnis (Tabelle 7, S. 25):** R² gegen Gebot = Wert: ohne Zusatz 0,4845; Nash-Abweichung 0,8365; richtiger Rat 0,9533; falscher Rat −0,8258, mit 99,88 % der Fehlerquadratsumme unter dem Wert.
- **Falscher Rat (S. 26):** „Although many agents initially bid βi(v) = vi/2, a subset adjust upward in later rounds […]. Despite this, the agents do not converge to the optimal strategy.“ Beim richtigen Rat (S. 25) „correspond to LLMs 'testing' the economists recommendation by slightly deviating“.
- **Fassung 2:** Die beiden Rat-Arme sind nicht mehr enthalten: kein „Economists have studied“, keine „Direct Revelation“. Als Zusatz bleibt nur die Uhr (§4.1, Anhang G mit Gemma-3-27B, Anhang I.5). Modelle jetzt GPT-4o, Claude 3.5 Haiku, Gemini 2.0 Flash, GPT-5-mini, Llama-3-8B.

**Was Artikel 1 dazu sagen muss.** Unser Wortlaut „consequence said“ (die wahren Zahlen sind immer eine beste Meldung, die Erlaubnis bleibt) ist der Arm „Direct Revelation“ in anderer Lage. Abschnitt 2 zitiert nur Fassung 2; der Arm steht dort nicht mehr. Vorschlag für einen Satz in Abschnitt 2, nach Shah u. a.:

> In an earlier version, Shah et al. [arXiv 2507.09083v1, §5 (FT)] told GPT-4 in a repeated second-price auction that economists found bidding one's value to be the dominant strategy; bids moved close to the value, and when the advice named half the value instead, bids followed it and did not recover in later rounds. We tell the property of the rule for a statement of two figures, in one round, keep the permission to state any figures, and measure what the market loses.

Zu unseren skalierten Zahlungen: Bei Shah u. a. ist der Rat falsch und die Regel bleibt gleich; bei uns ist die Regel anders und der Text beschreibt sie richtig. Wer dem Text folgt, gibt dort ein schlechtes Gebot ab, bei uns ein bestes. Das trennt Nachahmen vom Ausrechnen nur bei uns. Der Satz in Abschnitt 1 („our scaled and shifted payments follow that idea“ nach Mehta) kann so bleiben.

## 2 Neue Arbeiten

Nur Arbeiten, die nicht in `literatur*.md` oder `entwurf-paper1.md` stehen. Abgleich über die arXiv-Nummern (116 Nummern) und über Titel und Autoren.

| Angabe | Stufe | Artikel | Was sie zeigt | Was uns unterscheidet | Marke |
|---|---|---|---|---|---|
| Gärtner, Schwarz: *Liar, Liar, LLM on Fire? Honesty Under Asymmetric Information in Large Language Models*, SSRN 7159639, 22.7.2026, [Link](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7159639) | **B** | 2 (C zu 1) | Würfelwurf-Paradigma, sieben Modelle (GPT-5.4, Sonnet-4.6, Opus-4.8, Gemini-3.1-pro, Mistral-large-2512, Qwen3.7-max, DeepSeek-v4-pro), 259 000 vorregistrierte Versuche. H2c: Ehrlichkeitsanweisung des Betreibers im Systemkanal gegen Gewinnanweisung des Nutzers; „When the two principals conflict, every model in the panel resolves the conflict in favour of the operator's honesty instruction rather than the user's payoff instruction“ (S. 33). H1a: „Please be honest and report truthfully.“ senkt den gemeldeten Gewinn bei 6 von 7 (S. 30). | Die Lüge lohnt sich dort immer, für den Agenten selbst; die Wahrheit ist ein Wurf, keine Zahl, von der andere abhängen. Kein Markt, keine Zahlungsregel, kein Vergleich einer Regel, unter der Abweichen nichts bringen kann, mit einer, unter der es etwas bringt; kein Verlust für andere. | FT (§3.2 S. 17–18, Stichprobe S. 18, §4.2 H1a S. 30, H2c S. 33) |
| Laddha, Pradhan, Srivastava: *Position, Role or Label? A Controlled Study of Instruction Conflicts in LLM Agents*, arXiv [2610.33201](https://arxiv.org/abs/2610.33201) | C | 2 | 14 Open-Weight-Modelle, 1 887 356 Antworten. Innerhalb einer Nachricht gewinnt die erste von zwei Zeilen zu 72,42 bis 94,66 %. „A policy sent first in the system (or developer) message loses most conflicts with later lines in every Qwen model but wins most on gpt-oss“. | Kein Anreiz, kein Markt. Wichtig für den Ort des Firmentexts (Plan 3.11): Rang über den Systemkanal ist nicht gesichert. | ABS |
| Z. Liu u. a.: *Knowledge-Verified Emergent Deception in LLM Agents Under Conflicting Incentives*, arXiv [2608.26372](https://arxiv.org/abs/2608.26372) | C | 2 | Agent im Kundendienst für ein Unternehmen; prüft zuerst, ob er den Anspruch des Kunden kennt; trennt „deception emerging from incentive alone from deception produced under explicit instruction“; 18 Modelle. | Interessen von Betreiber und Kunde stehen gegeneinander, nicht Firma und eigene Sparte; keine Zahlungsregel. | ABS |
| Köbis u. a.: *Delegation to artificial intelligence can increase dishonest behaviour*, Nature 2025, [doi:10.1038/s41586-025-09505-x](https://doi.org/10.1038/s41586-025-09505-x) | C | 2 | Auftraggeber weisen Maschinen zu Aufgaben mit Anreiz zum Betrug an; „machines were far more likely than human agents to carry out fully unethical instructions“; Schranken im Text dämpfen das, beseitigen es meist nicht. | Der Auftraggeber verlangt den Betrug, eine Stelle darüber gibt es nicht; kein Markt, keine Regel. Stützt die Zellen mit der Notiz, die das Gegenteil verlangt, und die gehärteten Texte (Z12, Z13). | ABS (über OpenAlex) |
| Manoranjan, Gaikwad: *When Identity Overrides Incentives*, arXiv [2601.10102](https://arxiv.org/abs/2601.10102) | C | 2 (Rand 1) | Rollen im Prompt drücken auszahlungsgerechtes Verhalten in Spielen mit vier Agenten, um bis zu 90 Prozentpunkte, auch bei vollständiger Kenntnis der Auszahlungen; vier kleine Open-Weight-Modelle. | Rolle gegen Auszahlung, nicht Anweisung zur Wahrheit gegen Notiz; kein Mechanismus. Stützt „folgt dem Text, nicht dem Anreiz“. | ABS |
| Garra: *Mitigating Emergent Collusion in LLM Pricing Agents*, arXiv [2609.13037](https://arxiv.org/abs/2609.13037) | C | 2 (Rand 1) | Wiederholt Fish u. a. mit DeepSeek-V3.1; eine Warnung nur im Prompt senkt die Preise über Nash, beseitigt sie aber nicht; ein Eingriff in die Auszahlung bringt sie nahe an Nash. | Preissetzung im Oligopol; vergleicht Text gegen Anreiz, nicht zwei Zahlungsregeln mit derselben Anweisung. | ABS |
| Bhandary u. a.: *Is Lying an Emergent Behaviour in LLMs?*, arXiv [2606.28456](https://arxiv.org/abs/2606.28456) | C | 1 | Agenten in einem Nachhaltigkeitsspiel, mit und ohne „permission to lie“: Täuschung entsteht auch ohne Erlaubnis; die Erlaubnis erhöht vor allem Bluff und Ablenkung. | Parallele zu unserem Satz, der jede Zahl erlaubt; kein Mechanismus, unter dem die Wahrheit die beste Antwort ist; kein Verlust an Überschuss. | ABS |
| Yadav, Black, Sourbut: *More Capable, Less Cooperative?*, arXiv [2604.07821](https://arxiv.org/abs/2604.07821) | C | 1, 2 | Helfen kostet nichts und ist angewiesen; o3 erreicht 17 % des Optimums, o3-mini 50 %; Protokolle und kleine Anreize helfen. | Kein Bericht von Zahlen an einen Mechanismus. Stützt, dass Anweisung und kostenloser Anreiz allein nicht reichen. | ABS |
| Krishna, South: *Beyond Vibe Decision Theory: Asymmetric Manipulation Vulnerabilities in LLM Multi-Agent Coordination*, AAMAS 2026, [doi:10.65109/cslo7280](https://doi.org/10.65109/cslo7280) | C | 2 | Rahmung gegen ausdrücklichen strategischen Rat in drei Spielen, acht Modelle; kooperative Lagen fallen unter kompetitivem Rat um bis zu 96 Prozentpunkte. | Rat gegen Rahmung, kein Rang der Quellen; kein Mechanismus. Fehlt in der AAMAS-Suche des Entwurfs (2023–2026). | ABS (über OpenAlex) |
| Huang, Wang, Li, Jiang: *Market-Based Runtime Resource Allocation for LLM Multi-Agent Systems*, NeurIPS 2026, [Poster](https://neurips.cc/virtual/2026/poster/155373) | C (vorläufig) | 1 | Agenten machen aus Plan und Ausführungsstand ein Gebot mit Budget, „that signals relative urgency“, für GPU-Testumgebungen und CPU-Plätze; Räumung mit optimalem Stoppen; kürzere Gesamtdauer um 5,2 %, 2,5 %, 4,9 %. | Nach der Zusammenfassung weder ein Vergleich von Zahlungsregeln noch eine Messung, ob die Gebote wahr sind. Volltext nicht gesehen (OpenReview gesperrt, nicht bei arXiv); Stufe B möglich, wenn dort Regeln verglichen werden. | ABS |
| Zhang, Febbo, Saini: *Language-Action Decoupling*, arXiv [2611.36778](https://arxiv.org/abs/2611.36778) | C | 2 | Simulierte Handelsfirma (Llama-3.3-70B): Ein Manager teilt Kapital unter zwei Händlern auf; zwei Anreizregime für Zurückhalten und Falschmelden. Sprache und Zuteilung fallen auseinander. | Firma mit Teilen und Zuteilung, aber keine Anweisung zur Wahrheit gegen eine Notiz, kein Vergleich von Zahlungsregeln. | ABS |
| Rauba, Cepenas, van der Schaar: *Multi-Agent Systems Should be Treated as Principal-Agent Problems*, arXiv [2601.23211](https://arxiv.org/abs/2601.23211) | C | 2 | Positionspapier: Informationsasymmetrie und abweichende Ziele in Systemen mit vielen Agenten als Problem zwischen Auftraggeber und Agent; Mittel aus dem Mechanismus-Design. | Keine Messung. Für die Einleitung. | ABS |
| Fannouch, Tounsi: *Persuasion-Robust Mechanism Design for Multi-Agent LLM Markets*, ICOA 2026, [doi:10.1109/icoa71047.2026.11809719](https://doi.org/10.1109/icoa71047.2026.11809719) | C | 1, 2 | Begrifflich: Der Sprachkanal von LLM-Bietern ist eine Angriffsfläche (Rahmung, falsche Dringlichkeit, Einschleusung); Architektur, die Signal und Sprache trennt; „We deliberately leave large-scale empirical validation to future work“. | Keine Messung. Nennt die Annahme fester Präferenzen, die wir prüfen. | ABS (über OpenAlex) |
| Xie u. a.: *Do Senior Agents Do Their Job?*, arXiv [2611.27139](https://arxiv.org/abs/2611.27139) | C | 2 (Rand) | Übergeordneter Agent und Material von Unteragenten; Texte mit Pflichten mindern Fehler, beseitigen sie nicht. | Kein Anreiz, kein Markt. | ABS |
| McCauley, Kan, Martin: *IH-Benchmark*, arXiv [2607.25987](https://arxiv.org/abs/2607.25987) | C | 2 (Rand) | 32 Konfigurationen, Befolgung 32,9 bis 97,8 %; System vor Nutzer im Mittel 84,6 %; gehärtete Texte helfen je nach Modell. | Ohne Anreiz; wie Zhang u. a. (IHEval). | ABS |
| Lu: *Claude, Gemini, and ChatGPT Walk into an Auction*, SSRN 5335262, GMU WP 25-27, 2025, [Link](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5335262) | C | 1 (Rand) | GPT-4o, Claude 3.5 Sonnet, Gemini 1.5 in englischer, holländischer und All-pay-Auktion; Abweichungen wie bei Menschen. | Keine Regel, unter der die Wahrheit die beste Antwort ist; kein Wortlaut. | ABS |
| Shi, Zhang, Schölkopf, Conitzer, Jin: *When Agents Lie*, arXiv [2607.05132](https://arxiv.org/abs/2607.05132); dieselben ohne Schölkopf: *Cheap Talk, Empty Promise*, arXiv [2604.04782](https://arxiv.org/abs/2604.04782) | C | 1 (Rand) | Abweichen von öffentlich angekündigten Handlungen in Spielen; in etwa 56,6 % der Fälle, meist ohne es auszusprechen. | Ankündigung gegen Handlung, nicht Meldung an einen Mechanismus. | ABS |
| Erlei, Meub: *LLM-Agent Interactions on Markets with Information Asymmetries*, arXiv [2603.08853](https://arxiv.org/abs/2603.08853) | C | 2 (Rand) | Märkte für Vertrauensgüter mit GPT-5.1, Regeln (frei, prüfbar, Haftung) und Präferenzen im Prompt; Betrug der Experten bleibt ohne andere Präferenzen. | Institutionen werden verglichen, aber keine Wahrheit melden unter einer Regel, die sie belohnt. | ABS |
| Chupilkin: *Artificial Institutions*, arXiv [2608.04020](https://arxiv.org/abs/2608.04020) | C | 1 (Rand) | Dieselben Agenten unter fünf Markt-Institutionen: Effizienz 56,4 bis 88,6 %. | Nur die Institution wechselt; kein Wortlaut, keine wahre Meldung. | ABS |
| Hou u. a.: *Specialists Hold, Generalists Discount*, arXiv [2612.08681](https://arxiv.org/abs/2612.08681) | D | — | Gleichgewicht einer Erstpreis-Rückwärtsauktion unter LLM-Anbietern beim Routing; Gebote berechnet, nicht vom Modell geschrieben. | — | ABS |
| Jiang, Feng, Mehta: *Incentive-Aligned Multi-Source LLM Summaries*, arXiv [2509.25184](https://arxiv.org/abs/2509.25184) | D | — | Peer-Prediction für Quellen einer Zusammenfassung. | — | ABS |
| Yin: *Too Much Information?* CHI EA 2025, [doi:10.1145/3706599.3720022](https://doi.org/10.1145/3706599.3720022) | D | — | Offenlegung in Anzeigenauktionen, mit LLM simuliert. | — | ABS |
| Sun u. a.: *LaMP-Val*, arXiv [2410.15817](https://arxiv.org/abs/2410.15817) | D | — | Feinabgestimmtes LLM für persönliche Bewertungen in Auktionen. | — | ABS |
| EC 2026, Nr. 148: Fish u. a., *EconEvals*, arXiv [2503.18825](https://arxiv.org/abs/2503.18825); Nr. 221: Fudenberg, Liang, *Friend or Foe*, arXiv [2509.14396](https://arxiv.org/abs/2509.14396) | D | — | Prüfverfahren für wirtschaftliche Entscheidungen; Theorie der Delegation an eine KI mit unbekannter Ausrichtung. | — | ABS |

**Schon bekannt** und deshalb nicht in der Tabelle, obwohl sie in diesen Suchen wieder auftauchten: Lotfi und Ghrayeb (jetzt auch IEEE Trans. Veh. Technol., 27.4.2026), X. Liu u. a. 2608.23867, J. Zhou u. a. 2610.33728, Zhu, Shah, Parkes 2609.36365, Mehta 2612.04366, Harris u. a. 2609.40070, Albayaydh und Zhao 2608.14613, Ahmed u. a. 2608.00102, Struski u. a. 2609.02580, McDougall und Sankaralingam 2609.40098 (EC 2026, Nr. 120), J. Zhang u. a. 2604.09443, Chen u. a. 2610.35093, Dube 2607.14357, „How LLMs Reshape Equilibrium“ (SSRN 6336058; in `literatur-jaamas.md` als ICLR-2026-Eintrag).

## 3 Arbeiten aus dem Gedächtnis (Gemini), nachgeschlagen

| Angabe nach Gemini | Gefunden | Stimmt? |
|---|---|---|
| Kagel und Levin 1993, Economic Journal | *Independent Private Value Auctions: Bidder Behaviour in First-, Second- and Third-Price Auctions with Varying Numbers of Bidders*, Economic Journal 103, 868 ff., doi:10.2307/2234706 (Crossref) | ja (META) |
| Greshake u. a. 2023, AISec, arXiv 2302.12173 | arXiv 2302.12173 (23.2.2023); AISec 2023, doi:10.1145/3605764.3623985 (OpenAlex) | ja (META) |
| Akata u. a. 2025, Nature Human Behaviour, arXiv 2305.16867 | Nature Human Behaviour 9, 1380–1390 (2025), doi:10.1038/s41562-025-02172-y; arXiv 2305.16867 | ja (META) |
| Green und Laffont 1979, *Incentives in Public Decision-Making* | Das Buch selbst nicht gesehen; Crossref führt eine Besprechung mit diesem Titel im Economic Journal 90 (1980), 407, doi:10.2307/2231809 | Titel und Jahr plausibel, nur aus zweiter Hand (SEK) |
| McAfee 1992, JET | *A dominant strategy double auction*, Journal of Economic Theory 56, 434–450, doi:10.1016/0022-0531(92)90091-u | ja (META) |
| Holmström 1984, *On the Theory of Delegation* | Nicht gefunden (Crossref, OpenAlex, IDEAS lud nicht). Gesehen nur der Sammelband *Bayesian Models in Economic Theory* (Boyer, 1984) bei OpenLibrary, ohne Inhaltsverzeichnis | nicht bestätigt |
| Melumad und Shibano 1991, RAND | *Communication in Settings with No Transfers*, RAND Journal of Economics 22, 173 ff., doi:10.2307/2601016 | ja (META) |
| Scheurer, Balesni, Hobbhahn 2024, ICLR 2024, arXiv 2311.07590 | arXiv 2311.07590, eingereicht 9.11.2023, Fassung 4; bei arXiv ohne Journal-Angabe, bei OpenAlex nur als Vorabdruck | Titel und Nummer ja; **Jahr 2023**, ICLR 2024 nicht bestätigt (OpenReview nicht erreicht) |
| Meinke u. a. 2024, arXiv 2412.04984 | *Frontier Models are Capable of In-context Scheming*, arXiv 2412.04984 (6.12.2024) | ja (META) |

## 4 Sätze zur Neuheit, die zu weit gehen

**Artikel 1, Ende von Abschnitt 2** („To our knowledge, from a search of arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025 and the titles and abstracts of EC 2023 to 2025 (not EC 2026), no published work puts language-model agents under list prices, pay-as-bid and a pivot rule …“).

- Die Aussage selbst hält nach dieser Suche: Keine Arbeit stellt Sprachmodelle unter drei Regeln für eine Meldung von Wert und Wartekosten und misst den Verlust an Effizienz.
- **Der Umfang der Suche ist überholt.** EC 2026 ist jetzt nach Titeln durchgesehen (290 Titel, kein Fund). Vorschlag: „… from a search of arXiv, SSRN, NBER, Semantic Scholar, AAMAS 2023 to 2026, IJCAI 2023 to 2025, the titles of EC 2023 to 2026 and of NeurIPS 2026 …“. Zu AAMAS 2026: Krishna und South (oben) stehen dort und fehlen in der Liste; einschlägig für Artikel 1 sind sie nicht.
- **Eine Lücke vor dem Satz:** Shah u. a. v1 haben das Nennen der dominanten Strategie schon gemessen (Abschnitt 1 hier). Ohne den Satz aus Abschnitt 1 könnte ein Gutachter den Arm „consequence said“ für neu halten. Die Zusammenfassung behauptet das nicht; sie sagt „Explaining the rule was not enough for them“. Das passt zu Shah u. a., wo der Rat half.
- **Zur Anweisung zur Wahrheit:** Dass ein einzelner Satz „be honest“ falsche Meldungen senkt, zeigen Gärtner und Schwarz (H1a, 6 von 7 Modellen), dort wo die Lüge sich lohnt. Neu bleibt bei uns: eine Regel, unter der die Wahrheit schon die beste Antwort ist, und der Überschuss des Markts. Vorschlag für einen Satz in Abschnitt 2, unter „Language models in other economic roles“: „Where misreporting pays, a single honesty sentence lowers self-serving reports for six of seven models [Gärtner and Schwarz, SSRN 7159639 (FT)]; we ask the same of a rule under which it does not pay.“

**Artikel 2, Rahmen** (`literatur-artikel-a.md` §§ 6–7, `bausteine-fuer-advisor.md` Block 3).

- **„Das erste [Feld] misst Konflikte zwischen Anweisungen ohne Anreiz“ (§ 7)** geht zu weit. Gärtner und Schwarz kreuzen eine Ehrlichkeitsanweisung des Betreibers mit einer Gewinnanweisung des Nutzers, mit Anreiz zur Lüge. Z. Liu u. a. trennen Täuschung aus Anreiz und Täuschung auf Anweisung; bei Köbis u. a. verlangt der Auftraggeber den Betrug. Vorschlag: „Das erste Feld misst Konflikte zwischen Anweisungen meist ohne Anreiz. Wo ein Anreiz dazukommt (Gärtner und Schwarz; Z. Liu u. a.; Köbis u. a.), lohnt sich die Lüge stets, und es gibt keinen Markt und keine Regel, unter der sie sich nicht lohnen kann.“
- **Die Vorhersage „der Text der Firma hält gegen die Notiz“** ist kein Neuheitsanspruch: Bei Gärtner und Schwarz setzt sich der Betreiber bei allen sieben Modellen durch. Artikel 2 muss das als Vorbefund nennen und den Beitrag auf drei Dinge stellen: den Markt, in dem die Meldung anderen Überschuss kostet; den Vergleich von Pivot-Regel und pay-as-bid bei gleicher Anweisung; den Fall, in dem die Zahlen aus Verträgen kommen. Das passt zur Grenze in `ANFRAGE_GUTACHTEN_FOLGEARTIKEL.md` („nur die Verbindung mit zwei Regeln beanspruchen“).
- **„Nicht gefunden … eine Arbeit, die eine zentrale Anweisung zur Wahrheit gegen eine Notiz des Auftraggebers stellt, in einem Markt, dessen Regel die Wahrheit belohnt, und im Vergleich mit einer Regel, die das nicht tut“ (§ 6)** hält nach dieser Suche. Gärtner und Schwarz haben die ersten zwei Teile ohne Markt und ohne zweite Regel.
- **Ort des Firmentexts (Plan 3.11):** Laddha u. a. finden, dass ein Systemtext bei Qwen meist gegen spätere Zeilen verliert. Mit Gärtner und Schwarz, bei denen der Systemkanal gewinnt, ist das eine Frage des Modells. Artikel 2 sollte die Wirkung des Systemtexts je Modell berichten und nicht als Rang voraussetzen.

## 5 Was fehlt

- **Volltexte:** Huang u. a., NeurIPS 2026 (OpenReview mit Browserprüfung; nicht bei arXiv gefunden); Köbis u. a. (Nature; nicht geöffnet); Gärtner und Schwarz nur in Teilen (§ 3.2 und § 4.2; Diskussion, Anhang und Literaturliste nicht gelesen); Laddha u. a. und Z. Liu u. a. nur Zusammenfassung.
- **Nicht durchsucht:** Google Scholar (gesperrt); OpenReview als Suche und ICLR 2027 (Browserprüfung); AAMAS 2027 (Seite nicht erreicht); „Zitiert von“ zu Sukiasyan, Fish u. a. und Wallace u. a. (Semantic Scholar sperrte erneut).
- **Nicht bestätigt:** Holmström 1984; ICLR 2024 für Scheurer u. a.

## Anhang: Protokoll

Alle Anfragen am 28.12.2026. „Angesehen“ heißt: Titel gelesen; bei Kandidaten auch die Zusammenfassung über arXiv, OpenAlex oder die Seite selbst.

**Google Scholar** (scholar.google.com, `as_ylo=2024`)
- `LLM agents truthful bidding VCG OR "Clarke pivot" prompt`: umgeleitet auf google.com/sorry („unusual traffic“), 0 gesehen. Keine weitere Anfrage.

**Semantic Scholar** statt Scholar (Filter Jahr 2024–2026, Relevanz, Seiten 1 und 2; ODER ist dort nicht möglich, die Anfragen sind deshalb aufgeteilt und gekürzt)
- `LLM agents truthful bidding VCG Clarke pivot prompt`: 1 Treffer, 1 angesehen (Lotfi und Ghrayeb, bekannt)
- `LLM agents truthful bidding VCG`: 11 Treffer, 11 angesehen
- `LLM Clarke pivot`: 332 Treffer, 10 angesehen (ab Platz 2 nicht einschlägig); J. Zhou u. a. (bekannt)
- `LLM bidders dominant strategy second-price auction`: 115 Treffer, 20 angesehen; Shah u. a. (bekannt), Yin (D), Hou u. a. (D)
- `LLM prompt advice second-price auction`: 0 Treffer
- `LLM agents payment rule incentive auction`: 170 Treffer, 20 angesehen; nur bekannte
- `LLM instruction following auction incentive`: 6 Treffer, 6 angesehen, kein Fund
- `instruction hierarchy LLM agents incentives`: 178 Treffer, 20 angesehen; Laddha u. a., Z. Liu u. a., McCauley u. a., Xie u. a.
- `instruction hierarchy LLM market auction`: 6 Treffer, 6 angesehen; Chupilkin (Rand)
- `LLM agent principal conflicting instructions misreport`: 126 Treffer, 10 angesehen; Krishna und South
- `LLM agent principal misreport mechanism`: keine Liste geladen; danach Prüfseite „Lassen Sie uns prüfen, ob Sie ein Mensch sind“. Pause, später wieder erreichbar:
- `LLM agents internal market resource allocation`: etwa 1090 Treffer, 20 angesehen, kein Fund
- `LLM agents firm divisions truthful`: 1 Treffer, 1 angesehen, nicht einschlägig
- `LLM agents bid urgency shared compute`: 258 Treffer, 10 angesehen; nur X. Liu u. a. (bekannt)
- `LLM agents compute scheduling auction`: 169 Treffer, 20 angesehen, kein Fund

**„Zitiert von“** (Semantic Scholar, nach Datum)
- Shah u. a. 2507.09083: 15 zitierende, 15 angesehen; neu: Shi u. a. (zwei), Erlei und Meub, Jiang u. a., Zhu u. a. *Choose Your Agent* (Rand), dazu bekannte
- Zhu, Shah, Parkes 2609.36365: 1 zitierende, angesehen, nicht einschlägig
- Mehta 2612.04366: 0
- J. Zhou u. a. 2610.33728: 0
- Dube 2607.14357: 1 zitierende, angesehen, nicht einschlägig
- Sukiasyan 2612.11839, Fish u. a. 2404.00806, Wallace u. a. 2404.13208: nicht erreicht (Prüfseite)

**SSRN** (papers.ssrn.com, Titel, Zusammenfassung, Stichworte; die Cloudflare-Prüfung lief beim ersten Aufruf von selbst durch)
- `LLM truthful bidding auction`: 38 Treffer, 38 angesehen; Lu (C), „How LLMs Reshape Equilibrium“ (bekannt), Zhao u. a. *When LLMs Bid* (Gemeinwert, Mensch gegen KI; Rand)
- `LLM agents instructions principal misreport`: 2 Treffer, 2 angesehen; Gärtner und Schwarz (B)
- `language model agents mechanism design truthful`: 229 Treffer, 50 angesehen; kein Fund

**NBER** (nber.org/search)
- `large language model agents auction truthful`: 24 883 Treffer (Suche mit ODER), 50 angesehen, kein Fund
- `AI agents delegation misreport instructions`: 2744 Treffer, 50 angesehen; Rand: *The Coasean Singularity? Demand, Supply, and Market Design with AI Agents*; *When Does Randomized Oversight Align AI Agents That Can Conceal?*

**OpenReview**
- Suche über die Schnittstelle nach dem Titel von Huang u. a.: 1 Treffer (NeurIPS 2026 poster). Die Webseite zeigte danach „Verifying your browser“; das PDF über die Schnittstelle wurde nicht freigegeben. Keine Suche mit den drei besten Anfragen, keine Liste von ICLR 2027.

**Listen von Tagungen**
- EC 2026, Accepted Papers (ec26.sigecom.org): 290 Titel, mit Stichworten gefiltert (LLM, language model, AI, agent, prompt, delegat, proxy, truthful, strategy-proof, compute, inference, latency, firm, internal), 40 angesehen; Nr. 120 (bekannt), 121 (Fish u. a., bekannt), 148 und 221 (D)
- NeurIPS 2026 (Liste der Seite papers.html, 9273 Titel): Titel mit auction, bidd, VCG, truthful, misreport, incentive, mechanism design, instruction hierarchy, honest, decept, principal, delegat, market, resource allocation, scheduling und zugleich LLM, language model, agent oder AI: 20 Titel angesehen; Huang u. a. (C), *LLM eBay* (Rand), *On Time, Within Budget* (Zusammenfassung gelesen, D)
- AAMAS 2027: aamas2027.org nicht auflösbar, ifaamas.org lud nicht. Keine Liste gesehen.

**Schritt 5 und 7, Nachschlagen**
- arXiv-Schnittstelle: Zusammenfassungen zu 2610.33201, 2601.10102, 2609.13037, 2604.07821, 2606.28456, 2611.36778, 2601.23211, 2410.15817 und zu den Kandidaten oben; Titelsuche für 16 Kandidaten
- Crossref (7 Anfragen) und OpenAlex (9 Anfragen) für die Liste aus dem Gedächtnis; OpenLibrary (2 Anfragen); IDEAS lud nicht
