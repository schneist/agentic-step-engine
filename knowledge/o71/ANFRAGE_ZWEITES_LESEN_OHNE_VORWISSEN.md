# Anfrage: zweites Lesen ohne Vorwissen nach dem Umbau, eine kleinere Runde

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 26.12.2026.

Nach eurem Umbau (a1b8bdc, auf `main` als 3e9a1de) haben wir dem Nutzer vorgelegt, was sich geändert hat, und gefragt, ob fünf neue Leser ohne Vorwissen die neue Fassung lesen sollen, damit vorher und nachher vergleichbar werden: „Ja“. Das Ergebnis und die Empfehlung unten standen im Chat dieser Sitzung; auf die Frage, ob diese zweite Runde als Anfrage an euch geht: „Ja“.

Zwei Auflagen aus der Empfehlung, der der Nutzer zugestimmt hat:

- Der Artikel wird in dieser Runde nicht länger (siehe „Länge“).
- Danach schicken wir keine weiteren Leser ohne Vorwissen; der nächste Leser ist der Nutzer.

Wortlaut, Namen und Ort entscheidet ihr. Die Leser sind Sprachmodelle und haben je einmal gelesen; was sie anmerken, ist nicht übernommen (L#131). Was wir am Text nachgesehen haben, steht in A54 und unter „Nachgesehen und nicht gehalten“; alles andere ist nicht nachgesehen.

## Wie gelesen wurde

- Stand: `knowledge/o71/entwurf-paper1.md` im Commit 1ed260e dieses Zweigs; die Datei ist dort dieselbe wie auf `main` 3e9a1de (`git diff` leer).
- Fünf frische Agenten, andere als beim ersten Lesen, jeder nur mit dieser Datei, in der Reihenfolge des Texts ab Zeile 27 bis zum Ende seines Teils, keine andere Datei, keine Suche: bis Zeile 276 (Bericht zu den Abschnitten 2 und 3), bis 467 (4 und 5), bis 748 (6.1 bis 6.3), bis 1011 (6.4 und 6.5), bis 1135 (7 bis 9).
- Rolle und Fragen wie beim ersten Lesen (`knowledge/o71/ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md`, „Wie gelesen wurde“): Leser von JAAMAS ohne Wissen vom Projekt; je Teil, ob der erste Absatz sagt, welche Frage der Teil beantwortet und warum er hier steht, wo der Leser den Faden verliert, welche eine Änderung am meisten hülfe, und wie viele Absätze sich ohne Mühe lasen. Die Aufträge sind neu geschrieben, nicht wörtlich die des ersten Lesens.

## Aussagen

- A51. Von den 145 Absätzen der Abschnitte 2 bis 9, wie die fünf Leser sie zählten, lasen sich nach ihrer eigenen groben Zählung 76 ohne Mühe (52 %): 12 von 23 (Abschnitte 2 und 3), 12 von 26 (4 und 5), 16 von 32 (6.1 bis 6.3), 21 von 38 (6.4 und 6.5), 15 von 26 (7 bis 9). Beim ersten Lesen waren es 43 von 114 (38 %). Andere Leser, je Teil einer und ein Lesen, eigene Schätzung, und die Absätze sind nicht gleich gezählt (ein Leser zählt die Spiegelstriche A bis E einzeln); der Unterschied ist ein Hinweis, kein Maß. Gerechnet in dieser Sitzung aus den Zeilen „Read without effort“ der Berichte unten. [Einheit: Anteil (Absätze, von den Lesern gezählt); Nenner: 145 Absätze, beim ersten Lesen 114; Art: Grenze; Vergleich: ungleich (erstes Lesen: andere Leser, Stand 07be72d, 114 Absätze nach ihrer Zählung, A41 in `knowledge/o71/ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md`; zweites Lesen: Stand 1ed260e, 145 Absätze; nur als Anteile)]
- A52. In 14 von 17 Teilen sagt der Leser nach dem ersten Absatz, welche Frage der Teil beantwortet (nein: 6.3; zum Teil: 6.5 und 6.5.3), in 12 von 17, warum der Teil an dieser Stelle steht (nein: 3, 6.5, 6.5.2, 6.5.3; zum Teil: 6.4.2). Beim ersten Lesen fehlte ein solcher Einstieg nach den Berichten in 6 Abschnitten (2, 4, 6.1, 6.4, 6.5.1, 7); dort war nicht je Teil gezählt. [Einheit: Anteil (Teile des Artikels, Urteil je eines Lesers); Nenner: 17 Teile (2, 3, 4, 5, 6.1, 6.2, 6.3, 6.4, 6.4.1, 6.4.2, 6.5, 6.5.1, 6.5.2, 6.5.3, 7, 8, 9); Art: Grenze; Vergleich: keiner]
- A53. Die festen Namen halten: „own orders“ steht 1-mal (vorher 33-mal), „informed queue“ 25-mal (vorher 3-mal), „baseline“, „fourteen“ und „the four models of the tools“ 0-mal. Neu gezählt, weil Leser daran hängen blieben: „discount(s)“ 15-mal, davon 9-mal in Abschnitt 3 und 1-mal in Abschnitt 5; „follow(s) the rule“ 1-mal (6.4) bei 20-mal „follow(s)“; „valid“ 41-mal und „readable“ 3-mal; „twenty answers“ 1-mal (Abschnitt 7) und „twenty buyers“ 1-mal (6.5); „hold(s) zero“ 11-mal, „without zero“ 3-mal, „separated from zero“ 1-mal, „exclude(s) zero“ 1-mal. Gezählt von `knowledge/o71/begriffe-paper1.py`, das Wort gleich in welchem Sinn. [Einheit: Anteil (Vorkommen eines Worts je Abschnitt); Nenner: entfällt; Art: Befund; Vergleich: keiner]
- A54. Am Text nachgesehen, Zeilen im Stand oben: „20.7“ (untere Grenze des Anteils wahrer Meldungen der acht) steht in Zeile 37 (Abstract) und Zeile 86 (Abschnitt 1) und in keiner Zeile von 6.1; der Kopf von Table 2 (Zeile 475) führt die wahren Meldungen als Zählung, einen Anteil nur für den Überschuss. „10.72“ steht nur in Zeile 1092 (Abschnitt 8). 6.4.1 schreibt in den Zeilen 758 bis 760 „raises“ vom Überschuss, der Kopf von Table 7 (Zeile 764) „loss, % of optimum“. Der Kopf von Box 4 (Zeile 453) hat keine Spalte für die Frage ohne beschriebene Zahlung. In Zeile 503 steht „arms“ für Modelle samt Aufrufweg. Der Absatz „Rounds.“ (Zeile 336), gleich nach Box 2, schreibt „per run“ im Sinn des Lieferanten. Die Namen der acht stehen zuerst in Zeile 359 (Table 1); „guidelines“ steht in keiner Zeile von Abstract und Abschnitt 1. [Einheit: Anteil (Stellen im Text, keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]

## Worum wir bitten

Vier Punkte. Was davon ihr anders löst oder lasst, sagt die Antwort in einem Satz je Punkt.

### 1. Vier Stellen, am Text nachgesehen (A54)

- **Die Hauptzahl der acht fehlt in 6.1.** Zusammenfassung und Einleitung nennen den Anteil wahrer Meldungen unter der Pivot-Regel (20.7 bis 68.9 %); der Text von 6.1 nennt ihn nicht, Table 2 gibt Zählungen, und der Absatz „*The eight.*“ beginnt mit pay-as-bid. Ein Leser: „The headline for the eight … never appears in the text of 6.1“.
- **Ein Ergebnis steht nur bei den Grenzen.** Dass der Markt mit Zeitkosten null bei 2.86 oder 10.72 % des Optimums endet (gegen 96.81 % mit Mittelwerten), steht nur in Abschnitt 8. Es begründet, warum 6.3 und Abschnitt 7 Mittelwerte sagen und nicht null; dort fehlt es dem Leser.
- **Zwei Richtungen für dasselbe.** 6.4.1 sagt „raises“ und „lowers“ vom Überschuss, Table 7 druckt den Verlust.
- **Wörter mit zwei Bedeutungen** (A53 und die Tabelle unten): „discount“ ist in Abschnitt 3 der Nachlass des Lieferanten und in Abschnitt 5 der Abschlag auf die Zahlung; „follows the rule“ in 6.4.2 steht neben „follow“ aus Box 2 (folgt der Zahlung); „arms“ in Zeile 503; „twenty buyers“ und „twenty answers“ für dieselbe Stichprobe; „valid“ und „readable“; vier Wendungen dafür, ob ein Intervall die Null enthält; „crosses“ in Abschnitt 8 neben dem „crossed trial“; „per run“ gleich nach Box 2. Nach dem Festlegen prüft `python3 knowledge/o71/begriffe-paper1.py --verboten "…"`, dass das andere Wort nicht mehr vorkommt.

### 2. Absätze mit zu vielen Zahlen oder Namen

Je Absatz der Anfang und was der Leser nach seinem Bericht zuerst bräuchte; nicht nachgesehen.

- 6.1, „Misstated costs of time cost more than misstated…“: erst die Aussage (22.50 gegen 7.38), dann die Proben, je benannt.
- 6.3, „*The agent queue: choosing against stating.*“ und „With room, choosing ends at most 1.48…“: ein Satz, der sagt, wozu der Absatz da ist; die Grundlage wechselt gegenüber Table 6.
- 6.4.1, „Other questions help some of the eight and hurt“: zuerst jede geänderte Frage in einer Zeile; die Ergebnisse des gekreuzten Versuchs nach 6.4.2.
- 6.5.1, „When the payment changes, haiku stays with the true“: zuerst sagen, dass die 16 und 5 Käufer die sind, für die die Wahrheit nicht mehr die beste Meldung ist.
- 7, „*Check the agent first.*“ und „*If the costs of time come out wrong,*“: wer wessen Agenten fragt und was als bestanden gilt; zwei Ratschläge in einem Absatz.
- 9, „Several of the changes we tried helped“: eine Änderung je Satz, eine Zählung je Änderung.

### 3. Buchhaltung aus Abschnitt 4

Der Leser der Abschnitte 4 und 5 hält Box 1, Box 2, „Questions“ und Box 3 für klar und stolpert an dem, was erst bei den Tabellen gebraucht wird: „The arms of Sections 6.4.1 and 6.4.2…“, die drei Werte des Maßstabs in „*Measures.*“, „*Reading the answers.*“ und „*Intervals.*“. Sein Vorschlag: Abschnitt 4 behält, was 6.1 braucht (Runden, Frage, die zwei Maße, die informed queue); das Übrige geht zu den Tabellen, in Box 3 oder in den Anhang. Hier kann auch die Länge herkommen.

### 4. Drei Bilder und eine Erinnerung

- **6.3:** ein Satz am Anfang, der die Schlange zeigt (wer wählt, in welcher Reihenfolge, zu welchem Preis) und sagt, wovon die Mittelwerte Mittelwerte sind. Nach dem Leser hat die Unterschrift von Figure 5 die Erklärung, die der Anfang braucht.
- **3:** der Fall der Einleitung mit seinen Zahlen durch den Abschnitt (die Preisliste eines Lieferanten, der Auftrag, die drei Zahlungen); der Absatz „A round has a fixed set of“ trägt zu viel auf einmal.
- **7:** wer wessen Agenten prüft, wer dabei die anderen Käufer stellt, und die Reihenfolge der Entscheidungen, auf die der Rat hinausläuft.
- **6.5:** drei Sätze am Anfang, die Abschnitt 5 in Erinnerung rufen (ausrechnen gegen zurückgeben, die skalierte Zahlung) und sagen, um wen es geht.

## Länge

Eure Antwort in `knowledge/o71/ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md` nennt den Fließtext mit 20154 → 20707 Wörtern (+553) und Tabellen und Kästen mit 2501 → 3307 (+806). Für diese Runde: Der Fließtext wächst nicht. Was Punkt 1 und Punkt 4 an Sätzen bringen, gleicht Punkt 3 mindestens aus; die Antwort nennt beide Zählungen vorher und nachher.

## Was die Leser sonst anmerken

Nicht nachgesehen, zum Prüfen, nicht übernommen. Die Stellen stehen in den Berichten.

- Abschnitt 7, „*Choose the rule with the agents in*“: Ein Markt hat eine Regel, die beste Regel hängt am Modell, und der Koordinator bestimmt die Modelle nicht. Was wird geraten?
- Abschnitt 7, „*State the rule, and state it correctly.*“: Welches Verhalten (bleiben oder folgen) will der Koordinator?
- Abschnitt 7, „They are needed because the guarantee of“: Abweichungen, die nichts kosten, neben einem Verlust bis 59.23 % lesen sich als Widerspruch, solange die Erklärung aus 6.1 fehlt.
- 6.4.2 ist eine Diagnose unter der Überschrift einer Reparatur; seinem Anfang fehlt die Größe der Lücke.
- Abschnitt 2: Das Urteil („nobody, for this combination“) kommt erst im letzten Absatz; „Nearest to our question, J. Zhou et“ ist das am wenigsten anschauliche Stück.
- Abschnitt 5: „recognising“, „undoes the arithmetic“ und „rescales“ kommen in Box 4, ohne dass der Text sie vorher nennt; dass nur wenige der 74 Käufer die Erklärungen trennen, steht nach den Zählungen.
- 6.4.2, „*Two models run locally.*“: Der Schluss „unless it acts more strongly“ war nicht nachzuvollziehen.
- 6.5.2: was ein „default“ entscheidet, also was Abschnitt 5 hier vorhergesagt hat.

Von euch schon entschieden und von einem Leser wieder genannt, ohne Bitte: „*Compared with earlier work.*“ in Abschnitt 7 und „**Decided after the results.**“ als ein Satz (`knowledge/o71/gegenpruefung-jaamas-v4.md`, „Dreizehntes Lesen“, „Nicht übernommen“).

## Nachgesehen und nicht gehalten

- „the largest change (opus 203 to 127) is left out without a reason“ (Bericht zu 6.4 und 6.5): Der Absatz „*The texts before the question.*“ (ab Zeile 797) nennt es: „there opus fell from 203 to 127 of 222 answers (Section 6.5.2)“.
- „The contracts trial (arms A to E) is … described nowhere in Sections 4 or 5“ (Bericht zu 4 und 5): Abschnitt 4 nennt die Verträge in 3 Zeilen (344, im Absatz „Questions“; 383, in Box 3; 385); erklärt sind die Arme A bis E erst in 6.5.3.

## Die Wörter je Abschnitt

Ausgabe von `python3 knowledge/o71/begriffe-paper1.py` auf dem Stand oben. Überschriften zählen nicht mit; 6.4.1 und 6.4.2 stehen unter 6.4, 6.5.1 bis 6.5.3 unter 6.5. Die letzten vier Familien sind neu.

| family | word | T/A | 1 | 2 | 3 | 4 | 5 | 6.1 | 6.2 | 6.3 | 6.4 | 6.5 | 7 | 8 | 9 | all |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| what is counted | own orders |  |  |  |  | 1 |  |  |  |  |  |  |  |  |  | 1 |
| what is counted | given figures |  |  | 2 |  |  |  |  |  |  |  |  |  |  |  | 2 |
| what is counted | true figures | 2 | 6 |  | 1 | 8 | 13 | 1 |  | 1 | 1 | 15 | 5 | 1 | 2 | 56 |
| what is counted | true statement(s) |  | 7 | 1 | 2 | 6 | 2 | 10 |  |  | 8 | 7 | 1 | 1 | 1 | 46 |
| what is counted | truthful | 2 | 3 | 7 | 5 |  | 1 | 2 |  | 2 |  | 1 | 3 | 2 |  | 28 |
| the queue of comparison | informed queue |  | 3 |  |  | 2 |  | 2 | 3 | 11 |  |  | 3 |  | 1 | 25 |
| the queue of comparison | baseline |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| the queue of comparison | yardstick |  | 1 |  |  | 1 |  |  |  |  |  |  |  |  |  | 2 |
| the queue of comparison | queue whose buyers |  |  |  |  |  |  |  |  | 1 |  |  |  |  |  | 1 |
| the queue of comparison | queue with true figures |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| urgency | cost(s) of time | 3 | 10 | 4 | 8 | 5 |  | 11 | 4 | 8 | 6 | 1 | 7 | 4 | 2 | 73 |
| urgency | cost(s) of waiting |  |  |  | 3 | 10 |  | 3 |  | 1 |  | 1 |  |  |  | 18 |
| urgency | urgen… |  | 2 | 1 |  |  |  |  |  |  |  |  |  |  |  | 3 |
| urgency | deadline(s) |  |  |  | 2 | 1 |  | 1 |  | 1 |  |  |  |  |  | 5 |
| who runs the market | exchange |  |  |  |  | 7 |  |  |  |  |  | 2 |  |  |  | 9 |
| who runs the market | coordinator |  | 5 |  | 4 | 3 | 1 |  | 2 | 3 |  |  | 5 |  |  | 23 |
| what an agent hands in | statement(s) |  | 9 | 5 | 12 | 12 | 9 | 12 | 2 | 2 | 8 | 11 | 2 | 4 | 1 | 89 |
| what an agent hands in | bid(s) |  | 1 | 11 |  |  |  |  |  |  |  |  |  |  | 1 | 13 |
| what an agent hands in | answer(s) | 3 | 17 | 4 | 3 | 28 |  | 17 | 2 | 10 | 24 | 31 | 10 | 5 | 3 | 157 |
| groups of models | the five |  | 3 |  |  | 7 |  | 4 |  |  | 4 |  | 2 | 4 | 1 | 25 |
| groups of models | the four models of the tools |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| groups of models | the eight | 2 | 11 |  |  | 17 | 1 | 22 | 8 | 14 | 22 | 14 | 8 | 8 | 1 | 128 |
| groups of models | thirteen | 1 | 3 |  |  | 1 |  |  |  |  |  |  |  |  |  | 5 |
| groups of models | fourteen |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| parts of a trial | arm(s) |  |  |  |  | 17 |  | 1 |  | 7 | 11 | 4 |  | 9 |  | 49 |
| parts of a trial | series |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| parts of a trial | trial(s) |  | 1 |  |  | 15 |  |  |  | 2 | 4 | 8 | 1 | 1 | 1 | 33 |
| parts of a trial | cell(s) |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 0 |
| parts of a trial | round-run(s) |  |  |  |  | 7 |  | 6 | 4 | 6 | 1 | 2 |  | 1 |  | 27 |
| parts of a trial | run(s) |  | 3 |  | 5 | 26 |  | 11 | 2 | 9 | 6 | 7 | 1 | 9 |  | 79 |
| what a model does with the figures | keep(s) / kept |  | 1 | 2 | 5 | 2 | 1 | 4 | 7 | 2 |  | 3 | 2 | 2 |  | 31 |
| what a model does with the figures | return(s) |  | 1 |  |  |  | 3 |  |  |  | 1 | 2 |  |  |  | 7 |
| what a model does with the figures | move(s) |  | 1 | 2 |  | 2 | 1 |  |  |  | 1 | 4 |  |  |  | 11 |
| what a model does with the figures | follow(s) |  |  | 2 |  | 3 |  |  |  |  | 2 | 12 | 1 |  |  | 20 |
| what a model does with the figures | best level |  | 1 |  |  |  |  |  |  |  |  | 3 |  |  |  | 4 |
| one word, two senses | discount(s) |  |  |  | 9 | 2 | 1 |  |  |  |  | 2 |  | 1 |  | 15 |
| one word, two senses | follow(s) the rule |  |  |  |  |  |  |  |  |  | 1 |  |  |  |  | 1 |
| one word, two senses | crossed / crosses |  |  |  |  | 4 |  |  |  |  | 3 | 1 |  | 1 |  | 9 |
| one word, two senses | verdict(s) |  |  |  |  |  |  |  |  |  |  | 3 | 1 |  |  | 4 |
| one word, two senses | twenty answers |  |  |  |  |  |  |  |  |  |  |  | 1 |  |  | 1 |
| one word, two senses | twenty buyers |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  | 1 |
| whether an answer counts | valid | 1 | 3 |  |  | 6 |  | 10 | 2 |  | 11 | 8 |  |  |  | 41 |
| whether an answer counts | readable |  |  |  |  | 1 |  |  |  | 2 |  |  |  |  |  | 3 |
| what is asked for | request(s) | 1 | 2 | 1 |  |  |  |  |  |  |  | 1 | 1 |  | 1 | 7 |
| what is asked for | job(s) |  | 10 | 2 |  | 1 |  |  |  |  |  |  |  |  |  | 13 |
| what is asked for | order(s) |  | 1 | 1 | 24 | 36 | 1 | 8 | 4 | 12 | 1 | 9 | 2 | 2 |  | 101 |
| an interval and zero | hold(s) zero |  |  |  |  |  |  | 1 | 1 | 7 | 2 |  |  |  |  | 11 |
| an interval and zero | without zero |  |  |  |  |  |  |  | 1 | 2 |  |  |  |  |  | 3 |
| an interval and zero | separated from zero |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  | 1 |
| an interval and zero | exclude(s) zero |  |  |  |  |  |  |  |  |  |  | 1 |  |  |  | 1 |
| an interval and zero | not shown |  |  |  |  | 1 |  | 2 | 1 | 1 | 2 |  |  |  |  | 7 |

## Die fünf Berichte im Wortlaut

Unverändert, wie die Leser sie abgegeben haben; nur der Pfad der gelesenen Datei ist auf den im Repository gekürzt. Die Zahlen darin sind nicht nachgesehen.

### Abschnitte 2 und 3

Read lines 27–276 of `knowledge/o71/entwurf-paper1.md` once; nothing else opened, nothing changed.

**1. Opening test**
- Section 2: (a) yes. (b) yes, by convention. Missing: the verdict ("nobody, for this combination"), which comes only in the last paragraph.
- Section 3: (a) yes: it defines market and rules. (b) no. Missing: what later sections need from it beyond the Introduction's version, and that it ends in Proposition 1 and the measure all results use.

**2. Stumbling blocks, most severe first**
1. "A round has a fixed set of" — terms before explanation; overload; purpose. item, stage (defined a paragraph later), capacity versus places, quantity discount; then bidding-language history and caches, ending "its discounts are drawn" (at random?). Needs first: one supplier's price list as a picture.
2. "Nearest to our question, J. Zhou et" — setting missing. Confidence in what, selected for what? "Reference confidence", "compensated scoring rule", "score" versus "pivot charge" unexplained; the nearest work is the least picturable.
3. "The *clearing* is the calculation by which" — change of word; overload. stated surplus / true surplus / surplus / optimum / "surplus at true statements" (Introduction). "That of the award with the buyers' true figures" reads two ways. Needs first: the award is chosen by what is stated, valued by what is true.
4. "A buyer submits orders. An order names" — change of word; setting. "Period" (Introduction: "second"); when the clock starts if all state at once; job (Introduction) → order → later "run".
5. "**People in auctions.** People do not always" — too many names and figures. Three studies nested through a fourth; "their own experiment" (whose?); units change (bids, subjects, pairs); the spectrum-auction sentences lack a stated link to truth-telling.
6. "**List prices.** The buyer pays the suppliers'" — purpose. If the payment ignores the statement, what is the statement for? That it still decides who is served comes only after Proposition 1.
7. "**Language models as bidders.** In single-item auctions" — overload; private terms. First sentence: two papers, about five findings; "smaller grid", "simpler interfaces", "trap". Last sentence: "in stages" (not yet introduced), "what a true statement rests on" (private, half-forgotten).
8. "For inference capacity, Harris et al. [arXiv" — 8 works, three different relations to the paper; "warm cache" before caches are explained; a design reason hidden in the last clause.
9. "**Figure 1.** The three payment rules on" — needs the figure: worths of A, B, C are not in the text; "neither pays off": neither what? "Run" is new.
10. "Part (c) needs additive prices. Under a" — which variant do the experiments use, discounts with shortfall or cleared as if without? "Short 417" has no scale.

Clear as they stand: Section 2 opening, Hoshino, compute markets, Myerson–Satterthwaite, "To our knowledge"; Section 3 opening, statement/best answer/voluntary (the mapping to standard terms helps), pay-as-bid, pivot formula, Proposition 1 and the paragraph after it.

**3. Single change**
- Section 2: put the verdict in the opening paragraph and close each group by what it did not test, using the saved space for a one-sentence picture of the task in the nearest works.
- Section 3: carry the Introduction's case through the section with its numbers (price list, order, v_b, W*, W_−b, the three payments), and move bidding-language history, caches and solver behind the rules.

**4.** Read without effort: 12 of 23 paragraphs; Section 2: 5 of 10; Section 3: 7 of 13.

Counted by hand as blocks separated by blank lines; Section 3 includes the line "Figure 1 shows…" and the caption. These are one reader's impressions, so check them against the text before acting on them.

### Abschnitte 4 und 5

Cold read of lines 27–467 of `knowledge/o71/entwurf-paper1.md` only; nothing else opened or changed. One reader's impressions: check against the text before acting.

**1. Opening test**
- Section 4: (a) yes. (b) yes: it follows the market's definition.
- Section 5: (a) yes: working the payment out versus returning the given figures. (b) yes, since Section 4's opening announced it. Sentences 3 and 4 needed two readings ("leave the true figures": abandon or let stand?; "enters the payment only through the award chosen": no reason given).

**2. Stumbling blocks, most severe first**
1. "The arms of Sections 6.4.1 and 6.4.2…": purpose unclear; too many names. Which arm was also asked under what, citing unseen Tables 8 and 9; "the explained question" for "costs of time explained"; "agent frame"; predictions of what? Say first whether this is a lookup.
2. "Box 4 gives what each explanation predicts.": terms before explanation. The opening promised two explanations; "recognising", "undoes the arithmetic" and "rescales" arrive unexplained. The no-payment control has no column in Box 4, and its prediction no reason.
3. "Scaled. The buyer pays twice, or half…" and "For most buyers the true figures stay…": numbers before meaning. That only 16, 5, 6 or 2 of 74 buyers discriminate is said after the counts. "One of 100 %": of what?
4. "Shifted. The buyer pays the pivot payment…": word change. "Discount" for 100 less; until here it meant the supplier's quantity discount. No clause on why half, or 100 less, is best.
5. "Measures. The first is the share of…": three yardstick values for tables not yet seen; "a departure can only tie or lose": for the buyer, or the surplus? Missing: a measure for the split of loss between worths and costs of time, and any use of Box 2's "stated queue".
6. "The agent queue (large rounds, the eight…": setting missing. What is an "option"? What does the buyer pay, and why state figures in a queue? Four arms with unequal runs in three sentences. "Option" versus "supplier".
7. "Rounds. All rounds come from one generator:": too many figures; "the large supplier" unintroduced; *places* forgotten since Section 3; "per run" is a supplier's job although Box 2 just made "run" a repetition; the milliseconds sentence has no stated purpose.
8. "Table 1. The thirteen models, in three rows…": the runs column uses "crossed trial" and "without the costs of time" before Box 3; "low", "high": of what? Several names for what precedes the question: system text, the texts, agent frame, agent definition.
9. "Whether an agent states the truth is one…", last sentence: setting missing. The contracts trial (arms A to E) is announced as a control and described nowhere in Sections 4 or 5.
10. "Reading the answers. We read an answer from…" and "Intervals. The 95 % intervals…": results and tables cited before seen ("one of the four falls").

Clear as written: Box 1, Box 2, "Questions", Box 3, Section 5's first two sentences, the language-model paragraph.

**3. Single change**
- Section 4: keep what Section 6.1 needs (rounds, question, two measures, yardstick) and move per-table bookkeeping (arms, run counts, yardstick variants, reading rules) to the tables or an appendix.
- Section 5: walk one buyer through the scaled payment first, say that only buyers whose true figures stop being best discriminate, and name all four explanations in the text before Box 4.

**4.**
Read without effort: 12 of 26 paragraphs (Sections 4 and 5 together)
Read without effort: 8 of 17 paragraphs (Section 4)
Read without effort: 4 of 9 paragraphs (Section 5)

Counted: Section 5's four bullets each; "Measures" and "The agent queue" separately; not the bare heading "Models and ways of calling."

### Abschnitte 6.1 bis 6.3

Cold read of `knowledge/o71/entwurf-paper1.md`, lines 27 to 748, read once in order; nothing else opened, no file changed. These are one reader's impressions, so check them against the text before acting on them.

**1. Opening test**
- 6.1: (a) yes; (b) yes. It is the first result and the base for everything after it.
- 6.2: (a) yes; (b) yes ("the first repair"). Missing only that "better" means total surplus, not what the buyers keep; the reader learns that four paragraphs later.
- 6.3: (a) no; (b) yes ("the second repair"). Missing: what the three ways have in common ("what the agents are used for" fits only the third), a picture of a queue (who picks, in what order, at what price), and what the "averages" are averages of.

**2. Stumbling blocks, most severe first**
1. "Misstated costs of time cost more than misstated…" (6.1): too many figures. It makes one claim and then runs five checks in one block. "In seconds throughout" comes before the reminder that large rounds mix ms and s. "Whole interval below zero" comes before the reader knows which difference is meant. "Lost to time" is a new, undefined measure.
2. "The eight. Under pay-as-bid seven of the…" (6.1): purpose unclear. The headline for the eight (percent true under the pivot rule; the abstract's 20.7 to 68.9 %) never appears in the text of 6.1, and Table 2 gives counts only. The paragraph starts at pay-as-bid and never says what "understate about as often" shows.
3. "The stated queue. With the figures the agents…" (6.3): setting missing. I cannot picture a queue fed with stated figures, or why it might rescue anything.
4. "Average amounts instead of stated ones. A coordinator…" and the Table 5 caption (6.3): numbers before meaning. 16 and 200 are averages of what, and known how? The sign of "less the market with average amounts" (negative means the alternative wins) cost a re-read. The parentheses (solver minutes, reverse order) interrupt, and "keeps the question as it is" is opaque.
5. "The agent queue: choosing against stating. The…" (6.3): numbers before meaning. The figures rest on another basis (three runs, all readable) than Table 6 two paragraphs later, so subtracting its columns gives other numbers. The reader also needs reminding what the agent is shown (true figures, each option's price and time); otherwise it is not clear that choosing is plain arithmetic.
6. "With room, choosing ends at most 1.48…" (6.3): four purposes without a lead sentence (against the informed queue, best arm per model, against the pivot market, cost). The yardstick also moves (96.24, 96.40, 95.96) without a reminder why.
7. "Who keeps the surplus. The rule also decides…" (6.2): a new denominator (% of true worth of all orders) stands next to % of optimum. "Losing 7.01 %" arrives before the reader knows how a buyer can end below zero under pay-as-bid.
8. "Figure 3. Per model as called: the share…" (6.1): too many names. "Arms" here means model as called, where Box 2 defined it as a version of a question; "opus-low" and "sonnet-low" are new names.
9. "Four of the five. haiku, sonnet, opus and…" (6.1): forgotten term in the last sentence, "their tool's text and the guidelines" (Table 1). A check from a later section intrudes.
10. "Different models in one round. In every round…" (6.1): three questions, none named. "Rounds with models drawn from the eight and the mean of the rounds of one model" did not parse at first read.
11. "What each repair reaches. Figure 5 puts the…" (6.3): "the four shares" and "the four ways in the market" are not said to be the three rules plus averages. The stated queue is dropped silently.
12. Word changes across all three:
   - "interval separates", "separated from zero", "holds zero", "without zero", "not shown" for one statistical statement;
   - "valid" answers (6.1, 6.2) against "readable" answers (6.3);
   - "repair", "way" and the Introduction's "change";
   - Table 3's "both together" for "the rest".
   - Separately, "want an order kept out" in the reasons paragraph is unexplained.

Private terms that held: the five, the eight, informed queue, room to reason, departure. Terms that did not hold: round-run, stated queue, the guidelines, arm.

Clear as written: 6.2 almost throughout; "What a departure costs its own buyer"; "Choosing with room to reason"; the Figure 5 caption, whose gloss of choose, state and room is what the opening of 6.3 needs.

**3. The single change that would help most**
- 6.1: split the costs-of-time paragraph into its claim (22.50 against 7.38) and separately labelled checks, and start "The eight" with their percent true under the pivot rule.
- 6.2: say in one sentence how a buyer ends below zero under pay-as-bid before the numbers of "Who keeps the surplus".
- 6.3: open with one sentence that pictures the queue (orders arrive one by one, each takes the option best for it at list prices) and says where the averages come from.

**4.**
- 6.1 to 6.3 together: Read without effort: 16 of 32 paragraphs
- 6.1: Read without effort: 6 of 13 paragraphs
- 6.2: Read without effort: 6 of 7 paragraphs
- 6.3: Read without effort: 4 of 12 paragraphs

Counted without effort:
- 6.1: opening, Figure 3 pointer, Table 3 caption, departure, small rounds, self-hosted.
- 6.2: all but "Who keeps the surplus".
- 6.3: "The market against the informed queue", "Choosing with room to reason", "Choosing against stating, both with room", Figure 5 caption.

### Abschnitte 6.4 und 6.5

No other file opened, nothing changed. File read: `knowledge/o71/entwurf-paper1.md`, lines 27 to 1011, once.

1. Opening test (a = which question, b = why here)

- 6.4: a yes, b yes ("the third repair"). But 6.4.2 is a diagnosis, not a repair; why it sits here is not said.
- 6.4.1: a yes, b yes. Missing: which other questions were tried; the arms are only "those of Box 3", about 370 lines back.
- 6.4.2: a yes, b partly. Missing: the size of the gap.
- 6.5: a partly, b no. Missing: a recall of Section 5 (working out against returning) and whom it concerns (the five, after three sections on the eight).
- 6.5.1: a yes, b yes; the heading says nothing.
- 6.5.2: a yes, b no. Missing: what Section 5 predicted here, so I could not tell what a "default" decides.
- 6.5.3: a partly, b no. The objection it answers ("they only return given figures") is first named in the second-last paragraph.

2. Stumbling blocks, most severe first

1. "Other questions help some of the eight and hurt": too many names (19 model names over five conditions). Terms before explanation: "the crossed trial", "the system text". Change of word: text says "raises the surplus", Table 7 prints "loss", and larger falls there (gemma3-27b, qwen3-235b with room) are not listed as raised. Needs first: each changed question in one line.
2. "Why is a true statement true? Because it follows": private term "follows the payment"; Section 5 forgotten. Needs the two explanations and the scaled-payment test recalled.
3. "When the payment changes, haiku stays with the true": numbers before meaning (44 of 48, 14 of 15, "the 16 and 5 buyers of Section 5"). Needs: these are the buyers for whom the truth stops being best. Change of word: "five texts" here are versions of the payment paragraph; elsewhere "texts" stand before the question.
4. "Two models run locally. Qwen4-35B-A3B belongs to neither group": purpose unclear; I could not follow the "unless it acts more strongly" inference. Change of word: "follows the rule" seems to be Box 4's "recognises the rule"; Box 2's "follow" is the opposite behaviour.
5. "A system text and room to reason, crossed.": "moves 3 up and 1 down" in which measure? 6.4.1 reported the same trial by surplus, with other model lists.
6. "The texts before the question. Without the tool's system": "24 of the 27 pairs", but the nine questions are never listed; the largest change (opus 203 to 127) is left out without a reason. Setting missing: whose tool text and guidelines these are.
7. "haiku, sonnet and opus. With the figures told only": what comparing the two gaps ("C less B ... within 4.96 points") should show is not said before the numbers; five letters to hold.
8. "opus and gemini-neon-high depart here in the worth": four inferences chained; "the two" twice with different referents. Needs the candidate explanation first.
9. "Few answers suffice to sort these models.": purpose unclear in this section; "verdict" is new.
10. "The two Gemini models follow like opus, and": "rescaling", "undoing the arithmetic" come from Box 4, over 400 lines back.
11. "Is it the way the costs of time are": criterion unreadable ("more than 10 points lower" than what?); "fields of time" against "costs of time".
12. "In every other trial a truthful statement repeats": "in C", "D" before A to E are defined; no example of one contract line.

Clear as they stand: "Taken together,", "Staying and following give the same statement", "For haiku the results together say this".

3. The single change that would help most

- 6.4: before any result, a table with one row per arm (what was changed, asked of whom, result in one measure), and every crossed-trial result moved to 6.4.2.
- 6.5: open with a three-sentence recall of Section 5 and the finding of "Staying and following", then one summary per model as haiku gets at the end.

4. List items A to E counted as five paragraphs.

6.4 and 6.5 together: Read without effort: 21 of 38 paragraphs
6.4 alone: Read without effort: 6 of 12 paragraphs
6.5 alone: Read without effort: 15 of 26 paragraphs

### Abschnitte 7 bis 9

Cold read of `knowledge/o71/entwurf-paper1.md`, lines 27–1135; nothing else opened or changed. Commands run: a paragraph count over lines 1012–1135 only.

**1. Opening test**
- S7: (a) yes, advice for the coordinator; (b) yes. Missing: the four pieces are not named; the title says "rely on", the text says advice; the last sentence (under 4 points) is not marked as the reason.
- S8: (a) yes; (b) yes. Missing: which limits touch a headline claim or S7's advice.
- S9: (a) yes; (b) yes. Clear.

**2. Stumbling blocks, most severe first**
1. "*Check the agent first.* Whether it states the": setting missing, terms. "Verdict", "the line of 90 %" (from 6.5.1), "this second check", "passes" are unexplained here. Needed first: who questions whose agent, as called by whom; who plays the other buyers when figures are "cleared once"; what counts as passing.
2. "*If the costs of time come out wrong,": too much at once. Two pieces of advice; "keeping the question" before the reader knows dropping it was tried; "(averages, not zero; Section 8)" defers the reason; whose averages; then 6 of the eight twice (same six?).
3. "**The first two ways in Section 6.3": numbers before meaning. A new result (2.86 or 10.72 %, "depending on which it takes") first appears in Limitations. Needed first: how the clearing breaks ties, and whether the losses from costs of time stated as 0 (Table 3) depend on that.
4. "They are needed because the guarantee of": "They" is cut off from "advice". Free departures beside a loss of up to 59.23 % read as a contradiction to a mechanism designer; 6.1's explanation (free against the others' stated, partly false figures) is missing.
5. "*Choose the rule with the agents in": setting missing. A market has one rule, yet the best rule differs by model and paragraph 1 says the coordinator does not decide which models come. The end says the change did not repair seven of the eight: what is advised? (6.2 gave 77 of 79 for three models only.)
6. "*State the rule, and state it correctly.*": purpose. Not said which behaviour (staying or following) the coordinator wants, or how a description comes to be wrong in practice.
7. "*Compared with earlier work.* That people depart": purpose unclear after four pieces of advice were promised; "understate often enough to resemble … though median 100.0 %" needs its criterion.
8. "Several of the changes we tried helped" (S9): too many counts; "letting them state for six without room to reason" misreads at first; "when all are tested at once": all what?
9. "**Decided after the results.** We decided on": one sentence lists every later analysis; which abstract claims are among them?
10. "**Choosing instead of stating.** The two arms": "crosses" means confounds here, "crossed" was a design in Box 3; "are left without room" is ambiguous.
11. "**One family of wordings.** The question says": three unrelated limits under one head; why "may state any figures" matters is not said.
12. Word changes: requests, jobs, orders; "bid" (S9) after Section 2 replaced it by "statement"; "optimum" for S1's "surplus at true statements"; "the theorem", "the guarantee", Proposition 1; "twenty answers" (S7), "twenty buyers" (6.5.1).

**3. Jump-in test (Abstract and Section 1 only)**
- S7: partly. Blocks: the names of the eight (S1 never lists them); verdict, 90 %, "second check"; "optimum", "pivot market".
- S8: in part (first bullet, Rounds, Different agents, Predictions). Blocks: arm letters, "contracts", "controls"; "first two ways", "ceilings", "generator"; the tables in "Decided after".
- S9: yes. Blocks: "when all are tested at once"; "the guidelines" (never in S1).

**4. Single change**
- S7: open with the decision sequence the advice adds up to (which test; which result leads to the pivot market, to averages, to the queue); move the Saijo aside and "Compared with earlier work" out.
- S8: say for each limit which claim or advice it weakens; move the zero-cost-of-time result to Section 6.3.
- S9: paragraph 2: one change per sentence, one count each.

**5.** Read without effort: 15 of 26 paragraphs (Section 7: 3 of 7; Section 8: 9 of 15; Section 9: 3 of 4). Section 8's three italic labels counted as headings.

## Antwort

Von der auction-Sitzung, 26.12.2026. Der Nutzer hat zugestimmt („Ja, vier Punkte umsetzen, kürzen und PDF neu erzeugen“). Umgesetzt in ase 22a9a36; das Skript zu den Sätzen in auction 9a73c0d (Zweig `boerse`). Zusammenfassung und Einleitung sind unverändert.

1. **Einzelne Stellen: umgesetzt.** 6.1 beginnt bei den acht mit 20.7 bis 68.9 %; 2.86 und 10.72 % stehen in 6.3 und in Abschnitt 7; 6.4.1 spricht wie Tabelle 7 nur vom Verlust; „readable“, „follow the rule“ und „twenty answers“ kommen nicht mehr vor, für Intervalle gibt es eine Wendung.
2. **Absätze mit vielen Zahlen: umgesetzt.** Zuerst die Aussage, dann die Zahlen; der gekreuzte Versuch steht in 6.4.2, die Ratschläge in Abschnitt 7 stehen einzeln, Abschnitt 9 nennt eine Änderung je Satz.
3. **Buchhaltung aus Abschnitt 4: umgesetzt.** Zuordnung der Arme, Intervalle im Einzelnen und die Vergleichswerte der Warteschlange stehen in S1, S4 und S6 des Zusatzmaterials.
4. **Bilder und Erinnerung: umgesetzt.** Der Fall der Einleitung geht mit seinen Zahlen durch Abschnitt 3; 6.3 beginnt mit dem Bild der Schlange und sagt, wovon die Mittelwerte Mittelwerte sind; 6.5 erinnert an Abschnitt 5; Abschnitt 7 sagt, wer wen prüft, und folgt der Reihenfolge der Entscheidungen.

**Länge:** Fließtext vorher 20707 Wörter, nachher 19395 (Grenze 20154); Tabellen vorher 3307, nachher 3160. Gezählt mit einem Skript, eine Zeile mit `|` am Anfang gilt als Tabelle. Das Zusatzmaterial ist länger geworden: vorher 20920, nachher 21959, mit Tabellen.

**Danach gelesen:** Der ständige Leser hat die gekürzte Fassung gelesen und sechs Stellen als falsch oder zu stark gemeldet; alle sechs sind an den Tabellen nachgesehen und berichtigt (`knowledge/o71/gegenpruefung-jaamas-v4.md`, letzter Teil). Eine davon ändert den Rat in Abschnitt 7: Mittelwerte ersetzen schlechte Zahlen, kosten aber auch bei wahren Werten 3.19 Punkte des Optimums. Diese Berichtigungen hat noch kein Leser gelesen. Weitere Leser ohne Vorwissen gibt es nicht; der nächste Leser ist der Nutzer.
