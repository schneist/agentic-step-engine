---
type: design
title: "Entwurf: Börse mit zwei bietenden Seiten in auction"
status: draft
updated: 2026-12-06
topic: O#71
---

# Entwurf: Börse mit zwei bietenden Seiten in auction

Zum Lesen, nichts davon ist gebaut. Gebaut wird erst nach Zustimmung des Nutzers; es sind Änderungen an Gebotssprache, Löser und Tests in `schneist/auction`. Grundlage: `docs/bid-language.md`, `docs/mip-formulation.md` und die Skripte unter `agents/` dort, Stand auction `e59d1d7`.

## 1. Was es heute gibt

- **Anbieter** bieten in LESS: Preis und Höchstmenge je Los, Regeln für Mengen- und Verbundrabatt, Aufschläge, eine gemeinsame Kapazität über mehrere Lose (`capacity`). Jedes Gebot wird geprüft und über seinen Hash bestätigt.
- **Ein Käufer** steht in der Ausschreibung: Bedarf je Los und `requirements`. Damit lassen sich schon heute ausdrücken: eine Frist als Summe der Millisekunden der Stufen eines Auftrags, Verspätung je angefangener Sekunde (`overCost`), eine Mindestquote des Erfolgs, Bezahlung bei Abnahme (`repeat`).
- **Die Zuteilung** minimiert Zahlungen plus diese Kosten des Käufers, exakt auf HiGHS, und wird ohne Löser nachgeprüft (`check-award`).
- **Mehrere Aufträge** gibt es nur in Skripten (`agents/auftraege.py`): Sie schreiben alle Aufträge als Anforderungen des einen Käufers in eine Ausschreibung. Dass die Zeit selbst Kapazität ist (ein Modell bedient Stufen nacheinander), rechnet nur Versuch 18, durch Aufzählen.

Was fehlt: Der Auftraggeber ist kein Bieter. Er hat keinen Wert, den er nennt, kann nicht abgelehnt werden, bestätigt nichts und bekommt keine eigene Zahlung.

## 2. Das Gebot eines Auftraggebers

Eine zweite Art Gebot, `order.json`, neben `bid.json`. Vorschlag:

```json
{ "auction": "agenten-2026-12", "buyer": "kunde-a",
  "orders": [
    { "id": "a", "workflow": "reparatur-bericht",
      "value": 250000,
      "waiting": { "per": 1000, "amount": 19 },
      "minSuccess": 950000,
      "untilAccepted": true } ] }
```

- `workflow` nennt einen Ablauf aus der Ausschreibung (Abschnitt 3).
- `value` ist das Höchste, was der Auftraggeber für den erledigten Auftrag zahlt (ganze Zahl in kleinsten Einheiten, wie alle Beträge). Liegt die Zuteilung darüber, bleibt der Auftrag liegen.
- `waiting` ist sein Zeitwert: Betrag je angefangener Zeiteinheit bis zur Abnahme. Alternativ `deadline` mit `lateCost`, wie heute in den Anforderungen.
- `minSuccess` und `untilAccepted` wie heute.
- Keine Gleitkommazahlen, keine Regeln mit Bedingungen im ersten Schritt. Mengenrabatt auf der Nachfrageseite („zehn Aufträge, dafür billiger“) wäre eine spätere Erweiterung mit den Regeln von LESS.

Geprüft, erklärt und bestätigt wird es wie ein Gebot eines Anbieters: `validate`, `explain` (in Sätzen, mit Beispiel: „bei 40 Sekunden bis zur Abnahme zahlen Sie höchstens …“), Hash, Bestätigung. Die Übersetzung aus eigenen Worten läuft beim Auftraggeber, wie heute beim Anbieter.

## 3. Der Workflow mit Ablauf im Kern

Die Ausschreibung bekommt `workflows`:

```json
"workflows": [ { "id": "reparatur-bericht", "stages": ["reparatur", "bericht"] } ]
```

- Im ersten Schritt ist ein Ablauf eine Folge von Stufen; ihre Zeiten addieren sich, ihre Erfolgsquoten multiplizieren sich. Das ist, was die Anforderungen heute rechnen.
- Eine Stufe ist ein Los der Ausschreibung (etwa `reparatur`), dessen Menge die Stufen aller Aufträge zählt. Anbieter bieten wie bisher auf Lose; eine Mengenregel über ein Los ist damit ein Rabatt über die Stufen vieler Aufträge, das sind die Skaleneffekte. (Beim Bau von Schritt 1 so festgelegt; der erste Entwurf hatte je Auftrag eigene Lose `<auftrag>-<stufe>`, damit griffen Mengenregeln nicht über Aufträge hinweg. Folge für Schritt 3: Die Räumung braucht je Auftrag und Stufe die Zuordnung zu einem Anbieter, weil Zeit und Quote je Auftrag gelten.)
- Stufen, die nebeneinander laufen (ein Ablauf als Graph), sind ein zweiter Schritt: Dann zählt nicht die Summe, sondern der längste Weg.

**Zeit als Kapazität**, zwei Stufen des Ausbaus:

| | was | Aufwand | Grenze |
|---|---|---|---|
| A | Kapazität als Zahl von Losen je Anbieter, wie heute (`capacity`) | klein, schon im Löser | Wer vor wem bedient wird, bleibt außen vor; Warten entsteht nur aus den eigenen Stufen |
| B | Kapazität als Plätze, die Stufen nacheinander belegen; die Zuteilung legt auch die Reihenfolge fest | groß: Reihenfolge-Variablen im Programm, exakte Nachprüfung der Zeiten | wächst schnell mit der Zahl der Stufen am knappen Anbieter; braucht eine Obergrenze in der Ausschreibung |

Empfehlung: A zuerst, damit die Börse mit zwei Seiten steht; B danach, weil erst B den zeitlichen Aspekt ganz trägt (Versuch 18: 8,0 bis 13,5 % Unterschied) und weil die Sätze zur Verzögerungszahlung von der Reihenfolge handeln.

## 4. Räumung

Ein Programm über beide Seiten:

- neu je Auftrag eine Variable „angenommen“;
- Ziel: Summe der Werte der angenommenen Aufträge minus Zahlungen an die Anbieter minus Wartekosten, so groß wie möglich;
- Bedarf, Anforderungen und Wartekosten eines Auftrags gelten nur, wenn er angenommen ist;
- alles andere (Preisfunktionen der Anbieter, Regeln, Kapazität) bleibt, wie es ist.

Eigenschaften, die der Bau halten muss:

- **Nichts ändert sich ohne Nachfrageseite.** Eine Ausschreibung ohne `workflows` und ohne `order.json` gibt dieselbe Zuteilung und dieselben Hashes wie heute; die 183 Tests bleiben grün.
- **Unabhängige Nachprüfung.** `check-award` rechnet Werte, Zahlungen, Zeiten und Quoten in exakter Arithmetik nach, ohne Löser, auch für abgelehnte Aufträge (Ablehnen ist nur richtig, wenn kein Preis unter dem Wert erreichbar war: das prüft nicht `check-award`, sondern der Löser mit Lücke 0, wie heute).
- **Zahlungsregel getrennt.** Die Räumung legt fest, wer was bekommt. Was jeder zahlt und erhält, rechnet ein eigener Schritt danach (Abschnitt 5), damit die Arbeit Regeln an derselben Zuteilung vergleichen kann.

## 5. Zahlungsregeln zur Wahl

Mit zwei bietenden Seiten gehen beste Zuteilung, wahre Gebote, freiwillige Teilnahme und eine Börse ohne Zuschuss nicht zugleich (Myerson und Satterthwaite 1983, aus der Erinnerung, nicht gelesen). Die Regeln unterscheiden sich darin, was sie aufgeben:

| | Regel | gibt auf | was wir dazu schon haben |
|---|---|---|---|
| a | Jeder zahlt und erhält sein Gebot; die Börse behält die Spanne | wahre Gebote auf beiden Seiten | Versuch 25: bei viel Warten kein gefundener Ruhepunkt der Anbieter |
| b | Zahlung nach Ersparnis auf beiden Seiten (VCG) | die Börse schießt zu | Versuch 14: schon bei einer Seite das 2,5- bis 5,6-Fache |
| c | Auftraggeber zahlen, was ihre Anwesenheit die anderen kostet (Verzögerungszahlung, Abrechnung nach gehaltener Dauer); Anbieter erhalten ihr Gebot | wahre Gebote der Anbieter | Satz 2, Versuch 27; Listenpreise der Anbieter sind heute ohnehin fest |
| d | Preise im Kern, möglichst nah an (b) | wahre Gebote, aber kein Zuschuss und keine Gruppe, die ohne die Börse besser fährt | Versuch 25: Ersparnisse lagen in vier Runden im Kern |

Ob (c) der Börse einen Überschuss oder ein Defizit lässt, ist gerechnet (Schritt 4, auction `121ccc8` auf `boerse`): Ohne Rabatt fehlt der Börse nie Geld, denn was die Anwesenheit eines Auftraggebers die anderen kostet, ist dann mindestens der Preis seiner eigenen Stufen. Mit Mengenrabatt kann Geld fehlen, und eine Zahlung kann unter null fallen: Wer einen Anbieter über die Rabattschwelle bringt, macht die Stufen der anderen billiger. Handbeispiel: ein Anbieter, 100 je Bericht, ab zwei Berichten 60 Nachlass je Stück, zwei Auftraggeber mit je einem Bericht. Beide Berichte kosten 80, jeder Auftraggeber zahlt −20, der Börse fehlen 120. In 200 zufälligen Runden des Testgenerators (Startwert 2026, 196 mit Zuschlag) griff in 95 ein Rabatt; in 45 davon war die Bilanz negativ, in keiner der 101 anderen. Die gezogenen Rabatte sind klein (1 bis 4 je Stück), keine Zahlung lag dort unter null. Im Beispiel `examples/agents` zahlen die Auftraggeber 11,05 USD, die Anbieter erhalten 8,75 USD, der Börse bleiben 2,30 USD.

Damit trifft (c) genau die Stelle, an der LESS seinen Vorteil hat: Skaleneffekte. Die Regel bleibt eingebaut, wie sie ist (ein Abschneiden bei null gäbe die wahren Gebote auf); welche Eigenschaft bei Rabatten weichen soll, entscheidet die Arbeit nicht vorab, sondern rechnet drei Regeln an derselben Zuteilung (Nutzer 2026-12-06; Versuch 28, auction `75bfd23`): Zahlung nach Verdrängung, alle zahlen ihr Gebot, Fehlbetrag anteilig auf die Auftraggeber. Erstes Ergebnis: Die anteilige Deckung bringt die Börse auf null und kostet wenig Anreiz (beste Gewinne zusammen 1,3 % des Überschusses bei großem Rabatt, je ein Abweichler auf einem Raster).

Empfehlung: Die Räumung so bauen, dass alle vier als Abrechnung danach rechenbar sind; (a) und (c) zuerst, (b) als Maßstab, (d) wenn die Arbeit es braucht. Für die erste Anwendung (c), weil dort die private Größe der Auftraggeber liegt und die Anbieter zu Listenpreisen liefern. Die Kernarbeit zeigt dann an derselben Zuteilung, was jede Regel kostet: Zuschuss der Börse, Gewinn durch Falschmeldung, Ruhepunkt ja oder nein.

## 6. Was die Kernarbeit damit behaupten könnte

1. Eine Gebotssprache für beide Seiten, die Skaleneffekte (LESS) und Abläufe mit Zeitwert ausdrückt, und eine exakte Räumung dazu.
2. Für die Nachfrageseite: wahre Meldung von Zeitwert und erwarteter Dauer unter Regel (c) mit Abrechnung nach dem Lauf (Beweis fehlt; Versuch 27 rechnet einen Platz).
3. Für die Angebotsseite: Zahlung zum Gebot je Stufe hat bei verbundenen Stufen keinen Ruhepunkt (kleines Beispiel mit Beweis fehlt; Versuch 25).
4. Was die Unmöglichkeit in Zahlen kostet: Zuschuss unter (b) gegen Verlust an Zuteilung unter (a), an gemessenen Runden.

## 7. Erste Anwendung

Knappe Kapazität eines großen Modells, mehrere Auftraggeber mit Workflows aus zwei Stufen und verschiedenem Zeitwert, drei bis fünf Anbieter (Modellkonfigurationen, auch die Gemini-Modelle). Verglichen mit Listenpreis und Warteschlange und mit einem Prioritätsmenü. Dauern, Kosten und Erfolg zuerst aus den vorhandenen Messungen (Versuche 15, 20, 21), für die Zeitschrift aus Läufen von außen (METR, DeepSWE).

## 8. Schritte (zugestimmt 2026-12-06: A vor B, Regel c, fester Höchstbetrag)

Stand: Schritte 1 bis 3 gebaut (`772f5a4`): Gebot des Auftraggebers, `workflows`, Schließen der Aufträge, Räumung (`auction/exchange.py`, Befehle `close-orders`, `clear`, `check-clearing`), Zahlung an die Anbieter zu ihrem Gebot. Schritt 4 gebaut (`121ccc8`): Abrechnung der Auftraggeber nach Regel (c) (`auction/settle.py`, Befehle `settle`, `check-settlement`); Proben: Beispiel von Hand, 285 andere Angaben von Wert, Zeitwert, Frist oder mit weggelassenem Auftrag in 12 zufälligen Runden ohne Gewinn, ohne Rabatt nie ein Fehlbetrag. Als Probe für Schritt 2 dient nicht `agents/auftraege.py`, sondern: vollständiges Aufzählen an 25 zufälligen Runden und die Gleichheit mit der Beschaffungsauktion, wenn alle Aufträge erledigt werden müssen. Schritt 5 gerechnet (Versuche 28 und 29), Schritt 6 gebaut (`eb04f49`: `places` an einer Kapazität, Reihenfolge je Platz in der Räumung, exakte Startzeiten in der Zuteilung) und angewendet (Versuch 30). Dabei ein Fehler der Räumung bei langen Laufzeiten gefunden und behoben (L#33). Offen: Workflows mit mehreren Stufen in der Anwendung, Ankünfte über die Zeit, Abrechnung nach gehaltener Dauer, gemessene statt gesetzter Skaleneffekte, Beweise. Der ganze Umbau lebt auf dem Zweig `boerse` in auction (Nutzer 2026-12-06), nicht auf `main`.

1. `order.json`: Modell, `validate`, `explain`, Hash, Bestätigung; Tests und Gegenproben. Kein Löser berührt.
2. `workflows` in der Ausschreibung; Aufträge werden zu Losen und Anforderungen. Die Skripte `agents/auftraege.py` und `frist.py` rechnen dieselben Runden als Probe (L#27).
3. Räumung mit „angenommen“ (Ausbau A); `check-award` erweitert; Probe: ohne Nachfrageseite byteweise dieselben Zuteilungen wie heute.
4. Abrechnung (a) und (c), (b) als Maßstab; Probe an den Fällen von `agents/theorie/probe.py` und Versuch 27.
5. Erste Anwendung rechnen und vorlegen.
6. Ausbau B (Reihenfolge am knappen Anbieter) als eigener Schritt mit eigener Rückfrage.
7. Räumen in Folge (zugestimmt 2026-12-07, gebaut in auction `98a4981` auf `boerse`): Eine Kapazität mit Plätzen kann `busyUntil` nennen, je Platz die Millisekunden ab Rundenbeginn, bis er frei ist; `exchange.busy_after` rechnet das aus einer Räumung für die nächste. Rabatte eines Anbieters zählen je Räumung. Seit `139265f` wird jede Räumung zweimal gelöst (L#34).
8. Gebots-Flow (zugestimmt 2026-12-22, auf `boerse`): Stufe 1 ohne Modell gebaut (auction `ebcfcfc`). `ase/order.flow.json` rechnet das Gebot eines Käufers aus seinen Verträgen (`derive-order`), prüft, bestätigt und legt es für `close-orders` ab. Probe `agents/gebotsflow.py`: 74 von 74 Käufern der kleinen Runden über ase, alle Gebote gleich den wahren, 30 von 30 Runden geräumt und abgerechnet, 0 Modellaufrufe. Stufe 2 (`ase/order-model.flow.json`, ein Agentenschritt bestimmt das Gebot aus den Verträgen in Sätzen; `agents/gebotsflow_modell.py` fragt am selben Tag auch direkt) ist gebaut. Probe mit acht Modellen und 2 Käufern (0.0867 USD, AWS): 0 von 16 Läufen kamen durch den Flow, weil der Ordner für die Antwort fehlte (Fehler im Flow, kein Befund über die Modelle); direkt 15 von 16 gültig. Schon der erste Aufruf im Flow kostet mehr als der ganze direkte (0.0250 gegen 0.0049 USD, ohne Cache; 4750 Eingabe-Tokens mehr im Median). Zweite Probe mit dem berichtigten Flow (0.0457 USD, dieselben 16 Fälle): 12 von 16 gültig; in 3 der 4 übrigen lag schon eine Antwort in richtiger Form vor, nur ohne `Done` (seither `roundsPerHole` 1, ohne Modell geprüft). Der erste Aufruf im Flow kostet wieder mehr als der ganze direkte (0.0258 gegen 0.0049 USD, ohne Cache). Die Serie mit 74 Käufern ist nicht gelaufen. Stattdessen `ase/order-answer.flow.json` ohne Agentenschritt: Das Modell wird direkt gefragt, der Flow prüft die Form, baut, bestätigt und legt das Gebot ab. Geprüft mit den 16 direkten Antworten (`agents/gebotsflow_antworten.py`, 0 Modellaufrufe in ase): 15 von 15 gültigen mit denselben Zahlen abgegeben, die ungültige und sechs eingebaute Fehler gestoppt. `agents/bieten.py` verbindet beides zu einem Befehl: fragt das Modell direkt, bei falscher Form einmal nach, und gibt über den Flow ab; Probe mit acht Modellen und einem Käufer (0.00409 USD, AWS): 8 von 8 Geboten abgegeben, bei nova-pro nach einer Nachfrage (falsches Feld). Seit auction `0672911` auch für mehrere Käufer einer Runde zugleich (`@all`): eine Kostengrenze für alle, ein Fehler bei einem Käufer hält keinen anderen auf, ein zweiter Start fragt nur, was fehlt; geprüft ohne Modell (11 Tests, sechs Gegenproben, eine echte Runde mit 3 Käufern bis zur Abrechnung), Probe mit acht Modellen und den 3 Käufern einer Runde (auction `6462597`, 0.01088 USD, AWS): 24 von 24 Geboten abgegeben, 8 von 8 Runden abgerechnet, 7 von 24 Geboten mit den wahren Zahlen in jedem Auftrag; in 6 von 8 Runden kostet das die Räumung nichts, bei glm-5 und gemma3-27b 485 von 2490. Dabei gefunden: Antworten mit geschweiften Klammern vor dem JSON werden als ungültig gelesen; in `bieten.py` behoben, in der Auswertung der Versuche (`melden.stated_orders`) offen (`agents/verpasst.py`: höchstens 297 von 125152 Antworten der Archive, die meisten je Modell in Versuch 65 bei deepseek-v3.2, 45 von 446). Nachlesen (zugestimmt 2026-12-22, auction `22ee89d`): Die Versuche lesen eine Antwort von der ersten bis zur letzten Klammer; mit dem letzten ganzen JSON-Objekt sind 390 Antworten mehr gültig. Der Vergleich je Tabelle des Artikels steht in `agents/README.md` von auction („The trials read a second time“, `agents/nachlesen_tabelle.py`); gespeicherte Serien und Artikel sind unverändert, der Artikel behält die bisherige und nennt die zweite in einem Absatz (Nutzer 2026-12-22). Intervalle zu Tabelle 2 bis 5 und der Vergleich der Zahlungsregeln auf denselben Runden: `agents/intervalle.py` (auction `98414d9`), noch nicht im Artikel.

Jeder Schritt endet mit grünen Tests, Gegenprobe und Vorlage; Merge nach `main` in auction nur nach „ja“, weil Gebotssprache, Löser und Tests betroffen sind.

## 9. Offene Fragen an den Nutzer

1. **Ausbau A vor B**, oder gleich die Reihenfolge am knappen Anbieter in den Löser?
2. **Zahlungsregel der ersten Anwendung**: (c) wie empfohlen, oder (a), näher an dem, was auction heute tut?
3. **Wert des Auftraggebers**: ein fester Höchstbetrag je Auftrag wie oben, oder soll ein Auftraggeber schon im ersten Schritt Rabatte über mehrere Aufträge ausdrücken können (LESS auf der Nachfrageseite)?

Siehe [Forschungsfrage](frage.md), [Theorie](theorie.md), [Mechanismen](mechanismen.md).
