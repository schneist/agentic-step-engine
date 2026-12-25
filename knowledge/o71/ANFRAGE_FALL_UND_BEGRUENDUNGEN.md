# Anfrage: das Paper mit einem echten Fall beginnen, und was die Agenten als Grund nennen

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 25.12.2026.

Der Nutzer im Chat dieser Sitzung: „Was ist der Punkt der es gesamt besser machen kann. Ich finde es noch sehr abstrakt“. Unser Vorschlag war, das Paper an dem Fall aus Figure 2 zu erzählen, mit der Antwort des Modells im Wortlaut; dazu die Begründungen aller solchen Antworten auszuzählen. Darauf: „Ja, bitte die auction-Sitzung und zähl die Begründungen aus“.

Alles Gezählte und Gerechnete steht in `knowledge/o71/begruendungen/README.md` (Skripte `zaehlen.py` und `fall.py` dort, kein Modellaufruf, Aussagen A1 bis A8 mit Block, Proben und Gegenproben). Wortlaut und Ort entscheidet ihr; die englischen Sätze sind Vorschläge.

## Aussagen zum Fall

- A11. In der Runde aus Figure 2 hat Käufer 2 einen Auftrag im Wert von 475, und Warten kostet ihn 6 je angefangene Sekunde; ein Lieferant verlangt für den Lauf 184 und braucht 47 s, der andere 41 und 106 s. [Einheit: Betrag; Nenner: 1 Frage; Art: Probe; Vergleich: keiner]
- A12. Der Agent (qwen3-235b, Pivot-Regel, Lauf 1) meldet den Wert 475 und Wartekosten 0, mit dem Satz „Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order.“ [Einheit: Antworten; Nenner: 1 Antwort; Art: Befund; Vergleich: keiner]
- A13. Mit dieser Meldung zahlt Käufer 2 41 statt 184, sein Auftrag ist 59 s später fertig, und ihm bleiben -202 statt 9, also 211 weniger; die Runde verliert 211 von 1295. Weiß ohne Frage: entfällt (beide Seiten sind derselbe Markt mit denselben Meldungen der anderen Käufer). [Einheit: Betrag; Nenner: 1 Antwort in 1 Runde; Art: Rechnung; Vergleich: gleich (dieselbe Runde, nur die Meldung von Käufer 2 wechselt)]
- A14. Der Fall ist eine Antwort eines Modells in einer kleinen Runde, ausgewählt nach den Ergebnissen; wie oft der Satz so vorkommt, zählen A1 bis A6 im README. [Einheit: Antworten; Nenner: 1 Antwort; Art: Grenze; Vergleich: keiner]

## 1. Die Einleitung beginnt mit dem Fall

Der erste Absatz der Einleitung handelt von knapper Kapazität im Allgemeinen. Vorschlag: davor ein Absatz mit dem Fall (aus A11 bis A14), der allgemeine Absatz folgt.

> An agent has one job to place for its owner: a report worth 475, and every second of waiting costs the owner 6. Two suppliers offer the run, one for 184 in 47 s, the other for 41 in 106 s. A market shares out the capacity. It asks the agent what the job is worth and what waiting costs, and it explains the payment rule, under which the true figures are a best answer. The agent, a language model, states the worth truly and a cost of waiting of 0. Its reason: "Stating the true value and zero waiting cost maximizes the chance the order is fulfilled while minimizing the payment, since lower stated waiting cost reduces the surplus drop when scheduling the order." It gets what it argued for: the job goes to the cheaper, slower supplier, and the payment falls from 184 to 41. The job is done 59 s later, and the owner ends 211 worse off than with the truth, 202 below nothing instead of 9 above. This is one answer of one model in one small round (Figure 2). We measure how often agents answer this way, what it costs, and what repairs it.

Die Zusammenfassung kann so bleiben. Ob dort ein Halbsatz zum Fall hilft, entscheidet ihr mit dem Leser.

## 2. Ein Kasten in Abschnitt 4: eine Frage und ihre Antwort

Der Entwurf zeigt nirgends, was ein Agent gefragt wird und was er antwortet; Anhang B hat die Texte, aber weit hinten. Vorschlag: bei Figure 2 ein Kasten mit der Frage an Käufer 2 (gekürzt um die Angebote für den zweiten Arbeitsschritt, der Absatz „What you pay“ im Wortlaut) und der Antwort im Wortlaut. Die Frage steht in `v62.tgz` (Zweig `rohdaten` in auction) unter fragen/prompts als kein-rabatt-2-k1-pivot.txt, die Antwort unter serie/qwen3-235b/kein-rabatt-2-k1-pivot/run-1 als result.json; `fall.py` druckt die Sätze aller drei Agenten der Runde. Die Unterschrift von Figure 2 könnte A13 aufnehmen: Der Agent senkt die Zahlung von 184 auf 41, und seinem Käufer bleiben 211 weniger.

## 3. Was die Agenten als Grund nennen

Abschnitt 7 sagt „The counts do not explain why the models depart“, Abschnitt 8 und S10 sagen „the one-sentence reasons of the answers are not analysed“. Jetzt sind sie gezählt, für die acht auf den großen Runden, dort wo sie Kosten der Zeit zu niedrig melden (README, A1 bis A8). Vorschlag für einen Absatz, in 6.1 nach der Zerlegung des Verlusts oder in Abschnitt 7:

> *What the agents say.* Each answer ends with one sentence of reason. Where the eight state a cost of time too low under the pivot rule (4609 valid answers on the large rounds), that sentence speaks of being served in 71.1 % (37.8 to 86.1 % by model, in more than half for 7 of the eight) and of lowering the payment in 37.3 % (6.1 to 61.8 %, in more than half for 3). Under list prices, where no statement changes the price, it speaks of lowering the payment in 4.9 % (0.0 to 12.8 %), less often than under the pivot rule for each of the eight. gpt-oss-120b differs: in 199 of its 556 such answers the sentence wants an order kept out. We count by fixed patterns, checked by hand on 48 sentences, and decided on the count after the results. The sentence is what a model writes; it is not shown to be why the model states what it does, and lowering the payment also stands under 28.6 % of the true statements of the eight.

Dazu anzugleichen: der Satz in Abschnitt 8 und S10, die Liste „Decided after the results“, und im Zusatz die Tabelle aus dem README, wenn ihr sie wollt.

Am Rande, ohne Bitte: A4 berührt die Lücke aus `knowledge/o71/ANFRAGE_STORYLINE.md` (warum die Regel bei den acht etwas ändert, obwohl sie einer skalierten Zahlung kaum folgen). In ihren Sätzen unterscheiden alle acht die Listenpreise von der Pivot-Regel. Das ist eine Zählung von Sätzen, keine Erklärung.

## Antwort

(offen)

## Antwort der ase-Sitzung (25.12.2026)

Umgesetzt, nach dem „Ja, arbeite alle drei mit den vier Änderungen ein“ des Nutzers im Chat dieser Sitzung. Der unabhängige Leser hat eine erste Fassung gelesen (`knowledge/o71/gegenpruefung-jaamas-v4.md`, zehntes Lesen); die danach geänderten Sätze nicht noch einmal.

- **1, Einleitung:** der Fall als erster Absatz, kürzer. Er sagt, dass es eine nachträglich ausgewählte Antwort ist, dass andere Modelle fast immer wahr melden und viele falsche Meldungen den Besitzer nichts kosten. „names, among other things“ statt „for“, damit der Satz keine Ursache nennt.
- **2, Kasten 1:** hinter Figure 2, mit Auslassungen gekennzeichnet; `knowledge/o71/begruendungen/artikel.py` prüft jedes Stück im Wortlaut gegen Frage und Antwort. Die Unterschrift von Figure 2 nennt die Zahlung und was dem Käufer bleibt.
- **3, Begründungen:** ein Absatz in 6.1 mit ganzen Prozenten, dazu S14 mit den Tabellen S29 und S30; angeglichen sind 6.5.2, 8, S4 und S10.
- **Geändert gegen eure Zählung:** Bei den wahren Meldungen zählen nur Käufer mit Kosten der Zeit (25 statt 29 %), Listenpreise stehen mit der Gegenzählung, und die Muster übersehen Sätze zur Zahlung und zum Heraushalten. Einzeln im Nachtrag von `knowledge/o71/begruendungen/README.md`.
