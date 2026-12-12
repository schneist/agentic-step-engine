---
type: reference-list
title: "Verwandte Arbeiten"
status: draft
updated: 2026-12-06
topic: O#71
---

# Verwandte Arbeiten

Im Volltext gelesen (durch Hilfsagenten, 2026-12-06):

- **Artola Velasco, Rontogiannis, Tsirtsis, Gomez-Rodriguez: Test-Time Compute Games** (arXiv 2601.21839, NeurIPS 2026; Hauptteil und Anhänge A, B gelesen). N Anbieter wählen den Rechenaufwand, Nutzer nicht strategisch und gleich; Nash-Gleichgewicht ineffizient (bis 19 %); umgekehrte Zweitpreisauktion mit Gebot aus Qualität und Preis, Kosten wahr zu bieten ist dominant. Kein Workflow, keine Kapazität, keine Zeit, ein Gewinner je Aufgabe.
- **McDougall, Sankaralingam: Pricing Time, Not Just Tokens** (arXiv 2609.40098, EC '26; vollständig gelesen). Ein Monopolist, Käufer mit privatem Zeitwert; Hardware-Stufen sortieren Käufer; zwei Stufen 26 bis 66 % mehr Gewinn. Preismenü statt Auktion, Ziel ist Gewinn; Warteschlangen und Kapazität ausdrücklich ausgeklammert.

Folge: Die Zweitpreisauktion mit Qualität und Preis ist nicht neu und muss zitiert werden. Neu wären Stufen eines Workflows als getrennte Lose, die Komplementarität daraus, Zeit als Kapazität und der Vergleich mit Listenpreis.

Neu gefunden am 2026-12-06 und zunächst nicht vollständig gelesen (Abgrenzung nach eigener Lektüre unten), beide mit Auktionen unter Agenten: SALE, Scaling Small Agents Through Strategy Auctions (arXiv 2602.02751; erste 100 000 Zeichen durch einen Hilfsagenten) und MarketBench (arXiv 2604.23897; ebenso). Die Abgrenzung oben steht unter dem Vorbehalt dieser beiden; siehe [Auswahl der Workflows](workflow-auswahl.md).

Zum Harness (nur Zusammenfassung gelesen): Zeng u. a., Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv 2612.02442); siehe [Harness gegen Modell](harness-gegen-modell.md).

Nur als Kurzfassung gelesen: Erdil, Inference economics of language models (arXiv 2506.04645); McDougall u. a., Agora (arXiv 2510.05111).

Noch nicht gelesen (aus den Literaturlisten): Bergemann, Bonatti, Smolin (EC 2025); Duetting u. a., Mechanism design for large language models (WWW 2024); Iyer u. a., How to sell a service with uncertain outcomes (EC 2025); Mendelson, Whang, Prioritätspreise in Warteschlangen (1990); Che, Scoring auctions (1993).

## Abgrenzung zu SALE und MarketBench (gelesen 2026-12-06)

Gelesen aus der HTML-Fassung von arXiv: bei SALE Zusammenfassung, Abschnitt 5 (Strategy Auctions), Schluss und Grenzen; bei MarketBench Einleitung, verwandte Arbeiten, Rahmen mit Proposition 1, Aufbau der Auktion, Abschnitt zur Ausführungsumgebung und Diskussion. Ergebnistabellen und Anhänge nicht.

- **SALE** (Alazraki, Shen, Bachrach, Mathur; arXiv 2602.02751): Die „Gebote“ sind kurze Pläne der Agenten. Bewertet wird zentral: Kosten aus Tokenpreis mal Planlänge, Wert aus Entropie des Plans und Noten einer Jury aus allen Agenten; die Gewichte sind auf einem Trainingssatz angepasst. Es gewinnt je Aufgabe der Agent mit dem kleinsten Kosten-minus-Wert. Kein Preis, keine Zahlung, keine Kapazität, kein Warten, ein Agent je ganzer Aufgabe. Modelle: Qwen3 von 4B bis 32B. Ergebnis laut Zusammenfassung: 52 % weniger Aufrufe des größten Agenten, 35 % weniger Kosten.
- **MarketBench** (Fradkin, Krishnan; arXiv 2604.23897): Die Agenten nennen vorab Erfolgswahrscheinlichkeit und Tokenverbrauch; daraus wird mechanisch ein Gebot für eine Beschaffungsauktion mit Mindestpreis, ein Modell je Auktion. Befund: Die Modelle schätzen sich schlecht ein, die Auktion weicht von der Zuteilung bei voller Information ab. Proposition 1 (zwei Agenten, einer besser und teurer): Der Markt schlägt feste Zuteilung und parallele Ausführung, wenn die Agenten ihre Eignung für die einzelne Aufgabe kennen. Die Autoren selbst ordnen SALE als Routing ein, nicht als Markt. Im Ausblick nennen sie als nächstes Objekt einen Produktionsplan (Budget gegen Erfolg und Zeit) statt eines einzelnen Gebots.

Was beide nicht haben und O#71 hat: knappe Kapazität des großen Modells und Wartekosten, den Vergleich mit Listenpreis und Warteschlange, Stufen eines Workflows als Lose mit einem Zeitplan, Bezahlung bei Abnahme, Aufträge, die über die Zeit ankommen. Beide begründen den Markt mit privater Information über die Eignung; O#71 begründet ihn mit Knappheit bei einem Preis, der den Markt nicht räumt.

Was sie haben und O#71 fehlt: Aufgaben aus fremder Quelle, nach Schwierigkeit geschichtet (SALE: 753 Aufgaben, fünf Klassen nach Menschenzeit); einen formalen Satz (MarketBench, Proposition 1); gemessene Selbsteinschätzung. Der Befund von MarketBench trifft die Bieter von Versuch 16, die für sich selbst bieten: Gebote aus Selbstauskunft sind wenig verlässlich. MarketBench stützt außerdem die Trennung von Harness und Modell: Dort ändert die Ausführungsumgebung das Ergebnis stärker als das Routing (35 von 50 gegen 23 bis 29 von 50, bei 321,3 gegen 5,82 Millionen Tokens).

## Konkurrenz vom Herbst 2026 (Zusammenfassungen gelesen 2026-12-06)

Zwei Arbeiten besetzen den Kern, auf den die Frage zuerst zugeschnitten wurde. Gelesen: Zusammenfassungen und Hauptteile (Einleitung, Modell, verwandte Arbeiten, Schluss; bei Elmachtoub u. a. Einleitung, Beiträge, Daten), nicht die Beweise. Die Abgrenzung steht in [Forschungsfrage](frage.md).

- **Harris, Prasad, Trockman, Haghtalab, Jordan: „Inference Auctions“**, arXiv 2609.40070, 30.09.2026. Nachfrage über der Kapazität; Nutzer bieten um schnellere Bedienung statt grober Preisstufen; effiziente Zuteilung der Priorität, schnelle Verfahren für Preise, die wahres Bieten lohnen; ein Agent, der mit Budget bietet; Versuche auf SGLang. Das ist die Auktion mit Verzögerungszahlung gegen das Prioritätsmenü, für einzelne Anfragen. Im Text nachgesehen: ein Modell auf einem Rechner, Wert linear im Rang innerhalb eines Stapels, Reihenfolge an den Präfix-Cache gebunden; die Dauer einer Anfrage und eine Abrechnung nach gehaltener Zeit kommen nicht vor.
- **Elmachtoub, Kanoria, Tan: „Joint Service Depth and Priority Design in Queueing Systems“**, arXiv 2610.33334, 23.10.2026. Ein Platz, Kunden mit privater Empfindlichkeit für Warten, zufällige Bediendauer („weil KI-Modelle probabilistisch sind“), Preismenü gegen zentrale Steuerung, kalibriert an veröffentlichten Läufen von Coding-Agenten (DeepSWE).
- **McDougall, Sankaralingam**, arXiv 2609.40098 (schon in [Model Serving](model-serving.md) benutzt): Zeitpräferenz als private Größe, Stufen der Hardware zur Selbstauswahl.

Folge: „Erste Auktion mit wahren Geboten für knappe Modellkapazität“ kann das Papier nicht behaupten. Was nach den Zusammenfassungen dort nicht steht: Aufträge aus mehreren Stufen an verschiedenen Modellen (Komplementarität, Versuch 25), Bezahlung bei Abnahme, die Abrechnung nach der gehaltenen statt der gemeldeten Dauer (Versuch 27). Beide Texte sind vor jeder weiteren Festlegung ganz zu lesen.

## Energie und Umwelt (nur Zusammenfassungen gelesen, 2026-12-06)

Für Glied 1 der Storyline ([Frage](frage.md)). Gefunden über die Suche von arxiv.org; die Zahlen stehen in den Zusammenfassungen, die Arbeiten selbst sind nicht gelesen und nicht geprüft.

- **Luo, Li, Wang, Chen: „Where Does the Energy Go? Profiling LLM Agent Inference on Blackwell GPUs“**, arXiv 2609.29707. Gemessen an zwei Grafikkarten mit einem offenen Modell: Ein Agent, der nacheinander arbeitet, braucht je ausgegebenem Token das 63-Fache der Systemenergie eines voll ausgelasteten Servers (kein Batching, wachsender Kontext, Leerlauf bei Werkzeugaufrufen); Batching verbessert die Energieeffizienz von 1 auf 16 Anfragen je Sekunde um das 3,2-Fache. Stützt Glied 1 und, als Messung von außen, den Skaleneffekt in Glied 4. Nachtrag 12.12.: Die Fassung v2 vom 06.12.2026 ist am Volltext gelesen (Einleitung und die Stellen mit den Zahlen); sie nennt statt des 63-Fachen die Spanne 32 bis 105 („32–105× the system energy per output token of serving at 16 requests per second“), mit zwei Modellen (Qwen3.8-27B, gpt-oss-20b) an Aufgaben aus SWE-bench Verified und Terminal-Bench 2.1. Der Satz zum Batching (3,2-fach) ist in v2 nicht nachgesehen. Im Artikel nicht zitiert (Bericht des unabhängigen Lesers, [Gegenprüfung](gegenpruefung-jaamas-wer-zahlt.md) Teil 34): Gemessen ist ein Agent allein auf einem Server mit zwei Grafikkarten („Agents run one task at a time … Running several agents concurrently would spread the idle power of the platform over more tasks, which we leave to future work“), Energie und kein Preis, die Werkzeuge laufen auf demselben Rechner, und die Vergleichsseite ist eine andere Last (unabhängige Anfragen, 16 je Sekunde, die höchste gemessene Rate); die Quelle nennt ihre Zerlegung selbst „descriptive“. Für „Agentenarbeit ist teuer zu bedienen“ bei einem Anbieter mit vielen Agenten trägt sie nichts.
- **Ruf, de Mailly Nesle, Detyniecki: „Toward Sustainable Agentic AI“**, arXiv 2611.12128. Schätzung von Energie und CO2 für Agenten beim Programmieren (SWE-bench Lite, drei Modelle); nur Ausgabe-Tokens gerechnet, also eine untere Grenze.
- **Bahi, Ourici, Gasmi: „Environmental Impact of Generative and Agentic AI“**, arXiv 2609.32960. Übersicht ohne eigene Messung: Agenten-Workflows vervielfachen die Energie eines einzelnen Aufrufs um eine bis mehrere Größenordnungen, je nach Zahl der Aufrufe.
- **Ali, Danish, Kaur, Litoiu, Asad: „Towards Energy-Efficient Large Language Model Inference: A Systematic Literature Review“**, arXiv 2611.18570. Literaturübersicht zu Techniken und Messung.

Vor einem Zitat in der Arbeit: die erste und zweite ganz lesen (die erste am 12.12. in Teilen gelesen, siehe dort; die zweite nicht); eine Quelle mit begutachteter Veröffentlichung oder einer Behörde zum Strombedarf von Rechenzentren fehlt noch (von hier nur arxiv.org erreichbar).

## Klassische Quellen (Stand der Prüfung 2026-12-06)

Bibliografische Angaben aus Suchtreffern der Verzeichnisse, die Seiten selbst und die Texte waren aus der Cloud-Umgebung nicht erreichbar (nur arxiv.org); also weiter ungeprüft im Sinn von „nicht gelesen“:

- Smith, W. E. (1956): Various optimizers for single-stage production. Naval Research Logistics Quarterly 3, 59–66. (Satz 1)
- Rothkopf, M. H. (1966): Scheduling with random service times. Management Science 12(9), 707–713. (Reihenfolge nach erwarteter Dauer, Versuch 27)
- Dolan, R. J. (1978): Incentive mechanisms for priority queuing problems. Bell Journal of Economics 9(2), 421–436. (Preis gleich der Verzögerung der anderen; Satz 2)
- Suijs, J. (1996): On incentive compatibility and budget balancedness in public decision making. Economic Design 2, 193–209.
- Mitra, M. (2001): Mechanism design in queueing problems. Economic Theory 17(2), 277–305. Mitra, M. (2002): Achieving the first best in sequencing problems. Review of Economic Design 7(1), 75–91.
- Mendelson, H.; Whang, S. (1990): Optimal incentive-compatible priority pricing for the M/M/1 queue. Operations Research 38(5), 870–883. (Prioritätsmenü)
- Afèche, P.; Mendelson, H. (2004), Management Science 50(7), 869–882; Kittsteiner, T.; Moldovanu, B. (2005), Management Science 51(2), 236–248 (Prioritätsauktionen, private Bediendauer); Hassin, R.; Haviv, M. (2003): To Queue or Not to Queue.
- Nisan, N.; Ronen, A. (2001): Algorithmic mechanism design. Games and Economic Behavior 35, 166–196 (Zahlung nach beobachteter Ausführung, „mit Verifikation“; andere Aufgabe). Angel, Bampis, Pascual, Thibault (2016): Truthfulness for the sum of weighted completion times (COCOON): nach Auskunft der Recherche gibt es dort mit Zahlungen kein bestes wahrheitstreues Verfahren, wenn die Längen privat sind; das steht gegen eine unbedingte Fassung des Befunds von Versuch 27 und ist vorher zu lesen.

Als neu nicht zu behaupten: Satz 1, die Reihenfolge nach erwarteter Dauer, die Verzögerungszahlung, das Prioritätsmenü.
