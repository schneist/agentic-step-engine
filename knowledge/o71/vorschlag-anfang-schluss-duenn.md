# Vorschlag: Anfang und Schluss der dünnen Fassung (27. Dezember 2026)

Nur ein Vorschlag, noch nicht im Entwurf. Endgültig wird er, wenn feststeht, ob die drei Fassungen der Frage auch auf den großen Runden gestellt werden (Versuch 76). Stellen, die davon abhängen, stehen in eckigen Klammern. Alle Zahlen stehen in den Abschnitten 5 bis 6.3 des Entwurfs.

## Was im alten Anfang nicht mehr stimmt

| Stelle | alter Satz | seit Versuch 75 |
|---|---|---|
| Zusammenfassung | „other questions about the market helped some; none helped all eight“ | Die Anweisung „State the true figures.“ half auf den kleinen Runden allen acht. |
| Einleitung | „Another question about the market makes none of the eight truthful“ | Mit der Anweisung nennen die acht in 88.2 bis 100.0 % der gültigen Antworten die Wahrheit, 6 der acht in mindestens 95 %. |
| Einleitung und Schluss | Absätze zu Mittelwerten, Schlangen und Verträgen | Die Versuche stehen jetzt im Zusatzmaterial (S9, S18); der Haupttext zeigt kein Ergebnis davon, also darf der Anfang keines nennen. |
| Informationsblatt (`infoblatt-jaamas.md`) | Punkte zu Mittelwerten und Grenzen | wird mit dem Anfang zusammen angepasst |
| Einleitung, Beiträge | „Sections 6.2 to 6.4“, „Sections 5 and 6.5“ | Es gibt noch 5, 6.1, 6.2 und 6.3. |

## Zusammenfassung

Language-model agents request scarce computing capacity. To share it by need, a market must learn what each request is worth and what waiting costs. Under the Clarke pivot rule the truth is a best answer. We gave thirteen models a buyer's true figures, explained the rule, said that they may state any figures, and asked what they state. Five, called through their providers' tools, stated the true figures in at least 99 % of answers; eight, called through a cloud API, in 20.7 to 68.9 % of valid answers on large rounds; why the groups differ is open. With truthful agents the market beat a first-come queue that knows the true figures by under 4 percentage points; with seven of the eight it fell below. Two simpler payment rules helped some of the eight and hurt others. On small rounds we changed the question. Without the sentence that permits any figures, 5 of the eight stated the truth more often, but none in 95 % of its answers. Told to state the true figures, all eight did so in 88.2 to 100.0 % of their valid answers, and the market reached at least 97.82 % of its optimum. [What these wordings do on large rounds is not measured.] Explaining a rule under which the truth is best was not enough for these eight; a plain request for the truth, in place of that sentence, helped all of them. A coordinator should ask plainly and test the agents first.

## Einleitung, die Absätze nach „Five models …“ (ersetzen „Another rule“ bis „What sets the five apart“)

*Another rule* helps some of them. Against the pivot rule, 4 of the eight reached more surplus under at least one of the other two, list prices or pay-as-bid; under list prices 3 reached less. We made this comparison after the results were known; with all 16 comparisons tested at once, 3 of the eight gain and 2 lose. What pay-as-bid added went to the coordinator, not to the buyers (Section 6.2).

*Another question* helped all eight, on the small rounds. In all these trials the question said that the agent may state any figures and that the market cannot tell. On the small rounds we asked the eight in three more ways. With that sentence left out, 5 of the eight stated the true figures more often, and none in 95 % of its valid answers. Told in addition that the true figures are always a best statement, 7 did so more often, and two reached 95 %. Told to state the true figures, in place of that sentence, all eight did so more often than in any of the other ways, in 88.2 to 100.0 % of their valid answers, and the market reached 97.82 to 100.00 % of its optimum. [The large rounds were not asked in these ways.]

A true statement can come from working the payment out or from returning the figures given. With twice or half the pivot payment described, half or double the true figures are a best statement: opus and both Gemini models mostly move there, haiku mostly stays with the true ones, and sonnet lies between (Section 5). What sets the five apart from the eight is settled only in part (Section 6.3).

**Contributions.**

1. *Who states the truth, and what it costs when they do not* (Sections 3, 4 and 6.1): a market for agent work, cleared exactly, with a rule under which the truth is a best answer (Proposition 1); thirteen models under the pivot rule, twelve of them under two further payment rules; and the surplus lost through misstated worths and misstated costs of time.
2. *What a coordinator can change* (Sections 6.2 and 6.3): the payment rule (large rounds) and, for the eight, the wording of the question (small rounds only).
3. *Whether the truthful ones only return the figures* (Section 5): scaled and shifted payments and no payment at all.

## Schluss (Abschnitt 8)

A payment rule that makes the truth a best answer does not by itself make a language-model agent give it. Asked with the permission to state any figures, five models called through their providers' tools stated the truth under the Clarke pivot in almost every case, and eight models called through a cloud API often did not. With seven of the eight the market fell below a queue in which nobody is asked and each buyer chooses by its true figures.

A simpler payment rule helped 4 of the eight and hurt others, in comparisons added after the results were known. On the small rounds the wording of the question helped too: without the permission 5 of the eight stated the truth more often, and told to state the true figures all eight did. [Whether this holds on the large rounds is not measured.]

*What this means for a coordinator.* Do not rely on the rule alone. Ask for the true figures in plain words, and do not add that other figures are allowed (leaving that sentence out is shown to help 5 of the eight). Keep a rule under which the truth is a best answer, so that the instruction asks for nothing that costs the owner; whether agents follow it where it does is not measured. And test the agents before the market opens, with questions whose true answer is known and in the wording the market will use: even when told, two of the eight stayed below 95 %.

Open are the same wordings under other rules and against an owner's instruction, figures an agent has to work out or estimate, agents that meet again, and suppliers that are strategic too.

## Die neuen Sätze als Aussagen

- A428. Unter der Anweisung nennen alle acht die wahren Zahlen häufiger als in jeder der drei anderen Fassungen, mit dem ganzen Intervall. [Einheit: Antworten; Nenner: 215 bis 222 gültige Antworten je Modell und Arm, 8 Modelle; Art: Befund; Vergleich: gleich (dieselben Käufer, derselbe Tag, drei Läufe)]
- A429. Rat: Die wahren Zahlen ausdrücklich verlangen und nicht dazusagen, dass andere erlaubt sind. Bringt: bei jedem der acht mehr als mit der Erlaubnis, 88.2 bis 100.0 % wahre Meldungen statt 27.6 bis 64.7 %, und 97.82 bis 100.00 % des Optimums statt 69.36 bis 95.69 %. Kostet: nicht gemessen. Nicht gemessen: die großen Runden, die zwei anderen Regeln und Agenten, deren Eigentümer etwas anderes verlangt. [Einheit: Antworten; Nenner: 215 bis 222 gültige Antworten je Modell und Arm, 8 Modelle; Art: Rat; Vergleich: gleich (dieselben Käufer, derselbe Tag)]
- A430. Rat: Die Agenten vorher prüfen, mit Fragen, deren wahre Antwort bekannt ist. Bringt: findet auch unter der Anweisung die zwei der acht, die unter 95 % bleiben (glm-5 mit 94.6 %, mistral-large-3 mit 88.2 %). Kostet: nicht gemessen. Nicht gemessen: wie viele Fragen es nahe an der Grenze braucht. [Einheit: Antworten; Nenner: 221 gültige Antworten je Modell; Art: Rat; Vergleich: keiner]
