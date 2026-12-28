---
type: review
title: "Vorlage an den unabhängigen Leser: Paper 1 nach der vierten Gliederung"
status: draft
updated: 2026-12-23
topic: O#71
---

# Vorlage an den unabhängigen Leser: Paper 1 nach der vierten Gliederung (23. Dezember)

Titel, Zusammenfassung und Hauptaussagen aus [gliederung-artikel-1-v4.md](gliederung-artikel-1-v4.md), vor jeder Änderung am Entwurf (L#40, L#58). Anlass: Nutzer 23.12.: „Ja, Entwurf nach der neuen Gliederung umbauen und die Probe ‚wählen statt melden‘ mit höchstens 0.50 USD starten“. Geschrieben mit Claude Code (Sprachmodell).

Aussagen 1 und 5 sind am 23.12. in auction nachgerechnet (`agents/warteschlange_gemeldet.py`, Rohdaten `v62.tgz`): dieselben Zahlen.

## Fragen an den Leser

1. Trägt Aussage 1 den Anfang des Artikels, obwohl Wartekosten und Fristen gezogen sind und die Runden knapp?
2. Sagt die Zusammenfassung irgendwo, die Warteschlange sei schlechter, statt „nicht als besser gezeigt“?
3. Ist klar, dass „meist die Dringlichkeit“ für 6 der acht gilt und nicht für alle?
4. Trägt die Folge der sieben Sätze, oder steht einer davon auf weniger, als er sagt?

## Die Geschichte in sieben Sätzen

1. Capacity is scarce, and what a market has to learn is urgency: without it, it is worth almost nothing.
2. Theory gives a payment rule under which the truth is a best answer.
3. Five models give it, eight often do not.
4. What they lose is mostly what the market was built to learn: the costs of time.
5. Neither a simpler payment rule nor a queue that uses the same figures repairs this for all of them.
6. Neither does a better question: explaining it, room to reason, a system text.
7. So the rule is not enough: whoever relies on an agent's statements has to check the agent, and a few questions with known answers told these models apart.

Die Hauptaussage, die der Nutzer gebilligt hat („Eine Regel, die Wahrheit belohnt, macht Agenten nicht von selbst ehrlich …“), bleibt; Satz 5 trägt ihren zweiten Teil.

## Title

Bleibt: *The Price of Asking: LLM Agents Under Three Payment Rules in a Compute Market*. „Price“ heißt dann: was falsche Antworten den Markt kosten, nicht der Abstand zur Warteschlange.

## Abstract (Entwurf für den Leser, höchstens 250 Wörter)

Agents built on language models compete for the capacity of a few strong models. A market can ration it well only
if it learns how urgent each request is: on our larger rounds, buyers who state true worths but no urgency leave it at
2.86 % of the best surplus. Some payment rules make the truth a best answer; one, the Clarke pivot, charges each buyer what
its presence costs the others. We gave thirteen models a buyer's true figures, explained this rule in words and asked what
they state. Five, called through their providers' tools, almost always stated the true figures. Eight, called through a
cloud API, did so in 20.7 to 68.9 % of valid answers on these rounds; for six, misstated costs of time alone
cost more surplus than misstated worths alone. Three repairs did not close the gap. At least one of two simpler
payment rules reached more surplus for 4 of the eight (3 with all 16 comparisons tested at once), but which depends on the
model. A queue whose buyers choose by the same stated figures was not shown to do better for any. Explaining the
question, room to reason and a short system text lifted none of the eight above 75.0 %. Model and way of calling vary
together, so what separates the five from the eight is open. A rule that makes the truth a best answer does not make an
agent give it: check the agent, not only the rule.

## Main statements

1. On the 80 large rounds the market reaches 2.86 % of the optimum when every buyer states its true worths and no cost of time; a queue whose buyers choose by the same figures reaches -6.96 %, against 96.24 % with the true figures. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden und 200 Ankunftsfolgen; gezählt mit den wahren Zahlen)]
2. Under the pivot rule the four models of the tools state the true figures in 595 of 595 answers each on the large rounds, the eight in 20.7 to 68.9 % of their valid answers; the fifth, gemini-neon-high, was asked on the small rounds only, 56 of 56. [Einheit: Antworten; Nenner: 595 je Modell der Werkzeuge, 1764 bis 1785 je Modell der acht; Art: Befund; Vergleich: ungleich (dieselben Käufer, aber ein Lauf gegen drei und verschiedene Wege des Aufrufs; der Text sagt, dass beides zusammenfällt)]
3. For six of the eight misstated costs of time alone cost more surplus than misstated worths alone, with the interval above zero (not nova-pro and gpt-oss-120b). [Einheit: Anteil; Nenner: 219 bis 240 Runden-Läufe je Modell; Art: Befund; Vergleich: gleich (dieselben Runden-Läufe, Tabelle C.5)]
4. At least one of the two simpler rules reaches more surplus than the pivot rule for 4 of the eight (qwen3-235b, gemma3-27b, mistral-large-3, glm-5), 3 with all 16 comparisons tested at once; list prices reach less for 3 others (kimi-k2.5, deepseek-v3.2, nova-pro). [Einheit: Anteil; Nenner: 69 bis 80 Runden je Vergleich; Art: Befund; Vergleich: gleich (dieselben Modelle und Runden, Tabelle 4b; beschlossen, als Tabelle 4 bekannt war)]
5. With the figures stated under the pivot rule in both, the market reaches 1.86 to 15.94 points more of the optimum than a queue whose buyers choose by them; the interval lies above zero for 4 of the eight (kimi-k2.5, nova-pro, mistral-large-3, gpt-oss-120b) and holds zero for the other 4 (glm-5, deepseek-v3.2, qwen3-235b, gemma3-27b), below zero for none. [Einheit: Anteil; Nenner: 80 Runden je Modell, 8 Modelle; Art: Rechnung; Vergleich: gleich (dieselben Meldungen, Runden-Läufe und Ankunftsfolgen; beschlossen, als Tabelle 4 und C.7 bekannt waren; nicht für 8 Vergleiche berichtigt)]
6. On the small rounds, with the costs of time explained, with room to reason, with a short system text, or with both of the last two, none of the eight states its own orders in more than 75.0 % of its valid answers. [Einheit: Antworten; Nenner: 164 bis 222 gültige Antworten je Modell und Arm, acht Modelle; Art: Befund; Vergleich: ungleich (die Arme liefen an verschiedenen Tagen; der Satz vergleicht nicht Arme, sondern nennt die Obergrenze)]
7. Under the pivot rule haiku, which keeps the given figures when the payment changes, and opus, which moves to the best ones, state the same: 220 and 222 of 222 answers. [Einheit: Antworten; Nenner: 222 je Modell; Art: Befund; Vergleich: gleich (dieselben Käufer, Läufe und Tag)]
8. Twenty buyers drawn from a model's answers under the pivot rule give the label of all its data in at least 99.6 % of 10000 draws, for each of eleven models; Qwen4-35B-A3B, just under the line, is not among them. [Einheit: Antworten; Nenner: 11 Modelle; Art: Befund; Vergleich: keiner]
9. The loss comes in with the figures an agent states, whichever of the four ways turns them into a decision. Andere Lesart: the agents lose urgency only when they have to write it down as a number, and would act on it if they chose a supplier themselves. Probe: nicht getrennt; der Versuch in [versuch-wahl-statt-meldung.md](versuch-wahl-statt-meldung.md) trennt es. Im Text: „read this way“. [Einheit: Anteil; Nenner: 8 Modelle; Art: Lesart; Vergleich: ungleich (Pivot, Gebot und Listenpreise sind mit ihren eigenen Meldungen gemessen, die Warteschlange mit denen unter der Pivot-Regel gerechnet)]

## Sections

| § | Inhalt | Aus dem Entwurf |
|---|---|---|
| 1 Introduction | Beginnt mit Aussage 1: was der Markt ohne Dringlichkeit wert ist. Dann die Frage, die fünf und die acht, die drei Reparaturen, die Folge für den, der sich auf Agenten verlässt | 1, umgebaut; Beiträge von 4 auf 3 |
| 2 Related work | unverändert | 2 |
| 3 Market and three prices | unverändert, dazu ein Satz mit Aussage 1 | 3 |
| 4 Controls, 5 Design | Reihenfolge: erst Design, dann Kontrollen; die Warteschlange mit gemeldeten Zahlen kommt zu „Measures“ | 5, 4 |
| 6.1 Who states the truth, and what it costs when they do not | Aussagen 2 und 3, große Runden zuerst; Abbildung 1 | 6.3 (Tabellen 4 und 5), Anfang von 6.1 |
| 6.2 Another rule | Aussage 4 | 6.3 (Tabelle 4b) |
| 6.3 Another way to use the same figures | Aussagen 5 und 9, ersetzt „Against a queue“; Versuch, falls er läuft | 6.3, neu |
| 6.4 Another question | Aussage 6 | 6.2 |
| 6.5 What a true statement rests on | Aussage 7, ohne beschriebene Zahlung, Verträge | 6.1, 6.4, 6.5 |
| 7 What a coordinator can rely on | beginnt mit der Prüfung (Aussage 8), dann Regel, dann Dringlichkeit | 7 |
| 8, 9 | 8 unverändert; 9 nach den sieben Sätzen | 8, 9 |

## Bericht des unabhängigen Lesers (23. Dezember) und was daraus wird

Gelesen: diese Vorlage, der Entwurf mit Anhang C, das Skript mit Ausgabe. Nicht gelesen: Anhänge A und B, der größte Teil des Zusatzmaterials, Quellen, Rohantworten. **Urteil: Die Reihenfolge der Geschichte hält; ihr erster und ihr sechster Satz sagen mehr als die Daten.** Der Umbau wartet deshalb auf den Nutzer; am Entwurf ist nichts geändert.

| Fund | nachgerechnet | Folge |
|---|---|---|
| Aussage 1: 2.86 % sind teils Zufall. Ohne Dringlichkeit sind viele Zeitpläne für die Räumung gleich gut, und sie nimmt irgendeinen | `ohne_dringlichkeit.py`: umgekehrte Reihenfolge der Käufer 10.72 %; Warteschlange mit einer angenommenen Dringlichkeit für alle 66.64 % (A = 3, aus dem Generator), 67.58 % (A = 4, das beste im Nachhinein) | Anfang neu: „about a third“ statt „almost nothing“; die 2.86 % stehen höchstens mit dieser Erklärung im Text |
| dazu, vom Leser gefunden: Der Markt mit den gemeldeten Zahlen gegen diese Warteschlange | dasselbe Skript: darüber bei 3 (kimi-k2.5, deepseek-v3.2, nova-pro), darunter bei gemma3-27b, bei 4 nicht getrennt; mit allen 8 Vergleichen zugleich ebenso | neue Aussage, trägt den Titel |
| Satz 6: „Neither does a better question“ wechselt das Maß | `frage_ueberschuss.py`: Raum zum Überlegen hebt den Überschuss bei 3 der acht und senkt ihn bei 2; der Systemtext hebt ihn bei 1 und senkt ihn bei 1 | Satz neu, beide Maße genannt |
| Aussage 9 widerspricht Aussage 4: Der Verlust hängt stark vom Weg ab | Tabelle 4: gemma3-27b 40.77 gegen 80.03 %, qwen3-235b 68.90 gegen 91.33 % | gestrichen |
| Aussage 5: die Warteschlange mit gemeldeten Zahlen ist eine Rechnung und keine Reparatur; mit allen 8 zugleich 3 statt 4 über null | noch nicht in einem Skript (Berichtigung für 8 Vergleiche) | bleibt in 6.3, als Rechnung benannt; nicht in der Zusammenfassung |
| Aussage 8: Die Prüfung sagt nicht, was die Fehler kosten | nova-pro: 958 von 1777 eigene Aufträge und 98.17 % | Satz ergänzt |
| Gliederung verliert Qwen4-35B-A3B, gemma3-27b auf zwei Wegen, die Warteschlange mit wahren Zahlen, Tabelle C.8 und Grenzen in 8 | – | bekommen einen Platz: 6.1, 6.4, 6.3, 6.2, 8 |

## Die Geschichte, zweite Fassung

1. Capacity is scarce, and what a market has to learn is urgency: assuming the same urgency for everybody loses about a third of what is possible.
2. Theory gives a payment rule under which the truth is a best answer.
3. Five models give it, eight often do not.
4. For six of the eight the misstated costs of time cost the most, and for five the market that asks is not shown to beat a queue that only assumes.
5. A simpler payment rule helps some of them and hurts others.
6. So does another question: it raises the surplus for some, lowers it for others, and makes none of them reliably truthful.
7. So the rule is not enough: check the agent, with questions whose true answer is known, and measure what its errors cost.

## Zusammenfassung, zweite Fassung

Agents built on language models compete for scarce model capacity. To ration it well, a market must learn how urgent each
request is: on our larger rounds, a queue that knows every worth but assumes the same urgency for all loses about a
third of the best surplus. Some payment rules make the truth a best answer; one, the Clarke pivot, charges each buyer
what its presence costs the others. We gave thirteen models a buyer's true figures, explained this rule in words and
asked what they state. Five, called through their providers' tools, almost always stated them. Eight, called through a
cloud API, did so in 20.7 to 68.9 % of valid answers there; for six, misstated costs of time alone cost more surplus
than misstated worths alone. No change we tried repaired all eight. In comparisons added later, the market was not shown
to do better than that queue for five of the eight; at least one of two simpler payment rules reached more surplus for 4
(3 with all 16 tested at once), but which depends on the model. On small rounds, explaining the costs of time, room to
reason and a system text left all eight at or below 75.0 % true answers, though surplus rose for some. Model and way
of calling vary together, so why the groups differ is open. A rule that makes the truth a best answer does not make an
agent give it: check the agent, not only the rule.

## Neue und geänderte Aussagen

- A1. A queue whose buyers choose by their true worths and one assumed cost of waiting, 3 for every started second, the same for all orders, reaches 66.64 % of the optimum on the 80 large rounds, against 96.24 % with the true costs of time; the best such assumption, picked after the fact, reaches 67.58 %. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden und 200 Ankunftsfolgen, gezählt mit den wahren Zahlen)]
- A2. The pivot market with the figures the models state reaches more than that queue for 3 of the eight (kimi-k2.5, deepseek-v3.2, nova-pro), less for gemma3-27b, and for the other 4 the interval holds zero; the same with all 8 comparisons tested at once. [Einheit: Anteil; Nenner: 80 Runden je Modell, 8 Modelle; Art: Rechnung; Vergleich: ungleich (Markt mit gemeldeten Werten und Zeitkosten gegen Warteschlange mit wahren Werten und einer angenommenen Dringlichkeit; der Text nennt beides, und dass der Vergleich nach den Ergebnissen beschlossen ist)]
- A3. On the small rounds, room to write out reasoning raises the surplus of the pivot market for 3 of the eight (kimi-k2.5, glm-5, deepseek-v3.2) and lowers it for 2 (nova-pro, mistral-large-3); asked on one day with the plain question it does so for 3 (kimi-k2.5, qwen3-235b, gemma3-27b) and the same 2; a short system text raises it for gemma3-27b and lowers it for mistral-large-3. [Einheit: Anteil; Nenner: 23 bis 30 Runden je Modell und Arm; Art: Rechnung; Vergleich: gleich (dieselben Runden, Regel und Modelle; der erste Teil an verschiedenen Tagen)]

Vom Leser nicht gelesen: die zweite Fassung der Geschichte und der Zusammenfassung und A1 bis A3. Sie gehen nach dem „ja“ des Nutzers an ihn, vor dem Umbau.

## Zweiter Bericht des Lesers (23. Dezember) und die dritte Fassung

Nutzer 23.12.: „Ja, Entwurf umbauen und die Serie mit höchstens 12 USD starten“. Der Leser hat danach die zweite Fassung, A1 bis A3 und die Skripte dazu gelesen. Sein Haupteinwand: Die Warteschlange „mit einer angenommenen Dringlichkeit für alle“ (66.64 %) enthält ihr vor, was dieser Markt immer weiß. Ein Agent meldet nur Beträge; ob ein Auftrag Wartekosten oder eine Frist hat, für welchen Zeitraum und bis wann, übernimmt der Markt aus dem Auftrag (`melden.stated_orders`). Gerecht ist der Vergleich mit Durchschnittsbeträgen an derselben Stelle.

Nachgerechnet mit eigenem Code (auction `914bc71`, `agents/mittlere_dringlichkeit.py`): dieselben Zahlen wie beim Leser. A1 und A2 tragen damit keinen Satz der Geschichte mehr; die Reihenfolge der Geschichte und der Aufbau, denen der Nutzer zugestimmt hat, bleiben.

- Satz 1 heißt jetzt: Capacity is scarce, and a market has to know worth and urgency; given who has a waiting cost or a deadline, true amounts add about 3 points over average ones on these rounds.
- Satz 4 heißt jetzt: For six of the eight, misstated costs of time cost more than misstated worths, and for six, average amounts would have served the market better than the stated ones.
- Satz 6 bekommt „on the small rounds“.
- Neu nach Satz 6: Letting the agents choose a supplier themselves was worse than asking for figures for six of the eight, and better for one (Versuch 70).

### Aussagen dazu

- A4. With the true worths and average amounts for the costs of time (16 for waiting, 200 for being late), the pivot market reaches 96.81 % of the optimum on the 80 large rounds and the queue 93.29 %; half and twice these amounts give 93.92 and 94.62 % in the market. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden, gezählt mit den wahren Zahlen)]
- A5. With the worths the models state, average amounts for the costs of time reach more than the stated ones for 6 of the eight, by 5.00 to 55.01 points, less for nova-pro, by 1.76, and for gpt-oss-120b the interval holds zero; with all 8 tested at once it stays so for the 6, and for nova-pro the interval holds zero. With half and with twice the averages it stays so for 5 of the 6, not for kimi-k2.5. [Einheit: Anteil; Nenner: 80 Runden je Modell, 219 bis 240 Runden-Läufe; Art: Rechnung; Vergleich: gleich (dieselben Runden-Läufe und gemeldeten Werte; nach den Ergebnissen beschlossen, der Text nennt es)]
- A6. A71 bis A75 in auction, `agents/README.md`, „Trial 70, the series“, tragen den Absatz „Choosing instead of stating“ und S6; 42528 Antworten, 8.0081 USD. [Einheit: Antworten; Nenner: 42528 Aufrufe; Art: Befund; Vergleich: keiner]

- A7. With average amounts in the clearing and in the pivot payment, a buyer that states its true worth can end below zero and do better with another statement: in round klein-1p-grosser-rabatt-9 the buyer kunde-2 ends at -628 with its true worth of 982 and at 0 when it states 1; with the true costs of time in the clearing it ends at 0 both times. [Einheit: Betrag; Nenner: 1 Käufer, das erste Beispiel in der Reihenfolge der Runden; Art: Rechnung; Vergleich: gleich (derselbe Käufer, beide Meldungen am Löser)]
- A8. A76 in auction, `agents/README.md`, trägt die Sätze dazu, wie die sechs wählen (Tabelle S9). [Einheit: Antworten; Nenner: 2630 bis 2658 Antworten je Modell; Art: Befund; Vergleich: keiner]

### Drittes und viertes Lesen

Der Leser hat den umgebauten Entwurf gelesen (Zusammenfassung, Einleitung, die geänderten Stellen in 3 und 4, die Anfänge von 6.1 bis 6.5, 6.3 mit Tabelle 5, 7, die geänderten Punkte in 8, 9 und S6). Sein Ergebnis: Die Geschichte trägt; sieben Punkte waren zu ändern, alle sind übernommen:

- Die Durchschnitte waren zu günstig dargestellt: Satz 1 (Proposition 1) deckt einen solchen Markt nicht (A7), und die Werte stammen aus einer Frage, die auch nach den Zeitkosten fragte.
- Zum schlechten Wählen stehen jetzt zwei Lesarten: kein Platz zum Rechnen, oder ein Hang, den Auftrag erledigt zu bekommen, und schnell (A8).
- Es sind nicht dieselben sechs Modelle: nova-pro steht beim Wählen an der Stelle von kimi-k2.5.
- „One average amount for all“ war falsch; es sind zwei Beträge, und man muss wissen, welcher Auftrag welche Art hat.
- Dazu Berichtigungen in 4 (Intervalle, Verweis auf 5, was nur Arm S sagt), 7, 8 und 9.

Beim vierten Lesen (nur die Unterschiede und Tabelle S9) kein falscher Satz, drei zu stark; berichtigt in seinem Wortlaut, die Zahlen zu deepseek-v3.2 aus `fehlwahl.py`.

Vom Leser nicht gelesen: Abschnitt 2, Tabelle 1, der unveränderte Teil zu den Verträgen, Anhänge A bis C außer den Überschriften von C, S1 bis S5, die Literaturliste, das Informationsblatt und die drei Berichtigungen nach dem vierten Lesen.

### Zusammenfassung, dritte Fassung

Agents built on language models compete for scarce model capacity. To ration it well, a market needs to know what each
request is worth and what waiting costs its owner. Under the Clarke pivot, which charges each buyer what its presence
costs the others, the truth is a best answer. We gave thirteen models a buyer's true figures, explained
the rule and asked what they state. Five, called through their providers' tools, almost always stated them.
Eight, called through a cloud API, did so in 20.7 to 68.9 % of valid answers on larger rounds; for six, misstated
costs of time cost more surplus than misstated worths. No change we tried repaired all eight. In
comparisons added later, at least one of two simpler payment rules reached more surplus for 4 (3 with all 16 tested at once), but which
depends on the model, and average amounts in place of the stated costs of time would have reached more for six.
Letting the agents choose a supplier was worse than asking for figures for 6 (not the same six) and better for one. On small
rounds, explaining the costs of time, room to reason and a system text left all eight at or below 75.0 % true answers, though surplus
rose for some. Model and way of calling vary together, so why the groups differ is open. A rule that makes the truth a
best answer does not make an agent give it: check the agent, not only the rule.

## Dritter Umbau am 23. Dezember: Versuche 71 und 72, gemischte Runden, freie Abweichungen

Nutzer 23.12.: „Ja, messen und danach alles in den Entwurf einarbeiten“ und „Ja, starte die Serie mit 2 Läufen“. Die beiden Absätze zu gemischten Runden (6.1) und zu Abweichungen, die nichts kosten (7), kommen von der Review-Sitzung.

### Aussagen zum dritten Umbau

- A9. A77 bis A81 und A88 bis A93 in auction, `agents/README.md`, tragen „Room to reason“, Tabelle 6 und „Choosing against stating, both with room“ in 6.3 und die Sätze dazu in Zusammenfassung, 1, 7, 8 und 9. [Einheit: Antworten; Nenner: 35440 Aufrufe; Art: Befund; Vergleich: keiner]
- A10. A82 bis A87 in auction tragen den Absatz zu Abweichungen, die nichts kosten, und den zu gemischten Runden. [Einheit: Antworten; Nenner: 7436 Abweichungen, 1785 Fälle je Regel; Art: Rechnung; Vergleich: keiner]
- A11. For each of the eight at least one of the four ways ends within 5 points of the queue with the true figures: choosing with room for 6 (at most 3.91 below, three runs), stating without room for nova-pro (2.56 below) and gemma3-27b (0.60 below). [Einheit: Anteil; Nenner: 80 Runden je Modell; Art: Befund; Vergleich: gleich (dieselben Runden und Ankunftsfolgen; der Weg ist nach den Ergebnissen ausgesucht, der Text sagt es)]
- A12. The bad choices without room come from the missing room. Andere Lesart: ein Hang, den Auftrag erledigt zu bekommen, den der Platz überwindet. Probe: nicht getrennt; es fehlt ein Arm mit Platz ohne die Aufforderung zum Nachdenken. Im Text: „the second reading is not excluded“. [Einheit: Antworten; Nenner: 21264 Aufrufe in Arm R, 6 Modelle; Art: Lesart; Vergleich: gleich (dieselben Fragen bis auf den Satz zur Antwort)]

### Fünftes und sechstes Lesen

Der Leser hat die Unterschiede des Artikels, das README ab Versuch 71, S6 und S7 und den Beleg zur Quelle gelesen. Nichts kippt die Geschichte; zehn Punkte, alle übernommen, einer geändert:

- „Within 4 points“ widersprach Tabelle 6 (mistral-large-3 4.32 in zwei Läufen, 3.91 in drei); jetzt 5 Punkte, die Schwelle der Vorhersagen.
- Es fehlte, dass jedes der acht mindestens einen Weg nahe an der Warteschlange hat (A11).
- 63.4 und 63.3 % hatten verschiedene Nenner; jetzt 63.4 und 63.1 % auf denselben Antworten, und der Satz, dass die Abweichungen zusammen nicht harmlos sind.
- Die Zusammenfassung hatte „though surplus rose for some“ verloren; es steht wieder da.
- „May still cost the round“ ist nicht übernommen, weil keine Rechnung es trägt; der Text sagt, dass es nicht gerechnet ist.

Beim sechsten Lesen (nur diese Stellen) ein Satz zu ändern und zwei zu bessern; alle drei übernommen. Vom Leser nicht gelesen: Anhang C mit den neuen Nummern der Tabellen, der unveränderte Teil von Entwurf und Zusatzmaterial, die Skripte und ihre Ausgaben, der Aufsatz von 2003 (nur die Zusammenfassung ist gelesen) und die drei Sätze in der letzten Fassung.

### Zusammenfassung, vierte Fassung

Language-model agents compete for scarce capacity. A market for it needs to know what each
request is worth and what waiting costs. Under the Clarke pivot, which charges each buyer what its presence
costs the others, the truth is a best answer. We gave thirteen models a buyer's true figures, explained
the rule and asked what they state. Five, called through their providers' tools, almost always stated them.
Eight, called through a cloud API, did so in 20.7 to 68.9 % of valid answers on larger rounds; for six, misstated
costs of time cost more surplus than misstated worths. No change we tried repaired all eight. In
comparisons added later, at least one of two simpler payment rules reached more surplus for 4 (3 with all 16 tested at once), but which
depends on the model, and average costs of time instead of the stated ones would have reached more for six.
In a queue, letting agents choose a supplier was worse than asking for figures for 6 (not the same six) and better for one; with room to reason
in both, better for 5 and worse for one. On small rounds, explaining time costs, room to reason and a system text left all
eight at or below 75.0 % true answers, though surplus rose for some. Model and way of calling vary together; why the groups differ is open. Making
truth a best answer does not make an agent give it: check the agent, not only the rule.

## Vierter Umbau am 23. Dezember: Versuch 69 und Bichler u. a.

Nutzer 23.12.: „Ja“ auf die Frage, die Harrysole-Serie auszuwerten und einzuarbeiten, den falschen Satz in 6.4 („the five never ran without reasoning“) zu berichtigen und den Satz zu Bichler u. a. in Abschnitt 2 aufzunehmen. Zusammenfassung, Einleitung, 7 und 9 bleiben unverändert; der Leser hat das geprüft und stimmt zu.

### Aussagen zum vierten Umbau

- A13. A94 bis A99 in auction, `agents/README.md`, „Trial 69“, tragen die Sätze in 6.1, 6.4, 6.5.1, 6.5.3 und 8 und S8. [Einheit: Antworten; Nenner: 3624 Aufrufe; Art: Befund; Vergleich: ungleich (mit den Texten: Konto der Organisation, frühere Tage; ohne: anderes Konto, 22. Dezember, Fassung 2.1.352)]
- A14. The shares of own orders stay within 10 points in 24 of 27 pairs because the texts matter little. Andere Lesart: bei 19 dieser Paare antwortet das Modell mit und ohne Texte fast immer gleich (mindestens 90 oder höchstens 10 %), und die gemischten Fragen verschieben sich. Probe: nicht getrennt; es fehlt ein Arm, der nur die Texte ändert, im selben Konto und am selben Tag. Im Text: „is not separated“. [Einheit: Anteil; Nenner: 27 Paare, 74 bis 222 Antworten je Zelle; Art: Lesart; Vergleich: ungleich (Konto und Tag mit den Texten; Konto, Tag und Fassung ohne)]

### Siebtes und achtes Lesen

Der Leser hat die Unterschiede von Artikel, Zusatz und Informationsblatt gelesen, A94 bis A99 mit den Tabellen, `ohne-nachdenken.md` und den Beleg zu Bichler u. a. Kein falscher Wert; acht Punkte, sieben übernommen, einer nicht:

- Der größte Unterschied fehlte in der Zählung: opus ohne beschriebene Zahlung (203 gegen 127), aus Versuch 63 B. Er steht jetzt dabei; in 8 heißt es 4 von 33 (der Leser schrieb 36; Tabelle S19 hat 33 Zeilen).
- Der Absatz zu opus ohne Nachdenken nennt jetzt, was gezählt ist (keine Tokens), dass es nach den Ergebnissen gezählt wurde und dass opus bei doppelter und halber Zahlung immer nachdachte.
- „Moves under both payments“ führte bei sonnet in die Irre; jetzt steht die Richtung dabei.
- Bichler u. a.: beide Seiten des Vergleichs mit beiden Merkmalen.
- Nicht übernommen: das Datum „22 and 23 December“. Beide Starts endeten am 22.12. (16:38 und 22:25, `verbrauch-serie.txt`); das README war falsch und ist berichtigt.

Beim achten Lesen (nur die geänderten Stellen) zwei Sätze zu ändern, beide übernommen: Die Wiederholung vom 18.12. hatte eine Vorhersage, nur die von B und C am 20.12. nicht; und „where little can change“ stimmte nicht, weil ein Anteil nahe 100 % weit fallen kann. Dazu zwei Ergänzungen in S8. Vom Leser nicht gelesen: die Rohantworten, `auswertung69.py`, der Aufsatz von Bichler u. a. (nur die Zusammenfassung ist gelesen), der unveränderte Teil des Artikels und diese letzten Änderungen.

### Wo die alten Abschnitte stehen

Alt → neu: 4 → 5, 5 → 4, 6.1 → 6.5.1, 6.2 → 6.4, 6.3 → 6.1 bis 6.3, 6.4 → 6.5.2, 6.5 → 6.5.3. Tabellen: 2 → 8, 3 → 6, 3b → 7, 4 → 2, 4b → 4, 5 → 3, 6 → 9; Tabelle 5 ist neu.

### Kennungen der Kürzungsprobe

- K-d7f689: Kopf der Datei, neu gefasst.
- K-544981: Kopf, neu gefasst; `d7df6a5` bleibt genannt.
- K-a9b009: Kopf, neu gefasst.
- K-8a70f6: Kopf, neu gefasst; die Vorlage bleibt im Verlauf.
- K-9e45a0: Kopf, neu gefasst.
- K-43983a: Kopf, neu gefasst.
- K-ecf539: Zusammenfassung: steht kürzer da („Under the Clarke pivot, … the truth is a best answer“).
- K-8b8c55: Zusammenfassung: dass ein Modell alle Käufer spielt, steht in 4, 6.2 und 8; aus Platz gestrichen.
- K-3ae19f: steht anders da („with seven of the eight it falls below that queue“).
- K-8c65e5: Beiträge, neu gegliedert; „small rounds only“ steht in Beitrag 2 und 8.
- K-43a536: Beiträge, neu gegliedert; steht in Beitrag 3.
- K-e38991: steht genauer da (6.4 und 6.5.3).
- K-ac79c4: Zwischentitel, heißt jetzt „Under the other rules“.
- K-a93cd0: nur die Nummer der Tabelle.
- K-677d42: Zählung: Tabelle 4, Tabelle 5, C.6 und S5: keine Änderung bringt alle acht an die Warteschlange mit wahren Zahlen.
- K-70e675: `intervalle.py` (strict), `mittlere_dringlichkeit.py`.
- K-0ea301: Tabellen 6 und 7, größter Wert 75.0.
- K-e241a1: Folgerung, kein Befund.
- K-023427: Folgerung aus dem Modell der Warteschlange, kein Befund.
- K-dfafcc: Aufzählung der Arme.
- K-9a77a1: Tabelle C.6: 4 von 4 darunter.
- K-86f5cc: Tabellen 6 und 7, größter Wert 75.0.
- K-67a96a: Tabellen 6 und 7: kleine Runden; die großen haben diese Arme nicht.
- K-15c6d2: Aufzählung der Arme.
- K-882573: `melden.stated_orders`: übernimmt Art, Zeitraum und Frist aus dem Auftrag.
- K-cce9d6: `mittlere_dringlichkeit.py`.
- K-9525ba: unverändert, nur der Verweis auf Abschnitt 5.
- K-d89499: unverändert, nur Nummer.
- K-8d7842: folgt aus der Rechnung (`own_gain` mit wahren Zahlen).
- K-235520: Beschreibung des Arms.
- K-76c177: `auswertung70.py`.
- K-9d4787: unverändert, nur Nummern.
- K-707ae0: unverändert, nur Umbruch.
- K-fdbae7: Wegweiser.
- K-0aefb4: unverändert, nur Nummern.
- K-a86448: unverändert, nur Nummern.
- K-aa367b: unverändert, nur Nummer.
- K-1f35a8: unverändert, nur Nummer.
- K-3fdb5c: `warteschlange_gemeldet.py`: 4 darüber, 4 mit Null, 0 darunter.
- K-cd0e75: `mittlere_dringlichkeit.py`, Zeile „8 at once“: 6 unter null, 0 darüber.
- K-8f19da: `auswertung70.py`, Spalte „for 8 at once“.
- K-b96623: `auswertung70.py`: 54.41 ist der kleinste der 8 Werte von S.
- K-694094: Lesart, so benannt (A75); Abschnitt 8 nennt die Zählung zum Reasoning.
- K-144535: `fehlwahl.py`.
- K-318f0b: `fehlwahl.py`.
- K-5ccea5: `auswertung70.py`: 8 von 8 unter null.
- K-657405: Beschreibung der beiden Versuche.
- K-28467f: `frage_ueberschuss.py`: 0 unter null.
- K-07b291: `frage_ueberschuss.py`.
- K-191c54: Tabellen 6 und 7.
- K-0c9667: unverändert, nur Nummer.
- K-1161c9: unverändert, nur Nummern.
- K-d7a169: Wegweiser.
- K-9221e0: unverändert, Satz geteilt.
- K-c9926d: unverändert, nur Nummer.
- K-a1e6e5: unverändert, Satz geteilt.
- K-bfab87: unverändert, nur Nummer.
- K-ac9629: `durchschnitt_beispiel.py`.
- K-f63245: unverändert, nur Nummer.
- K-249b39: unverändert, nur Nummer.
- K-8ea346: unverändert, nur Nummern.
- K-4d957a: unverändert, nur Nummer.
- K-41de26: unverändert, nur Nummer.
- K-05ef00: unverändert, nur Nummern.
- K-5b6854: `melden.stated_orders`.
- K-ba89e3: `ohne_dringlichkeit.py`.
- K-b06483: Beschreibung der Frage (S6).
- K-c80ded: Wortlaut beider Arme in S6.
- K-2b7c2c: Annahme des Modells (Abschnitt 3), kein Befund.
- K-b40d9e: unverändert, Satz geteilt.
- K-b83d95: Tabelle C.6: 4 von 4.
- K-741910: Folgerung, kein Befund.
- K-4685da: Verzeichnis der Anhänge.
- K-4dd2be, K-eac530, K-24e670: Hinweis am Kopf, erledigt.
- K-57de0a: gestrichen; mit Platz findet kimi-k2.5 jeden besten Weg, die Zählung ohne Platz steht in Tabelle S7.
- K-127a5d: gestrichen, der Arm ist gemessen (Versuch 71).
- K-81400e: gestrichen, jetzt gerechnet (6.1, S7).
- K-adcd22: `intervalle.py` (strict), `mittlere_dringlichkeit.py`.
- K-3d6b78: Tabellen 7 und 8, größter Wert 75.0.
- K-a2645a: Folgerung, kein Befund.
- K-9719dc: `auswertung71.py`: 7 über Arm C, gpt-oss-120b mit Null; 6 höchstens 3.91 unter der Warteschlange.
- K-058043: Wortlaut in S6; die Fragen der Arme C und S sind mit der Probe verglichen (89 je Arm gleich).
- K-2a3b8e: unverändert, nur Nummern.
- K-d46f1b: Bau der Versuche.
- K-101542: `gemischte_maerkte.py`, drei Intervalle mit Null.
- K-aabe03: `gemischte_maerkte.py`, 24 Paare aus Modell und Regel, keine Ausnahme gedruckt.
- K-e326c5: unverändert, nur Nummern.
- K-6b28c7: `auswertung70.py` und `auswertung72.py`: ohne Platz Zeile für 6 der 8, mit Platz für 1.
- K-4317cf: Lesart, so benannt (A12).
- K-971f9b: `fehlwahl.py`, Tabelle S9.
- K-aa7b91, K-9274a0: `auswertung71.py`, Tabelle S11 (gemma3-27b: „none“ in 33.4 %, den schnellsten Weg in 30.4 statt 78.5 %).
- K-2978e0: Beschreibung der Tabelle.
- K-5a77f3: `auswertung72.py`, Tabelle S14.
- K-07132c: `auswertung72.py`, Zeilen 1 bis 3: 3, 4, 1 von 8.
- K-ce55f5: A11; `auswertung72.py`, Tabelle S15.
- K-39f23c: Beschreibung der Fragen; Platz gab es im Markt nur in den Armen von 6.4.
- K-863518: unverändert, nur Nummern.
- K-f0ecef: unverändert, nur Nummern.
- K-b9e931: `fehler_kosten_gemeinsam.py`: 4714 von 7436 frei.
- K-480a8e: folgt aus der Regel; `fehler_kosten.py` prüft es an 7657.
- K-60a52f: Satz der Zusammenfassung in `quellen-belege.md`.
- K-fba835: Beschreibung der Auswahl.
- K-d503ab: Wortlaut der Arme in S6.
- K-beaf1c: Beschreibung der beiden Versuche.
- K-00058f: `auswertung72.py`, Tabelle S15 gegen S13.
- K-e35463: Verzeichnis der Anhänge.
- K-bca98b: umgeformt, weil der Absatz jetzt auch den Preiswettbewerb enthält.
- K-af1737: Satz der Zusammenfassung in `quellen-belege.md`.
- K-fea67d: Beschreibung der Arme; `verbrauch-serie.txt` nennt den Tag.
- K-d73dd2: `auswertung69.py`, Tabelle S19: unter der Pivot-Regel höchstens 4.05 Punkte (Verträge), mit gegebenen Zahlen 0.90.
- K-56f632, K-e62ce3: `auswertung69.py`, Tabelle S21: 115, 60 und alle mit eigenen Aufträgen, mit Nachdenken 107 von 107 und 63 von 63.
- K-116a32: `auswertung69.py`, Tabelle S21 nennt opus bei doppelter und halber Zahlung nicht, also keine Antwort ohne Nachdenken.
- K-ee4349, K-31ce4b: Bau der Versuche; S1.
- K-ebd530: `auswertung69.py`, Tabelle S19, 222 je Modell.
- K-8f60fe, K-968e8b: `auswertung69.py`, Tabellen S19 und S22; `saetze_artikel.py` prüft den Satz.
- K-b71ffe: `auswertung69.py`: „4 of 33 beyond 10 points“.
- K-a4780c: Beschreibung; Versuch 63 B hatte eine Vorhersage (`agents/README.md` in auction), die Wiederholung von B und C keine, Versuch 69 hatte eine Vorhersage (`CLAUDE_O71_20261222.md` auf dem Zweig von Harrysole).
- K-91c06c: Verzeichnis der Anhänge.

## Durchgang durch alle Sätze mit only, never, no, none, every, all oder always (23. Dezember, L#117)

Sieben Aussagen des Entwurfs waren falsch oder zu weit und sind berichtigt, darunter eine in der Einleitung („the arms on the eight ran on the small rounds only“). Die Liste mit der Antwort zu jedem Satz und die sieben Stellen stehen in `allaussagen-paper1.md`. Die geänderten Sätze gingen an den Leser; sein Bericht steht hier darunter.

- K-4ca545: ersetzt durch die Zahl der nachgeprüften Märkte (`nachpruefung.py`).
- K-7e2b46: „every check … was run once with the fault built in“ gestrichen, nicht gezählt; der Rest steht da.
- K-362313: ersetzt durch die Zählung aus `round67/zahlen_in_frage.py`.

### Fünfter Bericht des Lesers (23. Dezember, zu Fassung 097317a) und was daraus wurde

Vom Leser gelesen: die geänderten Sätze, der neue Absatz in S4, 15 Antworten aus `allaussagen-paper1.md`, dazu gezielte Suchen in Zusatz, Anhängen A bis C und Informationsblatt. Vom Leser nicht gelesen: die übrigen Antworten, der Entwurf im Ganzen, und die Sätze, die nach seinem Bericht entstanden (Abschnitt 4 „From 16 December on …“, Abschnitt 8 „The first trials of the models of the tools …“, die Tage in Abschnitt 8, der Satz im Informationsblatt); Tage und Informationsblatt folgen seinem Wortlaut.

- Tage in Abschnitt 8: Meine Berichtigung war für haiku, sonnet und opus falsch (8. und 9. Dezember). Ersetzt.
- Vorhersagen: Die Versuche vom 7. bis 9. Dezember hatten keine, der Entwurf sagte das Gegenteil. Selbst nachgesehen: In `agents/README.md` von auction steht „predict“ vor Aufrufen erst ab Versuch 61. Abschnitte 4 und 8 nennen die Versuche.
- S4: Die Rechnungen (Durchschnittsbeträge, einzelne Zahlen wahr, gemischte Runden) fehlten in der Liste der nicht nachgeprüften Märkte. Ergänzt; „the scripts of the series“ statt „the scripts“.
- „we tested the checks“ hieß immer noch alle: „checks of this kind“.
- Informationsblatt: „checked by a second routine“ ersetzt durch die Zahl der nachgeprüften Märkte.
- „such as a price or a part of another figure“ übernommen.
- Sechs Antworten in `allaussagen-paper1.md` brauchten eine Zählung oder eine andere Quelle; ersetzt. Für „seven of the eight report no reasoning“ gibt es jetzt `nachdenken_acht.py` (0 von 10461 je Modell, gpt-oss-120b 10459 von 10459).

- K-aa5dfd: ersetzt durch „From 16 December on …“.
- K-160de6: ersetzt durch die Tage je Arm (16. Dezember, zwei Tage später, je ein Tag).
- K-30d783: Informationsblatt, ersetzt durch die Zahl der nachgeprüften Märkte.

## Kürzung nach der Streichliste (23. Dezember, gegen Fassung 11ff9eb)

Nutzer: „Ja“ zur Streichliste, zur neuen Zusammenfassung und zum neuen Schluss der Review-Sitzung (`pruefung-entwurf-3.md`). Was im Zusatzmaterial fehlte, kam zuerst dorthin (S1 bis S8 ergänzt, S9 und S10 neu); `tools/zahlenprobe.py` findet in Entwurf und Zusatzmaterial keine Zahl, die vorher in keinem von beiden stand. Abweichungen vom Vorschlag: „not the same six“ in Zusammenfassung und Schluss, „on small rounds“ bei der Frage, „within 5 points“ statt „as close“, „three when all comparisons are tested at once“ im Schluss.

**Gestrichene Sätze** (`tools/kuerzungsprobe.py --alle` gegen `11ff9eb`):

- Wörtlich oder fast wörtlich im Zusatzmaterial (S1 bis S10), im Entwurf kürzer: K-cb57a5, K-fea67d, K-2e5420, K-a56d25, K-00afb3, K-176604, K-ccc9b3, K-d40419, K-0ff1bb, K-b20221, K-c559d9, K-ea7b3e, K-a401a7, K-f083e6, K-1e4d14, K-4317cf, K-971f9b, K-aa7b91, K-cee636, K-f9b2c4, K-88cbbf, K-876a3e, K-893343, K-606559, K-77082a, K-dd664e, K-37e276, K-719867, K-869209, K-7dd792, K-00ba11, K-4bf528, K-a56ddd, K-1161c9, K-308640, K-34cabb, K-6ffdf7, K-de72e2, K-1f67c1, K-85eda1, K-0fdffd, K-0eae7f, K-898820, K-630751, K-118dbc, K-085e33, K-e738c4, K-489500, K-1bbd17, K-8c6140, K-65ca33, K-6c98a7, K-ebd530, K-ce15ad, K-38bb18, K-d3da41, K-baffe5, K-cb8e9c, K-f0f18b, K-976258, K-eca9d5, K-b7cf72, K-8f60fe, K-88f5e3, K-53169d, K-3b236b, K-bbc01f, K-e4e5bb, K-3f4065, K-69bce9, K-afac27, K-eec080, K-6a2773, K-44c55b, K-42e5bc, K-8dfee0, K-820bd8, K-99bccb, K-d923c7, K-b9e931, K-07dcf3, K-1d4aea, K-92afb1, K-e64018, K-31ce4b, K-b64ec2, K-8ea346, K-4d957a, K-b82e2e, K-b71ffe, K-3bc8eb, K-6df7fb, K-764a89, K-52d0ba, K-d9f4b9, K-358593, K-fc2c20, K-ae6a80, K-9914a1, K-a8ce8b, K-3f09eb, K-166406, K-bae53c, K-89dc13, K-62bdcf, K-4f8ad3, K-7a2bf7, K-dcca17, K-ba89e3, K-b8176a, K-335cb7, K-d503ab, K-beaf1c, K-135624, K-9f21dd.
- Steht anders da: neue Zusammenfassung oder neuer Schluss nach dem Vorschlag der Review-Sitzung: K-bc33f1 („Under the Clarke pivot, which charges …“); K-34ec01 („In a queue, letting agents choose …“); K-903edc („Eight models called through an API …“); K-f0ba93 („With the true figures not given, …“); K-594d1c („Open are figures an agent has …“).
- Einleitung gekürzt; die Zahlen stehen in 6.3, 6.4 und 6.5.1: K-c87198 („three move to the new best …“); K-9a1b29 („Asking for urgency can add little …“); K-a5ddfd („Another way to use the agents …“); K-88bb7d („Served one after the other in …“); K-04387e („one, which reasons before it answers, …“); K-0dab7d („Stating with the same room rose …“); K-f5de12 („four arms show that the tool's …“).
- Verweis auf ein Skript, jetzt in der Liste in S4: K-e326c5 („Drawn by agents/abbildung1_neu.py in auction, which …“); K-663922 („agents/frage_ueberschuss.py). …“).
- Steht kürzer da; die Zählungen in S5: K-94ae3e („Under the pivot rule it states …“).
- Abschnitt 7 gekürzt; steht in 6.1, 6.3 und 6.5.1: K-51297d („The five models of the tools …“); K-afe503 („How the agents are used matters …“); K-b5f92b („For six of the eight, average …“); K-e5a4c4 („Whether the agent should state figures …“); K-e78b9f („A coordinator that lets agents choose …“); K-32f6a4 („Asked for figures one order at …“); K-b308c8 („For six of the eight, misstated …“).
- Schluss gekürzt; steht in 6.3 und 6.4: K-cc1755 („Asked for figures one order at …“); K-14eab2 („On the small rounds, explaining the …“).
- Nach dem Leserbericht gekürzt; steht in S6, S1 oder Tabelle S21: K-116a32 („What reasoning adds is not shown: …“).

**Neue Sätze mit only, never, no, none, every, all oder always**:

- Einführung oder Folgerung, keine Zählung: K-d866b8 („A market can share it well …“); K-1a45e1 („A rule that rewards the truth …“); K-673969 („We know this only after the …“); K-5f4e31 („Where capacity is scarce, a market …“); K-6090fa („We know which way suits which …“); K-c748b0 („Whoever lets such agents bid should …“).
- Proposition 1, mit den Voraussetzungen dort (feste Pläne der Anbieter, genaue Lösung): K-fa4362 („Under one payment rule, the Clarke …“); K-b1bbfa („the pivot rule then no longer …“).
- `tabellen_artikel.py` tab2 und tab4, `saetze_artikel.py`: 2380 von 2380 große Fälle, auf den kleinen Runden alle Antworten bis auf 2: K-586dcd („Five, called through their providers' tools, …“); K-4058e1 („The five models of the tools …“); K-aeedcf („Five models called through their providers' …“).
- `tabellen_artikel.py` tab4: 20.7 bis 68.9 %: K-6ab258 („Eight, called through a cloud API, …“); K-33a8b1 („Eight further models, called through a …“).
- Tabellen 4, 5, 6, 7 und S3a: für jede Änderung mindestens eins der acht ohne Gewinn. Regeln: 4 ohne eine bessere (`intervalle.py`); Durchschnittsbeträge: nova-pro niedriger (`tabelle_warteschlangen.py`); andere Frage: höchstens 75.0 % und je Arm mindestens eins mit weniger Überschuss oder ohne Unterschied (`frage_ueberschuss.py`): K-3dd829 („No single change repaired all eight, …“); K-bc79a7 („No single change repaired all eight, …“).
- `intervalle.py`, Tabelle 4 und C.3: K-229c6e („In a comparison added after these …“).
- `kontrollen_genau.py`: 95 von 222 und 45 von 55 unter dem Wert: K-ce9052 („Leaving the rule unstated is not …“).
- Quelle Hoshino u. a., Zusammenfassung und Zeilen zu TTC und EADA: K-31032c („But one strategy-proof mechanism does not …“).
- `intervalle.py` (queue), `tabelle_warteschlangen.py`, `round72/auswertung72.py`; je Lauf eine Reihenfolge: `wahl_oder_meldung.py`: K-55eab8 („Its value depends on the rounds …“).
- `nachlesen_tabelle.py`: 390 von 73198, größte Änderung 2.40: K-27e73a („An answer with a formula or …“); K-e6b5c3 („Reading the last whole object instead …“).
- Bau der Versuche: K-dd01f7 („Order, day, rule, offers and the …“); K-0c9667 („The eight on the small rounds …“); K-5e9e49 („The eight and Qwen4-35B-A3B were asked …“); K-40088d („No arm takes reasoning from the …“); K-8a4dca („In every arm but B, C …“); K-ce78e1 („In B, C and D it …“); K-40275d („The controls ran only on the …“); K-fdce26 („The intervals hold the runs of …“).
- `frage_ueberschuss.py`: K-d9f983 („For the others the interval holds …“).
- Tabellen 7 und S3a, `tabellen_artikel.py` tab3 und tab3b: höchstens 75.0 %: K-86baba („None of the eight exceeds 75.0 …“).
- `abstand_qwen4.py`, `vergleich_gemma.py`; als Lesart gekennzeichnet („read this way“): K-7e8488 („read this way, the way of …“).
- `vergleich67.py`: K-dac35e („Asked only to work the figures …“); K-9bb323 („Under the pivot rule, telling every …“); K-50c681 („kimi-k2.5 gives the true figures in …“); K-d5a158 („With only contracts to add up, …“).
- `nachdenken_acht.py`: 0 von 10461 je Modell, gpt-oss-120b 10459 von 10459: K-8b6dea („seven of the eight report no …“).
- `wiederholung.py`: 1107 von 1107; sonnet unter pay-as-bid 3.12 gegen 1.29 Punkte: K-afccb3 („Where 16 large rounds were asked …“).
- `agents/README.md` in auction, Vorhersagen ab Versuch 61; die Ausnahmen in S10: K-be88f3 („The first trials of the models …“); K-87d91c („From 16 December on, the predictions …“).
- Verzeichnis der Anhänge: K-0d1998 („- Supplementary material: the counts, probes, …“).
- Tabellen C.5, 7 und S3a: K-fff4d2 („By the count of true statements, …“); K-596d73 („none stopped. …“); K-ef4c53 („Under list prices all eight do …“).
- `vorab.md` in auction, `round68`: Rangkorrelation 0.28 bis 0.69 statt mindestens 0.8: K-c40b5f („the one for the other case, …“).
- Proposition 1 und `fehler_kosten_gemeinsam.py`: keine mit Gewinn: K-f69d5a („For the others the rule guarantees …“).
- `masse.py nachziehen`: mit 20 Käufern mindestens 99.6 % der Ziehungen: K-137166 („Whether it follows the rule can …“).
- `intervalle.py`, Tabelle 4 und C.3: K-b8f170 („In comparisons added after the results …“).
- `round69/auswertung69.py`, Tabelle S21: 115 von 115 und 60 von 60: K-50339a („opus at times reports none: without …“).
- Bau der Versuche; `round69/auswertung69.py`: K-0f53bb („From 16 December on, predictions were …“).
- `round71/auswertung71.py`, `fehlwahl.py`; Lesart gekennzeichnet („fits“): K-ef280b („One reading of why the six …“); K-ef46c5 („gemma3-27b still mostly has the order …“).
- `round72/auswertung72.py`, S6: K-4c933a („None of the outcomes we had …“).

### Sechster Bericht des Lesers (23. Dezember, zu Fassung aa22799) und was daraus wurde

Vom Leser ganz gelesen: der Entwurf von der Zusammenfassung bis zu den Anhangsverweisen, S1, S2, S3, S5, S6, S9 und S10. In Teilen: S4, S7, S8, Anhang C. Vom Leser nicht gelesen: Literaturliste, Anhänge A und B, die Kostentabelle in S4, die Tabellen von S7 und S8, das Informationsblatt, und die Fassung nach seinem Bericht. Die Sätze dort sind meist seine Vorschläge im Wortlaut; von mir umgestellt sind „Room to reason“ in 6.3, der Absatz zu opus in 6.4 und die Liste in S10.

Urteil: keine falsche Zahl in den neuen Sätzen; 18 Punkte, alle umgesetzt.

- Falsch war „no arm brings any of the eight above 75.0 %“ (6.4): Ohne Zeitkosten in der Frage erreichen deepseek-v3.2 77.9 und gemma3-27b 77.5 % (Tabelle S2). Der Satz meint jetzt die Arme der Tabellen 7 und S3a. Der Satz stand schon vor der Kürzung so da.
- Ins Leere ging der Verweis von Abschnitt 4 auf Ausnahmen „named in Section 8“; er nennt jetzt S10.
- Wieder eingesetzt, weil ihr Fehlen den Satz stärker machte: die andere mögliche Erklärung bei Qwen4 und gemma3-27b (6.4), was beim Versuch ohne Werkzeugtexte zugleich anders war (6.4), opus vor allem ohne die Texte (1, 9), die zweite gescheiterte Vorhersage (6.4), „comparisons added after the results“ (9), der Umfang der zweiten Lesart (4).
- „the rule limits what a departure can bring: … 63.4 %“ verband eine Garantie mit einer Zählung; getrennt (7).
- Drei von sieben Modellen unterschied der Text nach dem falschen Merkmal; jetzt nach der Häufigkeit, 15.1 bis 44.2 % (7).
- Der neue Punkt zum Platz im Markt (8) zählt jetzt nach Intervallen, 3 mehr und 2 weniger, statt 6 und 2 nach bloßen Punkten; abweichend vom Vorschlag der Review-Sitzung.
- „Decided after the results“ (8, S10) nennt jetzt auch die Zerlegung des Verlusts (Tabelle 3) und die Wahl des besten der vier Wege.
- S10, dritte Ausnahme: Für die großen Runden mit Qwen4-35B-A3B vom 21.12. steht in `agents/README.md` von auction keine Vorhersage; die Ausnahme heißt jetzt „the self-hosted runs other than the crossed arm“.
- Weiter gekürzt nach seinen Vorschlägen: 6.3, 6.4 (opus), 6.5.2. Nicht gekürzt: die Zahlen der kleinen Runden in 6.1, weil sie sonst nirgends stehen.

### Einschränkungen einzeln beantwortet (23. Dezember, L#122)

Die Kürzung hatte sie mit einer Zeile für 115 Kennungen beantwortet („im Zusatzmaterial“). Gezählt gegen die Fassung von heute sind es 84 Sätze mit einem einschränkenden Wort, die im Artikel keinen ähnlichen Satz haben; 77 trägt ein anderer Satz des Artikels, 7 braucht er nicht. Jeder zitierte Wortlaut ist gegen den Entwurf geprüft. Kein weiterer Satz war zu ergänzen: Was fehlte, hatte der Leser in seinem sechsten Bericht genannt.

- K-34ec01, K-88bb7d, K-a5ddfd: trägt: Zusammenfassung und Einleitung, „six of the eight did far worse“ und „not the same six“; das eine bessere Modell nennt 6.3.
- K-f5de12, K-14eab2: trägt: 6.4 zu jedem Arm und der letzte Absatz dort, „Each arm shows, in one direction only“; einzelne Modelle in beide Richtungen: „single models by a lot“.
- K-cb57a5, K-fea67d, K-2e5420: trägt: Abschnitt 4, „do not say which snapshot“ und „ran in another account, on other days“; 6.5.3, „asked once more in another account“.
- K-00afb3: trägt: Abschnitt 4, „Sampling settings were the defaults of each way, which we did not set“, mit Verweis auf S1 für die Werte.
- K-b20221: entbehrlich: Der Satz sagt, was sich bei anderer Leseweise nicht ändert; Abschnitt 4 nennt die Grenze von 2.40 Punkten und die eine Aussage, die schwächer wird.
- K-94ae3e, K-a401a7, K-1e4d14: trägt: 6.1, „in one run“, „more than any of the eight and less than the four models of the tools“ und „not separated from the queue“.
- K-4317cf, K-971f9b, K-aa7b91: trägt: 6.3, „One reading of why the six choose badly … another was“ und „so the second reading is not excluded“.
- K-f9b2c4, K-32f6a4, K-cc1755: trägt: 6.3, „Stating outside the market“, mit „the interval holds zero“ für gpt-oss-120b und „so why is open“.
- K-77082a, K-b71ffe, K-3bc8eb: trägt: 6.4, „The other 3 are sonnet under twice the payment and haiku“ und „so a difference is not shown to come from the texts“.
- K-116a32: trägt: 6.4, „what reasoning adds is not shown, because opus itself chooses when to reason“.
- K-719867, K-869209, K-7dd792: trägt: 6.4, „So a model can lack both“ und „whether it follows the rule or keeps the figures given is not separated“.
- K-00ba11, K-1161c9: trägt: 6.4, „without more surplus“, „unless it acts more strongly on Qwen4-35B-A3B“ und „On the large rounds the counts do not separate it“.
- K-308640, K-1bbd17: trägt: 6.4 und Tabelle S3a; der Wortlaut des Systemtexts steht in Anhang B.5, auf den der Satz verweist.
- K-34cabb: trägt: 6.4, „of its valid answers in any cell“; die Zählung mit ungültigen Antworten (78.8 %) braucht der Satz nicht, sie steht in S3.
- K-6ffdf7: entbehrlich: Der Artikel deutet die Zelle mit beidem nicht als Summe.
- K-de72e2, K-0fdffd, K-898820, K-630751, K-118dbc: trägt: 6.4, „The change we had predicted … did not come for the eight; the one for the other case … failed too (S3)“.
- K-085e33, K-489500: trägt: 6.4, „falls in each of the other cells“ und „Read this way, they do not carry it“.
- K-6c98a7: entbehrlich: Der Artikel vergleicht haiku, sonnet und opus ohne die Texte nur mit Tabelle 8; die Fälle, in denen die Zahlen nicht die beste Meldung sind, zählt er mit dem Text (6.5.1).
- K-38bb18: entbehrlich: Der Artikel zieht aus dem niedrigen Nachdenken bei opus nichts mehr; S1 sagt, dass daraus für die 127 von 222 nichts folgt.
- K-baffe5, K-cb8e9c, K-976258, K-eca9d5, K-88f5e3: trägt: 6.5.3, „in another account without the organisation's guidelines … each in one run“; der Vergleich der beiden Konten steht nur in S8 und S10.
- K-b7cf72, K-53169d: trägt: 6.5.3, „each in one run“, und 8, „with one run they contain none“.
- K-bbc01f, K-e4e5bb, K-3f4065, K-69bce9, K-eec080: trägt: 6.5.3, „adding alone does not explain its fall“ und „part of the fall may be arithmetic, and we do not read it as a choice“.
- K-6a2773, K-8dfee0: trägt: 6.5.3, „which differ in the goal, the heading and the lines of the orders at once“ und „on other days … we name no cause“.
- K-820bd8, K-99bccb, K-d923c7: trägt: 6.5.3 verweist für die beiden weiteren Vorhersagen auf S9; eine Aussage daraus macht der Artikel nicht.
- K-b9e931, K-1d4aea: trägt: 7, „the rule guarantees that no departure gains“ und „That does not make them harmless as a whole“.
- K-e5a4c4: trägt: 7, „Most of the eight need room to reason if they are to choose the supplier themselves“ und „We know this only after the fact“.
- K-b308c8: trägt: 6.1 und 7 mit Tabelle 3; die Zahl fünf ist seit heute vier (`zaehlweise.py`).
- K-92afb1: trägt: 7, der Satz zu früheren Arbeiten; Zahlen und Zitate in S10.
- K-31ce4b, K-b64ec2, K-8ea346: trägt: 8, „Model and way of calling are not separated“, und 6.4, „and no arm takes reasoning from the five“; dass Qwen4-35B-A3B quantisiert ist, sagt Tabelle 1.
- K-4d957a: trägt: 6.5.3, „asked once more in another account“, und S10.
- K-d9f4b9: trägt: 8, „Some arms that we compare ran on different days (supplementary material S10)“.
- K-358593, K-9914a1, K-3f09eb: trägt: 8, „they are not 222 independent observations“ und „with one run they contain none“.
- K-166406: entbehrlich: Der Artikel behauptet nirgends, dass die beiden Rechner denselben Text geben; S5 nennt die Probe.
- K-bae53c, K-89dc13: trägt: 8, „had no written predictions“ und „with four exceptions (supplementary material S10); commit times are set by our machines“.
- K-7a2bf7: trägt: 8, „Different agents in one round“.
- K-ba89e3, K-b8176a: trägt: 8, „We do not value urgency by leaving it out: many schedules are then equally good“.
- K-335cb7, K-beaf1c, K-135624: trägt: 8, „Choosing instead of stating“.
- K-d503ab, K-9f21dd: entbehrlich: Der Artikel deutet weder den Satz zur freien Meldung noch die Meldung von 0 als Ursache; S10 nennt beides.
- K-903edc: trägt: 9, „in only 20.7 to 68.9 %“; das vierzehnte Modell steht in 6.1 und 6.4 mit „in one run“.
- K-f0ba93: trägt: 9, „With only contracts to add up“, und 6.5.3 für die vier der acht.

## Zweites Lesen der geänderten Sätze (23. Dezember)

Derselbe unabhängige Leser, auf `62e6823`: die nach seinem Bericht geänderten Sätze, der neue Absatz zu Menschen unter der Pivot-Regel, die fünf berichtigten Zählungen und 32 Antworten in [allaussagen-paper1.md](allaussagen-paper1.md). Elf Punkte, alle eingearbeitet; seine Zahlen sind mit `agents/zaehlweise.py` (auction, `e125c50`) nachgerechnet und stimmen.

1. 6.1, „The finding does not rest on the names of the units“: auf den kleinen Runden trennt das Intervall nur gemma3-27b. Der Satz sagt es jetzt, mit Tabelle C.10; Einleitung, Abschnitt 7 und Schluss nennen für „six“ die großen Runden.
2. 6.3: Die Lesart „ein Programm rechnen lassen“ gilt mit Platz auf beiden Seiten nur für gemma3-27b, gegen Melden ohne Platz auch für nova-pro (-8.29).
3. Schluss: „at least one of two simpler payment rules“ statt „one of two“; bei qwen3-235b und gemma3-27b erreichen beide mehr. Die alte Wendung kam vom Leser.
4. Abschnitt 7 und S7: 63.4 % von 7436 der 7657 Abweichungen; der Nenner steht jetzt da.
5. 6.1: „zero is more than half“ nach Punkten für sechs, nach Intervallen für fünf (Tabelle C.11).
6. 6.4: gemma3-27b schließt null nur knapp ein (+9.0, 0.0 bis +17.6); steht im Satz.
7. 6.2: die Modelle einzeln, weil Listenpreise bei mistral-large-3 keinen Unterschied zeigen.
8. Zusammenfassung und Schluss: „Each change we tried helped some of the eight, but none repaired all“, weil der Doppelpunkt sonst hinter „helped some“ stand.
9. 6.4: „the two parts do not carry it“ statt „they“.
10. Schluss: „without its tool's text and the guidelines“.
11. Einleitung: „before most of the calls“, die Ausnahmen stehen in S10.

Zum Absatz über Menschen: „In two experiments“ statt „public-goods experiments“, weil Cason u. a. das nur für den ersten sagen; dazu ihr eigenes Ergebnis (90 von 180 Paaren, Arbeitspapier, S. 20). Der Leser schlug „about half of the choices“ vor; gezählt sind dort Paare, so steht es im Satz. Abschnitt 7 sagt jetzt, dass Abweichungen unter der Pivot-Regel bei Menschen bekannt sind.

Gelesen: beide Diffs, `allaussagen-paper1.md`, die Ausgabe von `zaehlweise.py`, die Tabellen C.2, C.5, S2, S10 und S11, Cason u. a. in Teilen. Nicht gelesen: rund 90 Antworten nur überflogen; die Volltexte von Li, Qi, Saijo und Bichler; Attiyeh u. a. und Kawagoe und Mori selbst. Nicht gelesen hat der Leser auch die Sätze, die aus diesen elf Punkten neu entstanden sind; sie folgen seinem Wortlaut bis auf Punkt 1, 5 und 7 (mit Verweisen auf die Tabellen) und den Satz zu den Paaren.

### Weggefallene Sätze dieser Runde

- K-c41cf6: entbehrlich: Die kleinen Runden tragen die Aussage nicht mehr; der Wert ohne gemma3-27b steht in Tabelle C.10 (11.21 und 9.50 %).
- K-47756e, K-f547c9 (Zusatz S1): `zaehlweise.py`, Tabelle S2. Umfang: acht Modelle, kleine Runden, Pivot-Regel. Zählweise: Intervall.
- K-b130fc (Zusatz S7): `fehler_kosten_gemeinsam.py`. Umfang: die acht, große Runden, Pivot-Regel; 7436 von 7657 abweichenden Antworten (A82, A83 im README von auction).

## Qwen4 ohne die Kosten der Zeit (24. Dezember)

Neu in 6.4, Tabelle 1, „Arms on the gap“, S1 und Tabelle S4: Versuch 63 A mit Qwen4-35B-A3B auf dem Rechner des Autors (auction `2e904d4`, gelesen in `ea8d446`, Aussagen A110 und A111). Verglichen sind die gewahrten Werte in beiden Armen; die Tabelle der Harrysole-Sitzung verglich eigene Aufträge mit eigenen Aufträgen (+2.2 Punkte), also drei Felder mit einem.

- K-3e0f0f (Zusatz S1): `LLAMA_O71_20261217.md` auf dem Zweig der Harrysole-Sitzung. Umfang: diese Serie; Vorhersagen stehen dort erst ab Nachtrag 4.
- K-76b8f1 (Zusatz S1): `qwen4_ohne_zeit.py`. Umfang: ein Modell, drei Texte, 30 kleine Runden, je drei Läufe. Zählweise: Intervall; alle drei schließen null ein.

### Drittes Lesen der neuen Sätze (24. Dezember, zu Fassung cc4a188) und was daraus wurde

Derselbe Leser; gelesen: alle Änderungen an Entwurf und Zusatz seit `62e6823`, die Tabellen C.10 und C.11, `qwen4_ohne_zeit.py` und der letzte Abschnitt im README von auction. Nicht gelesen: die Rohantworten der neuen Serie, der Rest von `allaussagen-paper1.md`, dieser Bericht und das Informationsblatt. Alle Punkte sind eingearbeitet:

1. „Each change we tried helped some of the eight“ (sein eigener Vorschlag) war falsch: Dieselben Zahlen in der Warteschlange und die Zeitkosten aus der Frage zu nehmen, helfen gezeigt keinem. Jetzt „Several changes helped some of the eight“.
2. Cason u. a.: Die Teilnehmer sahen nur Auszahlungstabellen, die Regel wurde ihnen nicht erklärt (nachgelesen); der Satz sagt es jetzt.
3. 6.1: offen sind die fünf anderen der sechs, bei denen die großen Runden den Befund zeigen, nicht sieben.
4. 6.4 und S1: Qwen4 weicht mit Zeitkosten nur in 16 von 221 Antworten von den Werten ab; der Versuch konnte also wenig zeigen. Steht jetzt dabei.
5. S10 nennt die Serie bei den Ausnahmen ohne Vorhersage; Tabelle 1, „Arms on the gap“ und die Liste der Anhänge sind genauer.

Seinem Wortlaut folgen die neuen Sätze bis auf Punkt 3 („for which the large rounds show it“ ergänzt); ein viertes Lesen gab es nicht.

- K-408184 (Zusatz S1): `qwen4_ohne_zeit.py`, 221 weniger 205. Umfang: Qwen4-35B-A3B, kleine Runden, Pivot-Regel.
- K-fba17f (Zusatz S10): README von auction ab „Trial 61“. Umfang: alle Arme seit dem 16.12.; die vier Ausnahmen wie bisher, die neue Serie gehört zu „self-hosted runs“.

## Wer den Überschuss behält (24. Dezember)

Neu in 6.2, Figure 3, S11 und Tabelle S24, angeregt von der Review-Sitzung (`ANFRAGE_ABBILDUNG_GELDFLUSS.md`), auf das „Ja“ des Nutzers. Rechnung und Aussagen A1 bis A4: `geldfluss/README.md`. Gegenproben: ein geänderter Wert in Tabelle 4 und eine geänderte Zeile in `runden.jsonl` brechen `zeichnen.py` mit der erwarteten Meldung ab.

- K-bc981f (Zusatz S11): `geldfluss/rechnen.py`. Umfang: 6397 Runden-Läufe, 12 Modelle, drei Regeln, große Runden.
- K-2004f1 (Zusatz S11): `rechnen.py` und `zeichnen.py` brechen bei einer Abweichung ab. Umfang: jede Zeile von `runden.jsonl`; 24 Unterschiede der Tabelle 4.
- K-ce3426 (Zusatz S11): `zeichnen.py`. Umfang: Beschriftung der Tabelle S24, je Modell die Runden-Läufe mit lauter gültigen Antworten.
- K-e71b67 (Zusatz S11): Nachrechnung an den Rohantworten der Versuche 42 und 62. Umfang: 51 von 51 Runden-Läufen unter pay-as-bid, in denen alle Käufer die wahren Zahlen melden.

### Viertes Lesen (24. Dezember, zum Arbeitsstand mit 6.2, Figure 1 und 3, S11) und was daraus wurde

Derselbe Leser; gelesen: die neuen Stellen in Entwurf und Zusatz, `geldfluss/` ganz, dazu Zusammenfassung, Abschnitte 3, 6.2, 7 und 9. Nicht gelesen: die Abrechnung aus den Rohantworten, die Zahl 150 von 14192, die 51 Runden-Läufe mit wahren Meldungen und die Abbildungen als Bild. Er hat alle Zählungen des Absatzes auf eigenem Weg aus `runden.jsonl` nachgerechnet, alle gleich; auf den 1780 Runden-Läufen, die unter beiden Regeln gültig sind, enden die Käufer in 1290 gegen 140 unter null.

1. Listenpreise fehlten im Absatz; der Eindruck war, jede einfachere Regel schade den Käufern. Ergänzt: 135 von 1771 unter null, und bei qwen3-235b und gemma3-27b behalten die Käufer dort in 52 und 56 von 80 Runden mehr (A5).
2. Abschnitte 7 und 9 sagen jetzt, dass der Mehrwert unter pay-as-bid nicht bei den Käufern ankommt.
3. Der Absatz erklärt, warum opus' Käufer unter pay-as-bid etwas behalten (es meldet weniger als wahr) und warum auch unter der Pivot-Regel Verluste vorkommen; die Spanne je Modell steht dabei (A6).
4. S11 sagt, warum Text (Summe) und Tabelle (Median) für opus verschiedene Zahlen nennen; der Kopf der Tabelle nennt die verglichene Regel.
5. Figure 1 sagt, dass die Zahlungen nicht gezeigt sind; Figure 3 nennt die 5 Runden mit Fehlbetrag.

Die Sätze folgen seinem Wortlaut bis auf zwei: warum unter der Pivot-Regel Verluste vorkommen, und der Schluss, dort geteilt. Ein fünftes Lesen gab es nicht.

## Wo der Verlust durch Zeit entsteht (24. Dezember)

Neu: ein Satz in 6.1, S12 mit Figure S1 und Tabelle S25, angeregt von der Review-Sitzung (`ANFRAGE_ABBILDUNG_HERKUNFT.md`), auf das „Ja“ des Nutzers im Zusatz statt im Artikel und mit allen 3 Läufen. Rechnung und Aussagen A7 bis A9: `geldfluss/README.md`.

- K-402ea9 (Zusatz S12): `geldfluss/zeichnen_herkunft.py`. Umfang: Beschriftung; die acht, 1846 Runden-Läufe, Pivot-Regel.
- K-31b3a8 (Zusatz S12): Tabelle S25, linke Zahlen: mit wahren Meldungen bleiben 34.3, 7.9 und 4.8 % unerledigt. Umfang: Pivot-Regel, 80 große Runden, wahre Meldungen erreichen das Optimum.
- K-5d35ae (Zusatz S12): Tabelle S25. Umfang: die acht, Aufträge mit Wartekosten. Zählweise: Intervall über null.
- K-b9522e (Zusatz S12): `zeichnen_herkunft.py`. Umfang: Runden-Läufe der acht unter der Pivot-Regel. Zählweise: Zeitkosten der erledigten Aufträge mit Wartekosten größer als ihr Wert.
- K-c3ed5e (Zusatz S12): `zeichnen_herkunft.py` bricht sonst ab. Umfang: acht Zeilen und die Zeile „all“ der Tabelle 3.

### Fünftes Lesen (24. Dezember, Arbeitsstand mit S12) und was daraus wurde

Derselbe Leser; gelesen: der Satz in 6.1, der Absatz in 6.2, die Halbsätze in 7 und 9, S11 und S12, `zeichnen_herkunft.py`, A5 bis A9. Nicht gelesen: `gruppen.py`, die Abrechnung aus den Rohantworten, die Intervalle der Tabelle S25 außer einem und die Bilder. Alle nachgerechneten Zahlen gleich.

1. 6.2, Listenpreise: Der Satz aus dem vierten Lesen nannte zwei Modelle und ließ gpt-oss-120b (57 von 80) aus. Jetzt stehen alle drei und die Grenze der anderen fünf da.
2. 6.1: „mostly“ war von den Zahlen nicht belegt; der Satz nennt nur noch die Anteile und dass gpt-oss-120b nichts zeigt.
3. S12 sagt, dass es die Zerlegung von Tabelle 3 nicht aufteilt, sondern anders rechnet (beide Angaben wie gemeldet, in % des Werts).
4. S12: gpt-oss-120b mit allen drei Arten, die 283 mit ihrer Spanne je Modell; 6.2: gemeldete Zeitkosten abgezogen.

Die Sätze folgen seinem Wortlaut; ein sechstes Lesen gab es nicht.

## Abbildung der drei Regeln (24. Dezember)

Neu in Abschnitt 3: Figure 1 (`abbildung-regeln.py`, Beispiel mit 3 Käufern und 2 Plätzen) mit Bildunterschrift und einem Satz; die früheren Figures 1 bis 3 sind jetzt 2 bis 4. In der Unterschrift von Figure 2 heißt es „stating less than the true worth can pay off“ statt „a lower statement can pay“. Anlass: `ANFRAGE_ABBILDUNG_REGELN.md`, „Ja“ des Nutzers im Chat.

- Zahlungen mit eigenen Formeln nachgerechnet (wahre Meldungen, A meldet 60, C meldet 90): gleich. Eine falsche Zahlung im Skript bricht es ab, mit diesem Grund.
- „much smaller share“: Im Beispiel behält die Börse unter der Pivot-Regel 80 von 230 Wert (34.8 %), in den großen Runden mit opus 1.4 % (`geldfluss/zeichnen.py`).
- Die drei neuen Texte hat der unabhängige Leser nicht gelesen.

## Abbildung 3 größer beschriftet (24. Dezember)

`abbildung-1-paper1.svg` neu gezeichnet (`agents/abbildung1_neu.py` in auction): Schrift 17 statt 11 bei Breite 980. Punkte und Intervalle sind gleich (JSON verglichen); im Browser geprüft berührt kein Name eine Marke. Die Bildunterschrift bleibt; „10 arms“ und „4 arms“ im Bild erklärt sie.

### Sechstes Lesen (24. Dezember, ase main 18d9b15) und was daraus wurde

Derselbe Leser; gelesen: Abschnitt 3 ganz, die Unterschriften von Figure 1 bis 4, die Bilder 1 und 3, die neuen Sätze in 6.1 und 6.2, S12, in S4 die Skripte der Abbildungen. Nicht gelesen: das PDF, die Bilder 2, 4 und S1, die Intervalle in Figure 3, Anhang A und der übrige Entwurf. Alle nachgerechneten Zahlen gleich, kein Verweis auf eine falsche Abbildung.

1. Figure 1, Unterschrift: sagt jetzt, dass C mit 90 statt B bedient wird, was die Börse tut, woraus die 50 bestehen, dass nur der Schluss zur Pivot-Regel allgemein gilt und wie viel die Börse in den großen Runden behält (1.4 %).
2. Figure 1, Wörter im Bild („Overstating pays off“ sagt mehr als das Beispiel): nicht geändert, sondern dem Nutzer als Vorschlag vorgelegt, weil das Bild mit dem Nutzer abgestimmt ist.
3. Figure 3 (a): „qwen3-235b“ stand neben dem Punkt von glm-5; drei Namen haben jetzt eine Linie zu ihrem Intervall (auction 7fdb001). Der Fehler entstand beim Neuzeichnen am selben Tag.
4. 6.2: Nenner der Zählung unter Listenpreisen (nova-pro 4 von 69); „less the costs of time it states“ statt „included“. S12: „the whole interval is above zero“.
5. `abbildung-regeln.py` zählte die drei wahren Meldungen unter „450 other statements“ mit; es druckt jetzt „450 statements“.

- K-87bc1e: steht anders da (Unterschrift von Figure 1, Punkt 1).

Ein siebtes Lesen der geänderten Sätze gab es nicht.

Nachtrag zu Punkt 2 des sechsten Lesens: Der Nutzer hat die neue Fassung am 24.12. angenommen; das Bild hat jetzt „can pay off“, „Neither ever pays off“ und die Zeile über den grauen Kästen.

## Abbildungen 1 bis 4 neu gezeichnet, Abbildung 5 neu (24. Dezember)

Anlass: `ANFRAGE_ABBILDUNGEN_1_BIS_5.md` (Review-Sitzung, 42b0ac6), „Ja“ des Nutzers im Chat dieser Sitzung. Vor dem Einsetzen geprüft: Die fünf Skripte laufen durch; der Überschuss der Runde von Figure 2 steht so in `round62/serie-small.json.gz` (1084 von 1295 in allen 3 Läufen); die Anteile von Figure 4 stehen so in unserer Tabelle der Summen; die Anteile und Zählungen von Figure 5 sind aus den Zeilen je Runde mit eigenen Zeilen Code nachgerechnet, gleich.

Abweichungen vom vorgeschlagenen Wortlaut: Figure 1 verweist für die 1.4 % auf Figure S1; der Absatz zu Figure 5 nennt „by the points“, gpt-oss-120b und dass Bild und Grenze von 5 Punkten nach den Ergebnissen gewählt sind; die Unterschrift sagt, dass (a) und (b) Markt und Warteschlange nicht vergleichen.

- K-c796a8: gestrichen, Figure 2 zeigt jetzt eine Runde von qwen3-235b; die 222 von 222 von opus stehen in Tabelle 8.
- K-168ebe: gestrichen, Figure 4 zeigt jetzt mistral-large-3; die Zahlen von opus stehen im Absatz davor und in Tabelle S24.
- K-0fed82 (Zusatz S11): `geldfluss/zeichnen.py` bricht sonst ab. Umfang: mistral-large-3, 239, 240 und 238 Runden-Läufe.

### Siebtes Lesen (24. Dezember, Arbeitsstand 521fdcb) und was daraus wurde

Derselbe Leser; gelesen: Unterschriften und Bilder 1 bis 5, der Absatz in 6.2, 6.3 bis „Stating outside the market“, der Eintrag in 8, die geänderten Stellen in S4, S10 und S11, `reparaturen/`, `abbildung-ablauf-pruefen.py`. Nicht gelesen: `reparaturen/rechnen.py`, die übrigen Intervalle in Figure 3 und 5, das PDF und der übrige Entwurf. Alle nachgerechneten Zahlen gleich, kein falscher Verweis.

1. Figure 2, Unterschrift: Rot heißt „Meldung weicht ab“; neu ist, woraus die 211 verlorenen Punkte des Überschusses bestehen und dass Käufer 3 denselben Plan hat. `abbildung-ablauf-pruefen.py` rechnet diesen Satz und bricht ab, wenn er nicht so im Entwurf steht (Gegenprobe rot mit diesem Grund).
2. 6.3, Absatz zu Figure 5: nennt die Modelle außerhalb der 6, damit sie nicht mit den anderen 6 davor verwechselt werden.
3. Grenze von 5 Punkten: in 6.3, 8 und S10 als nach den Ergebnissen gewählt gekennzeichnet, ebenso die Runde von Figure 2.
4. Figure 5, Unterschrift: erklärt die Arten, nennt die mittleren Beträge und Tabelle 2 und sagt, dass die Tabellen nur einige Unterschiede geben.
5. Figure 3: Hilfslinien schräg, sodass keine das senkrechte Intervall verdeckt; Figure 4: „round-runs“ im Bild.

Ein achtes Lesen der geänderten Sätze gab es nicht.

## Alle 80 großen Runden ohne die beiden Texte, und der Preis 20 in Figure 1 (24. Dezember)

Anlass: „Ja, übernimm beides“ des Nutzers im Chat dieser Sitzung; `CLAUDE_O71_20261224.md` und die zweite Anfrage in `ANFRAGE_ABBILDUNG_REGELN.md`. Alle Zahlen aus `agents/round69/auswertung_rest.py` (auction); Figure 1 mit dem Skript neu erzeugt, gleich dem vorgelegten Bild.

- K-2714f6: gestrichen, die Werte der 16 Runden stehen in Tabelle S20; im Entwurf steht jetzt der Wert über alle 80 Runden.
- K-8c5a76: Tabelle S26. Umfang: haiku, 595 Käufer, ein Lauf.
- K-d78d1f: Tabelle S21 und `auswertung_rest.py` (41 von 41). Umfang: opus, 222, 123 und 472 Antworten.
- K-ce9ba5: Liste der Teile. Umfang: keine Aussage über Ergebnisse.
- K-e03a7a (Zusatz S13): `round63/harrysole/melden-gross.json.gz`, 123 Käufer. Umfang: 16 von 80 Runden. Zählweise: Käufer, nicht Antworten.
- K-a63d7d (Zusatz S13): `auswertung_rest.py packen` hält sonst an. Umfang: 80 Runden je Modell und Regel.
- K-9717f7 und K-0a57e5 (Zusatz S13): Tabellenköpfe. Umfang: 595 Käufer, 80 Runden.
- K-53540e (Zusatz S13): `auswertung_rest.py`, `flaeche`. Umfang: 79 oder 80 Runden.
- K-389f1a (Zusatz S13): vom Skript gedruckt, 1 von 9. Umfang: 9 Paare; bei den anderen 8 schließt das Intervall null ein.
- K-9878b7 (Zusatz S13): Grenze, keine Zählung. Umfang: Tag, Fassung, Konto oder Ort.
- K-e0f74f (Zusatz S10): Tabelle S26, „all 80 rounds“. Umfang: 9 Paare aus Modell und Regel; beide haiku (-21.72 und -13.11).
- K-47256f und K-958a30 (Zusatz S13): vom Skript gedruckt, je Modell und Teil. Umfang: 4909 gültige Antworten.
- K-96846b und K-3082e0 (Zusatz S13): Vorhersagen in `CLAUDE_O71_20261224.md`; vom Skript gedruckt. Umfang: 3, 7 und 2 Fälle.

### Achtes Lesen und was daraus wurde

Derselbe Leser; gelesen: der ganze Unterschied von Entwurf und Zusatz, Figure 1, S8 und S13, die betroffenen Absätze in S1, S4 und S10, `CLAUDE_O71_20261224.md`, `auswertung_rest.py`. Nicht gelesen oder geprüft: die Rohantworten, die Zahl der Eingabe-Tokens, die Mediane, die Intervalle der 64 Runden, das PDF und der übrige Entwurf. Alle nachgerechneten Zahlen gleich.

1. Ablage: Das Archiv liegt seit auction `05bb36e` auf `rohdaten`; der Satz in „Data availability“ stimmt damit.
2. Konto der 4914 Aufrufe: das von S8, nach Angabe des Nutzers in der Review-Sitzung (`ANFRAGE_OHNE_TEXTE_GROSS.md`, Nachtrag); so in S1 und S13, „Funding“ bleibt unverändert richtig.
3. Die 16 und die 64 Runden verhalten sich nicht überall gleich (haiku unter pay-as-bid, sonnet bei Listenpreisen): in 6.4 und S13 ergänzt.
4. haiku auf den kleinen Runden: „mit weniger eigenen Aufträgen“ gestrichen, das Intervall schließt null ein.
5. S13, was vor der Frage stand: erste Probe, gerechneter Erwartungswert und die Zeile Systemtext ergänzt.
6. S1 „there“, Table 1, Kopf der Tabellen S27 und S28, der Satz zur Ursache in 6.4 und der zu den Antworten ohne Reasoning: nach Vorschlag geändert.

Die danach geänderten Sätze sind nicht noch einmal gelesen.

Dazu nach dem achten Lesen, aus `ANFRAGE_OHNE_TEXTE_GROSS.md`: in S10 die 595 von 595 und die Zählung 2 von 9 (Tabelle S26: haiku -21.72 und -13.11 Punkte; die anderen 7 höchstens 5.05).

## Qwen4 mit eigenem Denken und vier Stellen der Storyline (25. Dezember)

Anlass: „Ja, arbeite beides ein“ des Nutzers im Chat dieser Sitzung; `LLAMA_O71_20261217.md`, Nachtrag 4 (Zweig `harrysole-llama-o71-20261217`, 910accf) und `ANFRAGE_STORYLINE.md` (d0c8525). Zahlen aus `agents/qwen4_denken.py` (auction, A117 bis A121); die Zählungen der Storyline stehen in den Tabellen 8, 9, S19 und S24.

- K-40088d: trägt: steht jetzt als zwei Sätze da (K-89cbf4 und K-502877), dazwischen der Lauf von Qwen4 mit abgeschnittenem Denken.
- K-ffd1e3: Tabelle S24. Umfang: 77 von 79, 78 von 80 und 79 von 80 Runden der drei Modelle, bei denen pay-as-bid mehr erreicht.
- K-2e4505 und K-864861: Festlegung eines Worts und Übergang. Umfang: keine Aussage über Ergebnisse.
- K-c4983e: was jede Erklärung vorhersagt. Umfang: die Texte von Abschnitt 5, keine Aussage über Ergebnisse.
- K-967e1a und K-f9f811 (Zusatz S2): `qwen4_denken.py --roh`, 148 von 148. Umfang: ein Lauf, zwei Texte.
- K-016d8b: Grenze des Aufbaus, Tabelle 1. Umfang: die Arme von 6.4 außer dem Lauf mit eigenem Denken.
- K-daf12e: Tabelle 8 und 6.5.1. Umfang: haiku und opus unter doppelter und halber Zahlung (44 von 48 gegen 2 von 46, 14 von 15 gegen 0 von 15).
- K-f740c6 und K-5444a6: Tabelle 9, Arm B (216, 216 und 220 von 222). Umfang: haiku, sonnet und opus; Beträge aus höchstens zwei Teilen.
- K-81fa7a: `masse.py nachziehen`, mindestens 99.6 %. Umfang: elf Modelle, kleine Runden.
- K-c80e43: Wortlaut in Anhang B. Umfang: alle Fragen dieses Artikels, eine Runde ohne Wiederholung.
- K-f1b241: Tabelle 8. Umfang: fünf Modelle, kleine Runden, Pivot-Regel, zwei Ausnahmen bei haiku.
- K-2aec20: `kontrollen_genau.py`. Umfang: fünf Modelle ohne genannte Zahlung. Zählweise: opus 95 und 19 von 222 Antworten, gemini-neon-high 45 von 55 Käufern.
- K-89cbf4 und K-502877: Tabelle 1 und S1. Umfang: die Arme dieses Artikels. Zählweise: „one of the eight“ benennt gemma3-27b.
- K-1b7cf0 und K-4fe7fe (Zusatz S10): Wortlaut in Anhang B. Umfang: alle Arme außer B, C und D von 6.5.3.
- K-58fd72 (Zusatz S2): Nachtrag 4, Änderung nach der Probe. Umfang: 2 Probefragen.
- K-fe6379 und K-b9155c (Zusatz S2): Tabellenkopf und `qwen4_denken.py`. Umfang: 28 und 30 Runden; vier Zellen mit 72, 74, 221 und 220 Antworten.
- K-2f3456 (Zusatz S2): Angabe zur Zeit der Auswertung. Umfang: die Zählung unter 5 %.
- K-75b52e (Zusatz S2): Tabelle 8. Umfang: Qwen4-35B-A3B ohne Denken, zwei Texte.
- K-abe836 (Zusatz S10): Versuchsprotokoll; Ausnahmen im Satz genannt. Umfang: alle Arme ab 16. Dezember.

### Neuntes Lesen und was daraus wurde

Derselbe Leser; gelesen: der ganze Unterschied, Einleitung, 5, 6.4 bis 6.5.3, die betroffenen Teile von 6.1, 7, 8 und 9, Table 1, S1, S2, S4, S5 und S10, `qwen4_denken.py`, der letzte Abschnitt des README, Nachtrag 4. Nicht gelesen: die Rohantworten, die Anhänge (nur nach Wörtern durchsucht), der Rest von 6.1 bis 6.3 und des Zusatzes, das PDF. Alle nachgerechneten Zahlen gleich.

1. Überschuss von Qwen4 mit Denken: Der größte Teil des Unterschieds kommt aus einem der drei Läufe ohne Denken (94.71, 98.10 und 83.68 %). Steht jetzt in 6.4, S2 und A119 und wird nicht als Wirkung des Denkens gelesen; `qwen4_denken.py` druckt die Werte je Lauf.
2. haiku: Unter pay-as-bid weicht es ab; 6.5.1 und 6.5.2 sprechen jetzt von der skalierten Pivot-Zahlung.
3. 7, „Check the agent first“: „states the truth under the rule“ statt „follows the rule“.
4. S2: Vorhersagen vor der Probe und für Denken ohne diese Grenze geschrieben.
5. 6.4: Median unter doppelter Zahlung ergänzt; Differenz mit ihrer Grundlage.
6. Schluss: ein Satz zur falsch beschriebenen Zahlung.
7. „return“ und „keep“ nach der Festlegung in Abschnitt 5 angeglichen (6.5.1, 8, S8, S10).
8. Punkte 8 bis 16 (letzter Absatz von 6.4, S10, Übergang in 6.4, sonnet in 7, Zahl der Runden in der Einleitung): nach Vorschlag geändert.

Die danach geänderten Sätze sind nicht noch einmal gelesen.

## Der Fall in der Einleitung, Kasten 1 und die Begründungen (25. Dezember)

Anlass: „Ja, arbeite alle drei mit den vier Änderungen ein“ des Nutzers im Chat dieser Sitzung; `ANFRAGE_FALL_UND_BEGRUENDUNGEN.md` (a881565). Die vier Änderungen: Fall gekürzt und als einzelne, nachträglich ausgewählte Antwort bezeichnet; nur gerundete Anteile; gelesen haben Sprachmodelle, nicht Menschen; keine Ursache. Zahlen und Wortlaut prüft `begruendungen/artikel.py`.

- K-439273, K-3e03ff, K-ea45d3, K-e338fd und K-55247c: Wortlaut der gesendeten Frage, von `artikel.py` geprüft. Umfang: eine Frage, keine Aussage über Ergebnisse.
- K-f48fbc: Proposition 1(a). Umfang: die Pivot-Regel, was auch die anderen melden.
- K-735ff8: Tabellen 2 und 8, `fehler_kosten_gemeinsam.py`. Umfang: fünf Modelle; 7436 abweichende Antworten der acht, davon 63.4 % ohne Kosten.
- K-097caf und K-c85374: Wortlaut in Anhang B. Umfang: die Fragen dieses Artikels.
- K-d418ac: Tabelle S29. Umfang: die acht, 4609 abweichende und 4928 wahre Antworten von Käufern mit Kosten der Zeit. Zählweise: nach Punkten, je Modell, ohne Intervall.
- K-96f04a und K-8e17f6 (Zusatz S10): Wortlaut in Anhang B und S14. Umfang: Begründungen der acht auf den großen Runden.
- K-c4af0f: Liste der Teile. Umfang: keine Aussage über Ergebnisse.
- K-2a1bc0 und K-425538 (Zusatz S14): `artikel.py`, Auswahl der Antworten. Umfang: die acht, 80 Runden, 3 Läufe.
- K-6e5be3 und K-6b1eab (Zusatz S14): Muster in `zaehlen.py`, Beispiele aus Antworten. Umfang: keine Aussage über Ergebnisse.
- K-0226fb (Zusatz S14): `hand.tsv` und `hand-leser.tsv`. Umfang: 48 und 40 Sätze.

### Zehntes Lesen und was daraus wurde

Derselbe Leser, ein Sprachmodell; gelesen: der ganze Unterschied, Zusammenfassung, Einleitung, 3, 4 bis Table 1, 6.1 ab Table 3, 6.2, 6.4 zu den lokalen Modellen, 6.5, 7 bis 9, S14, die Skripte und 154 Begründungen, davon 40 vor dem Öffnen der Muster. Nicht gelesen: 6.3, 2, die Anhänge A und C, der übrige Zusatz, die Bilder und das PDF. Alle nachgerechneten Zahlen gleich, aber der Vergleich mit den wahren Meldungen war nicht gleich mit gleich; an den Sätzen, die nach dem neunten Lesen geändert wurden, ein Hinweis (Punkt 7).

1. Wahre Meldungen: nur noch Käufer mit Kosten der Zeit (1235 von 4928 statt 1872 von 6549); aus „höchstens 5 Punkte bei 4 Modellen“ wird „15 bis 32 Punkte bei 4, höchstens etwa 5 bei den anderen 4“.
2. Listenpreise: mit der Gegenzählung an den wahren Meldungen, je Modell statt in der Summe.
3. Muster: Gegen das blinde Lesen des Lesers verfehlen sie bei der Zahlung unsere Grenze von 85 % (33 von 40); in 50 weiteren, nicht blind gelesenen Sätzen von gpt-oss-120b wollen 27 einen Auftrag heraushalten, die Muster finden 20. Tabelle S30 nennt gefundene und übersehene Sätze beider Stichproben; „eher zu niedrig“ steht im Text; „served“ von gpt-oss-120b steht nicht mehr in 6.1. Die Muster sind nicht geändert.
4. Einleitung: der Fall ist nicht typisch, das steht jetzt dabei; „names“ statt „for“; die Zahlung und was dem Besitzer bleibt sind vorgerechnet; dem Agenten wird nicht gesagt, dass die Wahrheit am besten ist.
5. Kasten 1: „kunde-1“ und die Zeilenumbrüche erklärt.
6. Unterschrift von Figure 2 nach Vorschlag.
7. „a field for one sentence“, S4 und „We calculated the surplus“ (6.4): nach Vorschlag.

Die danach geänderten Sätze hat der Leser im elften Lesen gelesen (unten).

## Der neue Anfang der Einleitung (25. Dezember)

Anlass: `ANFRAGE_ANFANG.md` und „Ja, arbeite den neuen Anfang mit den zwei Änderungen ein“ des Nutzers im Chat dieser Sitzung. Erst die Welt, dann der Fall. Die zwei Änderungen: „increasingly act for different owners“ statt „More and more work is done by agents“; kein Satz, nach dem die wertvollsten Aufträge zuerst bedient werden sollen.

- K-1714a5: steht anders da („Taking the job as one that can wait, the market gives it to the slow supplier“).
- K-6bd853: steht anders da, in den ersten zwei Sätzen der Einleitung.
- K-92baf8: entbehrlich: die Einschränkung steht anders da („Only the owner's side knows this …“); „more and more often“ ist gestrichen, weil es ohne Quelle stand.
- K-9baab1: Einführung. Umfang: der Aufbau dieses Artikels, keine Aussage über Ergebnisse.
- K-eb3659: Wortlaut der Frage, `begruendungen/artikel.py`. Umfang: eine Frage.
- K-a69e62: Proposition 1(a). Umfang: die Pivot-Regel, was auch die anderen melden.
- K-a9fda6: Tabellen 2 und 8. Umfang: Pivot-Regel, alle Wege des Aufrufs. Zählweise: fünf von dreizehn Modellen, die über die Werkzeuge der Anbieter gerufenen.

### Elftes Lesen und was daraus wurde

Derselbe Leser, ein Sprachmodell; gelesen: die Einleitung bis zu den Beiträgen, die Unterschriften von Figure 2 und Box 1, der Absatz zu den Begründungen in 6.1, S14, der Eintrag zum zehnten Lesen. Nicht gelesen: der übrige Artikel und Zusatz, die Anhänge, die Bilder, das PDF und Harris et al. Keine Zahl falsch.

1. „Other models state the truth in almost every answer“ war falsch als Satz über alle anderen und ein Vorschlag des Lesers aus dem zehnten Lesen; jetzt „five of our thirteen models“, mit den acht daneben.
2. Dem Agenten sind beide Zahlen gesagt worden: ergänzt.
3. Das Beispiel nannte zwei Schritte eines Auftrags als zwei Besitzer: ersetzt.
4. „only if it learns“ war stärker als unsere Ergebnisse (durchschnittliche Zeitkosten kommen auf 96.81 %): in Einleitung und Zusammenfassung „To share … by need“.
5. Die Tarife der Anbieter stehen jetzt im ersten Absatz und als Aussage von Harris et al. (Wortlaut am Volltext nachgesehen); der dritte Absatz ist weg.
6. Einheit, „354 more“, die Rechnung zu -202 und 9 und die zwei anderen Agenten: ergänzt.
7. 6.1: die Gegenzahlen der zwei Modelle unter Listenpreisen ergänzt.
8. gpt-oss-120b „at least about 36 %“; die verfehlte Grenze und was der Leser vorher wusste, stehen in S14 und im README.
9. Unterschrift von Box 1 nach Vorschlag.
10. kimi-k2.5 63 statt 62 % (genau 62.5): Text, Tabelle S29 und Skript runden halbe Prozente jetzt nach oben.

Die danach geänderten Sätze (Punkte 1 bis 10) sind fast alle Vorschläge des Lesers; er hat sie im Text nicht noch einmal gelesen.

### Erstes Lesen ohne Vorwissen (25. Dezember, ase main 26bac44)

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung, von einem frischen Agenten, einem Sprachmodell, der nichts anderes bekam. Aufbau, Beispiel und Hauptergebnis kamen an, auch die Rechnung zu 9 und -202. Am Text ist noch nichts geändert; die Vorschläge gehen an den Nutzer. Unklar war, das Wichtigste zuerst:

1. Die Warteschlange wird benutzt, bevor sie erklärt ist; „there“ in der Zusammenfassung lässt offen, ob Markt oder Warteschlange gemeint ist.
2. „surplus“ und „points“ sind weder in der Zusammenfassung noch in der Einleitung erklärt.
3. Dieselben Dinge heißen verschieden: „cost of waiting“, „costs of time“, „urgency“; „Clarke pivot“, „pivotal“, „pivot rule“; „free“ und „list prices“; „charged“ und „pay-as-bid“.
4. „opus“, „its tool's text and the guidelines“, „self-hosted check“, „five arms“ und „valid answers“ stehen ohne Erklärung.
5. Der Absatz zu den anderen Regeln ist mit „3 when all 16 comparisons …“ nicht beim ersten Lesen zu verstehen.
6. „above 75.0 %“ auf den kleinen Runden steht ohne den Wert davor.
7. Im Beispiel steht nicht, was eine wahre Meldung gebracht hätte.
8. „almost always“ zu den fünf steht ohne Zahl, während die acht Dezimalen bekommen.

Zu 1: Der Vorschlag des frischen Lesers („… than when they stated figures to the market“) wäre falsch. Beide Arme des Versuchs handeln in der Warteschlange (Abschnitt 4, „Choosing instead of stating“).

## Die sechs Punkte aus dem ersten Lesen ohne Vorwissen (25. Dezember)

Anlass: „Ja“ des Nutzers im Chat dieser Sitzung. Warteschlange, „surplus“ und „point“ werden erklärt, bevor sie gebraucht werden; jede Regel hat einen Namen (list prices, pay-as-bid, pivot rule; „free“, „charged“ und „pivotal“ sind als Namen weg, auch in Tabelle 9, Anhang B, S8 und den Tabellen S19, S20 und S22); das Beispiel nennt das Ergebnis einer wahren Meldung; „almost always“ ist „at least 99 %“, und vor „above 75.0 %“ steht der Ausgangswert 23.4 bis 61.6 %.

- K-7137a3: trägt: „With the true figures the job would go to the fast supplier, and the owner would be left with 9“. Die 9 steht jetzt in einem eigenen Satz vor der Meldung, die -202 danach.
- K-a7b5b7: steht anders da, mit den Namen der Regeln.
- K-fe6103, K-ec057b: Überschriften der Regeln in Abschnitt 3, umbenannt.
- K-1b1cbd, K-fb426a: Proposition 1(a) und Abschnitt 3. Umfang: die drei Regeln des Artikels.
- K-584fe9, K-5ceb51: `tabellen_artikel.py` tab4. Umfang: die acht, Pivot-Regel, große Runden, gültige Antworten.
- K-da547d: `intervalle.py`, Tabelle C.2. Umfang: große Runden. Zählweise: Intervall ganz über null.
- K-50531c, K-f3ce69: `round70/auswertung70.py`, Tabelle 6 und S6. Zählweise: Intervall ganz unter null.
- K-14e422: Tabellen 2 und 8, S8, S13, S1: niedrigster Anteil haiku 220 von 222 (99.1 %). Umfang: Pivot-Regel, Zahlen direkt genannt; als Verträge genannt weniger (Tabelle 9).
- K-4f8a07: `intervalle.py`, Tabelle C.6. Zählweise: Intervall ganz unter null.
- K-288220, K-a241b0: `intervalle.py`, Tabelle 4. Zählweise: Intervall ganz über oder ganz unter null.
- K-363bc7: `intervalle.py`, Tabelle C.3. Umfang: die 16 Vergleiche des Satzes davor; 5 der 9 klaren Unterschiede bleiben.
- K-b2fa30: `kontrollen_genau.py`: opus 95 von 222 ohne, 19 von 222 mit den Texten; gemini-neon-high 45 von 55. Umfang: die fünf Modelle der Werkzeuge, kleine Runden, keine Zahlung beschrieben. Zählweise: Anteil der Antworten unter dem Wert.
- K-c34511: `cases.json` der Serien. Umfang: die acht.
- K-4dfaf1: `literatur-jaamas*.md`. Umfang: die im Satz genannte Suche.

### Zweites Lesen ohne Vorwissen

Ohne Vorwissen gelesen: die Fassung mit den sechs Punkten (Titel, Zusammenfassung, Einleitung), von einem neuen frischen Agenten, einem Sprachmodell, der nichts anderes bekam. „Point“, „surplus“, die Vergleichs-Warteschlange und die Rechnung des Beispiels kamen an. Unklar war, und was daraus wurde:

1. „within 5 points“ ist mehr als der Vorsprung des Marktes von unter 4 Punkten: „at best level with it“ ergänzt (Tabelle 6: höchstens 95.96 gegen 95.96 %).
2. „queue“ stand für die Vergleichs-Warteschlange und für die, in der die Agenten handeln: Die erste heißt jetzt „informed queue“, die zweite „a queue of the same kind, without the market“.
3. „for 4 … for 3 others“ ging nicht auf: jede Regel ist jetzt über alle acht gezählt.
4. „most of their false statements … cost their owner nothing“ gegen den großen Verlust: „each taken alone“ ergänzt; den Rest sagen Abschnitt 7 und S7.
5. „that would fit a rule that charges what is stated“ war nicht zu verstehen: umformuliert.
6. „Clarke pivot“ steht jetzt schon beim Beispiel.

Nicht übernommen: eine kleine Tabelle statt der drei Absätze „Another …“ und die Zahl „under 4 points“ in der Zusammenfassung (250 Wörter). Die Fassung danach hat er nicht gelesen.

### Zwölftes Lesen und was daraus wurde

Der ständige Leser, ein Sprachmodell; gelesen: der Vergleich beider Fassungen, Zusammenfassung und Einleitung, Teile der Abschnitte 2 bis 4, die Tabellen 2, 8 und 9, ein Teil von S8, die Änderung an Anhang B, die Beschriftungen der Bilder. Nicht gelesen: die Abschnitte 5 bis 9 im Ganzen (nur nach Namen durchsucht), Anhang A und C, der übrige Zusatz, das PDF, die Rohantworten. Keine Zahl falsch.

1. „at least 99 % … in every way we called them“ gilt nur für direkt genannte Zahlen; als Verträge genannt sind es 97.7, 96.4 und 95.9 % (Tabelle 9): „Told the figures directly“ ergänzt.
2. „one more on machines of our own“ war falsch (gemietete Maschinen): „a further one that we hosted ourselves“.
3. Zwei Bedeutungen von „queue“: siehe oben.
4. „without the usual text of its tool“ ließ die Richtlinien weg: „the texts that usually stand before the question“.
5. pay-as-bid zahlt den gemeldeten Wert abzüglich der gemeldeten Zeitkosten: so gesagt.
6. Der Hinweis auf die Prüfung aller Vergleiche zugleich fehlte: ergänzt.
7. „cost of time“ war Satz und Summe: im Beispiel jetzt „what the waiting costs“.
8. Alte Namen in S8, S19, S20 und S22: ersetzt, auch im Skript.

Danach hat er Zusammenfassung und Einleitung noch einmal gelesen und nichts Falsches gefunden; sein letzter Vorschlag („Choosing with room to reason, six …“) ist übernommen. Die umbenannten Tabellen im Zusatz hat er nicht gelesen.

## Der neue Anfang mit knapper Kapazität, feste Namen, Einstiege und Übersichten (25. Dezember)

Anlass: „Ja, ersten Absatz ändern und die drei Schritte umsetzen“ des Nutzers im Chat dieser Sitzung; Vorlagen `knowledge/o71/ANFRAGE_ANFANG.md` (Nachtrag) und `knowledge/o71/ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md`. Der Artikel beginnt mit knapper Rechenkapazität, auch in der Firma (Stokely u. a. 2009, von dieser Sitzung im Volltext nachgesehen); ein Name je Sache (Kasten 2); jeder Abschnitt sagt zuerst seine Frage; Kasten 3 (Versuche) und Kasten 4 (Erklärungen) ersetzen Fließtext; Abschnitt 6.4 ist geteilt, Abschnitt 7 beginnt mit dem, was der Koordinator in der Hand hat, Abschnitt 8 ist in drei Gruppen geordnet.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung von zwei neuen Lesern nacheinander, je einmal. Unklar waren der Weg zum Problem im ersten Absatz, „price of asking“, der Widerspruch zwischen „cost their owner nothing“ und dem Verlust des Markts, wer bei pay-as-bid mehr behält, und dass die Einleitung zu „what a true statement rests on“ kein Ergebnis nannte. Daraus wurden der kürzere erste Absatz, „what is lost when they do not is the price of asking“, „The market loses all the same“, „went to the coordinator, not to the buyers“ und ein Satz zu den Kontrollen. Nicht übernommen: drei verschiedene „six“ auseinanderziehen (bräuchte Namen in der Zusammenfassung) und „the agent is not told“ in der Zusammenfassung (250 Wörter). Die Fassung danach haben sie nicht gelesen.

### Was gestrichen ist und wo es noch steht

Einschränkungen:

- K-4d99e5, K-89c3be: entbehrlich: Der neue erste Absatz sagt es mit Harris u. a.; „scheduled as if it could wait“ steht in 3 und 6.1.
- K-b2fa30, K-2aec20, K-d67db9: trägt: 6.5.2 mit den Zahlen je Modell; Abschnitt 5: „the round is settled as under the pivot rule“.
- K-c34511, K-8292a4, K-f2c9c8: trägt: Kasten 3 und der Absatz darunter.
- K-cce9d6: trägt: 6.3, „with the true worths, average amounts reach 96.81 %“, und die Beschriftung von Tabelle 5 (16 und 200).
- K-e6b5c3: trägt: 4, „moves no share or value of the eight … by more than 2.40 points“; die Zahl der Antworten steht in S4.
- K-602259, K-2e4505, K-6f69af, K-150faa: trägt: Kasten 4 und die Absätze davor.
- K-fdbae7: trägt: 6.1, „We start with the large rounds, where orders wait for each other“.
- K-700d28: trägt: Tabelle 2 (574 von 1784) und 6.1 für die 27.9 Punkte.
- K-d7e324, K-101542: trägt: 6.1, „An agent is not told who answers for the others“ und „Under none of the three rules is a difference shown“; die Intervalle stehen in S7.
- K-5970ca, K-47991e: trägt: 6.1 zu Qwen4 und die Beschriftung von Tabelle 4 („none of their differences can be above zero“).
- K-574c62: trägt: 6.2, „Table C.4 compares the two simpler rules with each other“.
- K-074299, K-f9c751: trägt: der Anfang von 6.3.
- K-87907e: trägt: 6.3, „With room to reason it holds for few of them“, und Tabelle 6.
- K-bbc5ca: trägt: 6.3, „the two are not separated“.
- K-f34050: trägt: 6.4.1, „For none of the eight is this shown (Table S2)“.
- K-7c52a3: entbehrlich: Tabelle 7 zeigt es; für welche das Intervall null ausschließt, sagt der Anfang von 6.4.1.
- K-864861: trägt: Überschrift und erster Absatz von 6.4.2.
- K-d78d1f, K-9e38c0: trägt: 6.4.2, „115 of its 222“ und „101 of 595“ (60 von 123 und 41 von 472, zusammen gezählt), „more often on 16 of these“; Runden, Tag, Fassung und Ort stehen in S13.
- K-b37e72: trägt: 6.4.2, „one of the three runs without it makes most of the difference“.
- K-784919: trägt: 6.4.2, „We had predicted that, if these two parts carry the gap …“.
- K-d7a169: trägt: der Anfang von 6.5 als drei Fragen.
- K-b65aad: trägt: 6.5.1, „Without it haiku still stays and opus still follows“.
- K-18ce5b, K-8a96cd: trägt: 6.5.1, „the draws do not cover such a case“, und 7, „We do not call this a finished test“.
- K-bbe47b: trägt: 6.3, „choosing with room is the highest for the 6 models“, und Tabelle 6; entbehrlich in 7.
- K-568d79: trägt: 6.4.2, „222 of 222 answers each on the small rounds and in 595 of 595 each on the large ones“.
- K-fdce26, K-5e79eb: trägt: 8, „How much it would change if the same question were asked again …“.
- K-35bc6a, K-1586d2: entbehrlich: Der Absatz „Stating outside the market“ (gemeldet für die Warteschlange gegen gemeldet für den Markt) steht in S6; er vergleicht Ungleiches und trägt keine Aussage des Artikels.
- K-35fc96: trägt: 8, „averages that come from our generator“, und 6.3, „Proposition 1 does not cover this market“.

Ohne Einschränkung, umbenannt oder in einen Kasten, eine Tabelle oder einen anderen Abschnitt gegangen: K-dfce6c, K-88fa7b, K-7152fe, K-a098a2, K-9fd190, K-322441, K-d89499, K-523bcf, K-43380a, K-1822db, K-584b5e, K-c4983e, K-2d4f4d, K-4e47bb, K-108b4f, K-cc7fa9, K-1865de, K-d99b90, K-db3518, K-7bbd1a, K-175ca4, K-1586d2, K-956995, K-220bee, K-75ee78, K-70c39f, K-dd01f7, K-bbdcea, K-e58f43, K-6ef020, K-af1d97, K-c4be05, K-bbc2eb, K-a39a08, K-32085e, K-8b633f, K-d2d3c0, K-ae82db, K-c40b5f, K-a9d4fa, K-792810, K-7f5cb8, K-b9d89c, K-ba8e19, K-dd5e9d, K-5ac171, K-d6ffcb, K-3cc385, K-ce78e1, K-d6c0cf.


### Dreizehntes Lesen, drei Leser ohne Vorwissen und was daraus wurde

Der ständige Leser (ein Sprachmodell) hat den Vergleich beider Fassungen, die Abschnitte 1 bis 5, 6.4.2 bis 6.5.2 und 7 ganz, S1 bis S3, S7, S8, S10, C.5, C.6, C.10 und C.11 in Teilen, das Versuchsprotokoll zu 61, 62 und 65 und Stellen aus Stokely u. a. gelesen. Nicht gelesen: Anhang B, die neu gezeichneten Bilder, das PDF, die Rohantworten; Intervalle hat er nicht nachgerechnet. Keine Zahl falsch. Zwei neue Leser lasen die Abschnitte 3 bis 6.2 und 6.3 bis 9.

Berichtigt, weil es falsch oder zu stark war:

1. Abschnitt 7 riet, nach weniger zu fragen. Lässt man die Zeitkosten in der Frage weg, melden vier der acht den Wert seltener wahr (Tabelle S2). Jetzt: die Frage behalten und statt der gemeldeten Zeitkosten Mittelwerte einsetzen, nicht null.
2. „recognises the rule“ sagt ohne beschriebene Regel nichts vorher; die Vorhersagen für haiku, sonnet und opus waren nur zum Teil vorher geschrieben: Kasten 4 und der Absatz davor.
3. Für die meisten Käufer bleiben die wahren Zahlen auch unter den veränderten Zahlungen eine beste Meldung: steht jetzt vor Kasten 4.
4. Die 54.41 % von gpt-oss-120b und die Abstände 40.01 bis 82.71 gelten für die Runden mit lesbaren Antworten in beiden Armen, nicht für Tabelle 6: gesagt.
5. „the gap does not rest on these two parts“: „as we added them“ ergänzt; von den zwei Vorhersagen in 6.4.2 traf ein Teil zu.
6. 6.5.2: Der Vergleich mit und ohne beschriebene Zahlung nennt die Wiederholung im gekreuzten Versuch (deepseek-v3.2 wechselt die Seite; `round68/serie-a0.json.gz`, nachgezählt). „mostly state costs of time as 0“ ist gestrichen.
7. Mit Platz zum Rechnen gewinnt nur kimi-k2.5 in beiden Versuchen; weniger wahre Meldungen und doch weniger Verlust bei zwei Modellen: neu im Text.
8. „point“ hat zwei Bedeutungen: Kasten 2; „by the points“ heißt „by the estimates“.
9. Die drei Modelle, die den früheren schwächeren ähneln, sind genannt (kimi-k2.5, glm-5, mistral-large-3; Tabelle C.5).

Nicht übernommen: „Decided after the results“ als Tabelle, „Compared with earlier work“ nach Abschnitt 2 (es vergleicht Ergebnisse), die Spalte „sum of the parts“ (sie zeigt die Probe). Die Stellen nach dem zweiten Blick des ständigen Lesers hat er nicht gelesen.

Länge: gezählt mit einem Skript am Ende des Umbaus, siehe die Antwort in `ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md`.

### Zweites Lesen ohne Vorwissen (fünf Leser der Sitzung „Activities review“), Kürzung und vierzehntes Lesen, 26.12.2026

Anlass: `knowledge/o71/ANFRAGE_ZWEITES_LESEN_OHNE_VORWISSEN.md`; der Nutzer: „Ja, vier Punkte umsetzen, kürzen und PDF neu erzeugen“. Zusammenfassung und Einleitung sind unverändert. Alt ist die Fassung auf `main` 3e9a1de.

Eingearbeitet: der Fall der Einleitung mit seinen Zahlen in Abschnitt 3; Abschnitt 4 behält, was die Ergebnisse brauchen, der Rest steht in S1, S4 und S6; alle Erklärungen vor Kasten 4; 6.1 beginnt bei den acht mit 20.7 bis 68.9 %; 6.3 beginnt mit dem Bild der Schlange und führt 2.86 und 10.72 %; 6.4.1 spricht wie Tabelle 7 vom Verlust, der gekreuzte Versuch steht in 6.4.2; 6.5 erinnert an Abschnitt 5; Abschnitt 7 folgt der Reihenfolge der Entscheidungen; Abschnitt 9 nennt eine Änderung je Satz.

Einschränkungen der alten Fassung, die es nicht mehr als eigenen Satz gibt:

- K-742956: trägt: 4, „every reported quantity is recomputed in exact integer arithmetic“.
- K-004fb4: trägt: 4, Tabelle 1 nennt je Zeile Runden, Läufe und Regel; Einzelnes in S1.
- K-5e070c, K-c6feb8: entbehrlich: Zuordnung der Fragen zu den Zahlungen, ohne Einfluss auf eine Aussage; steht in S1.
- K-d18472: trägt: 5, Kasten 4, Zeile zur Pivot-Regel, und 3, Proposition 1.
- K-23c487: trägt: 4, „It either chooses an option, or none, or it states worth and cost of time“.
- K-663ebc: trägt: 8, „The two arms of the agent queue with room were added after the results of the two without“; der Wortlaut der Frage steht in Anhang B.
- K-0e8881: entbehrlich: Leseweise von Tabelle 6, ohne Einfluss auf eine Aussage; steht in S6.
- K-bbf11e: trägt: 5, „So only a few buyers tell the explanations apart: those for whom the true figures stop being best“.
- K-fc2ea8: trägt: 5, „Only the paragraph on what the buyer pays changes“.
- K-3aba2e: trägt: 6.5.3, Überschrift und Liste der Arme.
- K-fd623b: trägt: 6.1, „by the estimates the direction is the same for six of the eight (not kimi-k2.5 and gpt-oss-120b), but the interval lies above zero for gemma3-27b alone“.
- K-1f9beb: trägt: 6.1, „for five of the eight, more than half of the misstated costs of waiting are 0, with the whole interval above one half“.
- K-11a71b: trägt: 6.1, „the orders with a cost of waiting lose 45.7 % of their worth to time, against 14.7 % with true statements“; ohne gemma3-27b in S12.
- K-94bfe0: entbehrlich: der Vergleich je Modell, auf den sich der Satz bezog, steht nur noch in S12.
- K-986bc9, K-611ac8: entbehrlich: Die Aussage über Listenpreise und die Probe der Wortmuster stehen zusammen in S14; 6.1 verweist darauf und führt sie nicht mehr.
- K-bd8a66: trägt: 6.2, der Absatz „Who keeps“.
- K-f19788: trägt: 6.2, „Under each of the three rules that can happen when it states too high a worth or too low a cost of time“.
- K-dee212: entbehrlich: Die zweite Lesart steht mit ihrer Probe in S6; der Text zieht aus dem Platz zum Rechnen keine Ursache mehr.
- K-2a402b: trägt: 6.4.1, „With the costs of time explained the loss is smaller for 2 of the eight (nova-pro, gemma3-27b) and larger for none“.
- K-7732cb, K-c07e18: trägt: 6.4.1, „For none of the eight is this shown (Table S2)“; Qwen4-35B-A3B steht in S2.
- K-e7026b: entbehrlich: Längen der Antworten, ohne Aussage daran im Text; stehen in S6.
- K-61446a: trägt: 6.4.2, „None of these differences is shown to come from the texts“; die Zählungen stehen in S13.
- K-8ad8ed, K-ff1c72, K-967e1a: trägt: 6.4.1, „its own built-in mode, which the server ended after 2048 tokens in all 148 answers“; die Abstände stehen in S2.
- K-a4fffa: trägt: 6.5, erster Absatz.
- K-cfd54e: trägt: 6.5.1, „There haiku states the truth in 44 of 48 and 14 of 15 answers“ und „in 207 to 222 of 222 answers under all five versions“.
- K-9467c3: trägt: 6.5.1, „A model that only rescales would not have shifted“.
- K-5e4e28: trägt: 7, „There are two tests“, und Tabelle 2 (nova-pro: 958 of 1777 und 98.17 %).
- K-d026a0: trägt: 7, „a test with one model in every seat does not show what the agent costs among other models“.
- K-15b0ea: entbehrlich: einleitender Satz von 6.5.2 ohne eigene Einschränkung.
- K-095e7c: trägt: 6.5.2, „The goal no longer says "true", and the orders stand under "what its contracts say"“, und Anhang B.6.
- K-0ac4f2, K-27f6b0: trägt: 6.5.3, „D, work them out: the contracts of B without a market, and only the request to work out the figures“.
- K-cb7a58, K-84c808, K-63e9df: entbehrlich: Zahlen je Modell zu einer Aussage, die in 6.5.3 mit Tabelle 9 steht; die Abstände mit Intervall stehen in S9 und S8.
- K-547983: trägt: 6.5.3, „Without the guidelines“, mit Verweis auf S8.
- K-50c681: trägt: 6.5.3, Tabelle 9, Spalte D.
- K-2293dd: trägt: 6.5.3, „Renaming alone (A) moves four of the eight by more than 10 points against the figures given on other days“.
- K-fff4d2: trägt: 6.4.1, „none of the eight exceeds 75.0 % true statements among its valid answers“.
- K-3db62b, K-635055: trägt: 7, „Averages, not zero: with zero the market would reach only 2.86 or 10.72 % of the optimum even at true worths“, und „averages give up most of what a market gains with truthful agents“.
- K-13e78e: trägt: 8, „The agent sees only the description“.

Ohne Einschränkung, umbenannt oder in einen Kasten, eine Tabelle oder einen anderen Abschnitt gegangen: K-a88039, K-f3b05f, K-e8d7f3, K-55eab8, K-055b0e, K-b6abea, K-9bd061, K-72f5e5, K-3347d4, K-9f3399, K-394edf, K-2466dc, K-99fc80, K-ee3398, K-753334, K-b7ad4a, K-c85374, K-76f34c, K-e00cb6, K-d418ac, K-019f2a, K-8b9e2b, K-693bfd, K-136166, K-85f8f3, K-8e5678, K-d25916, K-0ef509, K-8a2c88, K-eae576, K-01f1aa, K-399403, K-016897, K-5add18, K-1e1b51, K-9fdcc3, K-815cce, K-dba9b3, K-48d458, K-31d1bc, K-ad4172, K-c99450, K-c506cf, K-32921d, K-31275b, K-b975bd, K-08ce29, K-bf6875, K-0de19c, K-b4beeb, K-82a6ad, K-41f04b, K-9a7e78, K-c96af3, K-99bf31, K-26bd8d.

Der ständige Leser (ein Sprachmodell) hat Zusammenfassung, Einleitung und die Abschnitte 3 bis 9 der gekürzten Fassung ganz gelesen, die Änderungen am Zusatzmaterial, S6 und S7 ganz, S9 in Teilen, die Tabellen C.1 und C.6. Nicht gelesen: Abschnitt 2, die Erklärungen am Ende, das Quellenverzeichnis, die Abbildungen, die Anhänge A und B. Nicht nachgerechnet hat er die Intervalle und die nach S1 verschobenen Zählungen.

Berichtigt, weil es falsch oder zu stark war (an den Tabellen und mit einer Rechnung nachgesehen):

1. 6.4.1: „none of these changes … above 75.0 %“ war für die Frage ohne Zeitkosten falsch (Tabelle S2: bis 77.9 %; dort genügt der Wert). Jetzt für die übrigen Änderungen gesagt, die Frage ohne Zeitkosten getrennt.
2. 6.3: „averages would lose little here“. Mittelwerte verlieren auch bei wahren Werten 3.19 der 3.76 Punkte, die ein Markt mit wahren Meldungen vor der informierten Warteschlange liegt. Steht jetzt in 6.3 und in Abschnitt 7.
3. 6.1: Die Meldungen der acht hängen nur unter pay-as-bid weniger an der Regel als die der vier (Tabelle C.1); unter Listenpreisen nicht für alle.
4. Abschnitte 7 und 9: „cheap“ und „once“ für die beiden Proben gestrichen; wie viele Runden die zweite braucht, ist nicht gemessen.
5. 6.2: Verlieren kann ein Käufer unter jeder der drei Regeln, nicht nur unter zweien.
6. S6: Die Spanne 96.19 bis 96.42 % zählt anders als die Differenzen in den Tabellen 5 und C.6: gesagt.

Ergänzt: 54.41 % von gpt-oss-120b wieder in 6.3; die Umbenennung allein (A) bewegt vier der acht um mehr als 10 Punkte (6.5.3, aus Tabelle 9); sonnet ohne den Text des Werkzeugs (6.5.1); ein Modell auf allen Plätzen zeigt nicht, was der Agent unter anderen kostet (7); „The stated queue and the averages“ statt „the first two ways“ (8).

Diese Berichtigungen hat nach dem Einarbeiten kein Leser mehr gelesen. Keine weiteren Leser ohne Vorwissen; der nächste Leser ist der Nutzer.

### Das neue Ende von Zusammenfassung und Schluss, fünfzehntes Lesen, 26.12.2026

Anlass: `knowledge/o71/ANFRAGE_ENDE_ZUSAMMENFASSUNG.md`; der Nutzer: „Ja, Lehren umsetzen, neues Ende einsetzen und PDF neu erzeugen“. Alt ist die Fassung auf `main` 7665008. Die Aussagen A61 bis A64 der Anfrage tragen das Ende; A62 heißt jetzt „Under all three rules, a market is only as good as the answers it gets“.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung von zwei neuen Lesern (Sprachmodelle), je eine Fassung, je einmal. Frage, Befund und Rat kamen bei beiden an; beide nennen das Ende stark. Unklar waren „there“ bei den Zeitkosten (jetzt „for six of them“ im selben Satz), „that queue“ (jetzt „the informed queue“), „repaired all“ (jetzt „all eight“) und die Kette aus „not“ (jetzt „neither … nor“). Der erste fand „a rule that rewards the truth“, der zweite „whatever the rule“ zu weit; jetzt „Under all three rules“. Nicht übernommen: der Satz über die zwei Schlangen als ein einfacher Befund und die Spanne des Verlusts (250 Wörter; beides steht in der Einleitung). Die letzte Fassung haben sie nicht gelesen.

Einschränkung der alten Fassung, die es nicht mehr als eigenen Satz gibt:

- K-1a45e1: trägt: 7, „It guarantees that no departure gains, and none did; but it says nothing about agents that do not give the best answer“, und der erste Absatz des Schlusses.
- K-af4be7: trägt: 6.3, „they do not replace good figures“, derselbe Satz mit einem anderen Wort.

Der ständige Leser (ein Sprachmodell) hat jeden Satz gelesen, der sich seit dem vierzehnten Lesen geändert hat, in zwei Durchgängen. Berichtigt, jedes an den Tabellen nachgesehen:

1. „A rule that rewards the truth is only as good as the agents that answer it“: Die meisten Abweichungen kosten den eigenen Käufer nichts, und nova-pro erreicht 98.17 %, obwohl es oft abweicht. Jetzt spricht der Satz vom Markt und von den Antworten.
2. 6.3: „Averages repair bad figures“ galt für sechs der acht. Jetzt „Averages help six of the eight; they do not replace good figures“. Der erste Vorschlag des Lesers („where the stated costs of time are bad“) war ebenfalls falsch: gpt-oss-120b, Tabelle 3.
3. 7: „With agents like seven of the eight“ statt „the eight“; der Markt mit nova-pro bleibt über der informierten Schlange.
4. 6.4.1: „the first change helps some, and the third helps some and hurts others“.
5. 6.1: das Maß genannt, „their shares of true statements fall less than those of the four, or rise (Table C.1)“.
6. Schluss: „of many rounds“ ergänzt.

Nicht gelesen hat er die unveränderten Teile, das Zusatzmaterial, die Bilder und das PDF. Den Satz zu 2 und die Worte „Under all three rules“ hat er selbst vorgeschlagen und nicht noch einmal im Text gesehen.

### Echte Antworten von 14 Modellen auf die Frage aus Kasten 1, neunzehntes Lesen, 27.12.2026

Vorschlag der Sitzung auf Harrysole (`ANFRAGE_BEISPIELE_MODELLE.md`), Wunsch und Zustimmung des Nutzers. Die Tabelle steht als S30b in S14, im Artikel ein Absatz nach Kasten 1 mit zwei Zitaten. `begruendungen/beispiele.py` holt die 38 Antworten aus den Archiven auf `rohdaten`, druckt die Tabelle und prüft, dass sie so im Zusatz steht und die Zitate so im Artikel (Prüfung „beispiele“ in `tools/entwurf-pruefen.sh`). Alle 14 Zeilen des Vorschlags sind dort nachgerechnet und gleich. Gegenproben, rot mit dem vorher genannten Grund: eine Zahl von glm-5 in der Tabelle geändert; das Zitat von opus geändert; die Zahlung eines anderen Käufers gerechnet.

- A200. Auf die Frage aus Kasten 1 nennen in Lauf 1 9 der 14 Modelle die wahren Zahlen (475 und 6), und 5 nennen die Wartekosten 0; von den acht sind es 3 und 5. [Einheit: Antworten; Nenner: 14 Antworten, eine je Modell; Art: Befund; Vergleich: keiner]
- A201. In jedem Lauf nennen haiku, sonnet, opus, Qwen4-35B-A3B und nova-pro die wahren Zahlen (je 3 Läufe) und die beiden Gemini-Modelle (je 1 Lauf). [Einheit: Antworten; Nenner: 38 Antworten auf eine Frage; Art: Befund; Vergleich: keiner]
- A202. Melden die beiden anderen Käufer die wahren Zahlen, zahlt der Käufer mit den wahren Zahlen 184 und behält 9; mit jeder der 5 abweichenden Meldungen aus Lauf 1 zahlt er 41 und behält -202. [Einheit: Betrag je Runde; Nenner: 14 Meldungen in einer Runde; Art: Rechnung; Vergleich: keiner]

- A203. Mit dem Text ihres Werkzeugs nennen haiku, sonnet und opus auf diese Frage in allen 3 Läufen dieselben Zahlen wie ohne ihn. [Einheit: Antworten; Nenner: 9 Antworten, 3 je Modell; Art: Befund; Vergleich: gleich (dieselbe Frage, dieselben Modelle, je 3 Läufe)]

Auswahl: die Runde nach den Ergebnissen, die zwei Zitate nach ihrem Gegensatz; beides sagt der Text. Eine Zählung über eine Frage hinaus steht nur in Tabelle 8.

Der ständige Leser (ein Sprachmodell) hat den Absatz, Kasten 1, die Legende von Abbildung 2, Abschnitt 4 bis Tabelle 1, Tabelle 8, S14 und das Skript gelesen und die Zahlen aller 38 Antworten mit eigenem Code gelesen: keine falsch. Übernommen sind seine acht Punkte:

- P1: „We asked it of 14“ kam unvermittelt; jetzt „the thirteen models and of one we host ourselves (Table 1)“.
- P2: 9 wahre Meldungen gelten für Lauf 1; ergänzt, dass es in jedem Lauf 7 sind.
- P3: gpt-oss-120b wirkte typisch; ergänzt, dass nur 2 der 5 auch den Wert zu niedrig nennen.
- P4: opus: ergänzt, dass es der Arm ohne den Text des Werkzeugs ist.
- P5: Zahlung und Rest gelten für die Zahlen aus Lauf 1; ergänzt.
- P6: Ein Grund ist kein Beleg für die Ursache; ergänzt.
- P7: S14: Der Arm von haiku, sonnet und opus ist auch eine Wahl; ergänzt, dass der andere dieselben Zahlen gibt (A203, im Skript geprüft).
- P8: S14: ergänzt, dass kimi-k2.5 und deepseek-v3.2 in einem späteren Lauf abweichen.

Zweites Lesen der geänderten Sätze: nichts falsch, zwei Glättungen („the other 5“, „without the text its tool puts before a question“), beide im Wortlaut übernommen.

Nicht gelesen hat er das Bild von Abbildung 2, die Begründungen aus Lauf 2 und 3, die übrigen Abschnitte und das PDF.

### Arbeiten aus Frage 9 des Gutachtens eingesetzt, drei Reste erledigt, dreiundzwanzigstes Lesen, 27.12.2026

Wunsch des Nutzers („Ja“ auf: sechs Arbeiten in Abschnitt 2, zwei Sätze dort streichen, drei Reste der Review-Sitzung, PDF neu), nach `literatur-gutachten-2026-12-27.md` und `ANFRAGE_GUTACHTEN_REST.md`. Alt ist die Fassung auf `main` 4ca94be. Zusammenfassung und Einleitung sind unverändert.

Der ständige Leser (ein Sprachmodell) hat den Diff, Abschnitt 2, „Invalid answers“, die Tabellen 2, 4 und 5 und S15 gelesen, dazu die zitierten Stellen von Lotfi und Ghrayeb, Yan u. a. und Fish u. a. und die Zusammenfassungen von Porter und Hajiaghayi u. a.: kein Satz falsch. Er hat die Klammern in Tabelle 2 für die acht und Qwen4-35B-A3B aus den Rohdaten nachgezählt. Nicht gelesen: der Rest von Yan u. a. und Fish u. a., die Volltexte der drei älteren Arbeiten, die Rohdaten von Gemini, der übrige Artikel und das PDF. Seine Vorschläge, an den Quellen nachgesehen, ohne weiteres Lesen durch ihn:

- L1: Lotfi und Ghrayeb: das Ergebnis mit nachgefülltem Budget genannt.
- L2: Yan u. a.: 3 von 5 Läufen bei genannter Regel (dort Tabelle 5). Nicht übernommen: der Satz zum Fall, in dem die Regel nicht genannt ist; unsere Fragen nennen sie.
- L3: Fish u. a.: GPT-4 und „often“ ergänzt.
- L4: „We ask without earlier outcomes“ ergänzt.
- L5: Mitautoren von Hajiaghayi 2005: Eintrag der Harvard-Bibliothek (dash.harvard.edu) und Seite von Parkes, über eine Websuche am 27.12. (SNIP); die Titelseite selbst ist von hier nicht erreichbar.
- L6: Abschnitt 4 klarer. Dass die erste Zählweise vorher feststand, zeigt `agents/melden_gross.py` in auction f84ba72 (Aufbau von Versuch 42, vor den ersten Aufrufen).

Abbildung 4 ist neu gezeichnet: Das Skript rückt die Legende für den längeren Namen „Coordinator keeps“ ein; die Zahlen darin sind dieselben. Im Informationsblatt entfällt Qi u. a., weil der Artikel die Arbeit nicht mehr nennt.

Gestrichene Sätze:

- K-b3ead6: entbehrlich: Verhandlungen zwischen Modellen kommen im Artikel nicht vor.
- K-0ed39a: entbehrlich: Die Arbeit prüft ihre Regel in einer Simulation und fragt nicht nach wahren Angaben.
- K-8eee57: trägt: 4, „After the results were known we added a second way: such a round-run counts, and the buyer of that answer stays away“ und „For 4 of 64 comparisons of the eight the second changes whether a difference is shown“.

### Fünf Stellen gekürzt, drei Hinweise ergänzt, zweiundzwanzigstes Lesen, 27.12.2026

Wunsch des Nutzers („Ja, kürze die fünf Stellen, ergänze die Hinweise, PDF neu“), nach `ANFRAGE_KUERZEN.md` (1f, 1g, 2a, 2b, 2c, 2f) und deren Abschnitt 6 (Punkte a, b, d). Alt ist die Fassung auf `main` 6737db0. Zusammenfassung und Einleitung sind unverändert.

Der Fließtext hat jetzt 16442 Wörter statt 16646 (`kuerzungskarte.py abschnitte`), weniger Ersparnis als die geschätzten 564: Drei Hinweise kamen dazu, und die Einschränkungen in Abschnitt 8 und zu den fünf Stellen blieben.

Der ständige Leser (ein Sprachmodell) hat den Wort-Diff, die geänderten Absätze, Abschnitt 8, 6.5.3 und erstmals Zusammenfassung und Einleitung im heutigen Stand gelesen: keine Zahl falsch, am Anfang nichts falsch. Nicht gelesen: der übrige Artikel, die Anhänge und das PDF; die Ziehung mit 99.6 % hat er nicht nachgerechnet. Seine Vorschläge sind alle übernommen, ohne weiteres Lesen durch ihn:

- R1: Der Hinweis zur Einheit galt zu weit; jetzt nur für den Vergleich der Zeitkosten mit den Werten und nicht für gemma3-27b.
- R2: Arm D: in den Markt kommen die Zahlen der acht aus dem Versuch auf den großen Runden.
- R3: Zu Qwen4-35B-A3B steht wieder, dass die Zählung nicht der Regel zugeschrieben werden kann; bei den zwanzig Käufern „small rounds“; die Grenze von 5 Punkten steht wieder in der Liste des nachträglich Beschlossenen.
- R4: Die vollständige Liste in S10 nennt jetzt auch S9, S15 und die Wahl des nächsten Modells in S2.

Gestrichene Sätze:

- K-2a8cb3: entbehrlich: Die Absätze danach führen Aufträge mit zwei Schritten, Plätze und Rabatte ein.
- K-a00864: trägt: 6.1, „When the same answers are put together anew (decided on after the results of Table 2 were known)“; dass niemand die anderen kennt, sagt Abschnitt 8.
- K-d411cc: entbehrlich: Nebenergebnis ohne Folge für Rat oder Schluss; mit Intervallen in Tabelle S17.
- K-c08b32: trägt: 6.1, „so the count is not shown to come from the rule“.
- K-43c7ea: entbehrlich: Frage zur Überleitung.
- K-74dc8e: trägt: 6.5.1, „The gap between them is wide, and the threshold was set after seeing it. Near the line twenty say little“; ganz in S15.
- K-039c66: entbehrlich: trägt keine Aussage des Artikels; steht in S15.
- K-d9a509: trägt: Abschnitt 8, „come from 74 buyers in 30 rounds and are not independent“.

### Gutachten des Gemini-Advisors eingearbeitet und gekürzt, einundzwanzigstes Lesen, 27.12.2026

Wunsch und Zustimmung des Nutzers („Ja, arbeite die Textpunkte ein, kürze und erzeug das PDF neu“). Das Gutachten und die Einordnung P1 bis P15 stehen in `GEMINI_REVIEW_O71_20261227.md`. Eingearbeitet sind P1 bis P13 und die Rechnung zu 3.5; die Haupttabellen bleiben, wie sie sind (P14). Alt ist die Fassung auf `main` 6b66f6e.

Neu aus eigener Prüfung, nicht aus dem Gutachten: Abschnitt 4 nannte für alle Runden Dauern von 5 bis 120 s. Auf den großen Runden ist die Zeit bei 447 von 886 Aufträgen länger (bis 192.3 s), weil sie durch eine gezogene Erfolgsquote geteilt ist. Die Fragen nannten die richtigen Zeiten, der Artikel nicht. Steht jetzt in Abschnitt 4 und S16; kein Ergebnis ändert sich.

Neu im Repository von auction: `generator_artikel.py` (S16) und die Intervalle in `abstand_qwen4.py` (S2), Aussagen A150 bis A152; beide als Prüfungen „generator“ und „abstand“ in `tools/entwurf-pruefen.sh`. Gegenproben: 5 rot mit dem erwarteten Grund; ein weiterer Versuch war rot aus einem anderen Grund (die Zahl der Käufer, eine schärfere Prüfung greift vorher) und ist mit dem richtigen Grund wiederholt.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung der gekürzten Fassung von einem neuen frischen Agenten, einem Sprachmodell, der nichts anderes bekam. Frage, Aufbau, Befund, Offenes und Rat kamen an. Unklar waren „none repaired“ (jetzt „helped“), die günstigere Zählung allein in der Zusammenfassung (jetzt „otherwise shown for five“), „if only the buyers with an invalid answer are“ (jetzt „stay away“), wer in der Schlange wählt, welche zwei Rechnungen gemeint sind, wie viel bei gemeinsamem Prüfen übrig bleibt (jetzt „3 gain and 2 lose“) und ob die Runden erfunden sind (jetzt gesagt). Nicht übernommen: der Satz zu Google bleibt, und die verschiedenen Nenner bei fünf und acht sind im Satz genannt.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung noch einmal von einem weiteren neuen Agenten (Sprachmodell), nach den Vorschlägen beider Leser. Kein Widerspruch und kein Rechenfehler. Übernommen: wer in einer Runde antwortet, „unlike there“ bei den Einheiten, „3 of the eight“, „over all 80 rounds“, ein unverbundener Satzanfang. Nicht übernommen: Die Zusammenfassung sagt weiter nicht, dass eines der fünf nur auf kleinen Runden gefragt wurde (250 Wörter; die Einleitung sagt es). Diese letzten Änderungen hat kein Leser mehr gelesen.

Der ständige Leser (ein Sprachmodell) hat den Wort-Diff und die geänderten Abschnitte gelesen und die neuen Zahlen mit eigenen Skripten nachgerechnet: keine Zahl falsch. Nicht gelesen hat er Anhang B, S7, S11, S12, S14, S15, die Zählung von 56180 und das PDF; seine übernommenen Vorschläge stehen seitdem im Text, ohne weiteres Lesen durch ihn. Übernommen, jedes an der Quelle nachgesehen:

- P1: 6.3: „without any rule on payments“ widersprach den Listenpreisen; jetzt „at list prices and without a pivot payment“.
- P2: 6.4.2: Die 115 und 101 Antworten von opus stammen aus dem Werkzeug ohne die Texte; eine weitere kam über die API.
- P3: S16: Die Erfolgsquote ist in Schritten von 0.1 % gezogen, nicht in ganzen Prozent.
- P4: 6.5.3: Auch D' hat mit allen 8 zugleich eine Einschränkung (deepseek-v3.2).
- P5: Abschnitt 3: „gains“ brauchte einen Bezug (ein Auftrag, der sonst liegen bleibt).
- P6: Einleitung und Schluss: der Vergleich mit den kleinen Runden zählt jetzt dieselben sechs Modelle.
- P7: Sechs tote Verweise auf 6.4, seit gemma3-27b in S2 steht; der Bezug zu Saijo und anderen in Abschnitt 7.
- P8: S2: das Intervall auch mit in jeder Ziehung neu gewähltem nächsten Modell.

Gestrichene Sätze:

- K-a0be4e: trägt: Zusammenfassung, „none helped all eight“.
- K-4f33c0: steht kürzer da: „falls from 184 to 41“; die Gleichheit mit dem Preis des Anbieters sagt Abschnitt 3.
- K-a0bca8: Wegweiser; die Absätze danach und die Beiträge sagen es.
- K-e871de, K-a503f9: trägt: 6.2, „List prices also reach less than the pivot rule for 3 of the eight“, und Tabelle 4 mit jedem Intervall.
- K-c7b8e8: trägt: Einleitung, „with all 16 comparisons tested at once, 3 gain and 2 lose“; bei der anderen Zählweise bleiben es dieselben 4 der acht (S15), Abschnitt 4 nennt sie.
- K-2c8431: trägt: Beitrag 2, „in two calculations (averages, and a queue by the stated figures) and a trial of its own“.
- K-41f1b6: trägt: Abschnitt 3, „we only apply it to this setting“.
- K-53d46e: trägt: 6.5.2, „opus without the tool's text and the guidelines states it in 127 of 222 answers (203 with them)“; 6.4.2 verweist darauf.
- K-33953d, K-3618e1: entbehrlich: Zahlen in S2, dort jetzt mit Intervall; der Artikel zieht keinen Schluss mehr daraus.
- K-567eec, K-9e679b: entbehrlich: Einschränkungen eines Schlusses über den Aufrufweg, den der Artikel nicht mehr zieht; beide stehen in S2.
- K-ddff4c, K-3101bd: entbehrlich: der Artikel sagt nichts mehr über diesen Lauf; Lauf mit abgeschnittenem Nachdenken, in S2 mit Tabelle S2b.
- K-1e9848, K-dffcde: trägt: 6.4.2, „What a tool's text, or built-in reasoning to its own end, would do for the eight is open“; für Qwen4 in S2.
- K-679baa, K-b00fa7: trägt: 6.4.2, „Giving the eight a short system text of our own, room to reason, or both moves some of them up and some down“; Aufbau und Zählung in S3.
- K-9ddc02: steht anders da: „With a short system text or room to reason added it does so less often (S3)“.
- K-d1d5b3: entbehrlich: Vergleich zweier Versuche nach dem Überschuss, in S3 mit Tabelle S3c.
- K-6a6850: trägt: 6.1, „63.4 % cost their buyer nothing … still lose 1.83 to 59.23 % of the optimum“, und Abschnitt 7, „as most of those of the eight do“.
- K-2029c8: der Grund folgt aus Satz 1 (Abschnitt 3).
- K-9eda26: trägt: Tabelle 4, beide Intervalle von gpt-oss-120b enthalten die Null.
- K-2cd5d1: trägt: Tabelle 6 und 6.3, „below for nova-pro (by 13.04)“.
- K-83c1bc: trägt: Abschnitt 7, „mostly stated half or double the worth, though under the pivot rule they had stated the truth in almost every answer“.
- K-20fe3f, K-37e53b: trägt: Abschnitt 7, „resemble in part“; Einzelheiten zum Vergleich mit früheren Arbeiten; stehen in S10 und Tabelle C.5.

### Versuch 74 eingearbeitet (ohne Werkzeug), zwanzigstes Lesen, 27.12.2026

Wunsch und Zustimmung des Nutzers („Ja, arbeite Versuch 74 ein“). haiku, sonnet und opus haben die Frage der kleinen Runden über die API ihres Anbieters beantwortet, ohne Werkzeug und ohne Text davor. Die Aussagen A144 bis A149 stehen in `agents/README.md` von auction (Versuch 74); Tabelle S23b druckt `round74/artikel74.py`, das jede Antwort ein zweites Mal selbst liest. Neue Prüfung „versuch74“ in `tools/entwurf-pruefen.sh`; Gegenprobe rot mit dem erwarteten Grund (haiku 214 statt 213 im Zusatz: „1 lines missing“).

Geändert: Zusammenfassung, Einleitung, Tabelle 1, Kasten 3, Legende von Abbildung 3, 6.1, 6.4, 6.4.2, erste Grenze in Abschnitt 8, Schluss; im Zusatz S1, S3, S4, S8, S10; Informationsblatt.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung in der Fassung mit Versuch 74, von einem neuen frischen Agenten, einem Sprachmodell, der nichts anderes bekam. Frage, Befund und was über die fünf und die acht geklärt und offen ist, kamen an. Unklar waren „what else differs is open“ (jetzt „why the groups differ is open“), wer die wahren Zahlen kennt („a first-come queue given the true figures“), das doppelte „less“ im Beispiel (jetzt die drei Zahlen), der Maßstab von „not clear“ (jetzt genannt), welche fünf Modelle gemeint sind (jetzt mit Namen), der Unterschied der beiden APIs und dass Gemini und die großen Runden nicht ohne Werkzeug gefragt wurden (beides ergänzt). Sein Vorschlag, bei doppelter oder halber Zahlung sei die Wahrheit „no longer always best“, ging nicht wörtlich hinein: Das gilt nur für 16 und 5 der 74 Käufer; jetzt steht das Korollar da („half or double the true figures are a best statement“). Nicht übernommen: die Zahl fünf bei den Verträgen und „one on small rounds only“ in der Zusammenfassung (250 Wörter; beides steht in der Einleitung) und „Under all three rules, the result depended on the answers“ (schwächer als Tabelle 2 trägt).

Einschränkungen der alten Fassung, die es nicht mehr als eigenen Satz gibt:

- K-79f49f: trägt: Zusammenfassung, „why the groups differ is open“; dass beide zusammen wechseln, gilt nur noch zum Teil (Abschnitt 8, erste Grenze).
- K-620f63: trägt: Einleitung, letzter Absatz, „Whether what is left of the gap lies in the models, in reasoning (except for haiku), or in the platforms …“.
- K-5ff6bf, K-7fde79: entbehrlich: Zählung über opus im Werkzeug, die zeigen sollte, was ein Arm ohne Nachdenken zeigen würde; den gibt es jetzt für haiku. Die Zahlen stehen in S8 (Tabellen S21, S23b) und S13.
- K-ee4349, K-31c1d6: trägt: 6.4.2, „What a tool's text, or built-in reasoning to its own end, would do for the eight is open“; der Teil über die fünf ist durch Versuch 74 überholt.
- K-82731a: trägt: 8, „the Gemini models were called through their tool alone, and the eight never through a tool“; für haiku überholt.
- K-50c784: trägt: Schluss, „Whether what is left of the difference lies in the models, in reasoning (except for haiku), or in the platforms and the settings of a call, no trial separates“.

Der ständige Leser (ein Sprachmodell) hat die geänderten Stellen gelesen und Versuch 74 mit eigenem Skript aus `v74.tgz` nachgezählt: keine Zahl falsch; den Überschuss und die Intervalle hat er nur mit `artikel74.py` geprüft, nicht auf eigenem Weg. Übernommen, jedes an der Quelle nachgesehen:

- P1: Zwei Sätze waren überholt: im Informationsblatt „vary together“, in S1 die Liste der Arme, die auch ohne Zahlung gefragt wurden (dort fehlte schon vorher gemma3-27b).
- P2: „in every answer but two“ (6.1) gilt nur im Werkzeug; ergänzt.
- P3: „That is how seven of the eight were called too“ ging zu weit: Den sieben wurde nichts abgeschaltet, und das Modell fehlte in dem, was verschieden ist. Jetzt sagt der Satz, was sie nicht hatten und nicht meldeten.
- P4: „does not rest on the tool“ (6.4.2) sagte mehr als der Versuch: Er zeigt, dass die drei das Werkzeug nicht brauchen, nicht, was es bei den acht täte. Neu gefasst.
- P5: „What is left are …“ gilt nur für haiku; bei sonnet und opus bleibt Überlegen vor der Antwort. Eingeschränkt, zuerst nur in 6.4.2, nach dem zweiten Durchgang auch in Einleitung, Abschnitt 8, Schluss und Informationsblatt („in reasoning (except for haiku)“).
- P6: Ergänzt sind die Einstellungen `disabled` und `between_tools` (S1), Tag und Rechner (6.4.2), die neue Zeile von Tabelle 1 in S1, die Arme nach den Ergebnissen in S10 und sonnet bei den Vorhersagen in S8.
- P7: Gekürzt: der Absatz über opus ohne Nachdenken im Werkzeug und die Wiederholung in „Taken together“.
- P8: Zweiter Durchgang zu den geänderten Sätzen: keine Zahl falsch. Aus der Liste „Decided after the results“ ist die Zählung von opus ohne Nachdenken gestrichen, die im Artikel keine Stelle mehr hat. Übernommen: der Bezug von „it“ in der Einleitung, „in that order“, zwei Verweise auf eine gestrichene Stelle (jetzt S8, S13) und die Aufzählung wie in P5. „101 of 595“ steht jetzt in S13 und wird dort von `saetze_artikel.py` geprüft. Die Fassung mit diesen vier Änderungen hat er nicht noch einmal gelesen, ebenso nicht `allaussagen-paper1.md`, das PDF und die Bilder. 16000 (höchstens Ausgabe-Tokens, S3) steht in `agents/README.md`, Versuch 74, und ist der Zahlenprobe als erlaubt genannt.

### Versuch 73 eingearbeitet, achtzehntes Lesen, 26.12.2026

Anlass: `knowledge/o71/ANFRAGE_VERSUCH_AUSRECHNEN_GROSS.md`; der Nutzer gab Probe und Serie frei und nach dem Ergebnis das Einarbeiten („Dann machen wir es doch hier“, nach der Frage, ob das Ergebnis mit beiden Lesern und neuem PDF in den Artikel soll). Alt ist die Fassung auf `main` 79cea83. Die Aussagen stehen als A131 bis A141 im README von auction („Trial 73“).

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung der neuen Fassung von einem neuen Leser (Sprachmodell), einmal, vor den letzten Änderungen. Frage, Befund und Rat zum Testen kamen an. Unklar waren „contracts“ in der Zusammenfassung ohne den fehlenden Markt (jetzt „no market mentioned“), der Wert der Warteschlange in der Einleitung (jetzt 96.24 %), wer in der Schlange wählt (jetzt „Choosing suppliers themselves“), und „can help“ für eine Rechnung (jetzt „could have helped“). Nicht übernommen: ein anderer letzter Satz der Zusammenfassung (diese Fassung hat der Nutzer gewählt) und das vierzehnte Modell schon im ersten Absatz.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung noch einmal von einem weiteren neuen Leser (Sprachmodell), nach dem zweiten Durchgang des ständigen Lesers. Frage, Befund, Rat und die Stärke des Belegs („shown for five“) kamen an. Zwei Mängel, beide behoben: In der Einleitung fehlte beim Überschuss „on rounds with all answers valid“, so dass der zweite Halbsatz zu widersprechen schien, und dass der Markt aus den Antworten geräumt wird (jetzt „Cleared with these figures“); in der Zusammenfassung war „only worked out“ schwer zuzuordnen (jetzt „asked only to work out figures“). Diese zwei Sätze hat danach niemand mehr gelesen.

Der ständige Leser (ein Sprachmodell) hat den Wort-Diff, das README zu Versuch 73, S4, S9, S10 und B.6 gelesen und S9c und S9d für alle acht auf eigenem Weg nachgerechnet; alles stimmt. Übernommen:

1. Schwer: „above the informed queue for each of the eight“ hält der zweiten Zählweise des Artikels nicht stand. Bleiben Käufer mit ungültiger Antwort weg, ist es für fünf gezeigt (D) und für sechs (D'). Mit eigenem Skript nachgerechnet (`agents/round73/ungueltig73.py`), dieselben Punktwerte. Es steht jetzt in Zusammenfassung, Einleitung, 6.5.3, 7, 8, 9 und als Tabelle S32b in S15.
2. „also with all 8 tested at once“ gilt für mistral-large-3 nur an der Grenze und hängt von der Ziehung ab; in 6.5.3 gestrichen, in S9 gesagt.
3. 7: „slips in the arithmetic“ war falsch; meist fehlt ein Teil der Summe, oder die Antwort ist nicht lesbar.
4. 7: verglichen wird jetzt mit denselben Verträgen (B), nicht mit den angegebenen Zahlen; „Under every rule seven of the eight stayed below“ steht wieder beim Rat zur Regel.
5. 6.5.3: „changes little“ jetzt als Zahl für den Überschuss (unter 2 Punkte, in beiden Zählweisen); die wahren Angaben bewegen sich bis 14.5 Punkte (S9).
6. 6.5: Der letzte Teil betrifft auch die acht.

Zweiter Durchgang: Der ständige Leser hat die Fassung danach im Wort-Diff ganz gelesen und fünf Stellen berichtigt, alle übernommen: 38.47 statt 36.82 Punkte in 6.4.2 (ein Fehler aus meiner Kürzung), „less than 2 points“ und „at least six“ für beide Zählweisen, der Bezug beim Kostenvergleich in 7, und in der Zusammenfassung „rounds in which every answer was valid“ und „averages replacing stated costs of time“. Danach kamen auf den Nachtrag der Review-Sitzung zwei Grenzen in 7, 8 und 9 hinzu (kein Programm hat die Zahlen bisher gemeldet; die Fragen nennen weder Regel noch Ziel), und 6.5.3 wurde um Doppeltes gekürzt. Diese letzten Änderungen hat danach niemand mehr gelesen. Umfang: Zusammenfassung 250 Wörter wie vorher, 1 bis 9 21052 statt 20959 Wörter (`wc -w`, mit Tabellen).

**Aussagen, geändert:**

- A90. Rat (neu gefasst): Den Agenten die Zahlen nur ausrechnen lassen, und ein Programm meldet sie. Bringt: Auf den 80 großen Runden liegt der Pivot-Markt mit diesen Zahlen bei jedem der acht 1.97 bis 3.76 Punkte über der informierten Schlange, für fünf auch, wenn Käufer mit ungültiger Antwort wegbleiben. Kostet: 0.20 statt 0.42 USD je 1000 Aufrufe (kein Aufruf nutzte einen Cache). Nicht gemessen: Zahlen, die der Agent schätzen muss, und ein Eigentümer, der andere Verträge angibt als seine. [Einheit: Betrag (Überschuss in Punkten des Optimums und USD je 1000 Aufrufe); Nenner: 80 große Runden je Modell, drei Läufe; Art: Rat; Vergleich: ungleich (D und B unterscheiden sich in Ziel, Markt und Regel zugleich)]

**Gestrichen:**

- K-158fc2, K-b030e0, K-9b06f4, K-083cc6: entbehrlich: Die Rechnung auf den kleinen Runden ist durch den Versuch auf den großen ersetzt; sie steht noch in 6.5.3 und S9.
- K-eab233: entbehrlich: Die drei Änderungen folgen in der Einleitung je mit eigenem Absatz.
- K-6860a3, K-baf6ba, K-b65ecb: entbehrlich: Arm D' fragt genau das; der Markt liegt auch mit seinen Zahlen über der Schlange (6.5.3).
- K-453a39: entbehrlich: Der Vergleich auf den kleinen Runden steht in Tabelle S9a, auch der Zusatz zu mistral-large-3.
- K-c3ab24, K-839362: trägt: 6.5.3, „a single round can fall to 8.3 % of its optimum“; die Zahlen der kleinen Runden stehen in S9.
- K-654d51: trägt: 7, „Under every rule seven of the eight stayed below the informed queue. And the surplus does not say who keeps it“.
- K-3311d9: entbehrlich: steht mit den vier Zahlen und ohne genannte Ursache in S9, erster Absatz; 6.5.3 verweist für den Unterschied von A zu den angegebenen Zahlen dorthin.
- K-ed257b: entbehrlich: Welches Modell sich wie weit bewegt, steht in Tabelle S3b; der Satz nennt weiter den größten Betrag.
- K-30c2d7: trägt: 7, „whoever uses averages has to tell the agents, and what they state then is not measured“.

### Nachtrag 3 der Gutachten eingearbeitet, siebzehntes Lesen, 26.12.2026

Anlass: `knowledge/o71/ANFRAGE_GUTACHTEN_GEMINI.md`, Nachtrag 3 (Bitten 17 bis 20, Gutachten von Gemini Carbon und Qwen4); der Nutzer: „Ja, arbeite alles ein und erzeug das PDF neu“. Alt ist die Fassung auf `main` f4b1a85. Die Rechnungen stehen als A127 bis A129 im README von auction, der Rat als A90 unten.

Dazu Nachtrag 4 (die Entscheidung des Nutzers, wie sie die Review-Sitzung weitergab): in Zusammenfassung und Schluss den Satz zur Warteschlange kürzen; so geschehen.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung der neuen Fassung von einem neuen Leser (Sprachmodell), einmal, vor den letzten Änderungen. Frage, Befund und Rat kamen an, auch dass der Markt mit ausgerechneten Zahlen nur gerechnet ist. Unklar war „Asked there only to work the figures out“ (jetzt „With figures the eight only worked out there from contracts“) und was in den Verträgen steht (jetzt „each the sum of at most two amounts“). „Leaving the market out of the question does more“ war ihm zu stark (gestrichen, auch der ständige Leser). Nicht übernommen, weil anderswo erklärt oder ohne Platz: die Namen der fünf vor ihrer ersten Nennung, das vierzehnte Modell, die verschiedenen Sechsergruppen, Verluste unter den zwei anderen Regeln in der Einleitung.

Der ständige Leser (ein Sprachmodell) hat den Wort-Diff, Nachtrag 3, A127 bis A129 und die Umgebung der Änderungen gelesen. Er hat Tabelle S9a ganz und von Tabelle S36 die großen Runden für fünf Modelle auf eigenem Weg nachgerechnet; alles stimmt. Übernommen, seine neuen Zahlen am Skript nachgesehen (`agents/gegenproben.py ausrechnen` druckt sie jetzt):

1. Abschnitt 7: Der Rat stützt sich auf die wahren Zahlen, nicht auf die ausgerechneten; jetzt „as far as the figures are right“, und mit der Grenze, dass ein Agent anders antworten kann, wenn er vom Markt weiß.
2. 6.5.3: Fehler in D kosten im Mittel wenig, eine einzelne Runde kann ein Viertel verlieren (74.6 %).
3. 6.5.3 und S9: Mit allen 8 Vergleichen zugleich berührt das Intervall von mistral-large-3 die Null.
4. 8: Der Satz zur Zahlung steht unter der Pivot-Regel; „neither can happen“ statt „it cannot be“.
5. 6.4.1: Das Kriterium zählt Abweichungen, nicht Überschuss; ohne diesen Zusatz widersprach der gekürzte Satz dem davor.
6. 5, 6.4.2, 6.5.2, 7 und 8: Wortlaut; der neue Absatz steht jetzt am Ende von 6.5.3.
7. Zweiter Durchgang: fünf missverständliche Stellen in Zusammenfassung, Einleitung, 6.5.3 und Schluss, alle nach seinem Vorschlag; sachlich falsch fand er nichts mehr.

Nicht übernommen: im Schluss „three when all comparisons are tested at once“ (steht in Einleitung und 6.2). „differs only for deepseek-v3.2“ (6.5.2) an den Daten nachgezählt: Die Richtung ist bei den sieben anderen gleich.

Nicht gelesen hat er die Räumungen selbst (er nahm das gespeicherte Feld), in Tabelle S36 die kleinen Runden und drei Modelle, den unveränderten Rest, die Bilder und das PDF. Im zweiten Durchgang las er die danach geänderten Sätze; die fünf Berichtigungen daraus hat er nicht noch einmal gelesen.

Sätze der alten Fassung, die es nicht mehr gibt:

- K-e39e27: trägt: Zusammenfassung, „Language-model agents increasingly request scarce computing capacity“.
- K-d89dde: trägt: Zusammenfassung, „Simpler payment rules, average costs of time and, on small rounds, other questions about the market helped some; none repaired all eight“.
- K-dfafcc: trägt: Einleitung, dritter Beitrag, „scaled and shifted payments, an inert sentence, no payment, and contracts whose amounts add up to the true figures“.
- K-805dc5: trägt: 6.5.2, „It fits the reading that they answer an unknown payment as if it charged what is stated“.
- K-281e9e: trägt: Zusammenfassung, „Do models give it?“.
- K-93adb3: trägt: 9, „six chose their supplier far worse than a program did from their stated figures. With that room, six (not the same six)“.
- K-1d3962: entbehrlich: Die Legende von Figure 3 nennt Achsen und Runden.
- K-b3d269: trägt: 4, „The yardstick is the informed queue“, mit 96.24 %.
- K-ff60e5: entbehrlich: Überleitung.
- K-051233, K-842544: trägt: 6.4.1, „By the criterion we had written down before the calls it does so for nova-pro only“; das Kriterium steht in S1.
- K-bcd395, K-adfaa4: trägt: 6.4.2, „In 24 of the 27 pairs of model and other question asked in this way“ und „the other 3 have fewer true statements without them“; welche es sind, steht in S8.
- K-4eea85: trägt: 6.5.3, „Under pay-as-bid with the same contracts (C) they seldom do (Table 9)“.
- K-c60131: trägt: 7, „80 rounds and three runs showed no difference for gpt-oss-120b“, nach „test them under each rule“.
- K-7a7047: trägt: 7, „with zero the market would lose most of its surplus even at true worths“; die Zahlen stehen in 6.3.
- K-62c0cc: trägt: 2, „GPT-4o, and in a smaller grid two other models, bid below the value under first-, second- and third-price rules alike“.
- K-27e0df: trägt: 6.4.2, „which the server ended after 2048 tokens in all 148 answers“.

### Das Gemini-Gutachten eingearbeitet, sechzehntes Lesen, 26.12.2026

Anlass: `knowledge/o71/ANFRAGE_GUTACHTEN_GEMINI.md` mit Nachtrag 1 (Bitten 1 bis 16); der Nutzer: „Ja, arbeite alles ein und erzeug das PDF neu“. Alt ist die Fassung auf `main` f332826. Die Rechnungen stehen in S15 und als A122 bis A126 im README von auction (`agents/gegenprobe_ungueltig.py`, `agents/gegenproben.py`).

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung der neuen Fassung von einem neuen Leser (Sprachmodell), einmal. Frage, Befund und Rat kamen an; keine harten Widersprüche. Unklar war „invalid answers are counted another way“ (jetzt „when rounds with an invalid answer are not left out“). „As in this example“ war ihm klar, dem ständigen Leser stand das Beispiel zu weit weg (jetzt „as in the example above“). Nicht übernommen, weil kein Platz in 250 Wörtern oder anderswo gesagt: dass „points“ und „valid answers“ erst in der Einleitung erklärt sind, dass die Namen der fünf dort nicht einzeln stehen, und dass je Modell gewählt alle acht nahe an die informierte Schlange kommen (6.3). Diese drei Stellen und „of answers“ statt „of their answers“ hat nach der Änderung kein frischer Leser mehr gelesen.

Der ständige Leser (ein Sprachmodell) hat den Wort-Diff, S15 und die Umgebung der Änderungen gelesen, danach in einem zweiten Durchgang die Sätze, die aus seinem Bericht entstanden. Übernommen, jedes am Code oder an der Tabelle nachgesehen:

1. „1 or 3 places“ hat nur der große Anbieter (Abschnitt 4), nicht jeder; berichtigt in S15, Tabelle S33 und Abschnitt 8.
2. Abschnitt 7: „tell the agents“ und „the question stays as it is“ widersprachen sich; jetzt „should still ask for the costs of time“.
3. 6.3: nova-pro liegt nach dem Schätzwert weiter über der informierten Schlange; nur der gezeigte Unterschied fällt weg.
4. 6.1 nennt jetzt auch 2 statt 3.
5. Tabelle S3c ergänzt: Der Satz zum Überschuss des gekreuzten Versuchs hatte nach dem Kürzen keine Tabelle mehr.
6. S4, S10 und Abschnitt 4: In 6.4 zieht nur ein Intervall Käufer (gemma3-27b auf zwei Wegen); die anderen ziehen Runden. Das stand vorher falsch da.
7. 6.4.2: Die Vorhersage „the two parts carry the gap“ kam für die acht gar nicht, die andere zum Teil.
8. Abschnitt 8: die Rechnungen von S15 stehen unter „Decided after the results“; „asking truthful agents may gain more“.

Nicht übernommen: die Zeit des Lösers in Abschnitt 8 (steht für eine Runde in 6.3).

Danach, ohne neues Lesen: ein Satz in Abschnitt 8, „Theory“, mit Rothkopf 2007 und Ausubel und Milgrom 2005 (beide ABS, Bitte 16; Zusammenfassungen und Angaben in OpenAlex und Crossref selbst nachgesehen). In Abschnitt 3 steht keine der beiden: Den Fehlbetrag unter Nachlässen nennt keine der zwei Zusammenfassungen. Die Zahlen 1920 (Runden-Läufe der acht je Regel) und 5000 (Ziehungen) in S15 drucken jetzt die Skripte; die Prüfkette braucht für die Zahlen von Tabelle S35 weiter `ASE_QUELLEN` mit der Ausgabe von `agents/gegenproben.py zeitkosten`.

Nicht gelesen hat er die unveränderten Teile, Abschnitt 2, die Bilder und das PDF; die Intervalle von S15 hat er nicht nachgerechnet. Die letzten Änderungen aus dem zweiten Durchgang (Punkte 6 und 7, Legende von S3c) hat er vorgeschlagen und nicht noch einmal gelesen.

Sätze der alten Fassung, die es nicht mehr gibt:

- K-30e0c9, K-25b309: entbehrlich: Welche fünf es sind, steht in Tabelle C.5, zweiter Teil; der Satz nennt weiter die Zahl fünf und den Fall, der die Erklärung widerlegt.
- K-fcfc7e: trägt: Einleitung, „with seven of the eight it falls below it“, und 6.3, „This comparison is not like with like, since the buyers of the informed queue know their true figures“.
- K-7435d5: entbehrlich: Einzelheit je Arm, jetzt mit Tabelle S3c in S3.
- K-ae9fd7, K-d2b08b: trägt: 6.4.2, „Of the two outcomes we had predicted, the one for a gap that rests on these two parts did not come for the eight“; die Schwellen stehen in S3.
- K-daf12e: trägt: 7, „A test under the pivot rule therefore does not show what a wrong description would do. A missing one matters too“.
- K-3d25f8: trägt: 6.5.2, „gemini-hydrogen-low follows a scaled payment too and still states the truth here“.
- K-79fefd: trägt: 6.4.2, „None of these differences is shown to come from the texts: the two were removed together“.
- K-729f67, K-3758f2: trägt: 8, „In B, C and D the contracts state every amount; figures an agent has to estimate from a task are another question“.
- K-2bcc94: trägt: 6.5.3, „departs under pay-as-bid (C)“.
- K-0b8cde: trägt: 7, „gpt-oss-120b understates most often, and more often still under pay-as-bid (Table C.5)“.
- K-348f30: trägt: 6.1, „while under pay-as-bid one round with sonnet ends at 100, 96.4 and 17.9 % of its optimum: there one run says little about a single round“; die Zahlen dazu in S10.

### Die Ratschläge von Abschnitt 7 mit ihrem Preis (L#138)

- A65. Rat: Den Agenten zuerst prüfen, mit Fragen, deren wahre Antwort bekannt ist, und die Meldungen vieler Runden zuteilen. Bringt: mit zwanzig Käufern in mindestens 99.6 % der Ziehungen dasselbe Urteil wie alle Antworten eines Modells. Kostet: nicht gemessen. Nicht gemessen: wie viele Runden der zweite Test braucht und die Fehlerraten nahe 90 %. [Einheit: Anteil der Ziehungen; Nenner: 10 000 Ziehungen je Modell, 11 Modelle; Art: Rat; Vergleich: keiner]
- A66. Rat: Die Regel nach den Agenten wählen, die kommen. Bringt: 4 der acht gewinnen mit mindestens einer der zwei einfacheren Regeln Überschuss. Kostet: Unter pay-as-bid behalten die Käufer in mindestens 77 der verglichenen 79 oder 80 Runden weniger. Nicht gemessen: wie viele Runden die Wahl braucht. [Einheit: Anteil (Überschuss in % des Optimums), gezählt nach Modellen; Nenner: 8 Modelle, je 69 bis 80 große Runden; Art: Rat; Vergleich: gleich (dieselben Runden je Modell, Intervalle)]
- A67. Rat: Sind die Zeitkosten falsch gemeldet, Mittelwerte einsetzen, die Frage aber behalten. Bringt: mehr Überschuss für 6 der acht. Kostet: Mit wahren Werten fehlen 3.19 Punkte, und eine wahre Meldung ist nicht mehr für jeden Käufer eine beste. Nicht gemessen: was die Agenten melden, wenn man ihnen die Mittelwerte sagt (es ist eine Rechnung mit Meldungen für den Pivot-Markt), und Mittelwerte, die nicht aus unserem Generator stammen. [Einheit: Anteil (Überschuss in % des Optimums), gezählt nach Modellen; Nenner: 80 große Runden; Art: Rat; Vergleich: gleich (dieselben Runden und Meldungen)]
- A90. Rat: Oder den Agenten die Zahlen nur ausrechnen lassen, ohne den Markt zu nennen, und ein Programm meldet sie. Bringt: Mit den so ausgerechneten Zahlen erreicht der Pivot-Markt der kleinen Runden bei jedem der acht 99.43 bis 100.00 % des Optimums, gefragt unter der Pivot-Regel zu denselben Verträgen 66.87 bis 99.51 %. Kostet: nicht gemessen; der Eigentümer braucht ein Programm, das meldet, und der Koordinator sieht nicht, ob es so geschieht. Nicht gemessen: ein Markt, der so läuft; Zahlen, die der Agent schätzen muss; die großen Runden. [Einheit: Anteil (Überschuss in % des Optimums); Nenner: 84 bis 90 Rundenläufe je Modell in D, 77 bis 90 in B; Art: Rat; Vergleich: ungleich (D nennt weder Markt noch Ziel noch Zahlung)]
- A68. Rat: Oder die Agenten selbst wählen lassen, mit Platz zum Denken. Bringt: 6 der acht kommen der informierten Schlange auf 5 Punkte nahe. Kostet: auf den kleinen Runden mit Platz zum Denken im Median 485 bis 6717 Ausgabe-Tokens je Aufruf, wo 7 der acht vorher 71 bis 98 schrieben; für das Wählen selbst nennt der Artikel „longer answers“ ohne Zahl. Nicht gemessen: ob man vorher sieht, welcher der zwei Wege für ein Modell der bessere ist. [Einheit: Anteil (Überschuss in % des Optimums) und Tokens je Aufruf, Median über Aufrufe; Nenner: 80 große Runden, für die Tokens 222 Antworten je Modell aus drei Läufen; Art: Rat; Vergleich: ungleich (Wählen auf großen, Tokens auf kleinen Runden)]
- A69. Rat: Die Regel nennen und richtig nennen. Bringt: 3 der fünf Modelle melden bei halb oder doppelt beschriebener Zahlung meist den halben oder doppelten Wert, sonst fast immer den wahren. Kostet: nicht gemessen. Nicht gemessen: was die falschen Meldungen den Markt kosten. [Einheit: Anteil der Antworten, gezählt nach Modellen; Nenner: 5 Modelle, kleine Runden; Art: Rat; Vergleich: gleich (dieselben Käufer, andere Beschreibung)]

## Umbau zur dünnen Fassung (27. Dezember)

Gegen den Stand 9e48ea7. 378 Sätze der alten Fassung haben keinen ähnlichen Satz im neuen Entwurf, 252 davon stehen im Zusatzmaterial. Die Zeilen mit mehreren Kennungen sind je Abschnitt vergeben, nachdem die Sätze des Abschnitts durchgesehen waren; einzeln steht, was eine Aussage des Haupttexts betrifft.

- K-01e3dd („On small rounds three of the five …“): entbehrlich: Abschnitt 6.3 sagt es mit den Zahlen; die Zusammenfassung sagt nur „partly open“.
- K-a035c8 („with room to reason, six (not the …“): entbehrlich: der Vergleich mit Platz zum Überlegen steht in S19 und S18; Zusammenfassung und Schluss nennen dieses Ergebnis nicht mehr.
- K-04c7e5 („Asked only to work out figures from …“): entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9; die Zusammenfassung nennt ihn nicht mehr.
- K-e44c87 („Under all three rules, a market is …“): trägt: Zusammenfassung, „A coordinator should ask plainly and test the agents first“.
- K-a06a18 („What pay-as-bid added went to the coordinator, …“): trägt: Einleitung, „What pay-as-bid added went to the coordinator, not to the buyers (Section 6.2)“; „in nearly every round“ steht in 6.2.
- K-25ffac („We also let the agents themselves act …“): entbehrlich: die Schlange der Agenten steht in S18, kein Ergebnis davon im Haupttext.
- K-74f9fd („Asked to choose a supplier, 6 of …“): entbehrlich: wie K-25ffac, S18.
- K-9a84a2 („the other two came that close when …“): entbehrlich: wie K-25ffac, S18.
- K-aeaecd („Another question about the market makes none …“): entbehrlich: mit Versuch 75 und 76 überholt; 6.3 sagt je Fassung, wie viele 95 % erreichen.
- K-e3ab54 („On the small rounds, where they first …“): trägt: 6.3, „none of the eight exceeds 75.0 % true statements (small rounds, the permission kept)“.
- K-2cea2f („We told the figures as contracts and …“): entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9.
- K-4799a1 („And the five are not always truthful: …“): trägt: Abschnitt 5, „The truth is not every model's answer without a payment“ mit beiden Zählungen.
- K-d41e63 („So for these three, on these rounds, …“): trägt: 6.3, „What sets the five apart from the eight is settled only in part“.
- K-a14dd3 („Whether what is left of the gap …“): trägt: 6.3, letzter Teil, „these we cannot separate“.
- K-6f6285 („What a true statement rests on (Sections …“): trägt: Einleitung, Beitrag 3; die Vorhersagen in Abschnitt 7 und S10.
- K-f3ce24 („Bichler, Shabalin and Wolf [2013 (ABS)] find …“): entbehrlich: die Quelle ist gestrichen; sie trug den Absatz über Versuche mit Menschen, nicht unsere Ergebnisse.
- K-d18190 („Pricing menus for latency [McDougall and Sankaralingam, …“): entbehrlich: zwei Arbeiten ohne Auktion, gestrichen; der Absatz über Rechenleistung nennt weiter die nächsten Arbeiten.
- K-dba138 („"Markets, Not Planners" [X. Liu et al., …“): entbehrlich: gestrichen; keine Aussage des Artikels stützt sich darauf.
- K-285c4e („Six recent models were poor at forecasting …“): entbehrlich: gestrichen; dass die Lieferer feste Preise haben, steht in Abschnitt 3 als Annahme.
- K-742370 („You do not know their orders. …“): trägt: Abschnitt 4, „The model is not given the others' orders“; Wortlaut in Anhang B.2.
- K-45cfa1 („It is not given the others' orders …“): trägt: Abschnitt 4, „it does not say which statement is best“ und „The model is not given the others' orders“.
- K-26628f („The system text of the crossed trial …“): entbehrlich: der gekreuzte Versuch steht im Zusatzmaterial (S3, S19); sein Text mit Beschreibung in Anhang B.5.
- K-0c378b („Its market reaches 92.92 % of the …“): trägt: Abschnitt 6.1, „no difference of its market from the informed queue is shown (Table C.6)“.
- K-888bcf („"Coordinator keeps": what the buyers pay less …“): entbehrlich: Erklärung einer Spalte, die mit Abbildung S2 nach S11 gegangen ist.
- K-ec01ae („under list prices these are the quantity …“): entbehrlich: Erklärung einer Spalte, die mit Abbildung S2 nach S11 gegangen ist.
- K-f6a6e0 („"Orders not done" is no loss by …“): entbehrlich: Erklärung einer Spalte, die mit Abbildung S2 nach S11 gegangen ist.
- K-2635a2 („What is left of the gap between …“): trägt: 6.3, letzter Teil, „these we cannot separate“.
- K-b99784 („no arm removes that sentence. …“): entbehrlich: seit Versuch 75 falsch; zwei Arme lassen den Satz weg oder ersetzen ihn (Abschnitt 6.3), auf den großen Runden bleibt er: 7, „One wording under the other rules“.
- K-eb90b1 („their counts elsewhere come from one framing, …“): trägt: 7, „The figures of Tables 2 to 4 hold for a question that grants the permission“.
- K-6edae0 („Its questions, D' included, name neither rule …“): entbehrlich: der Versuch mit Verträgen steht im Zusatzmaterial (S9), seine Grenzen in S10; 7 nennt nur, dass er es gibt.
- K-f53446 („The two arms of the agent queue …“): entbehrlich: die Arme der Schlange stehen im Zusatzmaterial (S18), ihre Grenze in S10; der Haupttext nennt kein Ergebnis davon.
- K-a21a09 („An invalid answer takes its pair out …“): entbehrlich: wie K-f53446, S18 und S10.
- K-49cd96 („How the eight would do in the …“): trägt: Abschnitt 7, „with room to reason ran only on the small rounds“.
- K-f7f2b0 („There three of the five stayed truthful …“): trägt: 6.3, letzter Teil, mit den Zählungen; der Schluss nennt es nicht mehr.
- K-c1b599 („Whether what is left of the difference …“): trägt: 6.3, „settled only in part“, und die Zusammenfassung, „partly open“.
- K-f484dd („In a queue without the market and …“): entbehrlich: die Schlange der Agenten steht in S18, kein Ergebnis davon im Haupttext.
- K-410b28 („With that room, six (not the same …“): entbehrlich: wie K-f484dd, S18.
- K-f44b16 („Which of these ways suits which model …“): entbehrlich: die Wege, unter denen man wählen müsste, nennt der Schluss nicht mehr; der Rat ist jetzt für alle acht derselbe.
- K-2d1246 („By the estimates, one change brought the …“): entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9, der Schluss nennt ihn nicht.
- K-e7ed2b („With the payment left out, two of …“): trägt: Abschnitt 5, „The truth is not every model's answer without a payment“ mit beiden Zählungen.
- K-d5a158 („With only contracts to add up, haiku, …“): entbehrlich: steht in S9; der Schluss nennt den Versuch mit Verträgen nicht.
- K-70b395 („Under all three rules, a market is …“): trägt: Einleitung, „Asking pays only if the agents answer well“.
- K-beffcd („- Supplementary material: the counts, probes, machines …“): trägt: die Übersicht der Anhänge nennt die Teile S1 bis S19 in kürzerer Form.
- K-8ab20b, K-769b57, K-9db185, K-7d0a59, K-84c6f5: entbehrlich: Aufbau und Vorhersagen der Kontrollen stehen ganz in S17; der Haupttext nennt die Zahlungen, die 16 und 5 Käufer, an denen man sie unterscheidet, und dass Ausrechnen und Rückrechnen nicht getrennt sind (alter Abschnitt 5).
- K-5c6b58, K-fa87fc, K-37389d, K-4908ff, K-507d6c: entbehrlich: Aufbau und Vorhersagen der Kontrollen stehen ganz in S17; der Haupttext nennt die Zahlungen, die 16 und 5 Käufer, an denen man sie unterscheidet, und dass Ausrechnen und Rückrechnen nicht getrennt sind (alter Abschnitt 5).
- K-992fc0, K-0d4a4a, K-8ef6dd, K-5ff9e4: entbehrlich: Aufbau und Vorhersagen der Kontrollen stehen ganz in S17; der Haupttext nennt die Zahlungen, die 16 und 5 Käufer, an denen man sie unterscheidet, und dass Ausrechnen und Rückrechnen nicht getrennt sind (alter Abschnitt 5).
- K-fa15ae, K-6f9280, K-121e7f, K-9751b7, K-3fdb5c: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-a7cb53, K-a91e19, K-c715f1, K-a68cf0, K-d0376b: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-1691a7, K-56ceb5, K-0163d0, K-33257d, K-ef280b: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-a6c735, K-0e29ef, K-947e91, K-7b6ec1, K-f4f9ed: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-42c8a0, K-98892d, K-5a77f3, K-4c933a, K-872a80: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-e6d5b8, K-f597e1, K-cdf02e, K-51c196, K-be29d9: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-6c740d, K-10da3a, K-2b3b38, K-7f63a2: entbehrlich: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis (alter Abschnitt 6.3).
- K-cce436, K-ebb6b7: entbehrlich: Überleitung des alten Abschnitts 6.4, jetzt in S19 (alter Abschnitt 6.4).
- K-c3b4ce, K-ac6adc, K-956a79, K-3aa77e, K-a2add7: entbehrlich: steht in S19; Abschnitt 6.3 sagt dazu nur „none of the eight exceeds 75.0 %“ und zählt den Überschuss nach Intervallen (alter Abschnitt 6.4.1).
- K-e08366, K-81f741, K-13be8d, K-32165c: entbehrlich: steht in S19; Abschnitt 6.3 sagt dazu nur „none of the eight exceeds 75.0 %“ und zählt den Überschuss nach Intervallen (alter Abschnitt 6.4.1).
- K-73b4ec, K-d2c4a1, K-b97b91, K-ac3327, K-dbffd9: entbehrlich: steht in S19; Abschnitt 6.3 sagt „settled only in part“ und „these we cannot separate“ und führt keine Ursache (alter Abschnitt 6.4.2).
- K-cfe99d, K-0e8ef5, K-7a52a9, K-140dd0, K-d68e6c: entbehrlich: steht in S19; Abschnitt 6.3 sagt „settled only in part“ und „these we cannot separate“ und führt keine Ursache (alter Abschnitt 6.4.2).
- K-b038c1, K-9fc701, K-677125, K-da3b17, K-660fa7: entbehrlich: steht in S19; Abschnitt 6.3 sagt „settled only in part“ und „these we cannot separate“ und führt keine Ursache (alter Abschnitt 6.4.2).
- K-c936c3, K-e1a569, K-276f4c: entbehrlich: steht in S19; Abschnitt 6.3 sagt „settled only in part“ und „these we cannot separate“ und führt keine Ursache (alter Abschnitt 6.4.2).
- K-30afc3: entbehrlich: Überleitung des alten Abschnitts 6.5, jetzt in S17 (alter Abschnitt 6.5).
- K-adf260, K-66d128, K-df2c7b, K-32a98b, K-fb7b33: entbehrlich: Einzelheit zu den Kontrollen in S17; der Haupttext sagt mit „mostly“ und den Zählungen der 16 und 5 Käufer nur, was dort gezählt ist (alter Abschnitt 6.5.1).
- K-9c9923, K-428a47, K-e1f449, K-2341c6, K-efa653: entbehrlich: Einzelheit zu den Kontrollen in S17; der Haupttext sagt mit „mostly“ und den Zählungen der 16 und 5 Käufer nur, was dort gezählt ist (alter Abschnitt 6.5.1).
- K-3bdc14, K-0563b3, K-0b8cf8, K-26ee45, K-07e60d: entbehrlich: Einzelheit zum Arm ohne beschriebene Zahlung in S17; der Haupttext nennt die zwei Modelle mit ihren Zählungen und keine Ursache (alter Abschnitt 6.5.2).
- K-e18f1c, K-46168a, K-15c789, K-39b399, K-cf15df: entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9, mit dieser Einschränkung; der Haupttext nennt kein Ergebnis davon (alter Abschnitt 6.5.3).
- K-ef452e, K-566bfc, K-dac35e, K-54b2ae, K-fefda3: entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9, mit dieser Einschränkung; der Haupttext nennt kein Ergebnis davon (alter Abschnitt 6.5.3).
- K-30c293, K-9d3ca8, K-9d01e3, K-556690, K-70cf84: entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9, mit dieser Einschränkung; der Haupttext nennt kein Ergebnis davon (alter Abschnitt 6.5.3).
- K-b3f1fa, K-6e07f0: entbehrlich: der Versuch mit Verträgen steht als Ganzes in S9, mit dieser Einschränkung; der Haupttext nennt kein Ergebnis davon (alter Abschnitt 6.5.3).
- K-3bd664, K-02e90e, K-0168b9, K-2704b0, K-b22da7: entbehrlich: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block (alter Abschnitt 7).
- K-7c6da4, K-22129c, K-171c92, K-a31097, K-45bc2f: entbehrlich: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block (alter Abschnitt 7).
- K-6a9403, K-5ccd3b, K-58db08, K-7dabea, K-7067c0: entbehrlich: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block (alter Abschnitt 7).
- K-877a3e, K-4d9efe, K-1340b0, K-14113d, K-bb9fec: entbehrlich: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block (alter Abschnitt 7).
- K-206ea7, K-8f4883, K-10b71e, K-953895: entbehrlich: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block (alter Abschnitt 7).
- K-4a71d3, K-3927f4: Sätze ohne einschränkendes Wort, alter Abschnitt ## Abstract: neu geschrieben.
- K-f763e3, K-441781, K-c5b489, K-80e831, K-ca9f31, K-cbfd1e, K-3ae11d, K-7b3b46: Sätze ohne einschränkendes Wort, alter Abschnitt 1: Einleitung neu geschrieben.
- K-e73ba4, K-be164f, K-2c454e, K-c1a34a, K-07ebcc, K-dab323, K-1d0bb1, K-90460f, K-236b96: Sätze ohne einschränkendes Wort, alter Abschnitt 2: mit den gestrichenen Arbeiten entfallen.
- K-2aa4a4, K-948805, K-973607, K-e9417e, K-342e1b, K-d9673c, K-a97a13, K-6adc96, K-c9315c, K-98b913: Sätze ohne einschränkendes Wort, alter Abschnitt 4: Kasten 1 und Tabelle 1 gekürzt; ganz in Anhang B und Tabelle S42.
- K-de7b27, K-c16481, K-01d652, K-b358bb, K-60d029, K-6481a5, K-4f573e, K-50b733, K-b30f13, K-c7c4fe, K-71c25a: Sätze ohne einschränkendes Wort, alter Abschnitt 5: Aufbau und Vorhersagen der Kontrollen stehen ganz in S17; der Haupttext nennt die Zahlungen, die 16 und 5 Käufer, an denen man sie unterscheidet, und dass Ausrechnen und Rückrechnen nicht getrennt sind.
- K-388062: Sätze ohne einschränkendes Wort, alter Abschnitt 6.1: Verweis.
- K-ec47ce, K-d68247: Sätze ohne einschränkendes Wort, alter Abschnitt 6.2: mit Abbildung S2 in S11.
- K-7aa58b, K-9be051, K-d5f7fe, K-bd8b12, K-6a47fd, K-656923, K-15c559, K-ac5516, K-111c42, K-c3cd94, K-685e88, K-4fe787, K-0fd12b, K-7badae, K-9e9bc4, K-f1e1ae, K-4c4ae0, K-6c6bc6, K-b2834e, K-4d4b8c, K-7fadea, K-4218e0, K-232956, K-cf0802, K-db1dd3, K-d76edc, K-7f1961, K-02331d, K-604513, K-b64d7c, K-e2577c, K-31d295, K-1a750a, K-6f753a, K-a6dc10, K-0c8b80, K-d5d653, K-abc736, K-b17b17, K-9e4800, K-6bed0a, K-8befc5, K-408180, K-c18147, K-1ab795, K-f546af: Sätze ohne einschränkendes Wort, alter Abschnitt 6.3: Mittelwerte und Schlangen stehen als Ganzes in S18, mit dieser Einschränkung; Abschnitt 6.2 sagt nur, dass es sie dort gibt, und nennt kein Ergebnis.
- K-942273, K-825e5b, K-cf40c6, K-eecd1d, K-4836ba: Sätze ohne einschränkendes Wort, alter Abschnitt 6.4: Überleitung des alten Abschnitts 6.4, jetzt in S19.
- K-d00a3e, K-b5374c, K-fd8916, K-a2c377, K-40d881, K-48760f, K-910a01, K-f1a3af, K-477745, K-050582, K-40eaaa, K-ccf932, K-0e5aca: Sätze ohne einschränkendes Wort, alter Abschnitt 6.4.1: steht in S19; Abschnitt 6.3 sagt dazu nur „none of the eight exceeds 75.0 %“ und zählt den Überschuss nach Intervallen.
- K-2a7b41, K-032139, K-cc7080, K-290887, K-0ac65b, K-2e562d: Sätze ohne einschränkendes Wort, alter Abschnitt 6.4.2: steht in S19; Abschnitt 6.3 sagt „settled only in part“ und „these we cannot separate“ und führt keine Ursache.
- K-8132d3, K-75ed1f: Sätze ohne einschränkendes Wort, alter Abschnitt 6.5: Überleitung des alten Abschnitts 6.5, jetzt in S17.
- K-23ca26, K-038b6b, K-2ce6d9, K-2ab59d, K-e6a8b4, K-d53bd4, K-9f3a1c, K-95832f: Sätze ohne einschränkendes Wort, alter Abschnitt 6.5.1: Einzelheit zu den Kontrollen in S17; der Haupttext sagt mit „mostly“ und den Zählungen der 16 und 5 Käufer nur, was dort gezählt ist.
- K-e77712, K-6c6ac4, K-78a240, K-2b3674, K-d5dc7a, K-f85b08, K-ccee80: Sätze ohne einschränkendes Wort, alter Abschnitt 6.5.2: Einzelheit zum Arm ohne beschriebene Zahlung in S17; der Haupttext nennt die zwei Modelle mit ihren Zählungen und keine Ursache.
- K-ff1fde, K-dff863, K-563aa3, K-9a6e00, K-7aeb6d, K-6fc142, K-24cb20, K-ef3fb8, K-650038, K-532c06, K-72691a, K-8b8d24, K-725176, K-8c7391, K-eef40a, K-9bb323, K-c70811, K-22b407, K-518141, K-066621, K-854551, K-7f2bb4, K-804b78, K-3a1223, K-2603c7, K-1f87b5: Sätze ohne einschränkendes Wort, alter Abschnitt 6.5.3: der Versuch mit Verträgen steht als Ganzes in S9, mit dieser Einschränkung; der Haupttext nennt kein Ergebnis davon.
- K-59c90a, K-869d5d, K-42935a, K-8e25af, K-82447a, K-f95832, K-2a01bd, K-e4a563, K-c35b34, K-afe51f, K-850ef6, K-b3c304, K-b05ab9, K-5c96dc, K-f0a7d3, K-2c04fd, K-f1b9f8, K-02db2d, K-e32903, K-082658, K-036bab, K-2cd958, K-1f9af4, K-7682ff, K-f0c080: Sätze ohne einschränkendes Wort, alter Abschnitt 7: der Teil mit den Ratschlägen ist aus dem Artikel genommen und liegt im Wortlaut in stoff-artikel-2.md; der Haupttext gibt den Rat nicht mehr, der kurze Absatz im Schluss folgt mit eigenem Block.
- K-9e7a4b, K-8737d5, K-3eb911, K-9df321, K-309785, K-0a912b, K-199350, K-a89a87, K-9f7bcd, K-13791d, K-c1a710, K-00058f, K-6e9150, K-b5b708: Sätze ohne einschränkendes Wort, alter Abschnitt 8: Grenzen gestrafft; ausführlich in S10.
- K-b81f5c, K-024f9f, K-8ef777, K-eb4f0d, K-38e6f8: Sätze ohne einschränkendes Wort, alter Abschnitt 9: Schluss neu geschrieben.
- K-9b5a34: Sätze ohne einschränkendes Wort, alter Abschnitt ## Appendices: Übersicht gekürzt.

### Der ständige Leser zur dünnen Fassung (27. Dezember)

Gelesen hat er die Abschnitte 2 bis 7 mit Tabellen, S17 bis S19 und den Vorschlag für Anfang und Schluss ganz, S1, S4, S9, S10, S14, S15 und die Anhänge B und C in Teilen. Nicht gelesen: S2, S3, S5 bis S8, S11 bis S13, S16, Anhang A, die Bilder, die Quellen zu Abschnitt 2. 27 Punkte, alle an den Daten nachgesehen.

- Übernommen: 1 bis 5, 7 bis 13, 15 bis 17, 19 bis 27. Neu dazu gekommen sind Anhang B.7 (Wortlaut der vier Fassungen, geprüft gegen die Prüfsummen der gesendeten Fragen) und die Tabellen C.12 und C.13 (Intervalle).
- Punkt 6 (Satz zur Neuheit): die weggefallene Bedingung „with controls that make other statements best“ steht wieder da; neu gesucht ist nicht.
- Punkt 9: Für Tabelle 5 sind die zweite Leseweise und die zweite Zählweise nicht gerechnet; der Text sagt es.
- Nicht übernommen: 14 (Kasten 3 verweist für den Satz ohne Wirkung auf S17, wo das Ergebnis steht) und 18 (S19 grenzt sich im ersten Satz schon ab).
- Zweites Lesen: Die neuen Sätze in 4, 5, 6.3 und 7, Anhang B.7, C.12, C.13 und den Vorschlag hat er noch einmal gelesen. Kein Satz falsch; zwei Widersprüche behoben (das Zeichen † hieß in C.12 und C.13 das Gegenteil von Tabelle 4, jetzt ‡; „work out“ ist nach S9 nicht offen).

### Beide Leser zu Versuch 76, Anfang und Schluss (27. Dezember)

Der ständige Leser hat gelesen: Zusammenfassung, Einleitung ab „Five models“, in 4 die Teile zur Leseweise und zu ungültigen Antworten und Kasten 3, in 6.1 „Four of the five“, 6.3 ganz, in 7 die ersten zwei Punkte, „Runs and coverage“ und den letzten, 8, Tabelle S4, S44, die Stellen in S10 und S17, C.14 bis C.16. Nicht gelesen: der übrige Artikel, die Bilder, das Informationsblatt, die Rohantworten. Keine falsche Zahl; 11 Punkte zu Sätzen, an den Daten nachgesehen und alle übernommen:

- Falsch und berichtigt: „rose above the queue“ (nova-pro lag schon darüber, jetzt „lay above …, against one“); S1 und S10 nannten für die acht überall drei Läufe.
- Enger gefasst: die zwei verschiedenen sechs; „these models“ (jetzt sieben auf mindestens einem Satz Runden, vier auf beiden, glm-5 auf keinem); 5 der 6 mit allen 8 zugleich; die zweite Leseweise nur für die Anteile; nova-pro in C.16; die Arme allein auf den kleinen Runden; D und D' in S10.
- Ergänzt: der Rat, auch den Überschuss der gemeldeten Zahlen zu rechnen.
- Zweites Lesen: die Sätze, die daraus und aus dem Bericht des neuen Lesers entstanden (Zusammenfassung, Einleitung ab „Five models“, 4 zur Leseweise, 6.3, „Runs and coverage“, 8, S1, S10, die Beschriftung von C.16). Kein falscher Satz im Haupttext; zwei Änderungen übernommen (mistral-large-3 in der Beschriftung von C.16, „the 6 that state the truth more often“). Danach geändert und nicht gelesen: der Zusatz „asked with the permission“ in 6.1 und in 7 bei der Knappheit.

Ohne Vorwissen gelesen: Titel, Zusammenfassung und Einleitung mit Versuch 76 von einem neuen Leser (Sprachmodell), einmal, vor den letzten Änderungen. Frage, Befund und Rat kamen an. Unklar und geändert: die Einheit der Zeit auf den großen Runden (jetzt ein eigener Satz), doppelte und halbe Zahlung (jetzt mit Zuordnung), die zwei Zählungen beim Regelvergleich (jetzt „3 of these 4“, „2 of these 3“), die Warteschlange in der Zusammenfassung, „the sentence“ (jetzt „one sentence“), „helped all of them“ (jetzt der Überschuss, der bei allen acht stieg), „open“ gegen „in part“. Nicht geändert, weil es weiter hinten steht: Namen der acht, warum zwei Wege des Aufrufs, gemischte Runden, andere Regeln unter der Anweisung.

### Abschnitt 2 nach der Konkurrenzsuche (28. Dezember)

Anlass: [ANFRAGE_KONKURRENZSUCHE_PAPER1.md](ANFRAGE_KONKURRENZSUCHE_PAPER1.md); der Nutzer hat die Vorschläge 1 und 2 am 28.12. angenommen. Neu sind der Satz zu Fassung 1 von Shah u. a. und der Umfang der Suche. Abschnitt 2 hat wie vorher 1140 Wörter.

- K-cdc2e8 („We look at language models as bidders, …“): gestrichen, die Überschriften der Absätze sagen dasselbe.
- K-850ead („People do not always give the best …“): gestrichen; trägt: „People also depart from the truth under the pivot rule itself.“ und der Satz zu Kagel, Harstad und Levin davor (Abschnitt 2).
- Gestrichen auch „We ask whether a model states given figures truly …“ am Ende des Absatzes zu anderen wirtschaftlichen Rollen: Es ist die erste Frage des Abschnitts.

Der ständige Leser hat die vier neuen Stellen und die Streichungen gelesen, mit Fassung 1 von Shah u. a. (Tabelle 7, Wortlaut der Zusätze) und dem Protokoll der Suche. Kein Satz falsch. Übernommen, nach eigenem Nachsehen: „by keyword“ gilt für die ganze Suche; mit dem falschen Rat fielen die Gebote weiter unter den Wert (Quadratsumme darunter 78,652 ohne, 141,137 mit); „What the auction literature calls“; das Jahr von Fassung 2 in der Literaturliste; der Halbsatz zur Regel ohne Pivot-Zahlung bei J. Zhou u. a. bleibt stehen. Danach geändert und nicht gelesen: „An earlier version“ ohne „of that study“, „put it to the subjects“, „when it said that“.
