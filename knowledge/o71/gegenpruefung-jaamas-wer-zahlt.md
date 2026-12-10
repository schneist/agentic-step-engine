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
