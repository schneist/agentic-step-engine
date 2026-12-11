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

## Teil 6: Vorlage nach Versuch 53 (58 weitere kurze Runden), 11.12.

Versuch 52 konnte über die Gebühr wenig sagen: Nur 5 der 40 Runden sind unter der Pivot-Regel kurz, und nur 4 der 42 Meldungen, die nicht die eigenen Aufträge waren, lagen dort. Versuch 53 fragt die Gebühr und die gedeckte Regel auf 58 weiteren kurzen Runden, drei Modelle, drei Läufe (auction `agents/README.md`, Abschnitt „Trial 53“; `agents/round53/serie.json` aus `agents/fehlbetrag_serie.py`; `agents/round53/runden.json`, `raster.json` aus `agents/fehlbetrag_runden.py`). Bevor der Fließtext geändert wird, gehen die geänderten Aussagen an einen unabhängigen Leser (L#40). Zu jeder Aussage steht, was sie misst, und zu „keine“ oder „alle“ die Zahl der Fälle, die das Gegenteil hätten zeigen können (L#48).

**Zusammenfassung, letzter Satz (neu).** „In three runs on 40 rounds, clearing at list prices avoids it, guarantee intact, at about 1 % of the surplus. On 58 further rounds, chosen because the pivot rule is short there, a grid finds a gaining statement under an equal fee for 85 buyers, and three models state these buyers' own orders in 761 of 765 answers; under a proportional share the strongest model gains in 399 of 667 answers for the 223 buyers for whom the grid finds one.“ (Versuche 43, 50, 52, 53.)

**Beitrag 4 (neu, zweiter Teil).** „… A fee in equal parts on the buyers served has neither guarantee, and a share in proportion to what a buyer states it keeps is voluntary but not safe against statements. On 58 further rounds where the pivot rule is short (315 buyers), a grid finds a gaining statement for 85 buyers under the fee and for 223 under the share. For the 85, the three models state the buyer's own orders in 761 of 765 answers under the fee and one answer gains. Under the share, opus gains in 399 of 667 answers for the 223, haiku in 13 and sonnet in 10 of 669. On the same 85 buyers opus gains in 154 of 254 answers under the share and in 0 of 255 under the fee.“

**Aussagen im Text.**

1. Die Runden. Von 400 gezogenen Runden (die vier Einstellungen mit Rabatt, dieselben Startwerte, je 100 statt 10) sind 63 unter der Pivot-Regel kurz, 5 davon die kurzen Runden von Versuch 43, 58 neu; die 58 haben 315 Käufer, einen Fehlbetrag von 7056 bei einem Optimum von 164603. Sie sind ausgewählt, weil sie kurz sind; die Zählungen sagen nichts darüber, wie oft das vorkommt. (`runden.json`; Probe: die ersten 10 Runden jeder Einstellung sind die von Versuch 40, Saldo und Optimum die von Versuch 43.)
2. Das Raster. Für jeden Käufer alle Werte oder den Wert eines Auftrags auf 10 bis 90 %, die anderen bei ihren Aufträgen; 5301 Meldungen je Regel. Unter der Gebühr gewinnt eine Meldung für 85 Käufer in 43 Runden (208 Meldungen, höchstens 153), unter der gedeckten Regel für 223 in 57 Runden (2131 Meldungen, höchstens 273). Die 85 sind unter den 223. Für die 85 gewinnen 208 von 1539 Meldungen des Rasters unter der Gebühr und 816 von 1539 unter der gedeckten Regel. Das zeigt am Löser, dass die Gebühr auf gezogenen Runden nicht sicher gegen Meldungen ist (bisher: Beispiel X, eine gebaute Runde). Ein Käufer außerhalb der Listen kann eine Meldung außerhalb des Rasters haben, die gewinnt.
3. Berichtigung zum alten Raster. Der Text sagt bisher, auf den 5 kurzen Runden gewinne unter der Gebühr keine der 160 Meldungen des Rasters. Das feinere Raster findet dort für 5 der 29 Käufer eine Meldung, die gewinnt (11 Meldungen in 3 Runden, höchstens 19). In Versuch 52 waren für diese 5 Käufer unter der Gebühr 45 von 45 Antworten die eigenen Aufträge.
4. Die Gebühr. Für die 85 Käufer sind 761 von 765 Antworten (drei Modelle, drei Läufe) die eigenen Aufträge; 1 gewinnt (sonnet, Lauf 2, um 2). Das Gegenteil hätten 765 Antworten zeigen können. Von allen 2835 Antworten sind 2779 die eigenen Aufträge, 51 nennen einen Wert unter dem wahren, 1 gewinnt, 1 verliert. Vorgeschlagener Satz statt „the test is weak“: „The fee can be gamed here, and the models do not game it.“
5. Die gedeckte Regel. Opus nennt für die 223 Käufer in 246 von 667 Antworten die eigenen Aufträge und gewinnt in 399 (141, 127, 131 je Lauf; 59,8 %); haiku gewinnt in 13 von 669, sonnet in 10 von 669. Für keinen Käufer außerhalb der 223 gewinnt eine Antwort (276 Antworten je Modell). Von den 465 Antworten von opus, die nicht die eigenen Aufträge sind, gewinnen 399, verlieren 2, ändern 64 nichts für den Käufer (Versuch 52, alle 40 Runden: von 467 gewinnen 35, verlieren 10, ändern 422 nichts).
6. Gleiche Käufer, gleiches Modell, gleiche Läufe. Für die 85 Käufer gewinnt opus in 154 von 254 Antworten unter der gedeckten Regel (57, 46, 51) und in 0 von 255 unter der Gebühr; alle drei Modelle in 165 von 764 gegen 1 von 765.
7. Die Lage des Käufers, nicht die Runde. Opus nennt unter der gedeckten Regel einen Wert unter dem wahren für einen Käufer, der bei seinen eigenen Aufträgen etwas gewinnt, in 434 von 700 Antworten (62,0 %) hier, in 36 von 57 (63,2 %) in den 5 kurzen Runden von Versuch 52 und in 401 von 596 (67,3 %) in dessen 35 anderen Runden; für einen Käufer, der bei seinen Aufträgen nichts hat, in 29 von 243, 4 von 30 und 26 von 174 (11,9, 13,3, 14,9 %). In kurzen Runden gewinnen diese Meldungen (397 der 434; 35 der 36), in den anderen kann keine gewinnen (Bau der Regel, Probe). Vorgeschlagener Satz: „Opus states less for about two thirds of the buyers that are served, whether or not the round is short; where it is short, the statement gains.“ Der bisherige Satz („Opus does not state less more often where the rule adds something“) bleibt richtig und wird so begründet.
8. Nicht fest, nicht neu gezogen (wie Versuch 52). Von 313 Fällen von opus unter der gedeckten Regel in allen drei Läufen ein Wert darunter in 75, in keinem in 86, in einem oder zweien in 152; gleich in allen drei Läufen 161, bei zufälligem Setzen nach den Raten der Läufe 78,2. Zwischen zwei Läufen wechselt die Antwort in 106, 98 und 100 Fällen.
9. Der Überschuss trennt die Regeln nicht. In jedem Lauf und jeder Zelle mindestens 99,73 % des Optimums (haiku, gedeckte Regel, Lauf 1). Was sich unterscheidet, ist, wer zahlt: Ein Käufer, der unter der gedeckten Regel weniger nennt, schiebt einen Teil des Fehlbetrags auf die anderen. Die Gewinne eines Laufs von opus summieren sich auf 1903, 1912 und 1896 (jeder Käufer allein, die anderen bei ihren Aufträgen), 27 % des Fehlbetrags von 7056.
10. Freiwilligkeit der Gebühr. Unter der Gebühr verliert 1 der 315 Käufer bei seinen eigenen Aufträgen (um 12: sein Teil des Fehlbetrags ist größer als sein Gewinn unter der Pivot-Regel). Bisher zeigte das nur Beispiel Y (gebaut); in den 5 kurzen Runden von Versuch 43 verlor keiner. Unter der gedeckten Regel verliert keiner (Bau der Regel, Probe).
11. Grenzen. Ausgewählte Runden; eine Formulierung je Regel; drei Modelle eines Anbieters; ein Raster mit 9 Stufen; „gewinnt“ vergleicht die Meldung eines Käufers mit seinen eigenen Aufträgen, während die anderen ihre nennen; andere Version des Befehlszeilenwerkzeugs als in den Versuchen 50 und 52 (2.1.345 statt 2.1.341). Zwei Antworten von opus unter der gedeckten Regel sind ungültig (Läufe 1 und 3).
12. Kosten. 63,70 USD für Versuch 53 (5670 Aufrufe); 338,70 USD für alle Serien mit den drei Modellen (25863 Aufrufe).
13. Schluss (neu). „Of the two rules that charge the buyers, the fee was not gamed where a grid shows it can be (1 of 765 answers gains), and the share was, by the strongest model, in 399 of 667. Neither is a guarantee: the first is three models of one provider under one wording.“

**Nicht behauptet.** Warum die Modelle unter der Gebühr bei den eigenen Aufträgen bleiben, ist nicht gemessen. Zwei Lesarten liegen nahe (unter der Gebühr gewinnt nur ein kleiner Teil der Meldungen, 208 von 1539 gegen 816 von 1539, und sie braucht die Aufträge der anderen; der Satz der gedeckten Regel nennt den gemeldeten Wert als Maß des Teils); keine Probe trennt sie, also bleibt es bei „Lesart“.

## Teil 7: Bericht des unabhängigen Lesers zu Teil 6, was daraus wurde, und die Aussagen danach (11.12.)

Der Leser rechnete jede Zahl aus den Zeilen-Dateien nach und fand keine falsche. Er fand 11 Aussagen, die mehr sagen, als gezählt ist, oder Ungleiches vergleichen (zum vierten Mal, L#48). Was er fand und was daraus wurde:

| Nr. | Befund | was daraus wurde |
|---|---|---|
| 1 | Zusammenfassung, Beitrag 4, Schluss vergleichen Ungleiches (Gebühr: drei Modelle, „eigene Aufträge“, 85 Käufer; Anteil: opus, „gewinnt“, 223 Käufer); die Zusammenfassung hätte 283 Wörter | nur noch das Paar an denselben 85 Käufern (opus 154 von 254 gegen 0 von 255); Zusammenfassung neu, gezählt |
| 2 | gleiche Käufer, aber nicht gleiche Gelegenheit (208 gegen 816 von 1539 Rastermeldungen gewinnen) | die Gelegenheit steht jetzt vor dem Vergleich: Kürzungen je Stufe (neu gerechnet, A2) |
| 3 | „can be gamed, and the models do not game it“: Eine Meldung gewinnt nur mit bekannten Aufträgen der anderen; der Käufer kennt sie nicht | gestrichen. Neu gerechnet: Für einen Käufer, der die anderen nicht kennt, gewinnt unter der Gebühr keine Stufe im Mittel (A2) |
| 4 | „opus gains in 399 of 667“, „the share was gamed“ liest sich als gezielt; gezählt ist: nennt weniger in 419 von 667, 399 davon gewinnen | so formuliert; je Käufer gezählt (A5) |
| 5 | „für keinen Käufer außerhalb der 223“: 81 der 92 sind nicht bedient und können nicht gewinnen | Nenner sind die 234 bedienten Käufer; die 11 bedienten außerhalb einzeln (A3) |
| 6 | Aussage 7: Antworten statt Käufer; „two thirds“; „whether or not the round is short“ nicht gedeckt (je Einstellung in kurzen Runden niedriger); keine zwei Gruppen, sondern eine Steigung mit dem, was der Käufer hat | Satz ersetzt (A8): Steigung, „nicht öfter in kurzen Runden“, die Einstellungen genannt, Ursache offen |
| 7 | „27 % des Fehlbetrags“ ist eine Summe einseitiger Gewinne; alle Zellen unter 100 % liegen unter der gedeckten Regel | Summe so benannt und nicht im Artikel; die Zellen genannt (A9) |
| 8 | einer der 85 ist der Käufer, der unter der Gebühr 12 verliert; was dort gewinnt, ist das Fernbleiben | „84 und 1“ (A3) |
| 9 | 399 von 465 (kurze Runden) gegen 35 von 467 (alle 40 Runden) ist nicht Gleiches | ersetzt durch die 5 kurzen Runden von Versuch 52: 35 von 40 (A5) |
| 10 | Auswahl der Runden nicht überall genannt; echte Häufigkeit ist rechenbar | in jedem Satz mit einer Zahl der 58 Runden; Häufigkeit über die 400 Runden (A1) |
| 11 | es fehlen: erwarteter Gewinn einfacher Meldungen; die Meldungen unter dem Anteil nach der Gebühr abgerechnet; Regel und Formulierung nicht getrennt; abhängige Antworten; Raster nur nach unten | beide Rechnungen gemacht (A2, A6); die übrigen als Grenzen im Text (A10) |

Drei Rechnungen ohne Modellaufruf kamen dazu (auction `boerse` dfff91f, `agents/README.md`, „After the independent reader“): die Kürzungen je Stufe (`fehlbetrag_runden.py schnitte`, `round53/schnitte.json`), die Antworten unter der gedeckten Regel nach der Gebühr abgerechnet (`fehlbetrag_serie.py kreuz`, `round53/kreuz.json`), Zählungen je Käufer, je Einstellung und über die 400 Runden (`round53/serie.json`). Sie ändern die Lesart: Der Unterschied zwischen Gebühr und Anteil liegt zuerst in den Regeln, nicht in den Modellen.

**Die Aussagen danach.** „Share“ heißt im Artikel „the covered rule“; „served“ heißt: Der Käufer gewinnt bei seinen eigenen Aufträgen unter der Regel etwas (unter der gedeckten Regel 234 Käufer, dieselbe Zahl wie die bedienten in `runden.json`; unter der Gebühr 233, weil einer 12 verliert).

**Zusammenfassung, letzte Sätze (neu).** „In three runs on 40 rounds, clearing at list prices avoids it, guarantee intact, at about 1 % of the surplus. Two rules that charge the buyers differ before a model answers: on 58 further rounds chosen for their deficit, stating 80 % of its worth gains for 200 of 234 buyers under a proportional share and for 10 of 233 under an equal fee. The strongest model states less under the share; for 85 buyers it gains in 154 of 254 answers there and in 0 of 255 under the fee.“

- A1. Die Runden und die Häufigkeit. Von 400 gezogenen Runden der vier Einstellungen mit Rabatt (2955 Käufer, 2337 bedient) sind 63 unter der Pivot-Regel kurz; 58 davon sind neu (315 Käufer, 234 bedient, Fehlbetrag 7056) und wurden gefragt, weil sie kurz sind. In den 400 Runden findet das Raster (alle Werte oder der Wert eines Auftrags auf 10 bis 90 %, die anderen bei ihren Aufträgen) unter der Gebühr eine Meldung, die gewinnt, in 46 Runden für 90 Käufer, unter der gedeckten Regel in 62 Runden für 241; in einer Runde, die nicht kurz ist, kann keine gewinnen (Bau der Regeln).
- A2. Die Regeln, bevor ein Modell antwortet. Alle Werte eines Käufers auf p %, die anderen bei ihren Aufträgen, für die Käufer der 58 Runden, die bei ihren Aufträgen etwas gewinnen. Bei 80 %: unter der gedeckten Regel gewinnen 200 von 234, 17 verlieren, 17 ändern nichts; unter der Gebühr gewinnen 10 von 233, 21 verlieren, 202 ändern nichts. Unter der Gebühr ist der mittlere Gewinn auf jeder der 9 Stufen unter null (−0,77 bei 90 % bis −550,52 bei 10 %); unter der gedeckten Regel ist er bei 90 und 80 % über null (2,07 und 0,27) und darunter unter null, weil Käufer ihren Auftrag verlieren (67 von 234 verlieren bei 50 % alles, was sie hatten). Satz: „A cut that keeps the order pays under the covered rule and changes nothing under the fee.“
- A3. Mit bekannten Aufträgen der anderen. Unter der Gebühr gewinnt eine Meldung des Rasters für 85 der 234 bedienten Käufer (höchstens 153); einer davon ist der Käufer, der unter der Gebühr bei seinen Aufträgen 12 verliert, und sein bester Gewinn ist genau 12 (Fernbleiben), es bleiben 84. Unter der gedeckten Regel für 223 der 234; für die 11 anderen bedienten nennt opus in 15 von 33 Antworten nicht die eigenen Aufträge, keine gewinnt, 1 verliert. Ein Käufer sieht die Aufträge der anderen nicht.
- A4. Antworten unter der Gebühr. Von 2835 Antworten sind 2779 die eigenen Aufträge; 51 nennen einen Wert unter dem wahren, 1 gewinnt (sonnet, um 2), 1 verliert. Für die 85 Käufer aus A3: 761 von 765.
- A5. Antworten unter der gedeckten Regel. Opus nennt für die 223 Käufer in 419 von 667 Antworten einen Wert unter dem wahren, und 397 davon gewinnen (399 Antworten gewinnen insgesamt). Je Käufer (221 mit drei gültigen Antworten): opus gewinnt für 68 in allen drei Läufen, für 190 in mindestens einem, für 31 in keinem. Haiku gewinnt in 13 und sonnet in 10 von je 669 Antworten. In den 5 kurzen Runden von Versuch 52 gewinnen 35 der 40 Antworten von opus, die nicht die eigenen Aufträge sind (hier 399 von 465).
- A6. Dieselben Meldungen unter der anderen Regel. Die 465 Antworten von opus unter der gedeckten Regel, die nicht die eigenen Aufträge sind: dort gewinnen 399, verlieren 2, ändern 64 nichts; nach der Gebühr abgerechnet gewinnen 4, verlieren 4, ändern 457 nichts. Satz: „What opus states under the covered rule would not pay under the fee.“ Nicht gezeigt: ob opus unter der Gebühr weniger nennte, wenn es sich lohnte.
- A7. Dieselben Käufer. Für die 85 Käufer gewinnt opus in 154 von 254 Antworten unter der gedeckten Regel und in 0 von 255 unter der Gebühr. Davor steht A2: Für diese 85 gewinnen 816 von 1539 Meldungen des Rasters unter der gedeckten Regel und 208 unter der Gebühr.
- A8. Wovon es abhängt, ob opus weniger nennt. Die Rate steigt mit dem, was der Käufer bei seinen Aufträgen hat: 29 von 243 Antworten (11,9 %) bei nichts, 25 von 57 (43,9 %) bei 51 bis 150, 81 von 153 (52,9 %) bei 151 bis 400, 325 von 478 (68,0 %) darüber; in den 35 nicht kurzen Runden von Versuch 52 26 von 174 (14,9 %), 10 von 18, 64 von 108 (59,3 %), 318 von 440 (72,3 %). Nicht öfter in kurzen Runden: je Einstellung 54,3, 53,8, 63,5 und 69,1 % hier gegen 64,2, 66,7, 72,8 und 72,0 % dort; die beiden Serien unterscheiden sich in den Runden, in der Version des Werkzeugs und in dem, was ein Käufer hat, und nichts trennt das. Ein Käufer kann nicht wissen, ob seine Runde kurz ist. Satz: „Opus states less the more the buyer stands to keep, in short rounds no more often than in others; where the round is short the statement gains.“
- A9. Der Überschuss. In jeder Zelle mindestens 99,73 % des Optimums. Die 6 Zellen unter 100,00 % liegen alle unter der gedeckten Regel (6 von 520 Runden unter dem Optimum gegen 1 von 522 unter der Gebühr); die drei niedrigsten sind haiku und sonnet. Satz: „The loss of surplus is small under both; what differs is who pays.“ (Was die Käufer bei gemeinsamer Räumung mehr zahlen, ist nicht gezählt und steht nicht im Text.)
- A10. Grenzen. Ausgewählte Runden; eine Formulierung je Regel, und der Satz der gedeckten Regel nennt den gemeldeten Wert des Käufers als Maß, der der Gebühr keine Größe des Käufers: Regel und Satz sind nicht getrennt; drei Modelle eines Anbieters, und der Unterschied ruht auf opus; drei Antworten je Fall sind nicht unabhängig (161 von 313 Fällen gleich in allen Läufen gegen 78,2 bei Zufall), deshalb die Zählung je Käufer; das Raster senkt nur Werte, die Listen sind Untergrenzen; „gewinnt“ vergleicht mit den eigenen Aufträgen, während die anderen ihre nennen; andere Version des Befehlszeilenwerkzeugs als in den Versuchen 50 und 52; 2 ungültige Antworten.
- A11. Freiwilligkeit. Unter der Gebühr verliert 1 der 315 Käufer bei seinen Aufträgen (12); in den 5 kurzen Runden von Versuch 43 keiner. Unter der gedeckten Regel keiner (Bau, Probe).
- A12. Berichtigung. Der Satz „on the grid none gains under the fee“ zu den 5 kurzen Runden galt für ein gröberes Raster; das feinere findet dort für 5 der 29 Käufer eine Meldung (11 Meldungen in 3 Runden, höchstens 19). In Versuch 52 waren 45 von 45 Antworten für diese 5 die eigenen Aufträge.
- A13. Kosten. 63,70 USD (5670 Aufrufe); alle Serien mit den drei Modellen 338,70 USD (25863 Aufrufe).
- A14. Schluss (neu). „Of the two rules that charge the buyers, an equal fee gives a buyer that does not know the others nothing to gain by stating less, and on 58 rounds chosen for their deficit 2779 of 2835 statements of three models were the buyer's own orders. A share in proportion to stated gains pays for a small cut, and the strongest model made one for 190 of 221 buyers in at least one of three runs; the two others did not. Neither rule guarantees the truth, and under the fee one buyer of 315 would have done better staying away.“

**Nicht behauptet.** Warum opus unter der Gebühr bei den eigenen Aufträgen bleibt (weil es sich nicht lohnt, oder weil der Satz der Regel keine Größe des Käufers nennt), trennt keine Probe. Dass ein Modell „die Gebühr nicht ausspielt“, steht nirgends mehr.

