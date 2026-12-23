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
