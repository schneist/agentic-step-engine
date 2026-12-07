---
type: question
title: "Forschungsfrage"
status: draft
updated: 2026-12-06
topic: O#71
---

# Forschungsfrage und Gliederung der Arbeiten

Gliederung vom 2026-12-06 (Nutzer): **die Auktion als Werkzeug im Mittelpunkt**, dazu **eine erste Anwendung mit Ergebnissen**; weitere Fragen (Harness, Schnitt, Investition) werden Folgearbeiten außerhalb von Zeitschriften, die das Werkzeug benutzen.

## Storyline (Nutzer 2026-12-06, gegen den Stand geprüft)

| | Glied | Beleg und Stand |
|---|---|---|
| 1 | Arbeit von KI-Agenten braucht viel Rechenleistung und belastet die Umwelt; es liegt im Interesse der Gesellschaft, sie effizient zu gestalten. | Quellen von außen, nur Zusammenfassungen gelesen ([Literatur](literatur.md), „Energie und Umwelt“). Eigene Messung von Energie gibt es nicht: Wir messen Geld und Zeit. In der Arbeit ein Absatz der Einleitung, kein Ergebnis. |
| 2 | Es gibt verschiedene Wege der Ausgestaltung: Listenpreis mit Warteschlange, Preismenü mit Prioritätsklassen, Auktion. | Versuche 25 bis 27; Konkurrenz vom Herbst 2026. Börse gegen Kauf der Reihe nach zum Listenpreis: Versuch 29, 0 bis 12,4 % mehr Überschuss. |
| 3 | Auktionen teilen effizient zu, weil sie Wissen heben, das nur die Bieter haben (Zeitwert, Dauer, Kosten). | Versuch 27: Meldung des Zeitwerts deckt bei breiten Zeitwerten 83,2 bis 86,1 % des Wegs zum Hellseher, bei engen 49,7 bis 50,5 %. Der Vorteil hängt an der Streuung der Zeitwerte. |
| 4 | Skalen- und Verbundeffekte sind vorhanden (Cache, Batching, Auslastung); LESS drückt sie aus. | Preisfakten in [Model Serving](model-serving.md); eine Quelle von außen misst Batching (Literatur). In den Runden bis Versuch 30 sind die Rabatte gesetzt. Gemessen in Versuch 31 an kleinen Aufgaben: zwei Aufträge in einer Sitzung kosten rund ein Viertel weniger, vier rund ein Drittel weniger, als fester Teil je Sitzung (43 bis 48 % eines Einzellaufs). Größere Aufgaben und der Verbund zwischen verschiedenen Aufgaben sind nicht gemessen. Versuch 32 rechnet die Anwendungen mit dieser Kurve. |
| 5 | Workflows bilden die Arbeit ab, auch im zeitlichen Verlauf. | Stufen, Dauer, Warten bis zur Abnahme und die Reihenfolge auf den Plätzen eines knappen Anbieters im Kern (Zweig `boerse`, Schritt 6; Versuch 30). In der Anwendung seit Versuch 33 zwei Stufen je Workflow und Ankünfte über ein Fenster; dort zeigt sich, dass einmaliges Räumen je Fenster das Warten nicht verdient, sobald Aufträge über mehr als wenige Minuten verteilt ankommen. Räumen in Folge gegen belegte Plätze ist seit Schritt 7 im Kern (Versuch 34): Es nimmt den Verlust des Sammelns weg; der Mehrwert der Börse braucht aber Aufträge, die zugleich da sind. |
| 6 | Gebote sind schwer zu formulieren; deshalb LESS erweitern, mit Prüfung, Erklärung in Sätzen und Bestätigung. | Für Anbieter gemessen (Übersetzung aus natürlicher Sprache); für Auftraggeber gebaut, nicht gemessen. Das ist ein Hindernis, das das Werkzeug abbaut, nicht die Spannung der Arbeit. |
| 7 | **Spannung:** Die Regeln müssen stabil sein (wahre Angaben lohnen, es gibt einen Ruhepunkt). Genau die Skaleneffekte, die die Zuteilung effizient machen, lassen die anreizgerechte Zahlung die Kosten nicht decken. | Börse Schritt 4: ohne Rabatt nie ein Fehlbetrag; mit Mengenrabatt in 45 von 95 zufälligen Runden, Handbeispiel mit Zahlungen unter null ([Entwurf](boerse-entwurf.md) §5). Anbieterseite: Zahlung zum Gebot ohne gefundenen Ruhepunkt bei viel Warten (Versuch 25). Beweise fehlen. |
| 8 | Daher braucht der Markt eine Steuerung in einem Rahmen: Jemand setzt die Regel und entscheidet, welche Eigenschaft weicht. | Folgt aus 7. Die Arbeit rechnet Regel (c) als Maßstab und daneben zwei Regeln, die den Fehlbetrag decken (alle zahlen ihr Gebot; Fehlbetrag anteilig auf die Auftraggeber), je mit dem Gewinn durch Falschmeldung (Nutzer 2026-12-06: ja). |
| 9 | Zusammen: ein Werkzeug, mit dem sich Marktregeln für Agentenarbeit vergleichen und Szenarien bewerten lassen. | Räumung, Abrechnung, unabhängige Nachprüfung stehen. `scenario` gibt es nur für die Beschaffungsauktion, nicht für die Börse. „Markt etablieren“ ist Ziel, nicht Ergebnis. |

Abgrenzung in einem Satz: Die Konkurrenz versteigert Priorität für einzelne Anfragen an ein Modell; hier sind es Skaleneffekte, Workflows mit Ablauf und zwei bietende Seiten (Glieder 4, 5 und der Aufbau als Börse).

## Kernarbeit: die Auktion als Werkzeug

**Eine Börse für Agentenarbeit: Beide Seiten bieten. Anbieter bieten Modellkapazität in LESS, Auftraggeber bieten auf Workflows mit Ablauf; eine Zuteilung räumt beides.**

Was das Werkzeug ausdrücken kann und warum das zählt (Nutzer 2026-12-06):

- **Skaleneffekte**: LESS drückt Mengen- und Verbundrabatte kompakt aus (Sprache und Auswahlmodell SQS aus der Dissertation des Autors, TUM 2011, laut README von auction). Beim Serving kommen sie aus Cache, Batching und Auslastung ([Model Serving](model-serving.md)).
- **Zeit**: Ein Workflow hat einen Ablauf; Stufen belegen Kapazität in der Zeit, Warten kostet (Versuch 18).
- **Koordination**: Eine Zuteilung über alle Aufträge und Anbieter statt einzelner Käufe nacheinander (Versuch 17).
- **Zwei Seiten**: Der Betreiber ist eine Börse, kein Verkäufer; Anbieter und Auftraggeber bieten.

Bausteine, mit Stand:

| | Baustein | Stand |
|---|---|---|
| K1 | Angebotsseite: Gebote in LESS mit Mengen- und Verbundrabatt, geprüft und bestätigt | vorhanden (auction, `less.py`, Übersetzung gemessen) |
| K2 | Zuteilung der Anbieter, exakt (SQS auf HiGHS, unabhängig geprüft) | vorhanden (`winner.py`) |
| K3 | Workflow mit Ablauf: Stufen, Reihenfolge, Kapazität in der Zeit, Warten bis zur Abnahme | im Kern (Zweig `boerse`): `workflows`, Warten bis zur Abnahme, Plätze mit Reihenfolge in der Räumung |
| K4 | Nachfrageseite: Gebote der Auftraggeber (Wert, Zeitwert oder Frist, erwartete Dauer) | gebaut auf Zweig `boerse` (`order.py`: Wert, Zeitwert oder Frist, Mindestquote); erwartete Dauer kommt aus den Geboten der Anbieter |
| K5 | Räumung der Börse: eine Zuteilung über beide Seiten | gebaut auf Zweig `boerse` (`exchange.py`), gegen vollständiges Aufzählen geprüft |
| K6 | Zahlungsregel für zwei Seiten | Regel (c) gebaut (`settle.py`); mit Mengenrabatt deckt sie die Zahlungen an die Anbieter nicht immer, siehe unten und [Entwurf](boerse-entwurf.md) §5 |
| K7 | Theorie: Was gilt für Anreize und Ruhepunkte | Skizzen für eine Seite (Sätze 1 bis 3, Versuche 25, 27 in [Theorie](theorie.md)) |
| K8 | Erste Anwendung mit Ergebnissen | erste Fassung gerechnet (Versuch 29): Abnahme und Tokens aus veröffentlichten Läufen, Dauer, Preise, Werte und Rabatte angenommen; ohne Stufen |

### Die schwierige Stelle: Zahlungen an einer Börse

Mit zwei bietenden Seiten lassen sich nicht alle vier Wünsche zugleich erfüllen: beste Zuteilung, wahre Gebote als beste Strategie, freiwillige Teilnahme, und eine Börse, die kein Geld zuschießt (Myerson und Satterthwaite 1983; aus der Erinnerung, nicht gelesen). Die Zahlung nach Ersparnis kostet die Börse Geld; schon bei einer Seite zahlt der Käufer damit das 2,5- bis 5,6-Fache (Versuch 14). Die Kernarbeit muss wählen, was sie aufgibt, und zeigen, was das kostet. Kandidaten: Zahlung zum Gebot (Versuch 25: bei viel Warten kein gefundener Ruhepunkt), Preise im Kern, eine Gebühr der Börse. Die Befunde zur Verzögerungszahlung und zur Abrechnung nach gehaltener Dauer (Versuch 27) gelten für die Nachfrageseite allein und gehen als Teil ein.

### Erste Anwendung (Vorschlag)

Knappe Kapazität eines großen Modells für Workflows mehrerer Auftraggeber, gegen Listenpreis mit Warteschlange und gegen ein Prioritätsmenü. Dauern, Kosten und Erfolg aus Messungen; für eine Zeitschrift aus Aufgaben von außen (METR, DeepSWE oder eigene Läufe auf Terminal-Bench).

### Abgrenzung (Texte gelesen 2026-12-06, Hauptteile)

- **Inference Auctions** (arXiv 2609.40070): eine Auktion um die Reihenfolge einzelner Anfragen an *ein* Modell auf *einem* Rechner; der Wert ist linear im Rang, die Reihenfolge ist an den Präfix-Cache gebunden, Zahlung nach VCG. Dauer, Aufträge aus mehreren Stufen und mehrere Modelle kommen nicht vor (im Hauptteil kein Treffer für „workflow“, „processing time“, „multi-stage“); als offene Richtungen nennt die Arbeit mehrere Rechner und reichere Latenz-Präferenzen. Sie nennt sich die erste anreizverträgliche Prioritätsvergabe für LLM-Serving; das kann die Kernarbeit also nicht sein.
- **Elmachtoub, Kanoria, Tan** (arXiv 2610.33334): eine Warteschlange im Dauerbetrieb, Kunden mit privater Warteempfindlichkeit, der Anbieter wählt Priorität und Bedientiefe, Preismenü zur Selbstauswahl; keine Auktion, ein Modell, keine Stufen. Kalibriert an 2 260 veröffentlichten Läufen von DeepSWE.

Was die Kernarbeit ihnen gegenüber hat: eine Gebotssprache für Skaleneffekte, den Auftrag als Workflow mit Ablauf an verschiedenen Modellen, zwei bietende Seiten, Bezahlung bei Abnahme. Was sie ihr voraushaben: Beweise, ein laufendes System (SGLang), Daten von außen.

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
