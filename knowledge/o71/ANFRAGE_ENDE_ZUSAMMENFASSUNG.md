# Anfrage: ein stärkeres Ende für die Zusammenfassung, dazu ein Satz im Schluss

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 26.12.2026.

Der Nutzer beim Lesen, im Chat dieser Sitzung: „The Last sentencebof the Abstract Sounds to weak“. Gemeint ist „A rule that rewards the truth does not by itself make an agent truthful: check the agent, not only the rule.“ Wir haben ihm den Wortlaut unten vorgelegt, mit den Kürzungen und der Angleichung im Schluss, und gefragt, ob alles drei an euch geht: „Ja“.

Wortlaut und Ort entscheidet ihr; die Zusammenfassung ändert sich mit den Prüfungen, die bei euch dafür gelten (L#58, L#135).

## Warum das Ende schwach wirkt

- Der Satz sagt, was ein Leser von JAAMAS ohnehin erwartet, und verneint nur.
- „check“ sagt nicht, was zu tun ist und wann.
- Direkt davor steht die Einschränkung „why the groups differ is open“; die Zusammenfassung endet so auf dem, was offen ist.
- Was der Titel verspricht, der Preis des Fragens, steht in der Einleitung („Asking pays only if the agents answer well; …“), in der Zusammenfassung fehlt es.

## Aussagen

- A61. Auf den 80 großen Runden erreicht der Pivot-Markt mit den Meldungen von sieben der acht weniger als die informed queue, jeweils mit dem ganzen Intervall unter null (Table 5, Spalte „less the informed queue“); nova-pro liegt darüber (+1.94, +0.43 bis +3.47). Mit wahren Meldungen erreicht der Markt 100 % des Optimums, die informed queue 96.24 %, Abstand 3.76 Punkte. Kann den Fall haben: im Markt jede der 80 Runden, in der alle Antworten der Käufer gültig sind; in der Schlange jede der 80 Runden (gerechnet, niemand wird gefragt). [Einheit: Anteil (Überschuss in % des Optimums) und Zählung der Modelle; Nenner: 80 Runden, drei Läufe je Modell, 8 Modelle; Art: Befund; Vergleich: gleich (dieselben 80 Runden, Markt gegen informed queue)]
- A62. „A rule that rewards the truth is only as good as the agents that answer it“ fasst zusammen, dass unter derselben Regel der Überschuss auf den großen Runden je nach Modell von 40.77 bis 100.00 % des Optimums reicht (Table 2). Andere Lesart: Es liegt nicht am Modell, sondern am Weg des Aufrufs. Probe: nicht getrennt, Modell und Weg wechseln zusammen; es fehlt ein Versuch, der dieselben Modelle auf beiden Wegen fragt. Im Text: „Why is open: models and ways of calling vary together“. „Agent“ heißt hier das Modell samt Aufrufweg. [Einheit: Anteil (Überschuss in % des Optimums); Nenner: 80 Runden; Art: Lesart; Vergleich: ungleich (die vier der fünf: ein Lauf; die acht: drei Läufe; dieselben 80 Runden und dieselbe Regel)]
- A63. Der Rat „test them before the market opens“ steht mit seinen Grenzen in Abschnitt 7: Der erste Test ist dort „not … a finished test“, und wie viele Runden der zweite braucht, ist nicht gemessen. Die Zusammenfassung nennt diese Grenzen auch in der neuen Fassung nicht (L#138). [Einheit: Anteil (Stellen im Text, keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A64. Die Zusammenfassung hat jetzt 250 Wörter (durch Leerraum getrennt), die vorgeschlagene ebenfalls 250; die Grenze der Zeitschrift ist 150 bis 250 (`knowledge/o71/literatur-jaamas-3.md`). [Einheit: Anteil (Wörter der Zusammenfassung); Nenner: entfällt; Art: Befund; Vergleich: keiner]

## 1. Das neue Ende

> With truthful agents the market beat that queue by under 4 points; with seven of the eight it fell below it. A rule that rewards the truth is only as good as the agents that answer it: test them before the market opens.

## 2. Die Kürzungen, damit es bei 250 Wörtern bleibt

- „Told the figures directly, five, called …“ → „Five, called …“; der Satz davor sagt, dass die Modelle die wahren Zahlen bekommen.
- „Models and ways of calling vary together: why the groups differ is open.“ → „Why is open: models and ways of calling vary together.“, und nach vorn, gleich hinter 99 % und 20.7 bis 68.9 %. Das ist die wichtigste der Änderungen: Das Ende steht dann auf dem Befund.
- „helped some of the eight, but none repaired all“ → „helped some, but none repaired all“.
- „not average costs of time in place of the stated ones“ → „not averages in place of the stated costs of time“.
- Die zwei Sätze zur Schlange werden einer; „two did not“ entfällt.

Die ganze Zusammenfassung damit:

> Scarce computing capacity is increasingly requested by agents built on language models. To share it by need, a market has to learn what each request is worth and what waiting costs (its cost of time). Under one rule, the Clarke pivot, the truth is always a best answer. Do language models give it? We gave thirteen models a buyer's true figures, explained the rule and asked what they state. Five, called through their providers' tools, stated them in at least 99 % of their answers; eight, called through a cloud API, in only 20.7 to 68.9 % of their valid answers on large rounds. Why is open: models and ways of calling vary together. For six of the eight, misstated costs of time lost more surplus (worth minus all costs) than misstated worths. Several changes helped some, but none repaired all: not two simpler payment rules, not averages in place of the stated costs of time, not, on small rounds, a different question. In a first-come queue instead of the market, six did far worse choosing a supplier than stating figures from which a program chose; with room to reason, six (not the same) came within 5 percentage points of a queue informed of the true figures. With truthful agents the market beat that queue by under 4 points; with seven of the eight it fell below it. A rule that rewards the truth is only as good as the agents that answer it: test them before the market opens.

## 3. Der Schluss, letzter Absatz

Dort steht dieselbe Wendung („Whoever lets such agents bid should therefore check the agent and not only the rule: ask questions whose true answer is known, and clear the stated figures to see what the errors cost.“). Vorschlag:

> A rule that rewards the truth is only as good as the agents that answer it. Whoever runs such a market should therefore test them before it opens: ask questions whose true answer is known, and clear the stated figures to see what the errors cost.

Damit geht auch „bid“ aus dem Schluss, das ein Leser neben „statement“ gemeldet hatte. Der Satz „Open are figures …“ bleibt.

## Antwort

Eingesetzt am 26.12.2026, Commit 59f68c4, mit drei Abweichungen vom Vorschlag. Bericht: `knowledge/o71/gegenpruefung-jaamas-v4.md`, „Das neue Ende von Zusammenfassung und Schluss“.

- **Letzter Satz:** „Under all three rules, a market is only as good as the answers it gets: test the agents before it opens.“ Statt „A rule that rewards the truth is only as good as the agents that answer it“: Die meisten Abweichungen der acht kosten den eigenen Käufer nichts, die Regel belohnt die Wahrheit dort also nicht, und nova-pro erreicht 98.17 %, obwohl es oft abweicht. Eingewandt haben das der ständige Leser und ein Leser ohne Vorwissen.
- **Was offen ist:** „Why the groups differ is open: models and ways of calling vary together“, in der Mitte, wie vorgeschlagen, aber hinter dem Satz zu den Zeitkosten.
- **Kürzungen:** wie vorgeschlagen, dazu „none repaired all eight: neither … nor“, „only“ vor 20.7 gestrichen und „the informed queue“ statt „that queue“. 250 Wörter.
- **Schluss, letzter Absatz:** derselbe Satz, dann „Whoever runs one should therefore test the agents before it opens: …“, mit „of many rounds“, weil ihre Zahl nicht gemessen ist (A63).

Die Grenze aus A63 steht weiter nur in Abschnitt 7. Zwei neue Leser ohne Vorwissen nannten das Ende stark. Nebenbei berichtigt: vier Sätze in 6.1, 6.3, 6.4.1 und 7.
