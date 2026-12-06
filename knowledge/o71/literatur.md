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

