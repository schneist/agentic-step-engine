---
type: draft
title: "Gliederung des Artikels für JAAMAS (Entwurf)"
status: draft
updated: 2026-12-09
topic: O#71
---

# Gliederung des Artikels (Entwurf, 8. Dezember; neuer Rahmen 9. Dezember)

Entwurf zur Abstimmung mit dem Nutzer. Zahlen stammen aus `agents/README.md` in `schneist/auction` (Zweig `boerse`, Stand 6d32db2) und aus `findings.md` (O#71); jede Zahl hier steht dort mit Lauf und Commit. Der Artikel wird englisch geschrieben; Titel und Abschnittsnamen deshalb englisch, die Erläuterungen deutsch.

## Stand 9. Dezember: Rahmen „The Price of Asking“

Der Nutzer hat am 9.12. den Rahmen gewählt („1 wie empfohlen“, [Durchsicht der Geschichte](gegenpruefung-jaamas-geschichte.md)). Der ganze Text steht neu in [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md); die Abschnitte unten sind der Stand vom 8.12. und gelten nur noch, wo dieser Abschnitt nichts anderes sagt. Zeitschrift oder erst Vorabdruck und Konferenz ist offen.

**Titel:** *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Hauptaussage:** Was ein Sprachmodell für einen Auftraggeber meldet, folgt dem, was die Meldung kostet. Kostet sie nichts (Abrechnung zu Listenpreisen), übertreiben die stärkeren Modelle; ist sie der Preis (Zahlung des Gebots), kürzen alle; entscheidet sie nur über die Zuteilung (Pivot), melden alle wahr, und dann hängt das Ergebnis weder vom Modell noch vom Lauf ab. Wahre Meldungen haben einen Preis, den der Fragende zahlt.

**Beiträge:** (1) Prüfstand: die Börse mit exakter Räumung und Proposition 1; (2) drei Preise, drei Richtungen auf 80 Runden mit vier Modellen, Verlust mit Intervallen gegen Warteschlange, Kontraktnetz und zentrales Modell; (3) weder Modell noch Lauf: drei Läufe auf 16 Runden (Versuch 47) und die Ausgabe-Tokens; (4) was wahre Meldungen kosten und wer zahlt (Einnahme des Betreibers, Fehlbetrag, Versuch 48, [Prüfung der Subventionsgeschichte](gegenpruefung-jaamas-steuer.md)).

**Aufbau:** 1 Introduction · 2 Related work · 3 The exchange · 4 Three prices for a statement (Proposition 1, Fehlbetrag, Pivot zu Listenpreisen) · 5 Experimental design · 6 Results (6.1 Three prices, three directions; 6.2 What the directions cost; 6.3 Neither the model nor the run; 6.4 What a statement costs to produce) · 7 Discussion (7.1 What true words cost, and who pays; 7.2 Rules that language models will face) · 8 Limitations · 9 Conclusion · Anhänge A Beweise, B Wortlaute, C Anwendung, D Dauern und Kosten.

**Tabellen und Abbildungen:** T1 Meldungen je Preis und Modell; A1 Überschuss mit Intervallen ([abbildung-1.svg](abbildung-1.svg), `agents/abbildung1.py` in auction); T2 drei Läufe; T3 Tokens; T4 wer zahlt.

**Was noch fehlt, nach Vorrang (9.12.):**

1. Entschieden (Nutzer 10.12.): Ziel bleibt die Zeitschrift (JAAMAS). Dritter Anbieter ja, „so wie Gemini“: auf Harrysole über die eigene Anmeldung und die Codex-CLI, kein API-Schlüssel; Anfrage [OPENAI_O71_20261210.md](../../OPENAI_O71_20261210.md), erst Probe. Offen: Messung „wer zahlt“ mit Modellen (dem Nutzer am 10.12. erklärt).
2. ~~Zweiter Löser oder duale Schranke auf den 80 Runden.~~ Erledigt 10.12. (Versuch 51, auction `c958bf0`): CBC erreicht in allen 80 Räumungen und in den 595 ohne je einen Käufer denselben Überschuss wie HiGHS.
3. Messung mit Modellen zu „wer zahlt“ (Pivot zu Listenpreisen, gedeckte Regel, Gebühr) auf Runden mit der gemessenen Linie; kostet Geld, Betrag erst nach einer Probe.
4. Gemini unter der Abrechnung zu Listenpreisen und in Wiederholung (Rechner des Nutzers); Probe mit dem stärkeren Modell frühestens ab 13.12.
5. Ein anderer Weg zu fragen als Vergleich (Prioritätsmenü, Budget an Punkten).
6. Anhang A ausschreiben (Strahlargument zu Proposition 2, Schranke auf ganzen Beträgen); Hotelling, Coase, Green und Laffont am Original; EC-Tagungsbände.
7. Modellversionen, Kosten beim zweiten Anbieter, Erklärungen, Informationsblatt.

Erledigt seit dem 8.12.: Streuung (Versuch 47, statt „zweiter und dritter Lauf für Versuch 42“); Planer, der fragt (Versuch 45); zweiter Anbieter (Versuch 44); Rohantworten gesichert (Zweig `rohdaten`).

## Arbeitstitel

- *Paying for Displacement: Truthful LLM Agents in a Two-Sided Exchange for Agent Work*
- *The Payment Rule, Not the Solver: Coordinating LLM Agents through an Exchange for Compute*

## Hauptaussage in einem Satz

In einer Börse für Agentenarbeit entscheidet die Zahlungsregel, nicht der Löser, wie viel Überschuss verloren geht: Unter Zahlung nach Verdrängung (Pivot) melden Sprachmodelle als Auftraggeber wahr und die Börse erreicht das Optimum; zahlen sie ihr Gebot, melden sie weniger, und mit schwächeren Modellen fällt die Börse unter eine Warteschlange zum Listenpreis; ein zentrales Modell, dem man die wahren Werte gibt, plant fast so gut wie der Löser, kann diese Werte aber nicht selbst erfahren.

## Beiträge

- **C1 Mechanismus.** Eine Börse mit zwei bietenden Seiten für Agentenarbeit: Anbieter bieten Preisfunktionen mit Mengen- und Verbundrabatt (LESS), Kapazität und Plätze; Auftraggeber melden Workflows aus Stufen mit Wert und Wartekosten; die Räumung wählt Aufträge, Anbieter je Stufe und Reihenfolge auf den Plätzen exakt.
- **C2 Garantien und Grenze.** Unter Zahlung nach Verdrängung: wahre Meldung dominant (B1), freiwillige Teilnahme (B2), ohne Rabatt kein Fehlbetrag (B3), alle drei in Lean geprüft. Mit Rabatt kann Geld fehlen (B4); unter allen effizienten, anreizgerechten Regeln mit freiwilliger Teilnahme ist dieser Fehlbetrag der kleinste (Satz U, Schritt (b) in Lean; Schritt (a) aus der Literatur).
- **C3 Verhalten.** Drei Sprachmodelle als Auftraggeber, ohne Hinweis auf die beste Meldung: unter Pivot wahr (Versuch 35: 664 von 666; Versuch 42: 1785 von 1785), unter Zahlung des Gebots nicht (54 von 665). Das hält bei verfremdetem Wortlaut (Versuch 37) und mit Rückmeldung über fünf Male (Versuch 36). Eine Falle, die wie Pivot aussieht, aber Weniger-Melden belohnt, erkennen die stärkeren Modelle (Versuch 38).
- **C4 Vergleich auf denselben Runden.** Auf 80 größeren Runden mit Plätzen: Pivot-Börse 100 %, zentrales Modell mit wahren Werten 99,47 bis 99,72 % (Versuch 41), Warteschlange zum Listenpreis 96,24 %, Kontraktnetz 96,42 % (Versuch 40), Börse mit Zahlung des Gebots 92,81 % (haiku), 97,42 % (sonnet), 99,24 % (opus) (Versuch 42). Wer keinen Zuschuss will, räumt zu Listenpreisen: 99,56 % ohne Fehlbetrag (Versuch 43).

## Gliederung

Englischer Textentwurf der Abschnitte 3 bis 6: [entwurf-jaamas-3-6.md](entwurf-jaamas-3-6.md) (8.12.). Zusammenfassung, Abschnitte 1, 2, 7 bis 9 und Erklärungen: [entwurf-jaamas-1-2-7-9.md](entwurf-jaamas-1-2-7-9.md) (8.12.). Abweichung von der Gliederung dort: Pivot zu Listenpreisen steht als vierte Regel in 4.3, nicht nur in den Ergebnissen.

### 1 Introduction

Agenten verschiedener Eigentümer teilen knappe Rechenzeit; jeder kennt nur den eigenen Wert und Zeitdruck. Frage: Wie koordiniert man sie so, dass die Zuteilung gut ist, obwohl die Agenten selbst melden? Drei naheliegende Antworten (Listenpreis mit Warteschlange, zentrales Modell als Planer, Auktion) und warum sie sich an zwei Stellen unterscheiden: Rechnen und Anreiz. Beiträge C1 bis C4. Ergebnis in einem Absatz mit der Tabelle aus C4.

Quellen: vier Quellen zu Rechenbedarf und Knappheit (bisher nur Zusammenfassungen gelesen); „Inference Auctions“ (arXiv 2609.40070) und Gemp u. a. (arXiv 2610.22201) als nächste Arbeiten zum Markt.

### 2 Related work

1. Sprachmodelle als Bieter: Shah u. a. (2507.09083), Zhu/Shah/Parkes (2609.36365), Mehta (2612.04366), Fish/Gonczarowski/Shorrer, Kesari, Khaleti u. a. Abgrenzung: dort eine Einheit, eine Seite, kaum Effizienzmaß.
2. Märkte und Auktionen für Rechenzeit und Agentenarbeit: Harris u. a. (Inference Auctions), Gemp u. a. (sequentielle Auktionen für Workflows), Elmachtoub u. a. (Preismenü), Wellman (marktorientierte Programmierung), Kontraktnetz (Smith 1980, Sandholm 1993).
3. Kombinatorische Börsen und Fehlbetrag der VCG-Regel: Myerson–Satterthwaite, Krishna–Perry, Parkes u. a. (Börsen), McAfee (Handelsreduktion), Cavallo (Umverteilung).

Stand: Berichte `literatur-jaamas.md` (arXiv) und `literatur-jaamas-2.md` (Klassiker über Crossref und OpenAlex, AAMAS 2023 bis 2026, IJCAI 2023 bis 2025; kein Klassiker im Volltext). Nächste Arbeit zu Versuch 41: „Markets, Not Planners“ (arXiv 2608.23867): zentraler LLM-Zuteiler leicht zu manipulieren, Markt mit VCG-artiger Zahlung, nur Anbieterseite; hier dagegen die Seite der Auftraggeber und der Befund, dass der zentrale Planer mit wahren Werten fast optimal plant. Keine Arbeit in AAMAS und IJCAI zu LLM-Auftraggebern unter Pivot gegen Zahlung des Gebots gefunden (Abwesenheit in einer Suche, kein Beweis). **Fehlt:** EC-Tagungsbände; Volltexte von Myerson–Satterthwaite, McAfee, Krishna–Perry.

### 3 Model

- Auftraggeber, Aufträge als Workflows aus Stufen, Wert, Wartekosten (je angefangene Zeiteinheit) oder Frist; Regel „bis zur Abnahme“ (Dauer über Erfolgsquote).
- Anbieter, Gebote in LESS: Stückpreis, Höchstmengen, Kapazität, Plätze, Mengenrabatt.
- Räumung: Zuteilung und Reihenfolge, die den gemeldeten Überschuss maximiert; exakte Zeiten (`left_shift`).
- Maße: Überschuss bei wahren Werten, Saldo der Börse, Gewinn eines Auftraggebers durch eine andere Meldung.

### 4 Payment rules and guarantees

- Drei Regeln: Zahlung nach Verdrängung (`pivot`), Zahlung des Gebots (`pay-as-bid`), anteilige Deckung des Fehlbetrags (`pivot-covered`).
- Sätze B1 bis B3 mit Beweis; Lean im Anhang (geprüft ist die Schlusskette; die Eigenschaften der Räumung stehen dort als Voraussetzung).
- B4 mit Handbeispiel (zwei Auftraggeber, es fehlen 120); Satz U als untere Schranke; was `pivot-covered` und `pay-as-bid` dafür aufgeben.
- Anbieterseite: Annahme fester Anbietergebote; Gegenbeispiel B5 (Zahlung zum Gebot ohne Ruhepunkt, Edgeworth-Kreislauf). Vorschlag unten.

### 5 Experimental design

- Runden: 30 kleine (Versuch 35: zwei bis drei Auftraggeber, kein oder großer Rabatt), 80 große (Versuch 40: 4 bis 6 oder 8 bis 12 Auftraggeber, 1 oder 3 Plätze, kein oder großer Rabatt).
- Modelle: haiku, sonnet, opus über `claude -p` ohne Werkzeuge; Wortlaut der Fragen im Anhang.
- Messung: eine Meldung allein (die anderen wahr) und alle zugleich.
- Prüfungen: Löser gegen vollständiges Aufzählen; Zuteilung der Börse als Schranke für jedes Vergleichsverfahren; Pläne auf zwei Wegen gemessen; Gegenproben. Kosten je Versuch.

### 6 Results

- **6.1 Truthfulness by rule** (Versuche 35, 42): Anteil wahrer Meldungen je Regel und Modell; angegebener Wert in Prozent des wahren.
- **6.2 Robustness**: verfremdeter Wortlaut (37: 1327 von 1331 wahr, aber die meisten Antworten nennen VCG oder Clarke), Falle (38: sonnet und opus erreichen 60,7 und 79,7 % der besten Gewinne, haiku bleibt meist wahr), Lernen mit Rückmeldung (36, ein Lauf).
- **6.3 Efficiency against baselines** (39 bis 42): die Tabelle aus C4, je Einstellung; wo die Börse mit Zahlung des Gebots unter die Warteschlange fällt (haiku in 25 von 79 Runden).
- **6.4 Budget**: Fehlbetrag unter Pivot mit gemessenem Rabatt (Versuch 32: in 33 bis 94 von 100 Runden; auf den Runden von Versuch 40 in 5 von 80), `pivot-covered` und sein Preis (Versuche 28 und 36), Pivot zu Listenpreisen als Regel, die Effizienz statt Geld aufgibt (Versuch 43: 99,56 %, nie ein Fehlbetrag).

### 7 Discussion

- Der Vorsprung der Börse liegt im Anreiz, nicht im Rechnen (41 gegen 42).
- Wiedererkennen oder Herleiten (37 und 38): Was folgt daraus für den Entwurf von Regeln für Sprachmodelle?
- Wann sich eine Börse lohnt: Knappheit, Zahl der Aufträge, Wartekosten (40: Vorsprung über die Warteschlange bis 6,0 %).
- Anbieterseite und Fehlbetrag: wer den Zuschuss trägt.

### 8 Limitations

Ein Lauf je Fall in den großen Runden; drei Modelle eines Herstellers; Werte und Wartekosten gezogen, nicht gemessen; alle Aufträge zugleich (eine Räumung); feste Anbietergebote; Kosten nach Listenpreis.

### 9 Conclusion

### Anhang

A Beweise und Lean; B Wortlaut der Fragen; C Prüfung des Lösers; D Kosten und Dauer je Versuch.

## Was nicht hineinkommt (Nutzer 8.12.: einverstanden)

Die Versuche bis 27 (Harness, Stufenfluss, Bieter-Modellkonfiguration) gehören zu einer anderen Frage und zahlen das Gebot; sie bleiben draußen oder kommen in einen Satz der Einleitung. Satz P (Räumperiode) und die Anwendung mit Läufen von METR (Versuche 31 bis 34) sind Folgearbeiten; im Artikel höchstens ein Absatz in der Diskussion. Grund: JAAMAS will Mechanismus, Garantie und Verhalten; jedes weitere Thema verdünnt das.

## Ist ein Satz zur Anbieterseite nötig? (Nutzer 8.12.: kein neuer Satz)

Vorschlag (Vermutung, was Gutachter verlangen): kein neuer Satz. Die Anbieter bieten fest; das wird als Annahme benannt und begründet: Mit zwei strategischen Seiten gehen Effizienz, wahre Meldung, freiwillige Teilnahme und eine Börse ohne Zuschuss nicht zugleich (Myerson–Satterthwaite, aus dem Gedächtnis, an der Quelle zu lesen), und das Gegenbeispiel B5 zeigt, dass Zahlung zum Gebot auf der Anbieterseite keinen Ruhepunkt haben muss. Ein Satz würde den Artikel verlängern, ohne die Hauptaussage zu tragen. Gegenvorschlag, falls der Nutzer ihn will: Pivot auch für die Anbieter, mit dem Fehlbetrag als Preis, gerechnet auf den Runden von Versuch 40.

## Was noch fehlt, nach Vorrang

1. **Literatur, Rest** (8.12. zum größten Teil erledigt, `literatur-jaamas-2.md` und `literatur-jaamas-3.md`): Myerson–Satterthwaite trägt die Annahme fester Anbietergebote (Korollar 1, Bayessch und interim, also erst recht für unsere stärkeren Eigenschaften); Krishna–Perry nur im Erwartungswert und in der Bayesschen Klasse, Satz U steht auf eigenem Beweis; offen: ob in unserem Typenraum der Typ 0 der zögerlichste ist; EC-Tagungsbände.
2. ~~Eine Regel, die Effizienz aufgibt statt Geld~~ erledigt mit Versuch 43 (Pivot zu Listenpreisen). Offen bleibt ein Satz im Artikel, warum die Handelsreduktion nach McAfee hier nicht direkt passt (eine Ware, eine Seite je Handel) und welche Verallgemeinerungen es gibt (Babaioff–Walsh, MUDA; an der Quelle zu lesen).
3. **Streuung**: ein zweiter und dritter Lauf für Versuch 42 auf einem Teil der Runden, und Versuch 36 mit mehr als einem Lauf.
4. ~~Autorenhinweise von JAAMAS~~ gelesen (8.12., `literatur-jaamas-3.md`): keine Längengrenze gefunden; Zusammenfassung 150 bis 250 Wörter, 4 bis 6 Schlüsselwörter; **Informationsblatt von 1 bis 2 Seiten Pflicht**; LaTeX mit Vorlage von Springer Nature, Zitate nummeriert; Preprint erlaubt; offener Zugang wahlweise (3390 USD); single-anonymous; **Nutzung von Sprachmodellen im Methodenteil dokumentieren**, Hilfe beim Schreiben offenlegen; **Data availability statement Pflicht**.
5. Schritt (a) von Satz U an der Quelle nachlesen.
6. Ein Lernverfahren ohne Sprachmodell als Bieter (Q-Learning oder Banditen) als Einordnung zwischen Theorie und Modell: wünschenswert, nicht zwingend.

## Daten (Nutzer 8.12.)

`schneist/auction` wird **erst bei der Einreichung** öffentlich (Nutzer 8.12.: „Erst bei Einreichung“). Vorher geprüft (8.12.): 4 Zweige, 192 Commits, keine Schlüssel, kein `record/`, keine Rohantworten, Lizenz Apache 2.0; sichtbar würden Name und Gmail-Adresse des Autors in den Commits und der Rechnername im Zweig `harrysole-gemini-o71-20261206`. ase ist schon öffentlich (Lean-Beweise).

## Tabellen und Abbildungen

- T1: Vergleich auf den 80 großen Runden (C4), je Einstellung.
- T2: wahre Meldungen je Regel, Modell und Versuch (35, 37, 42).
- T3: Falle (38).
- A1: angegebener Wert in Prozent des wahren, je Modell unter Zahlung des Gebots (Verteilung).
- A2: Überschuss je Einstellung für Warteschlange, Börse mit Zahlung des Gebots je Modell und zentrales Modell.
