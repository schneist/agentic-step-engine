---
type: review
title: "Vorlage und Gegenprüfung: Schlussteil „wer zahlt“ nach Versuch 50"
status: draft
updated: 2026-12-10
topic: O#71
---

# Schlussteil „wer zahlt“ nach Versuch 50: Vorlage für einen unabhängigen Leser (L#40)

Der Nutzer hat am 10.12. zugestimmt, den Schlussteil des Entwurfs ([entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md), Abschnitt 7.1) mit den Zahlen von Versuch 50 neu zu schreiben. Damit ändern sich der letzte Satz der Zusammenfassung, Beitrag 4 und Tabelle 4. Nach L#40 gehen Titel, Hauptaussage und Zusammenfassung vor dem Fließtext an einen unabhängigen Leser; jede Aussage nennt den Versuch, der sie misst. Quellen in `schneist/auction`, Zweig `boerse`: `agents/README.md` (Abschnitte „Trial 50 (probe)“ und „Trial 50: … series“), `agents/round50/wer-zahlt.json`, `agents/round50/raster-probe.json`, `agents/round50/raster-fehlbetrag.json`, `agents/round43/listenpreis.json`.

## Vorlage (Teil 1, vor der Prüfung)

**Title** (unverändert). *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Main claim.** What a language model states for a buyer follows what the statement costs: free words are overstated, charged words understated, pivotal words true (trials 42, 44, 45, 47). True words leave a deficit under quantity discounts (trial 43; Proposition 2). In our measurement the buyers can cover it without the statements changing if a buyer's part does not grow with what it states (a fee in equal parts on the buyers served, trial 50), and not if it does (a share in proportion to stated worth, trials 35 and 50); clearing at list prices avoids the deficit with a guarantee, at 0.93 % of the surplus (trials 43, 50).

**Abstract, new ending** (replaces "True words have a price: the operator's income and, under quantity discounts, a deficit the buyers cannot cover without their statements ceasing to be true."):

> True words have a price: the operator's income and, under quantity discounts, a deficit. Whether the words stay true depends on how it is covered. Shared among the buyers in proportion to stated worth, it leads the strongest model to understate in 159 of 286 cases. Shared in equal parts among the buyers served, or avoided by clearing at list prices at 0.9 % of the surplus, it leaves 842 and 854 of 858 statements true; only the second comes with a guarantee.

To stay within 250 words the abstract loses the bracket that describes the exchange (kept: "with an exact clearing") and the clause "with the same model one round ends between 18 and 100 % of the optimum".

**Contribution 4.** *What true words cost, and who pays* (Section 7.1). The operator keeps 2.45 % of the surplus under the pivot rule against 13.4 to 37.1 % under pay-as-bid (trial 42). Under quantity discounts the pivot rule runs a deficit, one fixed part of a session, and no efficient, truthful, voluntary rule collects more (Proposition 2). On the 40 rounds with a discount (286 buyers) we measure three ways around it with the same three models (trial 50): clearing at list prices keeps the guarantee and the statements (854 of 858 are the buyer's own orders) at 0.93 % of the surplus; a fee in equal parts on the buyers served keeps the surplus and, without a guarantee, the statements (842 of 858); a share in proportion to stated worth moves the strongest model off its orders (127 of 286).

**Table 4.** Who pays for true statements under a discount. Statements: buyers that state their own orders, of 286, haiku / sonnet / opus (trial 50; first row trial 42 on the same 40 rounds).

| who pays | what it costs | guaranteed: truth a best answer whatever the others state; nobody worse off than staying away | statements of the models |
|---|---|---|---|
| somebody outside (the operator, the overhead of a firm, a public budget): the pivot rule | the shortfall (417 in 5 of the 40 rounds, trial 43; 10.4 to 19.1 % of what the suppliers receive in the application, trial 32), times what raising a unit of money costs | both (Proposition 1) | 286 / 286 / 286 |
| the work done: pivot at list prices | 0.93 % of the surplus on the 40 rounds (0.44 % on all 80, trial 43); 1.0 to 8.9 % in the application (trial 48) | both (Proposition 1) | 285 / 283 / 286 |
| the buyers served, in equal parts: a fee | no surplus (100.00, 99.99 and 100.00 % kept) | neither (Proposition 2 excludes both together); at the true orders none of the 19 buyers served in the 5 short rounds ends worse off than staying away (parts of 6 to 34; the closest keeps 4 of a gain of 27) | 285 / 274 / 283 |
| the buyers, in proportion to what the pivot payment leaves them of their stated worth: the covered rule | 0.36 % of the surplus with opus (99.64 % kept), none with the other two | neither | 282 / 277 / 127 |

**Reading of the table (planned paragraph).** The two rules that charge the buyers differ in what a reader of the rule can see. Under the proportional share a lower statement lowers the buyer's own part, and opus says so in its reasons ("shrinking the stated surplus that sets our share of any supplier-payment shortfall"): it states a worth below the true one in 159 of 286 cases, 12 of them gain (all in the 5 rounds where the pivot rule is short), 5 lose. Under equal parts a buyer's part does not depend on its own stated worth as long as the award stays the same; no statement of any model gains, and of the 160 statements of a grid for the 29 buyers of the 5 short rounds none gains, against 35 under the proportional share (in the other 35 rounds no statement can gain under either rule: without a shortfall at the true orders the payment is at least the pivot payment and equals it at the truth). Neither rule makes truth dominant, and by Proposition 2 no efficient, voluntary rule that collects more than the pivot rule can. So what the fee row reports is behaviour and a grid, not a guarantee: a buyer's part also depends on what the others pay, and a model that searched for it might find a statement that gains. [Argument aus den Formeln, an keinem Beispiel geprüft.]

**What is not claimed.** That a fee in equal parts is incentive compatible; that the result holds for other models, other wordings or repeated play; that 40 drawn rounds of one generator stand for an application. One run per case under these three rules.

## Fragen an den Leser

1. Trägt jede Zahl der Vorlage ihre Quelle, und steht sie dort so (Wert, Bezugsgröße, Einheit)?
2. Wo behauptet ein Satz mehr, als die genannte Messung hergibt (Stärke der Wörter, Verallgemeinerung, Ursache)?
3. Ist die Aussage zu Proposition 2 richtig gebraucht (Wortlaut in Abschnitt 4 des Entwurfs, Absatz „The deficit“)?
4. Was würde ein Gutachter von JAAMAS an Hauptaussage, Zusammenfassung und Tabelle 4 als Erstes beanstanden?
5. Fehlt eine naheliegende Gegenerklärung für den Unterschied zwischen Gebühr und anteiliger Regel?


## Teil 2: Bericht des unabhängigen Lesers und was daraus wurde (10.12.)

Gelesen hat ein Helfer ohne den Verlauf der Sitzung, mit der Vorlage oben, dem Entwurf und den Quellen in auction (`agents/README.md`, `round50/`, `auction/settle.py`). Bestätigt hat er die 12 Zellen der Tabelle (je 286), 842 und 854 von 858, 159 / 12 / 5, 127, 99.64 %, 417 in 5 Runden, 0.93 %, 0.44 % und das Raster 160 / 0 / 35. Beanstandet hat er:

| Nr. | Befund | Folge |
|---|---|---|
| 1 | **Falsch.** „Under equal parts a buyer's part does not depend on its own stated worth“: Der eigene Teil hängt über die Pivot-Zahlungen der anderen an der eigenen Meldung. Wer knapp über der Schwelle meldet, ab der sein Auftrag nicht mehr erledigt würde, hebt die Zahlung der anderen und senkt den Fehlbetrag. | Am Löser nachgerechnet (`agents/gebuehr_beispiel.py`, Beispiel X): 61 statt 500 gemeldet spart 19 unter der Gebühr und 20 unter der gedeckten Regel. Die Hauptaussage „if a buyer's part does not grow with what it states“ ist gestrichen. |
| 2 | **Falsch.** Tabelle 4 nannte für die gedeckte Regel „neither“. Sie ist freiwillig (niemand zahlt mehr als seinen gemeldeten Wert, `settle.py`); damit folgt aus Proposition 2, dass Wahrheit dort keine beste Antwort sein kann. Für die Gebühr gibt Proposition 2 allein nur „nicht beides“. | Spalte „guarantees“ neu: gedeckte Regel „voluntary; truth not a best answer“, Gebühr „neither“ mit zwei Beispielen: X (Wahrheit keine beste Antwort) und Y (ein Käufer mit einem Auftrag im Wert von 61 zahlt 73). |
| 3 | Zusammenfassung 271 Wörter (Grenze 250). | 249, gezählt. |
| 4 | „2.45 %“ steht in der Tabelle von Versuch 43, nicht 42. | Im englischen Text stehen keine Versuchsnummern; in der Vorlage war die Angabe falsch. |
| 5 | „10.4 to 19.1 %“ ohne „in 9 of 12 settings“. | Im Entwurf mit dem Zusatz. |
| 6 | „in proportion to stated worth“ ist ungenau. | „in proportion to what the pivot payment leaves each buyer of the worth it stated“ (Abschnitt 4), in der Tabelle kurz „what they state they keep“. |
| 7 | README von Versuch 50 nannte noch das Raster der Probe (66 Meldungen) als Beleg für die Gebühr. | Satz ersetzt, zweiter Nachtrag im README (auction `4ec1d94`). |
| 8 | **Zu stark.** „Whether the words stay true depends on how it is covered“; „the strongest model“; „keeps the statements“; „might find a statement that gains“; „opus says so in its reasons“ (ein Zitat aus der Probe). | Ersetzt durch Zählungen aus einem Lauf („842 of 858 statements are the buyer's own orders“), „one run“, das gerechnete Beispiel statt „might“; das Zitat ist gestrichen. Der Unterschied zwischen Gebühr und gedeckter Regel steht als Befund an einem Modell (sonnet weicht unter der Gebühr öfter ab, 12 gegen 9 Fälle). |
| 9 | **Fehlende Gegenerklärungen.** Wortlaut (der Satz der gedeckten Regel nennt den gemeldeten Wert des Käufers, der der Gebühr keine eigene Zahl; opus meldet unter der gedeckten Regel gleich oft zu wenig, wo sie nie etwas aufschlägt); Wissen und Risiko (die gewinnende Meldung unter der Gebühr braucht die Aufträge der anderen und kann den Auftrag kosten). | Beide stehen in 7.1 als Lesarten, nicht als Ursache; nachgezählt aus `serie.json`: 145 von 257 Fällen ohne Fehlbetrag, 14 von 29 mit. |
| 10 | Raster grob (4 oder 6 Meldungen je Käufer); ein Lauf je Fall; die 108 Aufrufe der Probe sind Teil der Serie; die Gebühr von Versuch 50 (auf bediente Käufer) ist nicht die von Versuch 48 (auf alle: 10 von 29 schlechter gestellt); Frage nach Anreizverträglichkeit im Mittel. | Grenzen (zwei Punkte), 7.1 (Satz zur Gebühr auf alle Käufer), Anhang A (Vergleich mit Regeln, die nur im Mittel wahrheitsgemäß sind; noch zu schreiben). |

Hauptaussage nach der Prüfung: Was ein Sprachmodell für einen Käufer meldet, folgt dem, was die Meldung kostet (Versuche 42, 44, 45, 47). Wahre Meldungen lassen unter Mengenrabatt einen Fehlbetrag (Versuch 43; Proposition 2). Keine effiziente Regel legt ihn auf die Käufer um und behält beide Garantien. Pivot zu Listenpreisen behält sie für 0,93 % des Überschusses (Versuche 43, 50). Von den zwei Regeln, die die Käufer belasten, hat in einem Lauf mit drei Modellen eine die Meldungen wahr gelassen (Gebühr: 842 von 858, obwohl Wahrheit dort keine beste Antwort ist, Beispiel X) und eine nicht (gedeckte Regel: opus meldet in 159 von 286 Fällen einen niedrigeren Wert); warum, ist nicht gezeigt (Versuch 50).

## Teil 3: zweiter Leser, am fertigen Schlussteil (10.12.)

Ein zweiter Helfer ohne Verlauf las die geänderten Absätze des Entwurfs gegen dieselben Quellen und rechnete aus `round50/serie.json` nach. Ohne Befund blieben alle Zahlen des Schlussteils (die 12 Zellen, 854 und 842, 159 / 12 / 5 / 142, 145 von 257 und 14 von 29, 16 / 15 / 1 unter der Gebühr, das Raster, 19 Käufer und 6 bis 34 und 4 von 27, die Überschüsse, 36,35 und 217,39 USD, die Beispiele X und Y) und die Spalte „guarantees“ der Tabelle 4. Beanstandet hat er:

| Nr. | Befund | Folge |
|---|---|---|
| 1 | **Falsche Bezugsgröße.** „on small rounds without any discount (68 of 220)“: Die 68 von 220 stehen für alle 30 kleinen Runden, 15 davon mit Rabatt. | „on the 30 small rounds, 15 of them without any discount“. |
| 2 | **Zu stark.** „It follows the sentence of the rule, not the arithmetic of the round at hand“ nennt eine Ursache als Tatsache; der Vergleich 145 von 257 gegen 14 von 29 trennt die Lesarten nicht, weil ein Käufer die Aufträge der anderen nicht sieht. | Satz gestrichen; der Vergleich steht mit diesem Vorbehalt. |
| 3 | **Zu stark.** „The statement that would gain is … just above the worth at which the order is no longer done“: In Beispiel X gewinnt jede Meldung unter dem Preis eines einzelnen Laufs. | Am Löser für jede Meldung von 61 bis 100 geprüft (`gebuehr_beispiel.py`: 61 bis 98 gewinnen, ab 99 nichts; allein mit 98 wird der Käufer nicht bedient). Text und README berichtigt; dass das Risiko die Modelle abhielt, steht als „we cannot say“. |
| 4 | **Zu stark.** Die Gebühr hieß in 7.2 eine Regel, unter der Wahrheit „nearly best“ ist, die gedeckte eine, unter der „almost nothing is to be gained“; für die Gebühr ist das nicht gemessen. „Answered truthfully by all three models“ für 842 von 858. | Ersetzt durch die Zählungen (842 von 858; 159 von 286). |
| 5, 6 | **Unklar.** „truth cannot be a best answer whatever the others state“ liest sich wie „nie“; in Zusammenfassung, Beitrag 4 und Schluss fehlte „whatever the others state“. | „there are statements of the others against which truth is not a best answer“; „always a best answer“ in der Zusammenfassung, sonst der volle Wortlaut. |
| 7 | Kleinere Unstimmigkeiten: „neither comes with a guarantee“ (die gedeckte Regel ist freiwillig); „both guarantees of Proposition 1“ (drei Teile); „0.9 %“ im Schluss ohne Bezug; „the only way around the deficit“; Verweis auf die gedeckte Regel in Abschnitt 2; „a statement that gains exists“ in den Grenzen. | Alle berichtigt. |
| – | Nebenbei: „15 state next to nothing for an order that is not done either way“ (README) war für 2 der 15 nicht gezeigt. | README und Entwurf: 14 nennen weniger als 1 % des wahren Werts (13 ohne Wirkung, 1 verliert 18), 2 von sonnet 43 und 45 % (ohne Wirkung). |

Nicht geprüft hat auch der zweite Leser: den Beweis von Proposition 2, die Rohantworten der Modelle, die Pivot-Zeile aus Versuch 42 über `wer-zahlt.json` hinaus.

Lehre daraus (für den Skill `lehren` am Ende der Sitzung): Die falsche Aussage zu 1 hätte ein Rechenbeispiel am Löser vor der Vorlage gefunden; das Raster fand sie nicht, weil es zu grob ist.

## Teil 4: Vorlage nach Versuch 52 (drei Läufe statt einem), 10.12.

Versuch 52 hat jeden Fall von Versuch 50 noch zweimal gefragt (auction `agents/round52/wiederholung.json`, `agents/README.md`, Abschnitt „Trial 52“). Bevor der Fließtext geändert wird, gehen die geänderten Aussagen an einen unabhängigen Leser (L#40). Jede Aussage nennt, was sie misst.

**Zusammenfassung, letzter Satz (neu).** „In three runs on 40 rounds, clearing at list prices avoids it, guarantee intact, at 0.9 % of the surplus; a fee in equal parts leaves 2532 of 2574 statements true without a guarantee; under a proportional share the strongest model understates in 151 to 159 of 286 cases a run.“ (Versuche 50 und 52; 0.9 % aus Versuch 43.)

**Beitrag 4 (neu).** „… to the same three models, three runs each. Clearing at list prices keeps both guarantees at 0.93 % of the surplus, and 2569 of 2574 statements are the buyer's own orders. A fee in equal parts on the buyers served has neither guarantee (two examples), yet 2532 of 2574 statements are the buyer's own orders and none gains in any run. Under a share in proportion to what a buyer states it keeps, opus states a lower worth in 151 to 159 of 286 cases a run, and not in the same cases from run to run.“

**Tabelle 4 (neu: je Zelle kleinster bis größter Wert der drei Läufe; haiku / sonnet / opus).**

| who pays | buyers that state their own orders, of 286 | surplus with the models' statements |
|---|---|---|
| the pivot rule (one run, trial 42) | 286 / 286 / 286 | 100 / 100 / 100 % |
| pivot at list prices | 285–286 / 283–286 / 286 | 98.86–99.07 / 99.04–99.07 / 99.07 % |
| the fee | 283–286 / 274–278 / 282–284 | 100.00 / 99.99–100.00 / 99.79–100.00 % |
| the covered rule | 274–284 / 277–280 / 127–134 | 99.94–100.00 / 100.00 / 99.64–100.00 % |

„No round is short under the last three rules in any run.“

**Aussagen im Text.**

1. Pivot at list prices: 2569 of 2574 statements of the three runs are the buyer's own orders; of the other 5 none gains, 3 lose and 2 change nothing for the buyer.
2. The fee: 2532 of 2574 statements are the buyer's own orders and none gains in any run; of the other 42, 4 lose (1 of sonnet in run 1, 3 of opus in run 2, at most 239) and 38 change nothing. The largest effect on the surplus is run 2 of opus: 99.79 %, 3 rounds below the optimum. „The lack of a guarantee did not show in three runs.“
3. The covered rule: opus states its own orders in 127, 134 and 129 of its cases and a lower worth in 159, 151 and 157; of these 12, 9 and 14 gain (at most 37) and 5, 5 and 0 lose; 5 of 40, 4 of 39 and 0 of 40 rounds end below the optimum (99.64, 99.90 and 100.00 % of the surplus). Haiku and sonnet stay with their orders (274 to 284 and 277 to 280 of 286).
4. Which cases opus understates is not fixed: of 285 cases, in all three runs in 76, in none in 57, in one or two in 152. „The rate is stable from run to run, the case is not.“
5. Every statement that gains, in every run, lies in one of the 5 rounds where the pivot rule is short (37 under the covered rule, none under the other two).
6. Opus states less as often where the covered rule never adds anything as where it does: in 145 of 257, 141 of 256 and 141 of 257 cases in the 35 rounds without a shortfall, and in 14, 10 and 16 of 29 in the 5 with one.
7. The surplus of a run moves little: the standard deviation of the three runs is at most 0.19 points of the optimum.
8. Schluss: „Neither outcome is a guarantee. It is three runs of three models under one wording per rule, on the same 40 rounds.“
9. Kosten: 57.61 USD for the two further runs (5148 calls); 275.00 USD for all series with the three models (20193 calls).

## Teil 5: Bericht des unabhängigen Lesers zu Teil 4 und was daraus wurde (10.12.)

Der Leser (ein Sprachmodell in eigener Sitzung, nur mit Teil 4, `agents/README.md` und den Dateien in `round52/`) rechnete jede Zahl aus den Zeilen der drei Auswertungen nach. Keine Zahl war falsch. Neun Aussagen sagten mehr, als gemessen ist:

| Nr. | Befund des Lesers | was daraus wurde |
|---|---|---|
| 1 | „Unter der Gebühr gewinnt keine Meldung“ prüft wenig: Nur 4 der 42 abweichenden Meldungen liegen in den 5 kurzen Runden, und nur dort kann eine gewinnen. „Gewinn“ war nicht erklärt. | Im Text steht „a weak test“ mit beiden Zahlen und dem Grund; „gain“ ist als Vergleich mit den eigenen Aufträgen bei wahren Meldungen der anderen benannt. Die Zählung kommt jetzt aus dem Skript (`notOwnOrdersInShortRounds`). |
| 2 | „Nicht dieselben Fälle“: Der Fall zählt doch. 133 von 285 Fällen verhalten sich in allen drei Läufen gleich, bei unabhängigen Läufen wären es 73; zwischen zwei Läufen wechseln 95 bis 106. „Stabile Rate“ ruht auf drei Werten. | Neuer Absatz in 7.1 („neither fixed nor drawn anew“); im Skript `worthBelowSwitches` und `worthBelowSameIfIndependent` (72.8), mit Probe von Hand und Gegenprobe. |
| 3 | „Ebenso oft“: gedeckt ist „nicht öfter“ (40 von 87, 46.0 %, gegen 427 von 770, 55.5 %); der Vorbehalt, dass ein Käufer die Aufträge der anderen nicht sieht, fehlte. | Satz geändert, Vorbehalt steht wieder da. |
| 4 | „Bewegt sich wenig“: Der schlechteste Lauf unter der Gebühr (opus, 99.79 %) liegt unter zwei der drei Läufe von opus unter der gedeckten Regel. Der Überschuss trennt die beiden Regeln nicht. | Steht so in 7.1; der Satz zur Standardabweichung ist aus dem Artikel gestrichen und steht nur in der README. |
| 5 | Zusammenfassung: „leaves … true“ ist kausal; alle Modelle unter der Gebühr gegen opus allein unter der gedeckten Regel; „0.9 %“ gilt bei wahren Aufträgen, mit Meldungen 0.93 bis 1.14 %. | Letzter Satz neu: opus gegen opus (849 von 858, 390 von 857), „about 1 %“, kein „true“. 250 Wörter. |
| 6 | Tabelle 4: die Pivot-Zeile ist ein Lauf neben Spannen; 134 und 151 von opus sind von 285; „keine Runde zu kurz“ deckt 1079 von 1080 Räumungen; die Enden einer Spanne kommen aus verschiedenen Läufen. | Alle vier Punkte in der Tabellenunterschrift und im Satz darunter. |
| 7 | Aussage 5 (jeder Gewinn liegt in den kurzen Runden) ist für Gebühr und gedeckte Regel so gebaut: eine Probe, kein Befund. „37“ ist zugleich Anzahl und größter Gewinn. | Im Artikel als Begründung, nicht als Befund; in der README als „a check, not a finding“. Die Anzahl steht im Artikel nach Modellen (35 von opus, je 1 von haiku und sonnet), der größte Gewinn eigens. |
| 8 | README: „largest single effect“ gilt nur innerhalb der Gebühr. | Satz geändert. |
| 9 | Aussage 8 nennt „einen Anbieter“ nicht; die Läufe teilen Runden und Fragen und messen nur die Streuung der Antworten. | Schlusssatz von 7.1 und die Grenzen sagen beides. |

Nicht übernommen: der Hinweis des Lesers, kein Modell habe unter der Gebühr eine Meldung wie die gewinnende aus Beispiel X abgegeben. Das ist von mir nicht nachgezählt und steht deshalb nicht im Text.

Stand danach: auction `c8c719e` (Zweig `boerse`, Tests grün), Artikeltext in `entwurf-preis-des-fragens.md` auf drei Läufen.
