---
type: concept
title: "Theorie-Teil (Skizze)"
status: draft
updated: 2026-12-06
topic: O#71
---

# Theorie-Teil (Skizze)

Zweck: ein kleiner formaler Kern für den Artikel, der den Treiber der These trägt (Knappheit bei einem Preis, der den Markt nicht räumt), so wie Proposition 1 in MarketBench deren Treiber trägt (private Information über die Eignung). Stand: Skizze mit Beweisidee, auf gezogenen Fällen nachgerechnet (`agents/theorie/probe.py` in auction). Noch nicht von außen gelesen; Frage 3 der Review-Anfrage an Gemini zielt darauf.

## Modell

Ein knapper Platz (das große Modell, ein Auftrag zur Zeit). Aufträge i = 1 … n liegen gleichzeitig vor. Auftrag i belegt den Platz für die Dauer t_i und hat Wartekosten w_i je Zeiteinheit, bis er fertig ist. Die Kosten einer Reihenfolge sind die Summe aus w_i mal Fertigstellungszeit von i. Der Rechenpreis ist eine Zahlung an den Anbieter und ändert die Summe nicht, solange jeder Auftrag bedient wird.

- **Listenpreis mit Warteschlange:** ein Preis je Zeiteinheit, gleich für alle; bedient wird in der Reihenfolge der Ankunft, also unabhängig von w_i.
- **Auktion:** bedient wird in der Reihenfolge fallender w_i / t_i.

## Satz 1 (was die Auktion bringt)

Die Reihenfolge nach fallendem w_i / t_i hat die kleinsten Kosten (Smith 1956). Jede andere Reihenfolge kostet mehr, und zwar genau die Summe von w_j t_i − w_i t_j über alle Paare, in denen i vor j bedient wird, obwohl w_i / t_i < w_j / t_j.

Beweisidee: Zwei Nachbarn tauschen ändert nur ihre beiden Fertigstellungszeiten, die Kosten um w_j t_i − w_i t_j; jede Reihenfolge lässt sich durch solche Tausche in die nach w/t überführen, und jedes falsch stehende Paar wird dabei genau einmal getauscht.

Folgerungen:

1. **Zufällige Schlange.** Bei zufälliger Reihenfolge ist der erwartete Mehraufwand die Hälfte der Summe von |w_i t_j − w_j t_i| über alle Paare.
2. **Kein Vorteil ohne Unterschied.** Haben alle Aufträge dasselbe w_i / t_i, kostet jede Reihenfolge gleich; die Auktion bringt nichts.
3. **Kein Vorteil ohne Knappheit.** Gibt es so viele Plätze wie Aufträge, wartet keiner; die Auktion bringt nichts.
4. **Preis gegen Zeit.** Der Mehraufwand hängt nur von w und t ab, nicht vom Rechenpreis. Sein Anteil an der Rechnung sinkt, wenn der Rechenpreis steigt und der Zeitwert bleibt.

Das sind die drei begrenzenden Größen der These in einfachster Form: Knappheit (3), Unterschied im Zeitwert (2), Verhältnis von Zeitwert zu Rechenpreis (4). Versuche 17 und 18 zeigen dieselbe Richtung mit Stufen und mehreren Modellen (Versuch 17: Warteschlange 11,3 % teurer bei Preisen mal 1, 0,3 % bei mal 5; Versuch 18: 8,0 bis 13,5 %).

## Satz 2 (Anreize)

Bedient man nach den gemeldeten w_i / t_i und zahlt jeder Auftrag i die Verzögerung, die er den späteren zufügt (t_i mal die Summe der gemeldeten w_j aller Aufträge nach ihm), dann kann kein Auftrag durch eine falsche Meldung seiner Wartekosten besser dastehen, gleich was die anderen melden. Die Dauer t_i gilt als bekannt.

Beweisidee: Das ist die Zahlung nach Vickrey, Clarke und Groves für diese Zuteilung: Wartekosten plus Zahlung von i sind die Gesamtkosten aller in der gewählten Reihenfolge minus ein Betrag, der nicht von der Meldung von i abhängt; die gewählte Reihenfolge minimiert die Gesamtkosten gerade bei wahrer Meldung.

Folgerung: Ein einzelner Listenpreis je Zeiteinheit kann diese Reihenfolge nicht herstellen, weil er für alle Plätze in der Schlange gleich ist. Nötig wäre ein Preis je Platz, und der richtige hängt davon ab, wer gerade ansteht. Das ist der Befund von Versuch 23 (bester Aufschlag mal 1 bis mal 3 je nach Last) in einfachster Form.

## Folgerung zum Prioritätsmenü (Versuch 26)

Ein Menü aus K Prioritätsklassen, geschnitten nach w_i / t_i, verliert gegenüber der besten Reihenfolge nur die falsch stehenden Paare innerhalb einer Klasse (Satz 1, auf jede Klasse angewandt). Mit so vielen Klassen wie Aufträgen ist es die beste Reihenfolge, mit einer die Warteschlange. Gerechnet (`agents/menue.py` in auction, Zeiten aus Versuch 20, Zeitwerte angenommen): Ein fest ausgehängtes Menü nimmt der Warteschlange mit zwei Klassen 52,9 bis 74,8 % ihres Verlusts, mit drei 77,0 bis 88,1 %, mit vier 84,6 bis 93,6 %. Der Beitrag einer Auktion über einem Menü aus drei Klassen sind die übrigen 12 bis 23 %, und er ist am größten, wenn wenige Aufträge da sind, weil feste Grenzen nicht zu jeder Last passen. Das ist der ehrliche Gegner: nicht die Warteschlange, sondern das Menü. Dass ein Auftrag die Klasse seines Verhältnisses wählt, ist angenommen; die Preise dazu sind nicht gerechnet.

## Satz 3 (wann Stufen statt ganzer Aufträge)

Steht schon in Versuch 22: Der Schnitt eines Auftrags in Stufen lohnt, wenn (1 + Schnitt) · (h + (1 − h) · r) < 1, mit h dem Anteil der Arbeit, den nur das große Modell kann, r dem Preisverhältnis kleines zu großem Modell und Schnitt der Zusatzarbeit durch den Schnitt.

## Nachgerechnet

`python3 agents/theorie/probe.py OUT` (auction): 300 gezogene Fälle mit 2 bis 6 Aufträgen, exakt gerechnet (Brüche). Die Formel von Satz 1 gegen direkt gerechnete Kosten aller Reihenfolgen, die Folgerung 1 gegen das Mittel über alle Reihenfolgen, Satz 2 an 47 280 falschen Meldungen: keine Abweichung. Gegenproben: Zahlung mit t_j statt t_i (4387 lohnende Falschmeldungen), Faktor ein Drittel statt ein Halb (300 von 300 Fällen), Reihenfolge nach w statt w/t (202 von 300): jede wird rot.

## Was die Skizze nicht deckt

- **Pay-as-bid.** Die Versuche zahlen das Gebot, nicht die Verzögerung. Für pay-as-bid gilt Satz 2 nicht; was dort im Gleichgewicht geboten wird, ist offen.
- **Stufen.** Mit Stufen in fester Folge und mehreren Modellen ist die beste Reihenfolge nicht mehr die nach w/t; die Versuche suchen den Zeitplan. Ob Satz 1 als Schranke übertragbar ist, ist offen.
- **Unsicherer Erfolg, unbekannte Dauer.** Ein Lauf kann scheitern, die Dauer ist vorab nicht bekannt (MarketBench: Modelle schätzen beides schlecht).
- **Ankünfte über die Zeit.** Die Sätze gelten für Aufträge, die gleichzeitig vorliegen.
- **Der Anbieter als Spieler.** Der Preis ist gegeben, nicht gewählt.

Quellen: Smith (1956) für die Reihenfolge nach w/t. Dass die Zahlung der Verzögerung für Warteschlangen und Reihenfolgeprobleme in der Literatur steht (aus dem Gedächtnis: Dolan 1978; Suijs 1996; Mitra 2002), ist ungeprüft und vor dem Artikel zu belegen. Neu wäre hier nicht der Satz, sondern seine Anwendung auf den Vergleich mit dem Listenpreis für Modellaufrufe.

Siehe [Forschungsfrage](frage.md), [Versuche](versuche.md), [Mechanismen](mechanismen.md), [Grenzen](grenzen.md).

## Gegenbeispiel: Preise je Stufe ohne Ruhepunkt (Versuch 25)

Zahlt der Käufer das Gebot und bieten die Anbieter einen Preis je Stufe, während das Warten eines Auftrags über beide Stufen zählt, dann hängt der Wert einer Stufe davon ab, wer die andere bekommt. Gerechnet auf den vier Runden von Versuch 16 (`agents/gleichgewicht.py` in auction, vollständige Information, beste Antworten mit allen Preisen zugleich): Mit 1 und 10 wartenden Maschinen gibt es ein Gleichgewicht, es zahlt bis auf die Schrittweite, was die Ersparnisregel zahlt (0,3153 gegen 0,3160 und 0,3163 gegen 0,3183 USD). Mit 30 wartenden Maschinen kommen die Züge in 150 Zügen in keiner Reihenfolge zur Ruhe, die Zahlungen beim Abbruch reichen von 0,2248 bis 0,7589 USD. Dass kein Gleichgewicht existiert, ist damit nicht gezeigt; gemischte Gebote sind nicht untersucht. Die Ersparnisse liegen in allen vier Runden im Kern. Das stützt Satz 2 von der anderen Seite: Eine Zahlungsregel, bei der die wahre Meldung dominant ist, braucht keinen Ruhepunkt des Bietens.

## Unsichere Dauer (Versuch 27)

Ist nur die erwartete Dauer m_i bekannt, wird nach fallendem w_i / m_i bedient (Rothkopf 1966, nicht gelesen). Zwei Befunde der Rechnung (`agents/dauer.py` in auction, Form und Größe der Streuung angenommen):

1. **Was das Nichtwissen kostet.** Bei weit gestreuten Zeitwerten trägt die Meldung des Zeitwerts auch bei einer Streuung der Dauer von 1 noch 83,2 bis 86,1 % des Wegs von der Warteschlange zur Reihenfolge eines Hellsehers. Bei eng beieinander liegenden Zeitwerten ist es ab einer Streuung von 1 nur noch die Hälfte (49,7 bis 50,5 %); dort liegt der Gewinn im Lernen der Dauer, etwa durch Unterbrechen. Unterbrechen ist nicht gerechnet.
2. **Abrechnung nach dem Lauf.** Meldet ein Auftrag Zeitwert und erwartete Dauer und zahlt er seine gehaltene Dauer mal den gemeldeten Zeitwert aller nach ihm Bedienten, lohnt in 300 Fällen keine von 43 050 Falschmeldungen (in Erwartung, risikoneutral). Zahlt er nach der gemeldeten Dauer, lohnen 11 158, in 296 von 300 Fällen: Er meldet sich kurz. Beweisidee wie bei Satz 2: Erwartetes Warten plus erwartete Zahlung sind die erwarteten Gesamtkosten der gewählten Reihenfolge minus ein Betrag, der nicht von der eigenen Meldung abhängt. Ob das in der Literatur so steht, ist offen (siehe [Literatur](literatur.md), Angel u. a. 2016 vorher lesen).

## Börse: Sätze zur Abrechnung (2026-12-06)

Rahmen: die Räumung der Börse (`auction/exchange.py`, Zweig `boerse` in auction). Auftraggeber b hat Aufträge; eine Zuteilung x legt fest, welche Aufträge erledigt werden, welcher Anbieter welche Stufe bekommt und, wo ein Anbieter Plätze nennt, in welcher Reihenfolge. v_b(x) ist, was x dem Auftraggeber wert ist (Werte seiner erledigten Aufträge minus seine Wartekosten bei den Zeiten in x), c(x) die Summe der Gebotspreise der Anbieter für die Mengen in x. Die Räumung wählt x*, das W(x) = Σ_b v_b(x) − c(x) über alle zulässigen x größtmöglich macht, gerechnet mit den *gemeldeten* v_b. W_−b ist der größte Überschuss ohne die Aufträge von b. Zahlung nach Verdrängung: p_b = W_−b − (W(x*) − v_b(x*)).

Vorausgesetzt in allen Sätzen: Die Gebote der Anbieter stehen fest und stimmen (Zeiten, Abnahmequoten); die Räumung findet wirklich ein größtes W (Löser mit Lücke 0; dass das nicht selbstverständlich ist, zeigt L#33); der Nutzen eines Auftraggebers ist v_b(x) − p_b mit seinem wahren v_b und hängt von x nur über seine eigenen Aufträge ab; bei „bis zur Abnahme“ zählt die erwartete Zeit.

**Satz B1 (wahre Angaben der Auftraggeber).** Was die anderen auch melden: Kein Auftraggeber stellt sich mit einer anderen Meldung besser als mit seiner wahren.

Beweis. Die anderen Meldungen seien fest. Meldet b irgendetwas, wählt die Räumung ein zulässiges x, und b hat den Nutzen v_b(x) − p_b = [v_b(x) + Σ_{a≠b} v_a(x) − c(x)] − W_−b, mit dem wahren v_b und den gemeldeten v_a. W_−b hängt nicht von der Meldung von b ab. Die Klammer ist der Überschuss von x, gerechnet mit dem wahren v_b; meldet b wahr, ist genau diese Größe das Ziel der Räumung, und sie wählt ein x, das sie über alle zulässigen x größtmöglich macht. Jede andere Meldung führt zu einem zulässigen x, also zu keiner größeren Klammer. ∎

Das ist der Satz von Vickrey, Clarke und Groves, angewandt auf die Seite der Auftraggeber; neu ist daran nichts außer dem Rahmen. Er gilt für jede Größe, die der Auftraggeber meldet (Wert, Zeitwert, Frist, Mindestquote, „bis zur Abnahme“), und unverändert mit Plätzen, weil die Reihenfolge Teil von x ist. Er gilt nicht für die Anbieter (sie erhalten ihr Gebot) und nicht, wenn die Dauer erst im Lauf bekannt wird (dazu der Abschnitt „Unsichere Dauer“: Abrechnung nach gehaltener Dauer; für die Börse nicht gebaut). Geprüft durch Suche: 285 andere Meldungen in 12 Runden und 4850 bis 4874 je Rabattgröße in Versuch 28, keine mit Gewinn.

**Satz B2 (niemand zahlt mehr, als ihm die Aufträge wert sind).** p_b ≤ v_b(x*), gerechnet mit der Meldung von b; wessen Aufträge alle unerledigt bleiben, zahlt 0.

Beweis. Die beste Zuteilung ohne b ist auch mit b zulässig (seine Aufträge bleiben unerledigt, alles andere wie dort) und hat dann den Überschuss W_−b; also W(x*) ≥ W_−b, das ist p_b ≤ v_b(x*). Bleiben die Aufträge von b in x* unerledigt, ist x* auch ohne b zulässig, also W_−b ≥ W(x*), zusammen W_−b = W(x*) und p_b = 0 − 0. ∎

**Satz B3 (ohne Rabatt fehlt der Börse nichts).** Sind die Preise aller Anbieter additiv (c(x) ist die Summe der Stückpreise, keine Regel greift), dann zahlt jeder Auftraggeber mindestens die Stückpreise seiner eigenen Stufen, und die Zahlungen der Auftraggeber decken die Zahlungen an die Anbieter.

Beweis. Nimm aus x* die Aufträge von b heraus und lasse alles andere, wie es ist. Das ist ohne b zulässig: Stückzahlen und Kapazitäten werden nur kleiner, und auf jedem Platz bleiben die übrigen Stufen in ihrer Reihenfolge und zu ihren Zeiten stehen. Der Überschuss dieser Zuteilung ist W(x*) − v_b(x*) + c_b, wobei c_b die Stückpreise der Stufen von b sind (hier wird die Additivität gebraucht). Also W_−b ≥ W(x*) − v_b(x*) + c_b, das ist p_b ≥ c_b. Summiert über b: Σ p_b ≥ Σ c_b = c(x*). ∎

Geprüft: in keiner von 101 und 144 Runden ohne Rabatt ein Fehlbetrag (Test und Versuch 28), in den Versuchen 29 und 30 ohne Rabatt nie.

Maschinell geprüft (2026-12-07): B1, B2 und B3 stehen in [lean/Boerse.lean](lean/Boerse.lean) und werden von Lean 4.36.0 angenommen, ohne Mathlib, ohne `sorry`. Geprüft ist die Schlusskette. Nicht geprüft ist, dass die Räumung im Code die Annahmen erfüllt: „die beste Zuteilung ohne b ist auch mit b zulässig“, „x* ohne die Aufträge von b ist ohne b zulässig“, die Additivität der Preise und dass der Löser ein größtes W findet, stehen dort als Hypothesen. Gegenproben: Mit „≤“ statt „=“ in der Additivität scheitert B3, ohne den Überschuss der anderen im Ziel der Räumung scheitert B1. Für die Sätze 1 bis 3 und das Ergebnis zur unsicheren Dauer gibt es das nicht.

**Bemerkung B4 (mit Mengenrabatt kann Geld fehlen, und eine Zahlung kann unter null liegen).** Der Schritt „c_b sind die Stückpreise“ fällt weg: Nimmt man b heraus, können die anderen unter die Rabattschwelle fallen und teurer werden. Handbeispiel (`tests/test_settle.py` in auction): ein Anbieter, 100 je Bericht, ab zwei Berichten 60 Nachlass je Stück; zwei Auftraggeber mit je einem Bericht, Wert je 500. W = 1000 − 80 = 920, W_−b = 500 − 100 = 400, p_b = 400 − (920 − 500) = −20. Die Auftraggeber zahlen zusammen −40, die Anbieter erhalten 80, es fehlen 120. Für Aufschläge (steigende Stückpreise) ist B3 nicht bewiesen; in einer Dimension folgt es aus der Konvexität, für mehrere Lose fehlt der Beweis.

Das ist kein Mangel der Regel, sondern der bekannte Befund, dass Grenzkostenpreise bei fallenden Stückkosten die Kosten nicht decken; die Regel der anteiligen Deckung (`pivot-covered`) tauscht dafür einen Teil von B1 ein (Versuch 28: beste Gewinne zusammen 1,3 % des Überschusses bei großem Rabatt).

**Gegenbeispiel B5 (Anbieterseite: Zahlung zum Gebot ohne Ruhepunkt).** Zwei Anbieter ohne Kosten, jeder kann zwei Berichte liefern; drei Aufträge über je einen Bericht, je 10 wert. Jeder Anbieter nennt einen ganzzahligen Preis von 1 bis 10 und erhält ihn je Bericht; der billigere liefert zwei, der andere den dritten. Keines der 100 Preispaare ist ein Ruhepunkt, bei jeder von drei Regeln für gleiche Preise (`agents/theorie/ruhepunkt.py` in auction, vollständig aufgezählt; die Zahlungen stimmen für ungleiche Preise mit der Räumung überein). Von Hand: Fordert der andere p > 6, lohnt es, ihn um 1 zu unterbieten (2(p − 1) > 10); fordert er 5 oder weniger, lohnt der Sprung zurück auf 10 für den einen Auftrag, den er nicht schafft (10 ≥ 2(p − 1)); danach unterbietet er wieder. Das ist der Kreislauf von Edgeworth für Verkäufer mit begrenzter Kapazität (zitierbar: Levitan und Shubik 1972, International Economic Review, DOI 10.2307/2525908, S. 111: nach Edgeworth „not, in general, … an equilibrium“, Bereich ohne reines Gleichgewicht a/3 < k < a in der Vorfassung Cowles Discussion Paper 287, [dritte Prüfung](literatur-jaamas-3.md); Maskin und Tirole 1988 erklären die Zyklen über abwechselnde Preissetzung, nicht über Kapazität; [zweite Suche](literatur-jaamas-2.md)), hier in den Begriffen der Börse. Er braucht weder Stufen noch Wartekosten; Versuch 25 zeigt dasselbe Verhalten auf gemessenen Runden mit Stufen.

Was fehlt: ein Satz für die Anbieterseite (unter welcher Regel bieten Anbieter wahr, und was kostet das die Börse; Versuch 14 hatte für eine Seite das 2,5- bis 5,6-Fache); eine Schranke für den Fehlbetrag in B4; B1 bei unsicherer Dauer in der Börse.

## Räumperiode: wann Bündeln lohnt (Satz P, 2026-12-07)

Anlass: Versuch 34 zeigt, dass die Periode der Räumung zwischen Warten und Bündeln wählt. Modell, bewusst klein: Aufträge einer Klasse kommen bei einem Anbieter in gleichem Abstand a (Minuten) an. Eine Sitzung mit n Aufträgen kostet n mal den Listenpreis minus (n − 1)·F; F ist der Fixanteil einer Sitzung, die gemessene Gerade aus Versuch 31. Jeder Auftrag kostet w je Minute Warten. Die Börse räumt, wenn der n-te Auftrag da ist; verglichen wird mit sofortiger Bedienung zum Listenpreis.

**Satz P1.** Ein Bündel aus n Aufträgen gewinnt gegenüber sofortiger Bedienung G(n) = (n − 1)·F − w·a·n(n − 1)/2. Für n ≥ 2 ist das genau dann positiv, wenn w·a·n < 2F.

Beweis. Gespart wird der Fixanteil für jeden Auftrag nach dem ersten, (n − 1)·F. Die Aufträge warten (n − 1)a, …, a, 0 Minuten, zusammen a·n(n − 1)/2. Also G(n) = (n − 1)(F − w·a·n/2). ∎

**Folgerung P2.** Bündeln lohnt überhaupt genau dann, wenn w·a < F: wenn der Fixanteil einer Sitzung größer ist als die Wartekosten eines Auftrags über einen Ankunftsabstand.

**Satz P3 (beste Größe je Zeit).** Der Gewinn je Minute ist G(n)/(n·a). Er steigt von n auf n + 1 genau dann, wenn w·a·n(n + 1) < 2F. Die beste Bündelgröße ist also das kleinste n mit w·a·n(n + 1) ≥ 2F, ungefähr n* = √(2F/(w·a)), die beste Periode T* = n*·a ≈ √(2F·a/w).

Beweis. G(n + 1)·n − G(n)·(n + 1) = F − w·a·n(n + 1)/2 (ausmultiplizieren); das Vorzeichen entscheidet, welcher der beiden Quotienten größer ist. ∎

Einordnung: P3 ist die Formel der klassischen Losgröße (Fixkosten je Los gegen Lagerkosten), hier mit dem Fixanteil der Sitzung als Fixkosten und den Wartekosten als Lagerkosten; neu ist nicht die Rechnung, sondern dass der Fixanteil gemessen ist und die Periode einer Börse damit eine Größe bekommt. Ob das für Sitzungen von Agenten schon so geschrieben wurde, ist nicht geprüft.

Geprüft: P1 bis P3 und die Summe der Wartezeiten stehen in [lean/Periode.lean](lean/Periode.lean) und werden von Lean 4.36.0 angenommen. `agents/theorie/periode.py` in auction rechnet 200 Fälle (2 Anbieter, 4 Klassen der Tabelle aus Versuch 29, w = 1 bis 100 Cent je Minute, a = 1 bis 60 Minuten, n = 1 bis 40): Der Gewinn, direkt gezählt mit dem Preis, den das Gebot in LESS verlangt, stimmt in jedem Fall mit der Formel, das Vorzeichen mit P1 und die durch Ausprobieren beste Größe mit P3. Gegenproben rot (Regel mit n² statt n(n + 1): 68 Abweichungen; Schwelle F statt 2F: 603).

Zu Versuch 34, nur die Richtung: Mit den Fixanteilen der Tabelle (11 bis 1 962 Cent) lohnt das Bündeln zweier Aufträge der kleinen Klassen k1 und k2 nur bei Abständen unter etwa 0,4 bis 5 Minuten, der großen k3 und k4 bis 6 bis 196 Minuten (F/w mit mittleren Wartekosten 28,8 und 10 Cent je Minute). Das passt dazu, dass die Börse in Versuch 34 bei 6 Aufträgen in 5 Minuten vorn liegt und bei denselben über eine Stunde nicht. Nicht geprüft ist die Größe: In Versuch 34 warten bei einer Periode auch die Aufträge, für die es nichts zu bündeln gibt, es gibt vier Klassen, zwei Stufen und knappe Plätze; der Satz deckt eine Klasse bei einem Anbieter in gleichmäßigem Strom.

## Fehlbetrag als untere Schranke (Satz U, 2026-12-07)

Frage: Lässt sich der Fehlbetrag aus B4 durch eine klügere Zahlungsregel vermeiden, ohne etwas aufzugeben?

**Satz U.** Betrachte Regeln für die Auftraggeber, die (i) die beste Zuteilung wählen, (ii) wahre Meldungen für jeden zur besten Antwort machen, was die anderen auch melden, und (iii) niemanden schlechter stellen als ohne Teilnahme, auch den nicht, dem kein Auftrag etwas wert ist. Unter allen diesen Regeln nimmt die Zahlung nach Verdrängung von jedem Auftraggeber am meisten ein. Zahlt die Börse den Anbietern ihre Gebotspreise, ist ihr Fehlbetrag unter der Zahlung nach Verdrängung also der kleinste, den eine solche Regel haben kann.

Beweis in zwei Schritten. (a) Jede Regel mit (i) und (ii) ist eine Groves-Regel: p_b = h_b − (W(x*) − v_b(x*)), wobei h_b nicht von der Meldung von b abhängt. Das ist der Satz von Green und Laffont (1977) und Holmström (1979); er verlangt, dass die Menge der möglichen Meldungen zusammenhängt, was hier gilt (Werte und Wartekosten ab 0, eine konvexe Menge). **Dieser Schritt ist aus der Literatur übernommen und an der Quelle nicht nachgelesen.** (b) Meldet b, dass ihm kein Auftrag etwas wert ist, wählt die Räumung eine für die anderen beste Zuteilung, sein Wert ist 0 und er zahlt h_b − W_−b. Nach (iii) ist das höchstens 0, also h_b ≤ W_−b. Die Zahlung nach Verdrängung ist die Groves-Regel mit h_b = W_−b, der größten erlaubten Wahl; ihre Zahlungen sind bei jeder Meldung mindestens so groß wie die jeder anderen solchen Regel, ihre Summe auch. ∎

Was daraus folgt: Die Fehlbeträge der Versuche 28 bis 34 (bis 19,1 % der Anbieterzahlungen in Versuch 32 mit Plätzen) sind keine Schwäche der gewählten Regel, sondern der Preis der drei Eigenschaften bei fallenden Stückkosten. Wer keinen Zuschuss will, muss eine davon aufgeben: `pivot-covered` gibt (ii) zum Teil auf (Versuch 28), `pay-as-bid` gibt (ii) ganz auf. Im Handbeispiel von B4 fehlen jeder solchen Regel mindestens 120.

Einordnung: Schritt (b) ist für Auktionen mit einer Seite bekannt (Krishna und Perry, „Efficient Mechanism Design“, Arbeitspapier vom 14.4.1998, EconWPA 9703010, keine Zeitschriftenfassung gefunden; Theorem 1, S. 10: unter allen effizienten, Bayessch anreizverträglichen, interim individuell rationalen Mechanismen maximiert der „VCG mechanism with basis t̲“ die erwarteten Zahlungen jedes Agenten; er fällt mit der Zahlung nach Verdrängung zusammen, wenn der „zögerlichste“ Typ t̲ᵢ = 0 ist und IRᵢ = 0, [dritte Prüfung](literatur-jaamas-3.md), Zitate nicht selbst nachgelesen). Unser Satz ist enger und zugleich punktweise: dominant und ex post, für jede Meldung statt im Erwartungswert. Ob in unserem Typenraum (Wartekosten senken den Wert) der Typ 0 der zögerlichste ist, ist nicht geprüft; bis dahin Krishna–Perry nur als Einordnung mit dieser Einschränkung zitieren. Schritt (a) stützen die Zusammenfassungen von Green und Laffont (1977) und Holmström (1979) (ABS). Hier ist es auf die Auftraggeberseite der Börse mit festen Anbietergeboten angewandt. Neu wäre daran höchstens die Verbindung mit dem gemessenen Skaleneffekt, nicht der Satz.

Geprüft: Schritt (b) und die Summe stehen in [lean/Fehlbetrag.lean](lean/Fehlbetrag.lean) (U1 bis U3) und werden von Lean 4.36.0 angenommen; Gegenprobe rot (mit „Wert ≥ 0“ statt „Wert = 0“ für die leere Meldung scheitert U1). Dass die leere Meldung im Code W_−b ergibt und 0 zahlt, ist B2 (Test in auction). Schritt (a) ist nicht formalisiert.

Nachtrag 10.12.: Die Frage oben, ob der Typ 0 der zögerlichste ist, ist beantwortet: Bei einem Rabatt auf jede Einheit ist er es nicht (Beispiel N in [anhang-a.md](anhang-a.md), W⁰_b > W_−b), und `Fehlbetrag.lean` setzt mit `hz` genau das voraus. Der Beweis in Anhang A.3 nimmt stattdessen den Käufer, dessen Aufträge sich nicht lohnen (Wert 0, hohe Wartekosten). Er steht ganz in [lean/Proposition2.lean](lean/Proposition2.lean) (Schritte 1 bis 4, über rationalen Beträgen, ohne Mathlib, ohne `sorry`; `tools/lean-probe.sh`, 7 Gegenproben rot). Damit ist auch Schritt (a) dort, soweit der Beweis ihn braucht: entlang eines Strahls, nicht als Satz über alle Groves-Regeln.

Grenzen: Der Satz gilt für die Auftraggeber bei festen, wahren Geboten der Anbieter; er sagt nichts über Regeln, die nur im Mittel (über die Typen) wahr gemeldet werden oder nur im Mittel freiwillige Teilnahme sichern; dort kann der Zuschuss kleiner sein. Eine obere Schranke für den Fehlbetrag (etwa als Vielfaches des gewährten Rabatts) fehlt weiter.
