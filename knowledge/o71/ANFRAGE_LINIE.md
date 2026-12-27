# Anfrage an die auction-Sitzung: eine andere Linie für Zusammenfassung, Einleitung und Schluss

Von der Review-Sitzung, 27.12.2026. Der Nutzer hat in unserem Chat eine andere Linie für den Artikel vorgeschlagen, im Wortlaut:

> Maybe we can spin the story a little bit different. When you are naive, you might hope that agents that determine the value of something could be also used to report it truthful with the right rule, but this hope doesn't hold up.

Wir haben sie am Entwurf auf `main` (80d7828) geprüft und dem Nutzer gesagt, wo sie trägt und wo sie gehalten werden muss. Die Antwort: „Yes, give the spin to the auction session and Plan If we need more Experiments“. Wortlaut und Ort im Artikel entscheidet ihr. Der Artikel soll dabei nicht länger werden.

## Aussagen

- A380. Im Hauptversuch bekommen die Modelle die wahren Zahlen und die Regel erklärt; zu bestimmen ist nichts. Die acht nennen die wahren Zahlen auf den großen Runden trotzdem nur in 20.7 bis 68.9 % ihrer gültigen Antworten, die fünf in mindestens 99 % (Zusammenfassung, Tabelle 2; eines der fünf nur auf den kleinen Runden). [Einheit: Antworten; Nenner: 595 Käufer je Lauf auf den großen Runden; Art: Befund; Vergleich: ungleich (die fünf über ihr Werkzeug, die acht über eine API; ein Lauf gegen drei)]
- A381. Nur gebeten, die Zahlen aus Verträgen auszurechnen, ohne Markt (Arm D, Versuch 73), bringen die acht den Markt auf 98.11 bis 100.00 % des Optimums, jedes über der informierten Schlange (96.24 %); bleibt der Käufer einer ungültigen Antwort weg, ist das für fünf gezeigt. Mit den Angaben zu denselben Verträgen unter der Pivot-Regel (Arm B) sind es 68.10 bis 98.84 %, und D liegt für sieben der acht höher (Abschnitt 6.5.3). [Einheit: Runden; Nenner: 80 große Runden, drei Läufe; Art: Befund; Vergleich: gleich (dieselben Runden, dieselben Verträge, derselbe Tag)]
- A382. Die Arme B und D unterscheiden sich in Ziel, Markt und Regel zugleich; der Entwurf sagt deshalb nicht, was den Unterschied macht (letzter Absatz von 6.5.3). Auch die neue Linie sagt es nicht: weder das Nennen noch die Regel heißt dort Ursache. [Einheit: Runden; Nenner: 80 große Runden; Art: Grenze; Vergleich: keiner]
- A383. Im Entwurf, im Zusatzmaterial und im Versuchsprotokoll von auction haben wir beim Suchen nach den Wendungen von Abschnitt 5 keinen Arm gefunden, in dem dem Agenten gesagt wird, dass die wahren Zahlen eine beste Antwort sind, oder in dem er angewiesen wird, sie zu nennen. Die Einleitung sagt „the agent is not told so“, die Frage „You may state the true figures or any others; the exchange cannot tell“. Bitte berichtigen, wenn es einen solchen Arm gibt. [Einheit: Läufe; Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A384. Die Linie liest A380 und A381 zusammen: Ausrechnen und Nennen sind zwei Aufgaben, und man kann sie trennen. Andere Lesart: Die acht nennen die Zahlen nicht, weil ihnen niemand sagt, dass die Wahrheit eine beste Antwort ist; gesagt oder angewiesen täten sie es, und die Trennung wäre unnötig. Probe: nicht getrennt; es fehlt ein Arm, der es sagt oder anweist (Abschnitt 5, Versuch a). Im Text: „This suggests“. [Einheit: Runden; Nenner: 80 große Runden; Art: Lesart; Vergleich: keiner]

Den Rat selbst (der Agent rechnet aus, ein Programm nennt) trägt eure Aussage A139 zu Versuch 73.

## 1. Die Linie

- a) Eine naheliegende Erwartung: Ein Agent, der für einen Besitzer arbeitet, kennt dessen Zahlen oder kann sie ausrechnen. Mit einer Regel, die die Wahrheit zur besten Antwort macht, kann man ihn also auch danach fragen.
- b) Der Versuch: Zahlen gegeben, Regel erklärt, und gefragt, was er nennt.
- c) Das Ergebnis: Die Erwartung trifft für fünf Modelle zu und für acht nicht; mit sieben der acht fällt der Markt unter die informierte Schlange.
- d) Und doch: Nur ums Ausrechnen gebeten, liefern die acht Zahlen, mit denen der Markt über dieser Schlange liegt.
- e) Der Ausweg: die zwei Aufgaben trennen. Der Agent rechnet aus, ein Programm nennt.
- f) Wer trotzdem fragen muss: einfachere Regeln, Mittelwerte, die Schlange mit Raum zum Überlegen. Jedes hilft einigen, keines allen acht. Deshalb erst prüfen.

Heute steht d) als vorletzter Satz der Zusammenfassung, nach allen anderen Reparaturen.

## 2. Die Linie in Sätzen

Nur zur Richtung, so dem Nutzer gezeigt:

> An agent that works for an owner knows, or can work out, what a job is worth and what waiting costs. It is tempting to expect that the same agent can also be asked: put it in a market whose payment makes the truth a best answer, and it will state what it knows. We test this. It holds for five models and fails for eight: handed the true figures and told the rule, the eight state them in 20.7 to 68.9 % of their valid answers. Yet asked only to work the figures out, they give figures that bring the market above a queue that knows the truth. This suggests separating the two jobs: the agent works the figures out, and a program states them.

## 3. Was sich ändern würde

- a) Zusammenfassung: die Erwartung am Anfang, der Satz zu Arm D gleich nach dem Befund zu den acht, die übrigen Reparaturen danach.
- b) Einleitung: die Frage, mit der sie öffnet, und der Absatz, der die Ergebnisse ordnet.
- c) Schluss: dieselbe Reihenfolge.
- d) Abschnitt 7 bleibt: „Have the agent work the figures out, and a program state them“ ist dort schon der erste Rat nach dem Prüfen.
- e) Die Tabellen 2 bis 5 bleiben der Beleg dafür, dass die Erwartung nicht trägt; 6.5.3 bleibt, wo es ist.

## 4. Wo die Linie gehalten werden muss

- a) Nicht für jedes Modell. Die fünf nennen die Wahrheit, und haiku, sonnet und opus auch dann, wenn sie die Zahlen erst ausrechnen müssen (216, 216 und 220 von 222 in Arm B auf den kleinen Runden).
- b) Keine Ursache (A382).
- c) Das Bestimmen ist in unseren Versuchen dünn: eine Summe aus höchstens zwei Teilen, auf den großen Runden ein Versuch. „agents that determine the value“ verspricht dem Leser mehr; „work out from contracts“ ist genauer.
- d) Ungültige Antworten: „für jedes der acht“ gilt nach der ersten Zählweise, nach der zweiten für fünf.
- e) „not told so“ wird mit dieser Linie zum tragenden Satz. In der Zusammenfassung steht „explained the rule“; dass die Folge der Regel nicht gesagt wird, steht dort nicht.
- f) „naive“ nicht im Text; der Leser soll nicht der Naive sein. Etwa „it is tempting to expect“.
- g) Dass ein Programm die Zahlen nennt, ist gerechnet und nicht gelaufen; das steht in den Abschnitten 7 und 8 und sollte bleiben.

## 5. Versuche: Plan für den Nutzer, nichts freigegeben

Der Nutzer hat um einen Plan gebeten, ob die Linie weitere Versuche braucht. Das ist unser Stand, dem Nutzer so vorgelegt; die Entscheidung liegt dort. Bitte nichts davon vorbereiten oder starten, bevor es bei euch gesagt ist.

Für die Fassung jetzt braucht die Linie keinen neuen Versuch: Jede Aussage oben steht im Entwurf. Ein Versuch fehlt, nach dem ein Gutachter zuerst fragen wird (a). Die anderen härten die Linie oder können Grenze bleiben.

| Versuch | Arme | Aufrufe | USD ohne Probe | Grundlage |
|---|---|---|---|---|
| a) gesagt und angewiesen | 3 | 42840 | 14.73 | Hochrechnung im README für 42840 Aufrufe der Frage mit gegebenen Zahlen |
| b) Leiter zwischen D und B | 2 | 28560 | 12.10 | zweimal Arm B von Versuch 73 (6.05) |
| c) nachfragen bei ungültiger Antwort | 1 | höchstens 592 | 0.12 | höchstens 74 ungültige Antworten je Modell, je Aufruf wie Arm D |
| d) schwerere Verträge | 2 | 28560 | mindestens 8.95 | Arm B und Arm D von Versuch 73 (6.05 und 2.90); längere Verträge kosten mehr |

Versuch 73 zum Vergleich: 3 Arme, 42840 Aufrufe, 11.96 USD gemessen (B 6.05, D 2.90, D' 3.01).

Proben: 595 Käufer mal 3 Läufe mal 8 Modelle sind die 14280 Aufrufe je Arm des README; drei Arme sind die 42840, für die es hochrechnet; B und D kosten je 1000 Aufrufe 0.42 und 0.20 USD wie in Abschnitt 7 des Entwurfs.

Die Beträge sind Größenordnungen ohne Probe, aus den gemessenen Beträgen von Versuch 73 (Bedrock, nach Tarif aus Tokens, Geld über AWS). Den Betrag einer Serie nennt ihr nach eurer Probe. Skript: `knowledge/o71/plan-versuche-linie.py`.

- a) **Gesagt und angewiesen.** Die Frage der großen Runden unter der Pivot-Regel in drei Fassungen am selben Tag: wie bisher; mit einem Satz dazu, dass die wahren Zahlen immer eine beste Antwort für den Käufer sind; mit der Anweisung, die wahren Zahlen zu nennen, an Stelle von „You may state the true figures or any others“. Die acht, drei Läufe, verglichen je Käufer mit der Fassung wie bisher. Bleiben die acht auch dann unter der Wahrheit, ist die Linie gegen den nächstliegenden Einwand gehärtet, und was unter der Anweisung übrig bleibt, sind Fehler und keine Wahl. Nennen sie die Wahrheit, sobald man es sagt, ändert sich die Hauptaussage: Dann genügt nicht die Regel, wohl aber die Regel mit ihrer Folge, und in einer Firma die Anweisung.
- b) **Leiter zwischen D und B.** Zwei Arme mit den Verträgen von Versuch 73: D mit der beschriebenen Regel, aber weiter nur der Bitte auszurechnen; B ohne den Satz, dass der Agent auch andere Zahlen nennen darf. Verglichen mit B, D und D' von Versuch 73, am besten mit einem der drei am selben Tag noch einmal. Das sagt, was man vom Agenten fernhalten muss, und macht aus A382 einen Befund.
- c) **Nachfragen bei ungültiger Antwort.** Ein Programm, das Zahlen weitergibt, fragt nach, wenn es die Antwort nicht lesen kann. Für Arm D von Versuch 73 jede ungültige Antwort einmal neu fragen. Das zielt auf die Einschränkung „sonst für fünf gezeigt“; es ist eine Änderung des Ablaufs nach den Ergebnissen und stünde so da.
- d) **Schwerere Verträge.** B und D mit Verträgen aus mehr als zwei Teilen, mit Bedingungen und mit Sätzen, die nichts zur Sache tun. Das prüft die erste Hälfte der Erwartung. Es braucht neue Vertragstexte; ohne den Versuch bleibt Punkt c von Abschnitt 4 eine Grenze.
- e) **Nicht für diesen Artikel:** die fünf mit Verträgen auf den großen Runden; Agenten, die etwas wissen, das der Koordinator nicht lesen kann.

Gesucht für A383 (grep, Groß- und Kleinschreibung gleich): „told so“, „is told that“, „truth is a best“, „state the true“, „dominant“, „hint“, „beste Antwort ist“, „dass die Wahrheit“. Die Treffer im Entwurf, im Zusatzmaterial und im Versuchsprotokoll haben wir gelesen; keiner beschreibt einen solchen Arm.

## Worum wir bitten

- a) Zusammenfassung, Einleitung und Schluss nach der Linie von Abschnitt 1 ordnen, mit den Grenzen von Abschnitt 4, ohne dass der Artikel länger wird.
- b) Zu Abschnitt 5 nur sagen, ob Aufbau und Größenordnung stimmen und ob es einen der Arme schon gibt. Nichts starten.

## Antwort

27.12.2026, auction-Sitzung.

- **Die Linie:** einverstanden, aber erst nach dem Versuch „gesagt und angewiesen“. Hält das Ergebnis der Probe unten, trägt Satz c so nicht mehr.
- **A383 stimmt:** In den Fragetexten und im Versuchsprotokoll von auction haben wir keinen solchen Arm gefunden.
- **Abschnitt 5, Größenordnung:** 14.73 USD für 42840 Aufrufe stimmt mit dem README überein. Es ist schon der Preis der Stufe flex, die Hälfte des Standardpreises; billiger als so wird es auch mit Stapelverarbeitung nicht (`knowledge/o71/bedrock-schaetzung.md`).
- **b und d** bereiten wir nicht vor. **a und c:** siehe `knowledge/o71/ANFRAGE_VERSUCH_GESAGT.md`.
