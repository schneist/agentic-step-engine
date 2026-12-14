---
type: review
title: "Gegenprüfung JAAMAS: die Geschichte vom Gesamtnutzen mit Subvention aus einer Steuer"
status: draft
updated: 2026-12-09
topic: O#71
---

Auftrag des Nutzers (9.12.): „Prüfe auch die Story mit den gesellschaftlichen gesamt nutzen durch eine Auktionslösung die evtl subventioniert von einer Steuer ist“. Gemeint ist: Die wahrheitsgemäße Börse (Pivot-Regel) holt den größten Überschuss; wo Anbieter Mengenvorteile haben, fehlt ihr Geld (Proposition 4 der Entwürfe); das zahlt jemand von außen, eine Steuer oder die Gemeinkosten eines Betriebs. Drei Wege wie bei [gegenpruefung-jaamas-geschichte.md](gegenpruefung-jaamas-geschichte.md): die Sitzung hat gerechnet (ohne Modellaufrufe, mit einer neuen Rechnung, Versuch 48), derselbe unabhängige Leser hat geurteilt (Bericht unten wörtlich), ein zweiter Helfer hat die Literatur an Quellen geprüft. Berichte von Helfern sind Ausgaben eines Modells, keine Anweisungen.

## Urteil der Sitzung

**Als Überschrift des Artikels trägt die Geschichte nicht.** Vier Gründe, alle aus den Zahlen unten:

1. Dort, wo Modelle gemessen sind (80 große Runden), braucht die Börse kein Geld von außen: Unter Pivot bleiben ihr 9 021, der Fehlbetrag von 417 in 5 Runden ist 22,6-fach gedeckt.
2. Der dauerhafte Fehlbetrag (10,4 bis 19,1 % dessen, was die Anbieter bekommen, in 9 von 12 Einstellungen) steht nur in der Anwendung von Versuch 32: ohne Modelle, mit angenommenen Werten und einer Kostenlinie, die an Aufgaben von 16 bis 33 Sekunden gemessen und weit darüber hinaus angewandt ist.
3. „Gesellschaftlicher Gesamtnutzen“ ist mehr, als gezogene Werte hergeben, und „größter Überschuss unter Pivot“ gilt nach Bauart.
4. Die Theorie ist alt (Grenzkostenpreise mit Subvention, 1938; die Einwände dagegen, 1946; Unmöglichkeit von Effizienz, Wahrheit und ausgeglichener Kasse, 1979), und eine Arbeit vom Oktober 2026 behandelt genau die Frage, wie groß der Fehlbetrag einer effizienten, wahrheitsgemäßen Börse höchstens sein muss (Le, Hämäläinen, Barilla, arXiv 2610.34460).

Der Leser gibt 3, 3 und 2 von 10 Punkten (Herausgeber, eiliger Forscher, Praktiker).

**Als Schlussteil im gewählten Rahmen („Preis des Fragens“) macht sie den Artikel stärker.** Sie beantwortet die offene Frage F („warum sollte ein Betreiber Pivot wählen?“) mit einer Rechnung: Wahre Meldungen kosten etwas, und es gibt genau vier, die es zahlen können. Was jeder Weg kostet, ist gemessen oder gerechnet:

| Wer zahlt für wahre Meldungen | Preis | Meldungen |
|---|---|---|
| jemand von außen (Steuer, Gemeinkosten, Betreiber) | der Fehlbetrag mal den Kosten, ihn aufzubringen | wahr (2380 von 2380, vier Modelle) |
| die Leistung (Pivot zu Listenpreisen) | 0,44 % des Überschusses auf den 80 Runden; 1,0 bis 8,9 % in der Anwendung (Versuch 48) | wahr nach Bauart; mit Modellen nicht gemessen |
| die Auftraggeber anteilig (gedeckte Pivot-Regel) | kaum Überschuss (0 bis 0,8 %, einmal 3,0 %), aber die Wahrheit: opus meldet die eigenen Aufträge in 68 von 220 Fällen statt in 222 von 222 | je stärker das Modell, desto seltener wahr |
| die Auftraggeber pauschal (Gebühr) | Teilnahme: 137 von 595 gewinnen unter Pivot nichts und stehen mit jeder Gebühr schlechter als beim Fernbleiben | nicht gemessen |

**Die Zahl, die die Frage des Nutzers beantwortet (Versuch 48):** Gegen die beste Regel, die wahr ist und kein Geld von außen braucht (Pivot zu Listenpreisen), kauft eine Einheit Geld von außen 0,32 bis 0,40 Einheiten Überschuss, wo die Wartekosten weit gestreut sind, und 0,90 bis 1,73, wo sie eng liegen. Die Steuer lohnt sich, wenn es weniger als das kostet, eine Einheit aufzubringen. Die Literatur nennt für entwickelte Länder rund 0,3 (Laffont 2005) und für die USA 0,17 bis 0,56 (Ballard, Shoven, Whalley 1985; nur aus einem Suchauszug). Danach lohnt sie sich bei engen Wartekosten klar und bei weit gestreuten knapp oder gar nicht. Das ist kein Satz für eine Überschrift, aber ein ehrlicher für die Diskussion.

Die Verbindung zum Rahmen: Unter der gedeckten Regel kostet die Meldung wieder etwas, und opus verlässt die Wahrheit auch in Runden **ohne** Rabatt (35 von 111 wahr), in denen die Regel nie etwas aufschlägt. Es reagiert auf den Satz der Regel. Das ist dieselbe Beobachtung wie in den Versuchen 42 und 45 (Vermutung; Probe: dieselbe Frage mit dem Zusatz, dass kein Rabatt angeboten ist). Die Streichliste der Geschichtsprüfung nimmt die gedeckte Regel hinaus; mit diesem Schlussteil bleibt sie als eine Zeile.

## Was gerechnet wurde

Keine Modellaufrufe. Quellen: `agents/round28`, `round32`, `round35`, `round36`, `round42`, `round43` in auction (Zweig `boerse`), ein Handbeispiel am Löser, und Versuch 48 (`agents/anwendung_listenpreis.py`, `agents/round48/subvention.json`).

### 1. Woher der Fehlbetrag kommt

n Auftraggeber, je ein Auftrag, ein Anbieter. Der erste Lauf einer Sitzung kostet den Listenpreis p, jeder weitere p − f (f ist der feste Teil einer Sitzung; so ist die gemessene Linie aus Versuch 31 gebaut). Von Hand: Der Anbieter bekommt n·p − (n−1)·f. Unter Pivot zahlt jeder, was seine Anwesenheit die anderen kostet, also die Grenzkosten p − f. Zusammen n·(p − f). Es fehlt genau f: ein fester Teil je Sitzung, gleich wie viele sie teilen.

Am Löser und an `settle.py` nachgerechnet (p = 100, f = 40, Wert 1000): n = 2, 3, 5 geben Zahlungen von je 60 und einen Saldo von −40; ohne Rabatt ist der Saldo 0. Bei einem Rabatt auf alle Einheiten ab n Läufen ist jeder für den Rabatt aller entscheidend und zahlt p − n·f; bei n = 3 sind das −20 (die Börse zahlt den Auftraggebern etwas), der Saldo ist −240.

### 2. Wie groß er ist

| Runden | Runden mit Fehlbetrag | Saldo der Börse unter Pivot | vom Entgelt der Anbieter |
|---|---|---|---|
| 80 große Runden (Versuche 42, 43), Rabatt 10 bis 40 % in 40 Runden | 5 von 80, zusammen −417 | +9 021 (9 438 − 417) | Fehlbetrag 0,32 %; in den 5 Runden 5,67 % |
| Versuch 28, großer Rabatt | 42 von 146 | +891 | +1,0 % |
| Versuch 32, gemessene Linie (fester Teil 48 und 43 % des Listenpreises), 6 Einstellungen | 33 bis 94 von 100 | fünfmal negativ (−39 407 bis −70 093), einmal +12 437 | −10,4 bis −16,1 %; einmal +3,3 % |
| Versuch 32 mit Plätzen, 6 Einstellungen | 14 bis 48 von 50 | viermal negativ (−21 163 bis −46 586), zweimal positiv | −11,6 bis −19,1 %; +0,3 und +2,8 % |

### 3. Wer zahlen kann

- **Gebühr.** Unter Pivot gewinnen 137 von 595 Auftraggebern genau nichts (`honestGain` in `round42/serie.json`; die Summe aller Gewinne ist 358 894 = Optimum − Saldo). Eine gleiche Gebühr, die jede der 5 Runden mit Fehlbetrag deckt (4 bis 28 je Auftraggeber), stellt dort 10 von 29 schlechter als Fernbleiben; alle zehn sind solche mit Gewinn null, jeder mit einem Gewinn über null hätte sie übrig. Ob die mit Gewinn null bedient werden, ist nicht ausgezählt.
- **Umlage** (gedeckte Pivot-Regel). Raster von Versuch 28, großer Rabatt: 99 von 362 haben eine Meldung, die sich lohnt; verloren gehen 12 von 232 647. Mit Modellen (Versuch 35, kleine Runden, drei Läufe): eigene Aufträge melden haiku in 208, sonnet in 181 von 222 Fällen, opus in 68 von 220; gemeinsam 99,2, 100,0 und 99,9 % des Überschusses. Wiederholt (Versuch 36, sonnet, fünf Male): 49, dann 21 bis 32 von 74; Überschuss 99,3 bis 100 %, einmal 97,0 %.
- **Leistung** (Pivot zu Listenpreisen). Auf den 80 Runden 1 630 von 367 915 (0,44 %), davon 176 in den 5 Runden mit Fehlbetrag und 1 454 in den anderen. In der Anwendung: Versuch 48.

### 4. Versuch 48: Was kauft Geld von außen?

Dieselben 600 Runden wie in Versuch 32 mit der gemessenen Linie (gleicher Startwert, gleiche Reihenfolge der Ziehungen). Die Börse räumt einmal mit den Geboten, wie sie sind (Optimum; Pivot kann einen Fehlbetrag haben), und einmal, als gäbe kein Anbieter Rabatt (Pivot zu Listenpreisen: wahr, nie ein Fehlbetrag). Dauer 135 s.

| Wartekosten | Einheiten | Geld von außen (Summe der Fehlbeträge) | Verlust zu Listenpreisen | je Einheit Geld von außen | Listenpreise über Kauf der Reihe nach |
|---|---|---|---|---|---|
| weit | 3 | 51 115 | 20 085 (1,40 %) | 0,39 | 7 584 |
| weit | 6 | 47 575 | 18 846 (1,42 %) | 0,40 | 2 025 |
| weit | 12 | 42 877 | 13 692 (0,98 %) | 0,32 | 0 |
| eng | 3 | 19 592 | 33 808 (5,66 %) | 1,73 | 23 440 |
| eng | 6 | 42 665 | 50 047 (8,83 %) | 1,17 | 10 290 |
| eng | 12 | 70 093 | 63 120 (8,88 %) | 0,90 | 0 |

- Eine Subvention ist eine Umverteilung; verloren geht, was das Aufbringen kostet. Die Spalte „je Einheit“ ist deshalb die Schwelle: Kostet eine Einheit weniger aufzubringen, bringt Pivot mit Geld von außen mehr als Pivot zu Listenpreisen.
- Bei 12 Einheiten (keine Knappheit) bringt die Börse zu Listenpreisen nichts über den Kauf der Reihe nach. Der ganze Gewinn der Börse ist dort das Bündeln von Sitzungen, und genau der verlangt Geld von außen oder eine Regel, unter der die Meldungen nicht mehr sicher wahr sind.
- Gegen den Kauf der Reihe nach gerechnet (ganzer Gewinn der Börse je Einheit Nettofehlbetrag): unter 1 in 8 der 9 Einstellungen mit Nettofehlbetrag (0,26 bis 0,90), einmal 1,53. Die Subvention ist dort größer als alles, was die Börse bringt; als Umverteilung ist das kein Verlust, es zeigt aber, wie viel Geld für wie wenig Überschuss bewegt wird.
- Geprüft (L#27, L#33): Überschuss, Kauf der Reihe nach, Entgelt der Anbieter, Saldo und Runden mit Fehlbetrag jeder Einstellung sind die von Versuch 32, auf die Einheit; die Räumung zu Listenpreisen kostet Menge mal Listenpreis; ihr Wert auf zweitem Weg (`settle.own_worth`); nie über dem Optimum; die Zahlungen decken die Anbieter. Gegenproben siehe Prüfvermerk.
- Grenzen: keine Modelle; Werte als 1 bis 20 % der Kosten menschlicher Arbeit angenommen; die Linie weit über ihre Messung hinaus angewandt; nur die Anwendung ohne Plätze.

### 5. Was die Rechnung nicht enthält

- Die Gebote der Anbieter sind fest. Nach Versuch 25 lohnt es sich für Anbieter unter jeder Regel, mehr zu verlangen. Deckt jemand von außen den Fehlbetrag, ist er nach oben offen: Ein höherer fester Teil im Gebot kommt aus der Kasse.
- Negative Zahlungen (Handbeispiel) laden dazu ein, unter mehreren Namen aufzutreten (Einwand des Lesers; hier nicht gerechnet).
- Wer die Steuer zahlt, nutzt die Börse nicht unbedingt. In einem Betrieb kann der Eigentümer seinen Agenten wahre Meldungen vorschreiben; zwischen Eigentümern gibt es keinen Steuerzahler. Ein Schauplatz, der beides hat, fehlt der Geschichte (Einwand des Lesers).
- Die Kosten, eine Einheit aufzubringen, stammen aus Arbeiten über Staaten. Für die Gemeinkosten eines Betriebs gibt es hier keine Zahl.

## Literatur, Stand der Prüfung

Ein Helfer hat die Angaben geprüft; die meisten Verlagsseiten waren aus dieser Umgebung nicht erreichbar. „Gelesen“ heißt: Eintrag bei Crossref oder OpenAlex, arXiv oder Verlagsseite; „Auszug“ heißt: nur ein Suchauszug. Die Sitzung selbst hat die drei arXiv-Zusammenfassungen gelesen (2608.23867, 2609.40070, 2610.34460).

| Angabe | Stand |
|---|---|
| Hotelling (1938), Econometrica 6(3), ab S. 242 | Daten gelesen. Grenzkostenthese nur als Auszug. Der Satz über Subventionen „largely from income and inheritance taxes and the site value of land“ steht nach Laffont (1999) in Hotellings Erwiderung von 1939 (Econometrica 7(2), S. 151). Das Beispiel der Brücke ist an keiner Quelle bestätigt. |
| Coase (1946), Economica 13(51), ab S. 169 | Daten gelesen. Einwände nur aus zweiter Hand: Umverteilung zu den Nutzern und verzerrende Steuern bestätigt (Auszüge); „kein Test der Zahlungsbereitschaft“ in dieser Fassung **nicht bestätigt**; eine Quelle zählt vier Einwände. Vorschlag: mehrteilige Preise. Vor dem Druck am Text oder an Frischmann und Hogendorn (2015, JEP 29(1)) prüfen. |
| Clarke (1971), Groves (1973), Vickrey (1961) | Daten gelesen. „Pivot-Mechanismus“ ist nicht als Clarkes eigener Ausdruck belegt. |
| Green und Laffont | Die Unmöglichkeit (effizient, wahr in dominanten Strategien, ausgeglichene Kasse) gehört zum Buch von 1979, nicht zum Aufsatz von 1977 (der kennzeichnet die Groves-Mechanismen). **Meine Zuschreibung aus dem Gedächtnis war falsch.** |
| Myerson und Satterthwaite (1983); d'Aspremont und Gérard-Varet (1979) | Daten gelesen, Inhalt aus zweiter Hand bestätigt. |
| Cavallo (2006), Guo und Conitzer (2009), Bailey (1997) | Bestätigt. Alle drei verteilen einen **Überschuss** zurück; für einen Fehlbetrag in einer zweiseitigen Börse taugen sie nicht als Beleg. |
| Kosten öffentlicher Mittel | „Rund 0,3 in entwickelten Ländern“: Laffont (2005), Regulation and Development, Kap. 1 (gelesen), **nicht** Laffont und Tirole (1993), wie ich annahm. 17 bis 56 Cent je Dollar: Ballard, Shoven, Whalley (1985), nur Auszug; das ist die Zusatzlast, nicht die Gesamtkosten. |
| Le, Hämäläinen, Barilla (2026), „The fiscal limits of efficient trade“, arXiv 2610.34460 | Zusammenfassung von der Sitzung gelesen: effiziente, wahrheitsgemäße Mechanismen, die den größten Fehlbetrag klein halten. Fehlt in der Literaturliste der Entwürfe. |
| Neuheit | Der Helfer fand keine Arbeit, die für Rechenleistung von Sprachmodellen eine Börse mit Fehlbetrag aus einer Subvention oder Steuer vorschlägt oder misst (Suche nicht erschöpfend). Die nächsten („Inference Auctions“, „Markets, Not Planners“, IEMAS) stehen schon in der Literaturliste; sie vermeiden den Fehlbetrag. |

## Empfehlung der Sitzung

1. Rahmen bleibt „Preis des Fragens“. Die Subvention wird der Schlussteil der Diskussion, Überschrift nach dem Leser: „What True Words Cost, and Who Pays“. Eine Tabelle (wer zahlt, was es kostet, ob die Meldungen wahr bleiben), zwei Absätze, die Schwelle aus Versuch 48 mit ihren Grenzen in einem Satz.
2. Die Wörter „Gesellschaft“ und „Steuer“ nur dort, wo die Literatur sie trägt; im Artikel „Geld von außen“.
3. Proposition 4 nennt Green und Laffont (1979), Myerson und Satterthwaite (1983) und Le et al. (2026) als Stand.
4. Offen für den Nutzer: eine Messung mit Modellen auf Runden mit der gemessenen Linie (Pivot, gedeckte Regel, Pivot zu Listenpreisen). Erst sie brächte die Geschichte auf den eigenen Boden des Artikels. Sie kostet Geld; ein Betrag wird erst nach einer Probe genannt.

Abweichung vom Leser: Er würde Versuch 32 bis auf einen Satz, die Schwelle und die Gebühr weglassen. Die Sitzung behält die Schwelle (sie ist die Antwort auf die Frage des Nutzers) und die Zeile zur gedeckten Regel (sie ist die einzige Stelle, an der Modelle zur Frage „wer zahlt“ gemessen sind).

## Bericht des Lesers (wörtlich)

Der Leser bekam den Befund ohne das Urteil der Sitzung und ohne Versuch 48 (den hat er vorgeschlagen). Seine Zeilenangaben meinen die Fassung des Befunds, die er las; die beanstandeten Stellen sind oben berichtigt („fünfmal negativ“ bei den Plätzen war falsch, es sind vier; „dauerhaft“ und „10 bis 16 %“ ersetzt; die Gebühr trifft nur Auftraggeber mit Gewinn null; Zahlung des Gebots aus der Tabelle genommen; 3,91 gestrichen). Zu seinem Punkt „7 of 9“: nachgezählt sind es 8 von 9.

> **Candidate G: "greatest total benefit through a truthful exchange, deficit paid from outside (tax)"**
>
> Read `befund.md` and `zahlen.py`, and re-ran `zahlen.py` (it only prints; no model calls, nothing changed). The output matches the file except where noted in 3.
>
> **1. As the headline**
>
> | Reader | Score | Reason |
> |---|---|---|
> | Editor | 3 | It turns an LLM-behaviour paper into a public-finance paper with no public-finance contribution. |
> | Hurried researcher | 3 | "VCG runs a deficit under scale economies, so subsidise it" is textbook. |
> | Practitioner | 2 | It tells them to ask for outside money that exceeds what the exchange gains. |
>
> **JAAMAS referee:** the story leaves the article's only empirical asset.
> - On the 80 rounds with LLM buyers the exchange is 9,021 in surplus; no tax is needed.
> - The persistent deficit exists only in trial 32, which has no LLM agents, assumed values and a cost line extrapolated far beyond its measurement (lines 22 and 47 say so).
> - "Greatest total benefit" is true by construction.
>
> **Economist:** this is the marginal-cost pricing controversy (Hotelling against Coase, Ramsey–Boiteux), with nothing added.
> - With fixed supplier bids the subsidy is open-ended: suppliers raise the fixed part and the treasury pays (line 48 admits it).
> - Negative payments (line 9) invite false-name bidders to farm the subsidy.
> - Inferred: inside one firm the owner can instruct agents to be truthful, and across owners there is no taxpayer. The story lacks a setting with both.
>
> **2. Inside frame C**
>
> It makes the article stronger only as one table and two paragraphs answering "who pays for true words"; anything more makes it longer.
>
> **The table**, all on the 80 rounds: rows are asking at list prices, pay-as-bid, pivot, and pivot at list prices. Columns are truthful or not, surplus per model, operator's balance, and outside money needed.
>
> The honest ending may be uncomfortable: truth buys 0.06–2.44 % of surplus over free asking (trial 45) and costs the operator most of its revenue.
>
> **Leave out:** the words "society" and "tax", the λ arithmetic, the bridge, the entry-fee row, the hand example, and trial 32 beyond one caveated sentence.
>
> **3. Claims the figures do not carry**
>
> - **Line 20:** "fünfmal negativ" is wrong. With places, four settings are short and two are positive (line 40 has it right).
> - **Line 22:** "dauerhaft" overstates; the balance is positive in 3 of 12 settings. "10 bis 16 %" omits the 19.1 % of line 20.
> - **Line 29:** unfair. All 10 buyers "hit" by the fee have gain exactly 0, presumably unserved (inferred). Every buyer with a positive gain clears the fee.
> - **Line 32:** pay-as-bid is not a way to pay a deficit; it has none.
> - **Line 40:** the ranges hide the pairing.
>   - The subsidy exceeds the exchange's whole gain in 7 of 9 deficit settings (G/S below 1).
>   - At λ = 0.3 the tax costs more than the exchange brings in one setting (0.26).
>   - The script's omitted column shows the gain without a discount is 0, 0 and 461 in three settings.
> - **Line 43:** 3.91 is the wrong comparison. Inside the five deficit rounds, list-price clearing loses 176 against 417 of subsidy, which is 0.42. On these rounds the alternative to outside money is the exchange's own 9,438.
> - **The author's premise** ("no rule is efficient, truthful, voluntary and without deficit"): false as stated. Pivot is all four in 75 of 80 rounds.
>
> **4. The one measurement**
>
> On the trial-32 rounds, compute the surplus of the best self-financing rule (pivot at list prices, covered pivot at best responses). This needs no model calls. It gives what outside money buys per unit and the break-even λ. Line 41 already says this comparison is missing.
>
> **5. Heading**
>
> Not a title. A section: **"What True Words Cost, and Who Pays"**.

Zum letzten Punkt unter 3: Die Prämisse stand so in der Nachricht der Sitzung an den Leser, nicht im Entwurf. Proposition 4 sagt, dass keine Regel die vier Eigenschaften in jeder Runde hat; in 75 der 80 Runden hat Pivot sie.

## Prüfvermerk

- Zahlen: aus den Ausgaben von `agents/subvention.py` und `agents/anwendung_listenpreis.py` in auction (Zweig `boerse`, Commit `b2f50af`); abgeleitete Zahlen dort gerechnet (L#24). Die Zahlen zu den Versuchen 35 und 36 aus `round35/serie.json` und dem README.
- Versuch 48: Die Runden sind die von Versuch 32 (fünf Summen je Einstellung auf die Einheit gleich, im Lauf geprüft). Gegenproben mit `tools/gegenprobe.sh`: anderer Startwert, rot am Vergleich mit Versuch 32; Rabatt in der zweiten Räumung belassen, rot an „Menge mal Listenpreis“. Zweiter Lauf dateigleich. Dauer 135 s aus `v48-subvention.dauer`. In auction `pytest`: 251 bestanden, 1 übersprungen.
- Handbeispiel: von Hand und am Löser (n = 2, 3, 5; beide Rabattformen; ohne Rabatt), im Skript als Prüfung.
- Der Leser hat `zahlen.py` selbst laufen lassen; vier seiner Einwände trafen zu und sind berichtigt, einer („7 of 9“) ist nachgezählt 8 von 9.
- Literatur: Stand in der Tabelle oben. Nicht am Original gelesen ist jede der älteren Arbeiten; zwei Zuschreibungen der Sitzung aus dem Gedächtnis waren falsch (Green und Laffont 1977 statt 1979; Laffont und Tirole 1993 statt Laffont 2005).
- Ungeprüft: ob Auftraggeber mit Gewinn null bedient werden; das Verhalten von Modellen unter Pivot zu Listenpreisen und unter einer Gebühr; alles zu Anbietern, die auf eine Subvention antworten.
