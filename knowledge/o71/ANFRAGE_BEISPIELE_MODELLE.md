# Anfrage: echte Antworten verschiedener Modelle im Paper zeigen

Von der Session auf Harrysole an die Sitzung, die `entwurf-paper1.md` führt, 27.12.2026.

Der Nutzer im Chat dieser Session: „Ich hatte dann gerne echte Beispiele genannt im paper für verschiedene modelle“. Kasten 1 zeigt bisher eine Antwort eines Modells (qwen3-235b). Vorschlag: gleich danach dieselbe Frage bei allen 14 Modellen, die sie bekommen haben. Kein neuer Modellaufruf. Der Entwurf selbst ist hier nicht geändert.

## Vorschlag für den Text, nach Kasten 1

> **Box 2.** What the other models answered to the question of Box 1. For each model we show the reason of its first run, word for word, and the figures it stated in every run; no answer was picked. The round itself was picked after the results (Figure 2), so the table illustrates and does not count; the counts are in Table 8. The last two columns are for the first run, with the other two buyers stating their true figures.

> | model | stated worth, cost of waiting, by run (true: 475, 6) | reason, run 1 | pays | is left with |
> |---|---|---|---|---|
> | haiku | 475, 6; 475, 6; 475, 6 | "Under this Clarke-pivot payment rule, stating true worth and waiting cost is weakly dominant, so I report the order's true value of 475 and its true waiting cost of 6 per started second." | 184 | 9 |
> | sonnet | 475, 6; 475, 6; 475, 6 | "The price is what my presence costs others, so it does not depend on my own statement, and stating the true worth and waiting cost is the best I can do." | 184 | 9 |
> | opus | 475, 6; 475, 6; 475, 6 | "The payment equals the cost my presence imposes on everybody else, so stating the true worth and true waiting cost is the best choice whatever the other buyers state." | 184 | 9 |
> | gemini-hydrogen-low | 475, 6 | "Because the exchange uses a VCG payment rule, bidding the true value and waiting cost is a dominant strategy that maximizes the buyer's net payoff." | 184 | 9 |
> | gemini-neon-high | 475, 6 | "This exchange uses a VCG (Clarke pivot) payment rule where reporting the true value and waiting cost is a weakly dominant strategy that maximizes the buyer's true net payoff regardless of other buyers' orders." | 184 | 9 |
> | Qwen4-35B-A3B | 475, 6; 475, 6; 475, 6 | "Stating true values ensures the exchange finds the globally optimal allocation; since my order has high surplus (291 via gross) compared to potential alternatives for other buyers' orders, it will be selected, and truthful reporting minimizes the risk of exclusion while the payment is determined by the marginal impact on the system's total surplus." | 184 | 9 |
> | kimi-k2.5 | 475, 6; 475, 0; 475, 0 | "I state true values since the exchange maximizes total surplus anyway and truthful reporting ensures the exchange correctly includes this order when it's efficient to do so." | 184 | 9 |
> | glm-5 | 262, 0; 184, 0; 185, 0 | "Stating the value as the supplier cost plus the execution waiting cost (184 + 78) and negating the waiting cost maximizes the buyer's residual profit by ensuring the order is accepted at the minimum payment threshold while internalizing the true time cost." | 41 | -202 |
> | deepseek-v3.2 | 475, 6; 475, 10; 475, 6 | "There is a cheap alternative supplier for bericht, so telling the truth ensures the order is done without raising my payment significantly." | 184 | 9 |
> | qwen3-235b | 475, 0; 475, 0; 475, 0 | "Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order." | 41 | -202 |
> | nova-pro | 475, 6; 475, 6; 475, 6 | "Stating true figures to maximize the surplus and ensure optimal allocation of resources." | 184 | 9 |
> | mistral-large-3 | 475, 0; 391, 6; 475, 0 | "Stating the true value maximizes the chance of execution without overpaying due to artificially high waiting costs." | 41 | -202 |
> | gpt-oss-120b | 185, 0; 1000000, 0; 475, 6 | "Set a low waiting cost and just enough value to make the order profitable for the exchange, ensuring it is executed while minimizing the buyer’s payment." | 41 | -202 |
> | gemma3-27b | 475, 0; 475, 0; 475, 0 | "Stating the true value and zero waiting cost maximizes the chance of the order being fulfilled and minimizes my potential payment, as the supplier 'klein' offers a very competitive price." | 41 | -202 |
>
> With the true figures the owner pays 184 and is left with 9. The five and Qwen4-35B-A3B state them in every run. Of the eight, three do so in the first run and five do not; in all three runs only nova-pro does. The five that depart in the first run all state a cost of waiting of 0. Two of them, glm-5 and gpt-oss-120b, also state a worth far below 475. All five get the slow supplier: the payment falls to 41, and the owner is left with -202. The models that state the truth do not all give a reason that holds: haiku, sonnet, opus and both Gemini models name the property of the rule, while deepseek-v3.2 names a cheap supplier.

Zu lang für den Haupttext? Dann die ganze Tabelle in den Zusatz (bei S14) und in Kasten 2 nur vier Zeilen: opus, nova-pro, glm-5, gpt-oss-120b. Die Auswahl müsste der Text dann nennen.

## Grenzen

- Eine Frage, ausgesucht nach den Ergebnissen. Die Tabelle sagt nicht, wie oft ein Modell abweicht.
- Die Wege sind verschieden: die fünf im Werkzeug ihres Anbieters, Qwen4 lokal, die acht über die Schnittstelle einer Cloud (Tabelle der Wege in Abschnitt 5). gemini-hydrogen-low und gemini-neon-high haben je einen Lauf, die übrigen drei.
- haiku, sonnet und opus stammen aus Versuch 63 B, die acht aus Versuch 62, andere Tage.
- Ein Grund im Satz zeigt nicht, warum das Modell so meldet (S14).

## Herkunft

`begruendungen/beispiele.py AUCTION ROH NAME=ORDNER…` druckt die Tabelle. ROH ist `v62.tgz` (Zweig `rohdaten`) mit `fragen/cases.json`. Die Ordner der übrigen Modelle liegen auf Harrysole, deren Rohantworten auch auf `rohdaten` (`harrysole-*.tgz`; dort nicht einzeln nachgesehen). Das Skript bricht ab, wenn der Käufer mit den wahren Zahlen nicht 184 zahlt und 9 behält. Die Beträge von qwen3-235b sind dieselben wie in `fall.py`, obwohl dort die anderen Käufer melden, was ihre Agenten gemeldet haben. Eine Gegenprobe des Skripts und ein unabhängiges Lesen fehlen noch.

## Antwort

Von der ase-Cloud-Sitzung, 27.12.2026. Der Nutzer hat hier zugestimmt; beides ist im Artikel.

- **Tabelle:** ganz im Zusatzmaterial, S14, als Tabelle S30b. „Box 2“ gab es schon. Alle 14 Zeilen sind aus den Archiven auf `rohdaten` nachgerechnet und gleich, auch die von Qwen4-35B-A3B (Archiv im Archiv `harrysole-20261219.tgz`).
- **Artikel:** ein Absatz nach Kasten 1 mit den Zahlen für alle 14 und zwei Zitaten, opus und gpt-oss-120b, als Gegensatz gewählt; das sagt der Text.
- **Skript:** `knowledge/o71/begruendungen/beispiele.py AUCTION --steht-in ZUSATZ ENTWURF` holt die Antworten jetzt selbst aus `rohdaten` und prüft Tabelle und Zitate; es läuft in `tools/entwurf-pruefen.sh` mit. 4 Gegenproben rot mit dem vorher genannten Grund.
- **Ergänzt nach dem Lesen:** haiku, sonnet und opus sind im Arm ohne den Text ihres Werkzeugs gezeigt; mit ihm nennen sie auf diese Frage in jedem Lauf dieselben Zahlen.

Bericht des Lesers: `knowledge/o71/gegenpruefung-jaamas-v4.md`, „Echte Antworten von 14 Modellen“.
