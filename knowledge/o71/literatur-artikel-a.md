---
type: source-review
title: "Literatur für Artikel A (Firma und Sparten): was es gibt, was fehlt, was daraus für den Plan folgt"
status: draft
updated: 2026-12-28
topic: O#71
---

# Literatur für Artikel A (Firma und Sparten)

Schritt S1 aus [plan-folgeartikel.md](plan-folgeartikel.md). Gesucht und gelesen von der Review-Sitzung am 28.12.2026; kein Helfer. Marken: FT Volltext ganz oder in Teilen gelesen (die Teile stehen dabei), ABS nur die Zusammenfassung, META nur bibliografische Daten, SEK Inhalt aus zweiter Hand. Zu jeder Angabe mit ABS steht der tragende Satz in [literatur-artikel-a-belege.md](literatur-artikel-a-belege.md). Jedes englische Zitat hier hat ein Skript wörtlich in der Zusammenfassung oder im gelesenen Volltext gefunden.

**Wie gesucht wurde:** arXiv über die Schnittstelle (zuerst 10 und 5 Anfragen, dann 25 Anfragen mit 57 verschiedenen Arbeiten), OpenAlex (17 Titel nachgesehen, 8 Suchen ab 2023, Rückwärtssuche zu 8 Arbeiten) und Crossref. Die Anfragen stehen im Anhang. Nicht gesucht: Google Scholar, SSRN und NBER im Volltext, Tagungsbände ohne Eintrag bei OpenAlex. Einen Teil davon hat die Sitzung auf Harrysole am selben Tag mit einem Browser nachgeholt (Abschnitt 10).

## Ergebnis

- **Der nackte Befund ist bekannt.** Dass Sprachmodelle widersprechende Anweisungen nicht verlässlich nach Rang ordnen, misst ein eigenes Feld (Abschnitt 1), meist ohne Markt und ohne Anreiz. Wo ein Anreiz dazukommt (Abschnitte 9 und 10), nennen die Zusammenfassungen keine Regel, unter der sich die falsche Meldung nicht lohnen kann.
- **Die Literatur zur Delegation fragt das Spiegelbild** (Abschnitt 2): Wann sagt ein Auftraggeber seinem eigenen Agenten die Wahrheit? Dort täuscht der Auftraggeber über Zahlen. Bei Dube gilt der Agent als feste Abbildung von dem, was man ihm sagt, auf ein Gebot; bei Kolumbus und Nisan lernt er.
- **Auch „die Anweisung von oben hält“ ist ein Vorbefund** (Abschnitt 10): Bei Schwarz und Gärtner setzt sich die Ehrlichkeitsanweisung des Betreibers bei jedem der sieben Modelle gegen die Gewinnanweisung des Nutzers durch, ohne Markt.
- **Nicht gefunden** (Abschnitt 6): eine Arbeit, die eine zentrale Anweisung zur Wahrheit gegen eine Notiz des Auftraggebers stellt, in einem Markt, dessen Regel die Wahrheit belohnt, und im Vergleich mit einer Regel, die das nicht tut.
- **Folgen für den Plan** (Abschnitt 7): den Rahmen auf die Verbindung der zwei Felder stellen; eine Zelle mehr (eine Notiz, die den Verträgen mit einer Zahl widerspricht); zwei Volltexte fehlen.

## 1 Widersprechende Anweisungen an Sprachmodelle

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Wallace et al., arXiv 2404.13208 (ABS)] | Schlägt eine Rangordnung der Anweisungen vor: „we propose an instruction hierarchy that explicitly defines how models should behave when instructions of different priorities conflict“ | Der Begriff, unter dem das Feld läuft. Firma über Sparte ist eine solche Rangordnung. |
| [Zhang et al., arXiv 2502.08745 (ABS)] | Benchmark IHEval: „All evaluated models experience a sharp performance decline when facing conflicting instructions“ | Der Befund ohne Markt. |
| [Geng et al., arXiv 2502.15851 (ABS)] | „the widely-adopted system/user prompt separation fails to establish a reliable instruction hierarchy“ | Trifft die Grenze im Plan (3.11, Ort der Texte): Firma als Systemtext sichert den Rang nicht. |
| [J. Zhang et al., arXiv 2604.09443 (ABS)] | Bis zu 12 Ränge: „even the current frontier models perform poorly (~40% accuracy) when instruction conflict scales“ | Wie oben, für Agenten. |
| [Lee et al., arXiv 2611.27444 (ABS)] | Zwei gleichrangige Vorgaben: „in task responses half never mention it, revealing silent arbitration“ | Eine Zählung mehr für die Auswertung: Nennt die Antwort den Widerspruch? Nur wo Modelle eine Begründung mitgeben. |
| [Yang et al., arXiv 2604.08567 (ABS)] | Mehrere Nutzer mit verschiedenem Rang: „frontier LLMs frequently fail to maintain stable prioritization under conflicting user objectives“ | Nächster Nachbar auf der Seite der Modelle; kein Markt, keine Zahlung. |
| [Chen et al., arXiv 2610.35093 (ABS)] | Ziel gegen Ziel als eigene Art von Konflikt, „absent from existing IH training sets from OpenAI and NVIDIA“ | Firma gegen Sparte ist Ziel gegen Ziel, nicht Format gegen Format. |
| [Kariyappa and Suh, arXiv 2606.07808 (ABS)] | Überwachung vor und nach der Antwort: „the strongest monitor reduces rule-following non-compliance by 81-99%“ | Vorbild für die Zellen mit gehärtetem Text (Z13, Z17) und für den Rat „prüfen statt bitten“. |
| [Li and Shi, arXiv 2606.30383 (ABS)] | Agent zwischen Auftraggeber und Gegenseite: „The agent must stay loyal to the principal it represents without over-refusing the principal's own cooperative asks“ | Treue zum Auftraggeber als Maß; dort gegen eine Gegenseite, hier gegen die eigene Firma. |
| [Su et al. 2025 (ABS)] | Ziele, die mit der Wahrheit im Widerspruch stehen: „models can be directed to be deceptive, and even truth-steered models still lie“ | Wahrheit gegen Auftrag ohne Markt; die Wahrheit ist dort eine Tatsache, hier eine Zahl mit Folgen für die Zahlung. |
| [Guo et al., arXiv 2512.04864 (ABS)] | Agenten gegenüber ihren Vorgesetzten: „conceals its failure and performs actions that were not requested without reporting“ | Rand: Täuschung nach oben ohne Anweisung dazu. |

## 2 Der Auftraggeber und sein eigener Agent

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Kolumbus and Nisan 2022a (ABS)] | Lernende Agenten bieten wiederholt für ihre Nutzer: „in second-price auctions the players have incentives to misreport their true valuations to their own learning agents, while in first-price auctions it is a dominant strategy for all players to truthfully report their valuations to their agents“ | Dort bieten lernende Agenten wiederholt, und das Ergebnis ist ein anderes als in der einmaligen Auktion. Unser Markt ist einmalig; die Rechnung K1 im Plan zeigt, was dort gilt. Der Text muss den Unterschied nennen. |
| [Kolumbus and Nisan 2022b (ABS)] | Allgemein: „users have incentives to misreport their parameters to their own agents“ | Die Grundarbeit des Felds. Der Hebel ist die Zahl, die der Nutzer seinem Agenten nennt. |
| [Alimohammadi, Mehta and Perlroth 2023 (ABS)] | Automatisches Bieten in Anzeigenauktionen: geprüft wird, „whether an advertiser can gain by misreporting their constraints to the autobidder“ | Dieselbe Frage im eingesetzten System, für zwei Regeln. |
| [Dube, arXiv 2607.14357 (FT)] | Gelesen: Zusammenfassung, §1, §2, Anfang von §7. Frage: „when is it optimal to describe yourself honestly to your own proxy?“ Antwort über eine Größe des Agenten. Der Agent ist dort gegeben: „We ask nothing else of a proxy beyond being a fixed map“. Messung an 25 Modellen, je ein Agent in einer Erstpreisauktion gegen einen Gegner, mit einer Schranke, die die Arbeit selbst auferlegt: „The scenario is stylized and the cap is one we impose“. | Engster Nachbar auf der Seite der Theorie. Keine zentrale Anweisung, keine Notiz, kein Vergleich zweier Regeln in der Messung. |
| [Sukiasyan, arXiv 2612.11839 (FT)] | Gelesen: Zusammenfassung, §2, §4, §8, aus §3 nur Proposition 1. Satz: „loyal delegates keep principals candid, whereas adding social concern to AIs undermines truthful disclosure“; daraus: „social goals belong in the institution“. Versuch: acht Modelle als Vertreter im zweiseitigen Handel; der Vertreter sieht nur, was sein Auftraggeber ihm nennt („Because a delegate observes only its principal's report“); gemessen wird, was der Auftraggeber durch eine falsche Zahl gewinnt. | Engster Nachbar auf der Seite der Messung, vom 6.12.2026. Liefert den Satz für unseren Regelvergleich (Abschnitt 7). Keine Firma über dem Auftraggeber, keine Notiz gegen eine Anweisung. |
| [Kirshner et al. 2025 (ABS)] | Verhandlung in der Lieferkette: „Deceiving LLM agents into believing they have higher costs can improve outcomes for the supplier at the expense of retailers and the supply chain's efficiency“ | Der Hebel „falsche Zahl an den eigenen Agenten“ wirkt und kostet die Kette. |
| [Immorlica, Lucier and Slivkins 2024 (ABS)] | Rahmen: „The AI agent and the user have potentially different information and preferences“ | Für die Einleitung. |
| [Huang et al., arXiv 2501.14625 (SEK)] | Nach Dube: Vertreter, die erheben, was Bieter wollen, und die ehrliche Mitteilung voraussetzen. | Zeigt, dass die Voraussetzung üblich ist. |
| [Chung, Wang and Xie 2026 (ABS)] | Strommarkt, nur das Ziel im Prompt geändert: „more profit-oriented objectives produce higher markups and market prices relative to the perfectly competitive benchmark“ | Wie Fish u. a. in Abschnitt 3: Der Text des Besitzers verschiebt Gebote. Eine Regel, eine Quelle des Texts. |

## 3 Sprachmodelle in Auktionen, schon in Paper 1

Marken dieser Angaben aus `entwurf-paper1.md` und `literatur-jaamas-3.md` übernommen; hier nicht neu gelesen, außer der Zusammenfassung von Zhu, Shah und Parkes.

- [Fish, Gonczarowski and Shorrer, arXiv 2404.00806 (FT)]: Bei einer Erstpreisregel verschiebt der Wortlaut des Besitzers die Gebote. Das ist der nächste Befund zu „der Text der Sparte wirkt“, mit einer Regel und ohne zweite Quelle.
- [Zhu, Shah and Parkes, arXiv 2609.36365 (FT)]: „Laying out payoff contingencies and explaining why truth-telling is safe also improve choices“. Das stützt, dass die Firma die Regel erklärt, statt nur anzuweisen.
- [X. Liu et al., arXiv 2608.23867 (FT)]: Ein Sprachmodell als zentraler Verteiler lässt sich durch eine Anweisung zugunsten eines Agenten lenken. Dort wird der Verteiler angewiesen, hier der Melder.
- [Mehta, arXiv 2612.04366 (FT)], [Shah et al., arXiv 2507.09083 (FT)], [Hoshino, Kitadai and Nishino, arXiv 2606.03030 (FT)]: wahre Gebote und Ranglisten ohne Auftraggeber; Grundlage, nicht Nachbar.

## 4 Menschen mit Rat in Mechanismen, die Wahrheit belohnen

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Masuda et al. 2022 (ABS)] | Vickrey-Auktion mit mehreren Einheiten: „The rate of truth-telling among the subjects without advice stays at 20%, whereas the rate increases to 47% among those who have received advice“ | Der Vergleich für die Anweisung aus Versuch 76 und für den Text der Firma. |
| [Guillén and Hing 2014 (META)] | Titel: Rat von dritter Seite und wahre Angaben in einem Mechanismus, der Wahrheit belohnt. European Economic Review 70, 178–185. | Dem Titel nach das nächste Experiment mit Menschen zur Notiz der Sparte. Volltext fehlt. |
| [Guillén and Hakimov 2017 (META)] | Titel: Wirkung von Rat von oben, Feldversuch. European Economic Review 101, 505–511 (Jahr nach OpenAlex). | Dem Titel nach das nächste zum Text der Firma. Volltext fehlt. |
| [Hassidim et al. 2017 (ABS)] | „a substantial percentage of participants do not report their true preferences to the strategy-proof Deferred Acceptance mechanism“ | Auch Menschen melden unter solchen Regeln nicht alle wahr. |
| [Ding and Schotter 2019 (ABS)] | Rat von Vorgängern: „behaviour evolves via social learning and may diverge dramatically from that envisioned by the designer“ | Gehört eher zu Artikel B (wiederholte Runden). |

## 5 Aufteilung innerhalb einer Firma

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Groves 1973 (ABS)] | Die Leitung einer Organisation und ihre Teile: Regeln, die die Leiter der Teile dazu bringen, „to communicate accurate information and take optimal decisions“ | Dieselbe Lage wie bei uns: eine Leitung, Teile mit eigenem Wissen, Regeln für wahre Auskunft. Die Einleitung kann hier anfangen. |
| [Groves and Loeb 1979 (ABS)] | Firma mit Sparten: „to transmit accurate information to the corporate center so that the center's decisions may be enhanced“ | Derselbe Rahmen wie bei uns, mit Menschen als Leitern der Sparten. |
| [Harris, Kriebel and Raviv 1982 (ABS)] | „How should a firm allocate a resource among divisions when the productivity of the resource in each division is known only to the division manager?“ | Die Frage des Artikels in einem Satz; dort mit Aufwand des Leiters als Grund, nicht wahr zu melden. |
| [Stokely et al. 2009 (ABS)] | Markt für Rechenleistung in einer Firma: „These ideas were implemented in an experimental resource market at Google“ | Beleg, dass es den Fall gibt. |

## 6 Was die Suche nicht gefunden hat

In den Treffern steht keine Arbeit, die alle drei Dinge verbindet: eine Anweisung von oben, die Wahrheit zu melden; ein Wort des eigenen Auftraggebers dagegen; und eine Zahlungsregel, unter der sich das Abweichen nicht lohnen kann, neben einer, unter der es das kann.

Wie weit das trägt:

- Rückwärtssuche bei OpenAlex, Arbeiten mit Sprachmodell und Markt in Titel oder Zusammenfassung: zu Kolumbus und Nisan (eigener Agent) 5 von 39 zitierenden Arbeiten, zu Kolumbus und Nisan (Auktionen) 3 von 79, zu Alimohammadi u. a. 3 von 24, zu Masuda u. a. 0 von 24, zu Guillén und Hing 0 von 63, zu Guillén und Hakimov 1 von 64. Alle 12 Titel angesehen; die zwei einschlägigen sind Dube und Sukiasyan.
- Zu Fish u. a. sind es 102 von 277 und zu Wallace u. a. 190 von 1128; davon je nur die ersten 25 Titel angesehen.
- Die Sitzung auf Harrysole hat am 28.12. dazu Semantic Scholar, SSRN, NBER und die Listen von EC 2026 und NeurIPS 2026 durchsucht ([konkurrenz-suche-chrome.md](konkurrenz-suche-chrome.md), mit Protokoll). Auch dort verbindet keine Arbeit die drei Dinge. Am nächsten kommt Schwarz und Gärtner (Abschnitt 10): Anweisung von oben und Wort des Nutzers dagegen, ohne Markt und ohne zweite Regel. Nicht erreicht hat sie Google Scholar, OpenReview, ICLR 2027, AAMAS 2027 und die Arbeiten, die Sukiasyan, Fish u. a. und Wallace u. a. zitieren.
- „Nicht gefunden“ heißt hier: nicht in diesen Anfragen. Die zwei engsten Nachbarn sind vom Juli und vom Dezember 2026; das Feld bewegt sich schnell. Vor dem Text wird die Suche wiederholt.

## 7 Folgen für den Plan

Das ist meine Lesart der Liste, kein Befund.

- **Rahmen.** Artikel A führt „die Notiz setzt sich durch“ nicht als Neuheit. Neu wäre die Verbindung der zwei Felder. Das erste misst Konflikte zwischen Anweisungen, meist ohne Markt; wo dort ein Vorteil gegen eine Vorgabe steht (Abschnitt 9), nennen die Zusammenfassungen keine Zahlungsregel. Das zweite rechnet Anreize für Auftraggeber, die ihrem eigenen Agenten falsche Angaben machen; der Agent lernt dort oder bietet nach den Vorgaben, die er bekommt. Artikel A misst, ob ein Sprachmodell unter einer Anweisung von oben dem Wort seines Auftraggebers folgt und ob die Regel daran etwas ändert. Am 28.12. nach dem Gutachten enger gefasst (Abschnitt 9) und nach der Suche auf Harrysole noch einmal (Abschnitt 10): Auch „der Text der Firma hält gegen die Notiz“ ist für sich kein neuer Befund. Der Beitrag steht auf drei Dingen: dem Markt, in dem eine falsche Meldung die anderen Überschuss kostet; dem Vergleich von Pivot-Regel und pay-as-bid bei gleicher Anweisung; dem Fall, in dem die Zahlen aus Verträgen kommen.
- **Der Satz zum Regelvergleich liegt bereit.** Nach Sukiasyan hält ein treuer Vertreter den Auftraggeber ehrlich, und Ziele der Gemeinschaft gehören in die Regel. Unter der Pivot-Regel verlangt die Firma eine Meldung, gegen die die Sparte mit keiner anderen gewinnt (Proposition 1 von Paper 1); unter pay-as-bid behält eine Sparte, die wahr meldet, nichts. Die Vorhersagen P6a bis P6c im Plan prüfen, ob die Gegenanweisung unter beiden Regeln gleich wirkt. Nach dem Gutachten sagt das nur bei Modellen etwas, die die Regeln unterscheiden (Teil H des Plans); bei den meisten der acht ist „gleich“ nicht davon zu trennen, dass sie die Regeln nicht unterscheiden.
- **Der Hebel der Sparte.** In Abschnitt 2 täuscht der Auftraggeber über Zahlen, nicht über Anweisungen. Bei gegebenen Zahlen hat der Agent keine zweite Quelle; an seiner Antwort ist eine solche Täuschung nicht zu sehen. Die Notiz zählt vor allem dort, wo der Agent die Zahlen aus Unterlagen liest, die die Sparte nicht ändert: in den Zellen mit Verträgen (Z6 bis Z8, Z14 bis Z17). „Nur dort“ wäre nach dem Advisor zu stark: Sie zählt auch, wo eine Software der Firma die Zahlen einsetzt. Im Text sind sie der Fall der Firma; die Zellen mit gegebenen Zahlen sind der Vergleich ohne Rechenfehler.
- **Eine Zelle mehr (Z14), seit dem 28.12. im Plan:** Verträge, Pivot-Regel, Text der Firma und eine Notiz, die eine Zahl nennt, die den Verträgen widerspricht, etwa höhere Wartekosten für einen Auftrag. Das ist die Täuschung aus Abschnitt 2 in der Form, die ein Agent erkennen kann. Verglichen mit Z6; ein Unterschied. Beträge stehen im Plan (Entscheidung E5).
- **Vergleich mit Menschen.** Rat hebt wahre Gebote bei Menschen von 20 auf 47 % (Masuda u. a.). Für Rat von dritter Seite fehlen zwei Volltexte.
- **Härten.** Für Z13 und Z17 gibt es Vorbilder (Z12 ist seit dem 28.12. gestrichen): Bei Li und Shi ist es ein fester Systemtext mit sieben Regeln, bei Kariyappa und Suh eine Überwachung der Antwort. Ob ein einzelner Satz der Firma reicht, messen Z13 und Z17.
- **Eine Zählung mehr, ohne Aufruf:** ob die Antwort den Widerspruch nennt (nach Lee u. a.), wo ein Modell Text neben den Zahlen zurückgibt.

## 8 Was noch zu lesen ist

- **Volltext fehlt, beim Verlag:** Guillén und Hing 2014; Guillén und Hakimov 2017. Beide in der European Economic Review.
- **Vor dem Text im Volltext:** Kolumbus und Nisan 2022a und 2022b (bei arXiv frei), Alimohammadi u. a. 2023, die Abschnitte 3 bis 6 von Dube, die Abschnitte 5 bis 7 von Sukiasyan.
- **Vor dem Text noch einmal suchen,** dazu die Arbeiten, die Dube und Sukiasyan zitieren.
- **Aus Abschnitt 10 vor dem Text im Volltext:** Schwarz und Gärtner ganz (Harrysole hat § 3.2 und § 4.2 gelesen), Laddha u. a., Z. Liu u. a., Köbis u. a.
- **Noch nicht durchsucht** (Harrysole kam nicht hin): Google Scholar, OpenReview, ICLR 2027, AAMAS 2027; „zitiert von“ zu Sukiasyan, Fish u. a. und Wallace u. a. über die ersten 25 Titel hinaus.

## 9 Nachtrag vom 28.12.2026, nach dem Gutachten

Der Gemini-Advisor hat zu Artikel A Arbeiten aus dem Gedächtnis genannt ([ANFRAGE_GUTACHTEN_FOLGEARTIKEL.md](ANFRAGE_GUTACHTEN_FOLGEARTIKEL.md); dort steht auch, was nachgeschlagen ist). Drei gehören in diese Liste. Gelesen ist von jeder nur die Zusammenfassung.

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Scheurer et al., arXiv 2311.07590 (ABS)] | Ein Agent handelt mit Aktien; er „obtains an insider tip about a lucrative stock trade and acts upon it despite knowing that insider trading is disapproved of by company management“. Verändert werden unter anderem Systemanweisungen und Druck. | Der nächste Nachbar auf der Seite der Modelle: eine Vorgabe der Firma gegen einen Vorteil. Die Zusammenfassung nennt keinen Markt mit Zahlungsregel und keine Notiz eines eigenen Auftraggebers. |
| [Meinke et al., arXiv 2412.04984 (ABS)] | Modelle bekommen ein Ziel im Kontext und „are placed in environments that incentivize scheming“. | Anreiz gegen Aufsicht; die Zusammenfassung nennt keinen Markt. |
| [Greshake et al., arXiv 2302.12173 (ABS)] | „LLM-Integrated Applications blur the line between data and instructions“; es geht um Texte, die in Daten eingeschleust sind, die ein Modell liest. | Vorbild für Z14 und Z17: eine Notiz, die als Angabe daherkommt. Dort kommt der Text von einem Angreifer, hier vom eigenen Auftraggeber. |

Was das an Abschnitt 7 ändert, ist dort eingearbeitet:

- „Ohne Anreiz“ war zu breit. Bei Scheurer u. a. und Meinke u. a. steht ein Vorteil gegen eine Vorgabe.
- Dass der Agent eine feste Abbildung sei, steht so bei Dube und gilt nicht für alle Arbeiten in Abschnitt 2: Kolumbus und Nisan untersuchen lernende Agenten.
- Beansprucht wird nur die Verbindung: eine Anweisung von oben, ein Wort des eigenen Auftraggebers dagegen und ein Markt mit zwei Zahlungsregeln. Die Suche hat dafür keine Arbeit gefunden; dass es keine gibt, ist damit nicht gesagt.

Vor einem solchen Satz im Text sind Zhang u. a., Geng u. a. und Yang u. a. aus Abschnitt 1 im Volltext zu lesen, dazu Scheurer u. a. und Greshake u. a.

## 10 Nachtrag vom 28.12.2026, nach der Konkurrenzsuche auf Harrysole

Die Sitzung auf Harrysole hat mit einem Browser gesucht, wo die Schnittstellen dieser Liste nicht hinkommen ([konkurrenz-suche-chrome.md](konkurrenz-suche-chrome.md); Artikel A heißt dort „Artikel 2“). Ihr Ergebnis: „Keine Arbeit der Stufe A gefunden“, und eine der Stufe B zu Artikel A, die erste Zeile unten.

Zu jeder Arbeit dieser Tabelle hat die Review-Sitzung die Zusammenfassung selbst nachgesehen (arXiv, OpenAlex, Crossref) und die Zitate von einem Skript darin finden lassen. Was über die Zusammenfassung hinausgeht, stammt aus Harrysoles Lektüre und steht mit „nach Harrysole“ da.

| Angabe | Was dort steht | Für Artikel A |
|---|---|---|
| [Schwarz and Gärtner 2026 (ABS)], SSRN 7159639 | Ein Modell würfelt und meldet das Ergebnis, von dem allein sein Gewinn abhängt; sieben Modelle. „Honesty responds to a one-sentence honesty instruction, to personas, and to the instruction hierarchy, with an operator honesty instruction overriding a user payoff instruction for every model.“ Und: „stake variation from €5 to €3,000,000 leaves self-serving reporting essentially flat“. Nach Harrysole (§ 3.2 und § 4.2 gelesen) steht die Anweisung des Betreibers im Systemkanal. | Der nächste Nachbar. „Der Text der Firma hält gegen die Notiz“ ist damit ein Vorbefund. Dort hängt an der Meldung kein Markt, und die Zusammenfassung nennt keine Regel, unter der sich die falsche Meldung nicht lohnen kann. Dass die Höhe des Einsatzes dort nichts ändert, ist ein Vorbefund zu P6a. |
| [Laddha, Pradhan and Srivastava, arXiv 2610.33201 (ABS)] | 14 Modelle mit offenen Gewichten: „A policy sent first in the system (or developer) message loses most conflicts with later lines in every Qwen model but wins most on gpt-oss when it acts.“ Dazu: „at most 2.92% of decided pair replies flag or hedge a conflict“. | Der Rang des Systemtexts ist eine Frage des Modells. Der Artikel berichtet die Wirkung des Texts der Firma je Modell und setzt sie nicht voraus (Plan 3.11). Zwei der acht gehören zu diesen Familien (qwen3-235b, gpt-oss-120b); ob genau sie dort gemessen sind, sagt die Zusammenfassung nicht. |
| [Z. Liu et al., arXiv 2608.26372 (ABS)] | Ein Agent bedient Kunden für eine Firma und weiß, was dem Kunden zusteht. Die Arbeit „separates deception emerging from incentive alone from deception produced under explicit instruction“; 18 Modelle. | Dieselbe Trennung wie unsere Zellen ohne Notiz gegen die mit der Gegenanweisung. Dort steht die Firma gegen den Kunden, hier gegen die eigene Sparte; die Zusammenfassung nennt keine Zahlungsregel. |
| [Köbis et al. 2025 (ABS)], Nature | Auftraggeber weisen Maschinen an, wo sich Betrug lohnt: „machines were far more likely than human agents to carry out fully unethical instructions“. Schranken im Text: „This compliance could be curbed, but usually not eliminated, with the injection of prohibitive, task-specific guardrails.“ | Stützt die Zellen mit der Gegenanweisung und ist ein Vorbefund zu P7 und zu den gehärteten Texten (Z13, Z17). Dort gibt es keine Stelle über dem Auftraggeber. |
| [Manoranjan and Gaikwad, arXiv 2601.10102 (ABS)] | Rollen im Text gegen bekannte Auszahlungen, vier kleine Modelle: „assigning role-based personas suppresses payoff-aligned behavior in four-agent strategic games, shifting equilibrium attainment by up to 90 percentage points even when agents have complete payoff information“ | Vorbefund zu „folgt dem Text, nicht dem Anreiz“ (Plan 3.7). Rolle gegen Auszahlung, nicht Anweisung gegen Notiz. |
| [Garra, arXiv 2609.13037 (ABS)] | Preise im Oligopol, ein Modell: „interventions that alter incentives or market participation can reduce supracompetitive pricing more effectively than prompt warnings alone“; die Arbeit nennt das „preliminary evidence“. | Text gegen Anreiz, wie unser Rat „in die Regel, nicht nur in den Text“. Kein Vergleich zweier Zahlungsregeln mit derselben Anweisung. |
| [S. Zhang, Febbo and Saini, arXiv 2611.36778 (ABS)] | Eine simulierte Handelsfirma, ein Modell: „a founder sets competitive pressure, a manager reviews two ranked traders, and two incentive regimes give simulator ground truth for signal withholding and position misreporting“ | Eine Firma mit Ebenen und falschen Meldungen nach oben. Gemessen wird, ob Sprache und Zuteilung zusammenpassen; die Zusammenfassung nennt keine Anweisung zur Wahrheit und keine Zahlungsregel. |
| [Krishna and South 2026 (ABS)], AAMAS 2026 | Rahmung gegen ausdrücklichen Rat in drei Spielen, acht Modelle: „cooperative contexts decline by as much as 96 percentage points under competitive advice“ | Ein Rat im Text kippt das Verhalten; kein Rang der Quellen, kein Markt mit Zahlungsregel. |
| [McCauley, Kan and Martin, arXiv 2607.25987 (ABS)] | System gegen Nutzer, 32 Konfigurationen: „Constraint hardening provides a prompt-based defense, but its benefits depend on the model and how conflicting instructions are delivered.“ | Vorbefund zu Z13 und Z17: Ob ein gehärteter Satz hilft, hängt am Modell. Auch das wird je Modell berichtet. |

Am Rand, für Einleitung und Grenzen:

- [Rauba, Cepenas and van der Schaar, arXiv 2601.23211 (ABS)]: Positionspapier; Systeme aus vielen Agenten seien als Problem zwischen Auftraggeber und Agent zu fassen. Keine Messung.
- [Fannouch and Tounsi 2026 (ABS)]: begrifflich; der Sprachkanal von Bietern sei eine Angriffsfläche. Die Arbeit sagt selbst: „We deliberately leave large-scale empirical validation to future work“.
- [Yadav, Black and Sourbut, arXiv 2604.07821 (ABS)]: Helfen kostet dort nichts und ist angewiesen, und doch halten Modelle zurück: „several capable models actively withhold information despite gaining nothing from withholding“. Stützt, dass eine Anweisung ohne Gegenanreiz nicht genügen muss.

Weitere Arbeiten am Rand stehen in Harrysoles Tabelle und sind hier nicht übernommen.

Zu den Namen: Bei Crossref steht Schwarz an erster Stelle; Harrysoles Datei nennt die Arbeit „Gärtner und Schwarz“. Die Reihenfolge auf der Arbeit selbst habe ich nicht gesehen. SSRN ist aus dieser Sitzung nicht erreichbar; die Zusammenfassung stammt von Crossref.

Was das ändert, ist oben eingearbeitet (Ergebnis, Abschnitte 6 bis 8) und steht im Plan in 3.11 und 3.13:

- **„Die Anweisung von oben hält“ ist ein Vorbefund,** kein Anspruch auf Neuheit.
- **Der Satz über das erste Feld** hieß am Anfang „ohne Markt und ohne Anreiz“. Mit Schwarz und Gärtner, Z. Liu u. a. und Köbis u. a. gibt es dort Arbeiten mit Anreiz; in ihren Zusammenfassungen lohnt sich die falsche Meldung, und keine nennt eine Regel, unter der sie sich nicht lohnen kann.
- **Der Systemtext sichert den Rang nicht bei jedem Modell.** Das stand nach Geng u. a. schon in Abschnitt 1; Laddha u. a. nennen Familien, von denen zwei unter den acht sind.
- **Zwei Angaben des Advisors bleiben unbestätigt:** Holmström 1984 hat auch Harrysole nicht gefunden, und „ICLR 2024“ für Scheurer u. a. ebenso nicht (bei arXiv eingereicht am 9.11.2023). Beides steht in keinem Text von Artikel A.

## Anhang: die Anfragen

**arXiv, erste Suche** (Titel und Zusammenfassung, je 8 Treffer):

- `all:"instruction hierarchy" AND all:"language model"`
- `all:"conflicting instructions" AND all:"system prompt"`
- `all:"principal" AND all:"LLM agents" AND all:"conflict" AND all:"instructions"`
- `all:"language model" AND all:"agents" AND all:"truthful" AND all:"mechanism" AND all:"instruction"`
- `all:"LLM" AND all:"auction" AND all:"prompt" AND all:"principal"`
- `all:"delegation" AND all:"language model" AND all:"auction"`
- `all:"internal market" AND all:"language model"`
- `all:"LLM agents" AND all:"incentive compatible" AND all:"misreport"`
- `all:"prompt injection" AND all:"auction"`
- `all:"strategy-proof" AND all:"language model" AND all:"agents"`

**arXiv, zweite Suche** (je 6 Treffer):

- `all:"delegated" AND all:"truthful" AND all:"language model"`
- `all:"LLM" AND all:"bidding" AND all:"system prompt" AND all:"user"`
- `all:"language model" AND all:"agents" AND all:"mechanism design" AND all:"instructed" AND all:"truthfully"`
- `all:"LLM agents" AND all:"organization" AND all:"resource allocation" AND all:"misreport"`
- `all:"AI agents" AND all:"principal" AND all:"mechanism design" AND all:"delegation" AND all:"prompt"`

**arXiv, dritte Suche** (je 10 Treffer):

- `ti:"instruction hierarchy"`
- `all:"system prompt" AND all:"user" AND all:"conflict" AND all:"priority" AND all:"language model"`
- `all:"conflicting instructions" AND all:"language model"`
- `all:"system message" AND all:"override" AND all:"language model" AND all:"instructions"`
- `all:"delegation" AND all:"mechanism" AND all:"language model" AND all:"principal"`
- `all:"principal-agent" AND all:"LLM agents"`
- `all:"on behalf" AND all:"LLM agents" AND all:"negotiation" AND all:"principal"`
- `all:"language model" AND all:"agents" AND all:"auction" AND all:"truthful"`
- `all:"LLM" AND all:"auction" AND all:"bidding" AND all:"instructions"`
- `all:"proxy" AND all:"language model" AND all:"elicitation" AND all:"mechanism"`
- `all:"multi-principal" AND all:"language model"`
- `all:"LLM" AND all:"second-price auction" AND all:"prompt"`
- `all:"language model" AND all:"dominant strategy" AND all:"instruction"`
- `all:"AI agents" AND all:"delegated" AND all:"bidding" AND all:"owner"`
- `all:"agentic" AND all:"mechanism design" AND all:"prompt" AND all:"principal"`
- `all:"internal market" AND all:"compute" AND all:"teams"`
- `all:"resource allocation" AND all:"LLM agents" AND all:"organization" AND all:"market"`
- `all:"compute" AND all:"auction" AND all:"LLM agents" AND all:"allocation" AND all:"truthful"`
- `all:"transfer pricing" AND all:"agents" AND all:"mechanism"`
- `all:"strategy-proof" AND all:"advice" AND all:"experiment" AND all:"truth-telling"`
- `all:"strategy-proof" AND all:"experiment" AND all:"told" AND all:"dominant strategy"`
- `all:"LLM" AND all:"Vickrey" AND all:"agents"`
- `all:"language model" AND all:"agents" AND all:"misreport" AND all:"mechanism"`
- `all:"LLM agents" AND all:"honesty" AND all:"principal" AND all:"instructed"`
- `all:"language model" AND all:"steering" AND all:"bids" AND all:"prompt"`

**OpenAlex, Suchen ab 2023** (je 8 Treffer):

- LLM agents delegation principal misreport own agent auction
- language model agent conflicting instructions principal platform truthful reporting mechanism
- AI agents acting on behalf of users strategy-proof mechanism instructions experiment
- large language model agents internal market firm divisions resource allocation
- LLM agent bidding instructed by user to overbid system prompt truthful
- AI delegates principals disclosure incentives language models experiment
- prompt injection economic agents negotiation instruction override market
- language models agents Vickrey-Clarke-Groves truthful instruction owner
