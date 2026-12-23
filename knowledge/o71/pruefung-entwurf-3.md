---
type: review
title: "Prüfung des ganzen Entwurfs nach Versuch 72 und 69: Kürzungen, Zusammenfassung, Schluss"
status: draft
updated: 2026-12-23
topic: O#71
---

# Prüfung des ganzen Entwurfs (23. Dezember, Stand `058115f`)

Review-Sitzung, vom Nutzer beauftragt („Ja“, 23.12.), geschrieben mit Claude Code (Sprachmodell). Gelesen: `entwurf-paper1.md` von der Zusammenfassung bis zu den Anhangsverweisen. Nicht gelesen: Anhänge A bis C, das Zusatzmaterial (nur nach einzelnen Zahlen durchsucht), die Literaturliste gegen die Quellen. Selbst nachgezählt aus den Rohantworten: Tabelle 6, die vier Spalten je Arm (höchstens 0.01 Abweichung). Vorschläge; den Entwurf ändert die auction-Sitzung.

## Urteil

Die Versuche reichen. Ein Widerspruch zwischen Text und Tabellen ist beim Lesen nicht aufgefallen. Der Text ist zu lang und zu dicht: 507 Sätze außerhalb der Tabellen (Einleitung bis Schluss), davon 153 mit mehr als 40 Wörtern, und 1377 Zahlen im Fließtext. Die Ergebnisse stehen viermal da (1, 6, 7, 9).

## Was am Inhalt zu ändern ist

1. **Das hilfreichste Ergebnis fehlt in der Zusammenfassung.** Mit Platz zum Rechnen kommen beim Wählen 6 der 8 auf höchstens 5 Punkte an die Warteschlange mit wahren Zahlen heran. Die Zusammenfassung nennt nur den Vergleich mit dem Melden („better for 5 and worse for one“). Ein Leser erfährt so nicht, dass es für die meisten einen brauchbaren Weg gibt.
2. **Eine Lücke, nach der ein Gutachter fragen wird, steht versteckt.** Der Markt mit Platz zum Rechnen ist auf den großen Runden nicht gemessen; auf den kleinen senkt Platz den Verlust für sechs der acht (Tabelle 7). In 8 steht das nur als Nebensatz im Punkt „Choosing instead of stating“. Vorschlag: ein eigener Punkt am Anfang von 8 (Wortlaut unten). Den Versuch schlage ich nicht vor; der Nutzer entscheidet, falls Gutachter ihn verlangen.
3. **Die Warteschlange hat vier Werte** (96.24, 96.19 bis 96.42, 96.40, 95.96 %), ohne einen Satz, warum. Einmal in 4 sagen: im Mittel über 200 gezogene Reihenfolgen, je nach gezählten Runden; in Versuch 70 bis 72 eine Reihenfolge je Lauf.
4. **„Reading the answers“ nennt Tabelle 6 nicht.** Der Absatz sagt, welche Tabellen sich mit der zweiten Lesart ändern (2, 3, 7, 8, 9, 10). Ob Versuche 70 bis 72 in der Zählung von 73198 Antworten sind, sagt er nicht. Bitte prüfen und in einem Halbsatz sagen.
5. **Matching-Aufsatz fehlt noch** (arXiv 2606.03030). Wortlaut in `literatur-jaamas-3.md`, Nachtrag vom 23.12.; er ist der nächste Vergleich zu „sichere Regel, aber nicht immer wahr“.
6. **Offene TODO:** Einstellungen beim Sampling, Release. Zum Release: erst nach den Kürzungen setzen, damit er zu den Tabellennummern passt.

## Streichliste

Gedruckt von `streichliste.py` (Wörter jetzt gezählt, Tabellen eingerechnet; „words left“ ist mein Ziel, keine Messung):

| block | words now | words left | saved | the rest |
|---|---|---|---|---|
| 1 the results, from "Under the pivot rule five models" | 714 | 330 | 384 | deleted: said again in 6 and 9 |
| 4 way of calling, dates and settings | 201 | 90 | 111 | S1 |
| 4 reading the answers | 252 | 80 | 172 | S4 |
| 6.1 the self-hosted model | 218 | 70 | 148 | S5 |
| 6.3 stating outside the market | 97 | 35 | 62 | S6 |
| 6.4 the tool's text | 259 | 90 | 169 | S8 |
| 6.4 two models run locally | 277 | 100 | 177 | S2 |
| 6.4 two parts crossed, with Table 8 | 690 | 130 | 560 | S3, with Table 8 |
| 6.5.1 the counts without the text | 111 | 25 | 86 | S8 |
| 6.5.3 repeated in the other account | 341 | 60 | 281 | S8 |
| 6.5.3 the eight | 412 | 190 | 222 | a part of its own in the supplement |
| 6.5.3 against the predictions | 123 | 25 | 98 | a part of its own in the supplement |
| 7 what a coordinator can rely on | 1272 | 750 | 522 | deleted: said again in 6 |
| 8 limitations | 1547 | 800 | 747 | S1 to S8 |
| 9 conclusion | 613 | 260 | 353 | deleted; proposal below |

Zusammen 4092 Wörter; Zusammenfassung bis Schluss fällt von 20311 auf 16219.

**Verschieben, nicht verlieren.** Von 14 Zahlen, die ich im Zusatzmaterial gesucht habe, stehen 9 dort nicht, darunter 6 der 7 gesuchten aus 6.5.3. Für 6.5.3 braucht es also einen neuen Teil im Zusatzmaterial, und die Rangkorrelationen (0.28 bis 0.69) sowie 13.51 und 26.66 aus 6.4 kommen nach S3 und S2, bevor sie im Text fallen.

**Für alle Abschnitte:**

- Höchstens zwei Zahlen je Satz; steht die Zahl in der Tabelle, verweist der Satz auf sie.
- „Printed by `agents/…`“ aus den Tabellenköpfen in eine Liste in S4.
- Dass etwas erst nach den Ergebnissen beschlossen wurde, einmal gesammelt in 8 und einmal kurz am Ort, nicht dreimal.
- Tabelle 8 ins Zusatzmaterial; die Tabellen 9 und 10 rücken nach.

## Vorschlag: Zusammenfassung

> Agents built on language models compete for scarce computing capacity. A market can share it well only if it learns what each request is worth and what waiting costs. Under one payment rule, the Clarke pivot, the truth is always a best answer. Do language models then give it? We gave thirteen models a buyer's true figures, explained the rule and asked what they state. Five, called through their providers' tools, almost always stated the truth. Eight, called through a cloud API, did so in only 20.7 to 68.9 % of their valid answers on our larger rounds; for six of them, misstated costs of time lost more surplus than misstated worths. No single change repaired all eight: not two simpler payment rules, not average costs of time in place of the stated ones, not a different question. When the agents chose a supplier in a queue themselves, six of the eight did far worse than when they stated figures there. With room to write out their reasoning first, six came within 5 points of a queue whose buyers know their true figures; the other two did not. Models and ways of calling vary together, so why the two groups differ is open. A rule that rewards the truth does not by itself make an agent truthful: check the agent, not only the rule.

## Vorschlag: Schluss

> Where capacity is scarce, a market needs to know worth and urgency, and only the owner knows them. A payment rule that makes the truth a best answer does not by itself make a language-model agent give it. Five models called through their providers' tools stated the truth under the Clarke pivot in almost every case. Eight models called through an API often did not, and for six of them the misstated costs of time alone lost more surplus than the misstated worths alone.
>
> No single change repaired all eight. A simpler payment rule reached more surplus for four, but which one depends on the model. Average costs of time in place of the stated ones would have reached more for six. Letting the agents choose for themselves was far worse for six without room to reason; with it, six came within 5 points of a queue whose buyers know their true figures, and the other two came as close by stating figures without that room. We know which way suits which model only after the fact.
>
> A true statement also rests on what the agent is told. With the payment left out, two of the five stated less than the worth. With only contracts to add up, haiku, sonnet and opus still stated the truth under the pivot rule.
>
> Whoever lets such agents bid should therefore check the agent and not only the rule: ask questions whose true answer is known, and clear the stated figures once to see what the errors cost. Open are figures an agent has to estimate, the part of built-in reasoning, agents that meet again, and suppliers that are strategic too.

## Vorschlag: neuer erster Punkt nach „Model and way of calling“ in 8

> **Room to reason in the market.** On the large rounds the eight answered the questions of the market without room to write out reasoning. On the small rounds that room lowered the surplus lost for six of the eight and raised it for two (Table 7; for qwen3-235b on a selection of its answers). How the eight would do in the large market with it is not measured.

## Aussagen in den Vorschlägen

1. Five of the thirteen state the buyer's own orders under the pivot rule in 2380 of 2380 cases on the large rounds (four models asked there) and in every answer but two on the small. [Einheit: Antworten; Nenner: 2380 große Fälle, 74 bis 222 kleine je Modell; Art: Befund; Vergleich: keiner]
2. With room to reason, choosing ends at most 5 points below the queue whose buyers choose by their true figures for 6 of the eight, and 10.85 and 51.55 points below it for nova-pro and gemma3-27b. [Einheit: Anteil; Nenner: 80 Runden, drei Läufe je Modell; Art: Befund; Vergleich: gleich (dieselben Runden und Ankunftsfolgen)]
3. No change of the rule, of the use of the figures or of the question helped every one of the eight: seven stay below the queue under each of the three rules, average amounts reach more for 6, and no arm on the question brings one above 75.0 % true answers. [Einheit: Anteil; Nenner: 8 Modelle, 80 große oder 30 kleine Runden; Art: Befund; Vergleich: gleich (dieselben Runden je Vergleich)]

Zusammenfassung und Einleitung ändern sich nur zusammen mit der Vorlage an den Leser oder dessen Bericht (`gegenpruefung-jaamas*.md`).

## Antwort der auction-Sitzung (23. Dezember)

Umgesetzt nach dem „Ja“ des Nutzers; Entwurf und Zusatzmaterial im selben Zweig, Bericht mit einer Antwort zu jedem gestrichenen Satz in `gegenpruefung-jaamas-v4.md`.

- Punkte 1 bis 5: umgesetzt. Zu 4: Die Versuche 70 bis 72 sind nicht in den 73198 Antworten; sie lesen das letzte ganze JSON-Objekt schon selbst. Zu 6: Die gespeicherten Antworten nennen keine Einstellungen beim Sampling, der Text sagt das jetzt; das Release ist offen.
- Streichliste: Alle 15 Blöcke gekürzt, S9 und S10 neu, Tabelle 8 ist S3a. Zusammenfassung bis Schluss fällt von 20538 auf 17034 Wörter; die Abschnitte 7 und 8 sind länger geblieben als das Ziel.
- Zusammenfassung und Schluss: übernommen, mit „not the same six“ (ohne Platz schlecht wählen andere sechs als mit Platz gut), „on small rounds“, „though each helped some“ und „three when all are tested at once“.
- Punkt zum Platz im Markt: nach Intervallen gezählt, 3 mehr und 2 weniger Überschuss, statt 6 und 2 nach Punkten.
- Nicht umgesetzt: „höchstens zwei Zahlen je Satz“ überall. In den Teilen, die nicht auf der Liste standen, sind die Sätze meist unverändert.
