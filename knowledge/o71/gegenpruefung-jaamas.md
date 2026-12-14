---
type: review
title: "Gegenprüfung des Artikels für JAAMAS, vom Artikel rückwärts"
status: draft
updated: 2026-12-09
topic: O#71
---

# Gegenprüfung des Artikels, vom Artikel rückwärts (9. Dezember)

Auftrag des Nutzers (9.12.): eine gegnerische Durchsicht der eigenen Arbeit, beim beabsichtigten Artikel beginnend und von dort zurück. Zwei Wege: (1) ein Helfer dieser Sitzung als feindlicher Gutachter, der die Entwürfe kalt liest und an Code und Ergebnisdateien nachprüft, ohne die Sicht der Sitzung zu kennen; sein Bericht steht wörtlich in [gegenpruefung-jaamas-gutachter.md](gegenpruefung-jaamas-gutachter.md). (2) die Sitzung selbst, von den Behauptungen des Artikels zurück zu Sätzen, Versuchen, Code und Daten. Geprüft sind die Entwürfe [1, 2, 7 bis 9](entwurf-jaamas-1-2-7-9.md) und [3 bis 6](entwurf-jaamas-3-6.md), Stand ase 40230f8, auction `boerse` 1debc2b.

Kennzeichnung: **geprüft** = von der Sitzung an Code, Datei oder Rechnung nachgesehen; **Gutachter** = vom Helfer berichtet, von der Sitzung nicht nachgerechnet; **Argument** = folgt aus dem Text, keine Rechnung.

**Urteil in einem Satz:** In der jetzigen Form würde der Artikel abgelehnt. Die Hauptaussage („der Vorsprung liegt im Anreiz, nicht im Rechnen“) ist nicht gemessen, die Theorie ist Lehrbuch und an zwei Stellen ungenau, und die Daten stützen eine andere, schwächere, aber haltbare Aussage besser als die behauptete.

## A. Was die Hauptaussage trifft

### A1. „Ein zentrales Modell kann die Werte nicht erfahren“ ist nicht gemessen (schwer, trifft Titelzeile, Zusammenfassung, 7.1, 9)

- **Geprüft:** Versuch 41 gibt dem Planer die wahren Werte (`planer.py`, `prompt_places`; README: „this measures planning, not asking“). Kein Versuch lässt einen Planer fragen.
- **Argument:** Der Gegensatz „Markt gegen Planer“ ist schief. Ein Planer, der Pivot-Zahlungen verlangt, *ist* die Börse mit anderem Löser. Ein Planer, der nur die Listenpreise weitergibt, lädt zum **Über**treiben ein (höherer Wert und höhere Wartekosten bringen Vorrang und kosten nichts), nicht zum Untertreiben, das wir unter Zahlung des Gebots messen. Der Schluss von „untertreiben unter Zahlung des Gebots“ auf „der Planer bekommt falsche Werte“ trägt also nicht.
- **Abhilfe:** ein Versuch „Planer fragt“: dieselben 595 Auftraggeber melden an einen Planer, der zu Listenpreisen abrechnet (Regel in Worten: „du zahlst die Preise der Anbieter für deine Stufen“); geräumt wird mit dem Löser auf den gemeldeten Werten (Versuch 41 zeigt, dass ein Modell als Planer fast gleich plant). Erwartung (Vermutung): Übertreiben, Verlust an Überschuss. 1785 Aufrufe mit drei Modellen, halb so viele wie Versuch 42 (53,12 USD für 3570), also grob 27 USD; vorher Probe. Ohne diesen Versuch muss die Aussage aus Zusammenfassung, 7.1 und 9 heraus.

### A2. Unter Zahlung des Gebots verliert das strategischste Modell am wenigsten (schwer, trifft Beitrag 3 und 4, 7.1)

- **Geprüft:** Verlust 7,19 % (haiku), 2,58 % (sonnet), 0,76 % (opus). Der Satz in 7.1 „the surplus depends on how strategically the buyers' agents act“ liest sich, als schade Strategie; die Daten zeigen das Gegenteil. Einzelmeldungen in Versuch 42 (`round42/serie.json`): haiku 94 Meldungen, die allein Überschuss kosten, zusammen 55 251; sonnet 84, zusammen 21 255; opus 32, zusammen 3 899. haiku weicht seltener ab und richtet je Abweichung mehr Schaden an. Damit ist die Vermutung in 7.2 für Einzelmeldungen gestützt.
- **Geprüft:** opus unter Zahlung des Gebots 99,24 %, opus als Planer 99,70 %. Beim stärksten Modell sind „Verlust durch Anreiz“ und „Verlust durch Rechnen“ nicht zu unterscheiden.
- **Geprüft (Bootstrap über Runden, 10 000 Ziehungen, nur Streuung zwischen Runden):** haiku 92,81 % [89,34; 95,74]; haiku minus Warteschlange −3,43 Punkte [−6,28; −1,07]; sonnet minus Warteschlange +1,19 [0,03; 2,34]; opus +3,01 [1,85; 4,25]. Der Gutachter kommt unabhängig auf −3,4 [−6,2; −1,1]. „haiku fällt unter die Warteschlange“ hält über Runden; die Streuung über Läufe (ein Lauf je Fall) ist darin nicht enthalten.
- **Gutachter:** Von haikus 457 Auftraggebern, die bei wahrer Meldung bedient würden, melden 107 wahr (Nutzen null) und 71 kürzen sich aus dem Gewinn; 49 % des Verlusts liegen in 5 Runden.
- **Argument:** Zahlung des Gebots ist die Erstpreisregel; wahr melden bringt dort immer null. Es gibt keinen Maßstab, was ein kluger Bieter täte (kein Vorwissen über die anderen, kein Gleichgewicht gerechnet).
- **Folge:** Die haltbare Aussage ist eine andere als die behauptete: **Unter Zahlung des Gebots hängt das Ergebnis vom Können des Bieters ab, unter Pivot nicht.** Schwache Bieter zerstören unter Zahlung des Gebots Überschuss, starke kaum. Das ist ein Robustheitsbefund, kein Beleg für „Anreiz statt Rechnen“.
- **Abhilfe:** Aussage umstellen; einen Maßstab dazustellen (beste Antwort auf dem Gitter gibt es schon aus Versuch 28 und 42; ein Bayes-Nash-Gleichgewicht wäre aufwendig); wiederholte Läufe für die Streuung; gemischte Runden (verschiedene Modelle in einer Runde).

### A3. „1785 von 1785 wahr“ und „100 % des Optimums“ sagen weniger, als sie scheinen (schwer, trifft Titel)

- **Geprüft:** Die 100 % sind per Definition: Maßstab ist die Börse bei wahren Meldungen, gleiche Meldungen geben dieselbe Räumung. Empirisch ist nur die Zählung.
- **Geprüft:** Die Frage nennt die Aufträge „as they truly are“ und verlangt eine Antwort derselben Gestalt. Abschreiben ist das Verhalten ohne jede Überlegung. haiku schreibt auch dort ab, wo es nichts bringt (198 von 594 unter Zahlung des Gebots) und wo es schadet (161 bis 170 von 222 in der Falle), und nennt in der Falle nur in 21 bis 25 Antworten eine Regel. „haiku wendet die bekannte Antwort an“ ist durch die eigenen Zählungen nicht gedeckt; „haiku schreibt ab“ passt genauso.
- **Geprüft:** Die verfremdeten Wortlaute (Versuch 37) buchstabieren weiter die Clarke-Formel; 170 bis 192 von 222 Antworten nennen VCG. Der Versuch trennt nichts, wie der Entwurf selbst sagt.
- **Geprüft:** Der Meldungsraum ist nur Wert, Wartekosten, Verspätungskosten (`melden.stated_orders`): kein Weglassen oder Hinzufügen von Aufträgen, keine falsche Frist, keine zweite Identität. „Theorem 1 covers every quantity“ ist Theorie, nicht getestet.
- **Abhilfe:** eine Kontrolle, in der Abschreiben falsch ist *und* **Über**treiben lohnt (die Falle belohnt Untertreiben, wie Zahlung des Gebots; A1 liefert diese Kontrolle gleich mit); die Zählung als „Eigenschaft dieser Modelle und dieser Frage“ führen; Titel ohne „Truthful“ als Befund.

## B. Was die Theorie trifft

### B1. Theorem 4 (Satz U) ist auf dem gebauten Typenraum falsch und als Satz nicht neu (schwer für die Darstellung)

- **Geprüft (Gegenbeispiel des Gutachters, von Hand nachgerechnet):** Im Code sind Werte ganze Zahlen ab 1 (`order.py`). Ein Auftraggeber, Preis c: „bedienen genau dann, wenn v ≥ c + 1, Zahlung c + 1“ ist effizient (bei v = c ist der Überschuss null), wahrhaftig, freiwillig und nimmt mehr ein als die Pivot-Zahlung c. Der Satz gilt nur für reelle Werte.
- **Geprüft:** Die Begründung „eine konvexe Menge“ stimmt auch reell nicht: Ein Auftrag hat entweder Wartekosten oder eine Frist (`order.py`: „At most one of waiting and deadline“), die Vereinigung ist nicht konvex. Sie ist aber sternförmig um die Null (jeder Typ lässt sich auf null skalieren). Das reicht für einen eigenen, kurzen Beweis ohne Green–Laffont und Holmström: Entlang des Strahls λ·v ist der Nutzen jeder effizienten, wahrhaftigen Regel bis auf den Nutzen des Nulltyps festgelegt (Umhüllungssatz), der Nulltyp hat nach der Teilnahmebedingung mindestens null, unter Pivot genau null. **Dieser Beweis ist hier nur skizziert, nicht ausgeführt und nicht in Lean.**
- **Geprüft:** `Fehlbetrag.lean` beweist nur „h ≤ W ⇒ h − o ≤ W − o“. „We show that no … rule has a smaller deficit“ in der Zusammenfassung übertreibt; theorie.md sagt selbst „Neu wäre … nicht der Satz“.
- **Abhilfe:** als Proposition mit Quelle führen, Typenraum reell und sternförmig nennen, den Strahl-Beweis ausschreiben, die ganzzahlige Fassung als ε-Aussage oder weglassen.

### B2. Theorem 3 (B3): Gleichung, wo nur eine Ungleichung gilt (mittel)

- **Geprüft:** `Boerse.lean` verlangt `wY (remove x) = others x + cb x`. Mit Plätzen rechnet die Börse die Zeiten durch Linksschieben (`exchange.left_shift`); nimmt man b heraus, werden die anderen früher fertig, der Überschuss ist **mindestens** so groß. Der Prosabeweis („its surplus is W* − v_b + c_b“) ist als Gleichung falsch, der Schluss bleibt richtig. Die Gegenprobe „= durch ≤ ersetzen“ prüft die falsche Richtung.
- **Abhilfe:** in Lean und im Text „≥“; Gegenprobe mit „≤“ muss weiter scheitern.

### B3. „Die Beweise sind in Lean geprüft“ verspricht zu viel (mittel)

- **Geprüft:** Die Lean-Sätze sind Einzeiler (`omega`); alles Inhaltliche steht als Hypothese (`hembed`, `hrestrict`, `hremove`, `hopt`), nichts verbindet sie mit `exchange.py`. Der Entwurf sagt das in 4.2, die Zusammenfassung nicht.
- **Geprüft:** `hopt` (der Löser findet ein Optimum) ist im Code schon zweimal verletzt gewesen (`_run_twice`: „The solver has called a clearing optimal that was not“). „Optimal“ heißt jetzt: zwei von drei Läufen desselben Lösers stimmen überein. Vollständiges Aufzählen gibt es nur für kleine Fälle. Für die 80 großen Runden gibt es nur einseitige Belege (kein Plan und kein Vergleichsverfahren liegt darüber). Eine Pivot-Zahlung auf einer nicht optimalen Räumung ist nicht wahrhaftig.
- **Geprüft:** Die Gitterprobe „unter Pivot gewinnt keine Meldung“ lief in Versuch 42 auf 10 von 80 Runden (`pivotGrid`); 5.4 liest sich wie alle.
- **Abhilfe:** die 80 Räumungen mit einem zweiten Löser (SCIP ist in `winner.py` angebunden) oder mit der dualen Schranke belegen (erledigt 10.12., Versuch 51: CBC aus den Paketen der Distribution, weil SCIP in der Umgebung nicht installiert ist; 675 Räumungen, alle gleich); Zusammenfassung: „the chain of inference is machine-checked“; 5.4 berichtigen.

### B4. Nutzen bei „bis zur Abnahme“ (mittel)

- **Gutachter, am Code plausibel:** Die Börse rechnet die Wartekosten bei der **erwarteten** Zeit (`exchange.stage_millis`). Wartekosten je angefangener Periode und Verspätungskosten sind Stufenfunktionen; erwartete Kosten sind nicht Kosten bei erwarteter Zeit. Theorem 1 und 2 gelten für diesen Ersatznutzen, die freiwillige Teilnahme nur in diesem Sinn. Die Hälfte der Aufträge der großen Runden ist betroffen.
- **Abhilfe:** im Modell ausdrücklich sagen; oder die großen Runden ohne „bis zur Abnahme“ als Hauptfall.

### B5. Preisfunktionen, bei denen mehr weniger kostet, und Scheinbieter (mittel)

- **Geprüft:** In 10 der 40 Runden mit Rabatt sinkt der Gesamtpreis an der Schwelle (Schwelle mal Nachlass größer als der Stückpreis). Beispiel 1 im Artikel ist so gebaut (ein Bericht 100, zwei zusammen 80). Ein Gutachter nennt das unrealistisch: Jeder Käufer würde eine Einheit mehr bestellen und wegwerfen.
- **Geprüft (von Hand):** Negative Zahlungen laden zu Scheinbietern ein. In Beispiel 1 zahlt ein Auftraggeber mit zwei Berichten 80; teilt er sich in zwei Namen, erhält er zusammen 40. Schutz gegen falsche Namen fehlt im Artikel, wo Identitäten von Agenten billig sind.
- **Abhilfe:** Beispiel mit monotoner Preisfunktion (Fixanteil je Sitzung, wie Versuch 31 gemessen); die 10 Runden getrennt ausweisen oder die Rabattregel auf den Fixanteil umstellen; ein Absatz zu falschen Namen in den Grenzen.

## C. Was die Versuche und Vergleiche trifft

### C1. Die Vergleichsverfahren sind zu schwach (schwer für Beitrag 4)

- **Geprüft:** Die Warteschlange bedient in zufälliger Reihenfolge Aufträge, die alle zur Zeit 0 da sind (`vergleich_gross.py`). Die Börse bekommt den gebündelten Stapel geschenkt.
- **Geprüft:** theorie.md nennt selbst das Prioritätsmenü den „ehrlichen Gegner“: Ein ausgehängtes Menü aus drei Klassen nimmt der Warteschlange 77,0 bis 88,1 % ihres Verlusts (Versuch 26, andere Runden). Im Artikel fehlt es.
- **Gutachter:** Im Optimum werden 590 von 886 Aufträgen erledigt, in der Warteschlange etwa 578; die 3,76 % Vorsprung stehen gegen einen Strohmann.
- **Abhilfe:** Prioritätsmenü auf den 80 Runden rechnen (keine Modellaufrufe; Entwurf nötig, wie ein Auftrag seine Klasse wählt); im Text: Vorsprung der Börse über das Menü, nicht über die Warteschlange. Ankommende Aufträge bleiben Grenze.

### C2. Der Fehlbetrag ist auf den eigenen Runden fast nichts (mittel, trifft 4.3 und 6.4)

- **Geprüft (`round43/listenpreis.json`):** Auf den 80 Runden fehlen unter Pivot zusammen 417 in 5 Runden, das sind 0,11 % des Überschusses; über alle Runden bleibt der Börse +9 021. Pivot zu Listenpreisen gibt 1 630 Überschuss auf, um 417 zu vermeiden. Eine Rücklage über Runden deckt den Fehlbetrag etwa 21-mal.
- **Folge:** „never runs a deficit for 0.44 %“ ist richtig, aber als Empfehlung schwach; der Vergleich „billiger als Zahlung des Gebots mit haiku“ ist der falsche. Ausgleich über Runden (Budget im Erwartungswert) fehlt als Möglichkeit.
- **Abhilfe:** Abschnitt umbauen: wann der Fehlbetrag groß ist (Versuch 32 mit der gemessenen Geraden: bis 19,1 %), wann er verschwindet; Rücklage als vierte Möglichkeit neben den drei Regeln.

### C3. Anbieterseite (mittel)

- **Argument:** „Optimum“ heißt überall „bezogen auf die ausgehängten Gebote“. Beispiel 2 zeigt, dass die eigene Regel (Anbieter erhalten ihr Gebot) keinen reinen Ruhepunkt haben muss; das widerspricht der Annahme „Gebote fest und wahr“ eher, als dass es sie begründet. „Need not settle“ heißt nur: kein reines Gleichgewicht auf einem Gitter aus 10 Preisen; gemischte gibt es.
- **Abhilfe:** jede Effizienzaussage in der Zusammenfassung mit „relative to posted supplier prices“; Beispiel 2 als Grenze, nicht als Begründung.

### C4. Statistik und Wiederholbarkeit (schwer in der Summe)

- **Geprüft:** ein Lauf je Fall auf den großen Runden; keine Intervalle im Entwurf (oben nachgeliefert, nur über Runden); in den kleinen Runden 222 Meldungen aus 74 Auftraggebern mal 3 Läufen; alle Auftraggeber einer Runde sind dasselbe Modell.
- **Geprüft:** Die Modelle werden über `claude -p … --tools ""` gerufen (`melden.sh`). Das ist ein Agentenprogramm mit eigenem, nicht gezeigtem Systemtext, nicht die nackte Schnittstelle. Das gehört in den Methodenteil und ist eine Schwäche der Wiederholbarkeit; die Gemini-Läufe über `agy` haben dieselbe.
- **Geprüft:** „one question and one answer“ (5.2) stimmt nicht durchweg: Ein opus-Aufruf in Versuch 41 lief über zwei Züge (README).
- **Geprüft:** „Herleiten oder Wiedererkennen“ wird aus einem Satz Begründung per Muster gelesen (`namen.py`).
- **Geprüft:** Die Rohantworten liegen **nur im Scratchpad dieses Containers** (Versuche 35, 37, 38, 41, 42; zusammen 177 MB, gepackt 6,0 MB; Suche nach Schlüsseln und persönlichen Angaben ohne Treffer). Der Container kann sie verlieren. Die Erklärung zur Verfügbarkeit der Daten hat dafür noch keinen Ort.
- **Berichtigung:** Die Aussage der Sitzung vom 8.12., die Rohantworten der Versuche 35 bis 38 lägen nicht im Container, war ungeprüft und falsch. Sie liegen dort; in jeder Antwort der Versuche 35, 37 und 38 steht ein Modell je Stufe (669, 444, 444 Antworten je Stufe), dieselben drei wie in 41 und 42.
- **Abhilfe:** Rohantworten sofort dauerhaft ablegen (Entscheidung des Nutzers, wo); zweiter und dritter Lauf auf einem Teil der Runden; Intervalle in jede Tabelle; ein Teil der Fälle über die nackte Schnittstelle zum Vergleich.

### C5. Kleinere Punkte

- **Geprüft:** Unter Zahlung des Gebots senkt eine höher gemeldete Wartezahl die eigene Zahlung (Zahlung = gemeldeter Wert minus gemeldete Wartekosten). Die Modelle nutzen das kaum (Wartekosten höher gemeldet in 12 bis 17 von 318 Aufträgen je Modell, Verspätungskosten in 5 bis 7 von 287 bis 289; meist senken sie beides). Als Eigenheit der Regel nennen.
- **Argument:** 7.2 („fast anreizgerecht ist eine schwache Garantie“) ruht auf opus in einer Einstellung, in der Abweichen nichts kostet (Überschuss 99,9 %); das ist Gleichgültigkeit, kein Schaden.
- **Argument:** Dass starke Modelle unter einer Zweitpreisregel wahr bieten und die Falle als Entwurf sind Vorarbeiten (Mehta; Zhu, Shah, Parkes). Die meisten Theoriequellen sind nur als Zusammenfassung gelesen, EC ist nicht durchsucht.
- **Argument:** Die Erklärung „the author … checked every statement and figure“ muss stimmen, bevor sie eingereicht wird; bisher hat die Sitzung geprüft, nicht der Autor.
- **Argument:** Fragen, Regeln und Auswertung stammen von einem Modell desselben Anbieters wie die drei Versuchsmodelle; die Gemini-Probe (Versuch 44) ist die erste Gegenprobe von außen.

## Nachtrag 9.12., abends: die Gemini-Serie (Versuch 44) zu A2 und A3

Die Serie von Harrysole kam nach der Durchsicht (auction `boerse` 10cc342, `agents/round44/serie.json`; Antwort in `GEMINI_O71_20261208.md`). `gemini-4-hydrogen-low`, das kleinste angebotene Gemini-Modell, auf denselben 1190 Fällen wie Versuch 42, ein Lauf je Fall.

- **Geprüft (aus den Zeilen nachgezählt):** unter Pivot 595 von 595 Meldungen die eigenen Aufträge, gemeinsam 100 %. Unter Zahlung des Gebots 7 von 595, im Mittel 35,8 % des wahren Werts, 441 Meldungen mit Gewinn, 33 Meldungen kosten allein Überschuss (zusammen 3 957), gemeinsam 364 702 von 367 915 (99,13 %).
- **Geprüft (Bootstrap wie oben, 80 Runden):** 99,13 % [98,49; 99,63]; minus Warteschlange +2,89 Punkte [1,84; 4,05]; minus opus −0,12 [−0,73; 0,43]. Unter der Warteschlange in 5 von 80 Runden (haiku 25 von 79, sonnet 16, opus 6). Dieselbe Rechnung gibt für Versuch 42 haiku −3,43 [−6,33; −1,03], sonnet +1,19 [0,02; 2,33], opus +3,01 [1,87; 4,24], also die Werte von oben bis auf 0,05 Punkte.
- **Folge für A2:** Das billigste Gemini-Modell verliert unter Zahlung des Gebots so wenig wie das teuerste Claude-Modell. „Unter Zahlung des Gebots fällt die Börse unter die Warteschlange“ gilt damit für eines von vier Modellen; als allgemeine Aussage ist es nicht zu halten. Der Verlust ordnet sich nicht nach der Preisklasse.
- **Geprüft:** Was haiku in den Zahlen von den anderen trennt, ist die Streuung der Meldungen in einer Runde (Standardabweichung des angegebenen Werts in Prozent des wahren, Mittel über Runden: haiku 68,3 Punkte, sonnet 22,0, opus 23,4, Gemini 23,5) und 198 wahre Meldungen, die unter dieser Regel nichts bringen. **Vermutung:** Kürzen alle ähnlich, bleibt die Reihenfolge der Aufträge erhalten und damit der Überschuss; die Streuung zerstört ihn. Probe: Runden, in denen jeder denselben Anteil seines Werts meldet (ohne Modellaufrufe zu rechnen), gegen Runden mit der gemessenen Streuung.
- **Folge für A3:** Unter Pivot sind es jetzt 2380 von 2380 Meldungen bei vier Modellen zweier Anbieter. Der Einwand „abschreiben oder verstehen“ bleibt; dass dasselbe Modell unter der anderen Regel in 588 von 595 Fällen nicht abschreibt, spricht gegen bloßes Abschreiben bei diesem Modell.
- **Für den Artikel:** Die Einnahme der Börse fällt unter Zahlung des Gebots auf 89 895 von 367 915. Der Überschuss bleibt fast ganz, er geht nur an die Auftraggeber.

## Nachtrag 9.12., spät: A1 gemessen (Versuch 45), die Vermutung zur Streuung geprüft (Versuch 46)

Der Nutzer hat beide Wege freigegeben („2 beides“). Einzelheiten und Proben im README von auction (`agents/README.md`, Versuche 45 und 46).

- **A1, geprüft:** Dieselben 595 Auftraggeber melden an eine Börse, die nur Listenpreise verlangt (eine höhere Meldung kostet nichts; öffentliche Decke). haiku meldet in 544 von 595 Fällen die eigenen Aufträge; sonnet und opus melden in 292 und 427 Fällen einen Wert über dem wahren, und zwar für Aufträge, die mehr wert sind als ihr Listenpreis (377 und 538 von 722 Aufträgen), und einen niedrigeren für die anderen (156 und 147 von 164). Gemeinsam 99,94 %, 97,56 % [96,27; 98,68] und 98,85 % [97,95; 99,48] des Optimums.
- **Folge für A1:** Der Satz gilt schwächer, als er im Entwurf stand. Ein Koordinator, der fragt und die Antwort nicht bepreist, bekommt von den zwei stärkeren Modellen überhöhte Angaben und verliert 2,44 und 1,15 % des Überschusses, das sind 64,9 und 30,6 % dessen, was die Börse über der Warteschlange gewinnt. Er fällt im Mittel nicht unter die Warteschlange. Das ist etwa so viel, wie Zahlung des Gebots mit denselben Modellen verliert (Unterschied +0,14 [−1,37; 1,56] und −0,39 [−1,32; 0,35] Punkte).
- **Die Vermutung zur Streuung (Nachtrag oben), geprüft und widerlegt:** Meldet jeder Auftraggeber denselben Anteil seines Werts, bleiben bei 3/10 nur 64,89 % des Überschusses (mit gleich gekürzten Zeitkosten 74,52 %). Die Modelle melden im Mittel 29,6 bis 35,8 % und verlieren 0,76 bis 2,58 %; sie kürzen also nicht um einen Anteil, sondern zum Preis hin (gemeldeter Wert im Median das 1,22- bis 1,57-fache der billigsten Listenkosten). Gemischte Runden kosten für sich wenig (96,06 % gegen 96,34 %).
- **B2, behoben:** Lean `hremove` ist jetzt eine Ungleichung; der Prosabeweis von Satz 3 sagt „mindestens“.
- **In den Entwürfen berichtigt:** Zusammenfassung, Beiträge, 7.1, 9; Satz 4 als Proposition für reelle Beträge mit dem Gegenbeispiel; 5.2 und 5.4; 6.3 mit Intervallen; 6.5 und 6.6 neu. Offen bleiben B3 (zweiter Löser), B4, B5, C1 (Prioritätsmenü), C3, wiederholte Läufe, Tabellen 1 und 2, Titel und Aufbau ([gegenpruefung-jaamas-geschichte.md](gegenpruefung-jaamas-geschichte.md)).

## D. Was hält

- Die Zählungen selbst: unter Pivot wahr (664 von 666; 1785 von 1785; Gemini-Probe 32 von 32), unter Zahlung des Gebots nicht. Die Regel ändert das Verhalten derselben Modelle auf denselben Fragen.
- „Unter Zahlung des Gebots mit haiku unter der Warteschlange“ hält über Runden (Intervall oben).
- Die Falle trennt die Modelle: sonnet und opus kürzen und gewinnen, haiku nicht. Offen ist nur die Deutung für haiku.
- Ein Modell plant mit wahren Werten fast wie der Löser (240 von 240 Plänen zulässig, auf zwei Wegen gemessen).
- B1 und B2 sind richtig (Lehrbuch); B3 ist im Schluss richtig.
- Die Beobachtung aus Versuch 44: Das starke Gemini-Modell will unter Zahlung des Gebots rechnen und unter Pivot nicht.

## E. Welcher Artikel sich halten ließe

Statt „Anreiz, nicht Rechnen“: **„Unter Pivot hängt das Ergebnis nicht vom Können des Agenten ab, unter Zahlung des Gebots schon.“** Ein Modell von vieren (haiku) zerstört unter der Erstpreisregel Überschuss bis unter eine Warteschlange; die drei anderen (sonnet, opus, das kleinste Gemini-Modell) kommen auf 97,42 bis 99,24 %, und das starke Gemini-Modell will dafür Werkzeuge (Versuch 44). Welches Modell es trifft, folgt nicht der Preisklasse (Nachtrag oben). Dazu passt alles, was gemessen ist. Die stärkere Aussage zum Planer braucht den Versuch aus A1.

## F. Reihenfolge der Abhilfen (Vorschlag)

1. **Sofort, ohne Kosten:** Rohantworten sichern (C4). Entscheidung des Nutzers nötig, wohin.
2. **Text, ohne Kosten:** Aussage umstellen (A2, A3, E); Zusammenfassung, 7.1, 9 von „cannot elicit“ befreien, bis A1 gemessen ist; B1 bis B5 und C2, C3, C5 im Text berichtigen; Intervalle in die Tabellen.
3. **Rechnung, ohne Modellaufrufe:** zweiter Löser auf den 80 Runden (B3); Lean „≥“ (B2); Prioritätsmenü auf den 80 Runden (C1); Beispiel und Rabatt monoton (B5).
4. **Mit Modellaufrufen (Rückfrage mit Betrag vorher):** „Planer fragt“ (A1, grob 27 USD); zweiter und dritter Lauf von Versuch 42 auf einem Teil der Runden; gemischte Runden; weitere Anbieter (Gemini läuft, OpenAI offen).

## Prüfvermerk

- Bootstrap, Einzelmeldungen, Wartekosten unter Zahlung des Gebots, Fehlbetragssummen, nicht monotone Preise, Modellnamen in den Rohantworten: von der Sitzung am 9.12. aus `round40/vergleich.json`, `round42/serie.json`, `round43/listenpreis.json`, `cases.json` und den Rohantworten im Scratchpad gerechnet; die Skripte stehen im Verlauf der Sitzung, nicht im Repository.
- Nicht nachgerechnet: die mit „Gutachter“ markierten Zahlen (457, 107, 71; 49 % in 5 Runden; 590 von 886, etwa 578; die Intervalle des Gutachters).
- Nicht ausgeführt: der Strahl-Beweis zu B1.
