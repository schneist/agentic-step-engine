---
type: question
title: "Forschungsfrage"
status: draft
updated: 2026-12-06
topic: O#71
---

# Forschungsfrage und Gliederung der Arbeiten

Gliederung vom 2026-12-06 (Vorschlag des Nutzers, bestätigt): **eine Kernarbeit** für eine Zeitschrift, die den Mechanismus und seine Theorie liefert, und **Folgearbeiten** außerhalb von Zeitschriften, die ihn als Werkzeug benutzen.

## Kernarbeit: der Mechanismus

**Wie vergibt man knappe Kapazität mehrerer Modelle an Aufträge, die aus mehreren Stufen bestehen, wenn Zeitwert und Dauer der Aufträge nicht bekannt sind, und welche Zahlungsregel hält die Meldungen wahr?**

Bausteine, mit Stand:

| | Baustein | Stand |
|---|---|---|
| K1 | Modell: Auftrag aus Stufen, jede Stufe von mehreren Modellen bedienbar (Dauer, Kosten, Erfolg), Kapazität je Modell über die Zeit, Wartekosten bis zur Abnahme | in Skripten benutzt (Versuche 15 bis 18), nicht als Modell aufgeschrieben |
| K2 | Zuteilung: exakt, als gemischt-ganzzahliges Programm | vorhanden (`auction/winner.py`, HiGHS) |
| K3 | Zahlung: Verzögerungszahlung; wahre Meldung des Zeitwerts dominant | Skizze und Rechnung an Fällen (Satz 2 in [Theorie](theorie.md)); Beweis für Stufen und mehrere Modelle fehlt |
| K4 | Abrechnung nach gehaltener Dauer hält auch die Meldung der erwarteten Dauer wahr | gerechnet (Versuch 27); Beweis fehlt; Angel u. a. 2016 vorher lesen |
| K5 | Negativbefund: Zahlt man das Gebot je Stufe, gibt es bei verbundenen Stufen keinen gefundenen Ruhepunkt | Gegenbeispiel aus gemessenen Runden (Versuch 25); ein kleines, von Hand prüfbares Beispiel mit Beweis fehlt |
| K6 | Einordnung gegen Warteschlange, Prioritätsmenü und die Auktion um einzelne Anfragen | Warteschlange und Menü gerechnet (Versuche 17, 26); der Vergleich mit einzelnen Anfragen fehlt |
| K7 | Werkzeug: ein nachvollziehbares Paket | fehlt; heute Skripte unter `agents/` in auction, in ase nichts gebaut |
| K8 | Auswertung an Dauern von außen | fehlt; Quellen ohne eigene Läufe: METR (24 008 Läufe), DeepSWE (Läufe mit Kosten, in Elmachtoub u. a. benutzt; nicht geladen) |

### Abgrenzung (Texte gelesen 2026-12-06, Hauptteile)

- **Inference Auctions** (arXiv 2609.40070): eine Auktion um die Reihenfolge einzelner Anfragen an *ein* Modell auf *einem* Rechner; der Wert ist linear im Rang, die Reihenfolge ist an den Präfix-Cache gebunden, Zahlung nach VCG. Dauer, Aufträge aus mehreren Stufen und mehrere Modelle kommen nicht vor (im Hauptteil kein Treffer für „workflow“, „processing time“, „multi-stage“); als offene Richtungen nennt die Arbeit mehrere Rechner und reichere Latenz-Präferenzen. Sie nennt sich die erste anreizverträgliche Prioritätsvergabe für LLM-Serving; das kann die Kernarbeit also nicht sein.
- **Elmachtoub, Kanoria, Tan** (arXiv 2610.33334): eine Warteschlange im Dauerbetrieb, Kunden mit privater Warteempfindlichkeit, der Anbieter wählt Priorität und Bedientiefe, Preismenü zur Selbstauswahl; keine Auktion, ein Modell, keine Stufen. Kalibriert an 2 260 veröffentlichten Läufen von DeepSWE.

Was die Kernarbeit ihnen gegenüber hat: den Auftrag als Verbund von Stufen an verschiedenen Modellen (K1, K5), die Abrechnung nach dem Lauf (K4), Bezahlung bei Abnahme. Was sie ihr voraushaben: Beweise, ein laufendes System (SGLang), Daten von außen.

### Eine offene Entscheidung im Kern

Wer ist der Spieler? Die Theorie (K3, K4) hat die **Auftraggeber** mit privatem Zeitwert als Spieler; das Repository auction und Versuch 25 haben die **Anbieter** als Bieter. Empfehlung: die Auftraggeber, weil dort die private Größe echt ist (hinter allen Anbietern steht heute derselbe Listenpreis); die Anbieterseite liefert Kosten und Dauern und den Negativbefund K5.

## Folgearbeiten: Anwendungen des Werkzeugs

Keine Zeitschrift nötig; jede rechnet mit dem Mechanismus der Kernarbeit und nennt ihre Annahmen.

| | Frage | Stand |
|---|---|---|
| F1 | Harness gegen ein Modell, das den Ablauf selbst macht | Versuche 19 bis 21, 24; [Harness gegen Modell](harness-gegen-modell.md) |
| F2 | Wann lohnt der Schnitt eines Auftrags in Stufen? | Versuch 22, Satz 3 (Schwelle 15 bis 30 % Zusatzarbeit) |
| F3 | Eigenes Modell und Investition: Was ist die Wahl wert, wann trägt sich eine eigene Maschine? | Versuch 24, [Model Serving](model-serving.md) |
| F4 | Wie viele Preisklassen braucht ein Anbieter? | Versuch 26 (drei Klassen: 77,0 bis 88,1 %) |
| F5 | Ankünfte über die Zeit, Mindestpreis unter Dauerlast | Versuch 23, mit den Schwächen, die das Review nennt |
| F6 | Bieter anderer Anbieter | zwei Gemini-Modelle über Harrysole, je 15 von 15 abgenommen |

## Was gleich bleibt

Treiber ist Knappheit bei einem Preis, der den Markt nicht räumt; ohne Knappheit und ohne Unterschied im Zeitwert bringt jede Vergabe dasselbe (Satz 1). Satz 1, die Verzögerungszahlung für einen Platz und das Prioritätsmenü sind Lehrbuchstoff und Einordnung, kein Beitrag (siehe [Literatur](literatur.md)).

Siehe [Theorie](theorie.md), [Mechanismen](mechanismen.md), [Versuche](versuche.md), [Auswahl der Workflows](workflow-auswahl.md), [Grenzen](grenzen.md).
