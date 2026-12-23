---
type: plan
title: "Gliederung Paper 1, vierte Fassung: Dringlichkeit ist der Markt, und keine Regel ersetzt die Prüfung des Agenten"
status: draft
updated: 2026-12-22
topic: O#71
---

# Gliederung Paper 1, vierte Fassung (22. Dezember, vom Nutzer am 23. Dezember angenommen)

Anlass: Nutzer 22.12.: „The Storyline seems thin“, dann „Yes, write the outline, draft abstract and queue experiment design“. Grundlage: [entwurf-paper1.md](entwurf-paper1.md) in der Fassung `c375532`. Am Entwurf ist nichts geändert. Englisch, was in den Artikel soll, Anmerkungen deutsch. Geschrieben mit Claude Code (Sprachmodell).

## Was dünn ist

Der Entwurf zählt, statt zu erzählen. Sein Ergebnis lautet „es hängt vom Modell ab“, und was auf dem Spiel steht, kommt erst in Abschnitt 6.3. Zwei Rechnungen ohne Modellaufruf ([warteschlange-gemeldet.py](warteschlange-gemeldet.py)) geben der Geschichte Anfang und Mitte:

- **Anfang.** Nennen alle Käufer ihre wahren Werte, aber keine Dringlichkeit, erreicht der Markt auf den 80 großen Runden 2.86 % des Optimums. Mit beidem sind es 100 %.
- **Mitte.** Der Entwurf stellt den Markt mit gemeldeten Zahlen neben eine Warteschlange mit wahren. Wählen die Käufer der Warteschlange nach denselben gemeldeten Zahlen, liegt der Markt für keines der acht Modelle nachweisbar unter ihr und für 4 darüber.

Die zweite Rechnung widerlegt einen Vorschlag dieser Sitzung vom selben Tag („asking has a small upside and a large downside“, gemessen an der Warteschlange). Der Abstand zur Warteschlange im Entwurf kommt aus den Zahlen, nicht daraus, dass der Markt fragt.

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

## Was im Entwurf unabhängig davon zu berichtigen ist

Aussage 5 trifft Sätze, die schon dastehen. Sie sind nicht falsch, weil sie „by their true figures“ sagen, führen aber zum falschen Schluss, dass Fragen schlechter sei als eine Warteschlange:

- Zusammenfassung: „The 4 stayed below a queue whose buyers choose by their true figures.“
- Einleitung: „With seven of them the market reaches less of the optimum than a queue …“ und „Asking pays only if the agents answer well: that is the price of asking.“
- 6.3, *Against a queue*: „It says what is at stake: with agents that answer like these seven, a market that asks does worse than a queue …“
- 7: „For seven of the eight, changing the rule did not repair the market: under every rule it stayed below a queue …“, ebenso im Schluss.

Vorschlag für 6.3, nach dem Vergleich mit den wahren Zahlen: „If the buyers of the queue choose by the figures the model stated, the queue falls to 24.83 to 94.11 % of the optimum. The market then reaches more for 4 of the eight, and for none is it shown to reach less (Table …). The distance to the queue above comes from the figures, not from asking for them.“

## Offen

- Aussagen 1, 5 und 9 sind neu. Das Skript gehört vor dem Einbau nach auction (`agents/`), mit Eintrag im README dort.
- Aussage 1 gilt für diese Runden: Wartekosten und Fristen sind gezogen, die großen Runden sind knapp. Der Text sagt „on these rounds“.
- Zusammenfassung und Einleitung ändern sich im Entwurf erst mit dem Bericht des Lesers (L#58).

## Auftrag an die auction-Sitzung (23. Dezember)

Der Nutzer hat die neue Geschichte angenommen: „Yes, adopt the new storyline too“. Sie ersetzt die Reihenfolge der dritten Fassung ([gliederung-artikel-1-v3.md](gliederung-artikel-1-v3.md)); die gebilligte Hauptaussage bleibt.

1. [warteschlange-gemeldet.py](warteschlange-gemeldet.py) nach auction (`agents/`) übernehmen, mit Eintrag im README dort; Aussagen 1 und 5 dort nachrechnen. Das Skript braucht `v62.tgz` vom Zweig `rohdaten` und highspy.
2. Titel, Zusammenfassung und Hauptaussagen an den unabhängigen Leser, vor jeder Änderung am Entwurf. Drei Fragen an ihn: Trägt Aussage 1 den Anfang, obwohl Wartekosten und Fristen gezogen sind? Sagt die Zusammenfassung irgendwo, die Warteschlange sei schlechter, statt „nicht als besser gezeigt“? Ist klar, dass „meist die Dringlichkeit“ für 6 der acht gilt, nicht für alle?
3. Danach den Entwurf nach der Tabelle „Sections“ umbauen, die Sätze zur Warteschlange berichtigen, den Absatz zu arXiv 2606.03030 aus [literatur-jaamas-3.md](literatur-jaamas-3.md) einsetzen. Kürzungs-, Zahlen- und Quellenprobe wie immer.
4. Nicht auf die Probe oder die Serie aus [versuch-wahl-statt-meldung.md](versuch-wahl-statt-meldung.md) warten: Die Gliederung trägt ohne sie. Aussage 9 bleibt bis dahin eine Lesart.
5. Die Ergebnisse von Harrysole (Claude ohne Systemtext) ändern die Tabellen 1, 2 und 4 und die Abschnitte 6.4, 6.5 und 8 der alten Zählung; beim Umbau diese Stellen so anlegen, dass die Zahlen später hineinpassen.

Ändert der Leser die Geschichte und nicht nur Sätze, geht das vor dem Umbau an den Nutzer. Der umgebaute Entwurf wird ihm vorgelegt.

## Nachtrag der auction-Sitzung (23. Dezember)

Aussagen 1 und 5 nachgerechnet: dieselben Zahlen (`agents/warteschlange_gemeldet.py` in auction, `79881f1`). Der unabhängige Leser hat Titel, Zusammenfassung und Aussagen gelesen. Er stellt den Anfang infrage, also wartet der Umbau auf den Nutzer: Die 2.86 % hängen an einer zufälligen Wahl unter gleich guten Zeitplänen (umgekehrte Reihenfolge der Käufer: 10.72 %), und eine Warteschlange, die für alle dieselbe Dringlichkeit annimmt, erreicht 66.64 %. Bericht, zweite Fassung der sieben Sätze und der Zusammenfassung: [gegenpruefung-jaamas-v4.md](gegenpruefung-jaamas-v4.md).
