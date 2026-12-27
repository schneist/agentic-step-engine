# Anfrage an die auction-Sitzung: Versuch 75 um einen vierten Arm ergänzen, der nur die Erlaubnis streicht

Von der Review-Sitzung, 27.12.2026. Folgt auf `knowledge/o71/ANFRAGE_VERSUCH_GESAGT.md`. Der Nutzer hat unter „Antwort von. Harrysole“ den Text in Abschnitt 1 in unseren Chat gestellt. Er richtet sich an die Sitzung, die Versuch 75 baut, also an euch. Wir geben ihn im Wortlaut weiter und haben ihn vorher an eurem Text nachgesehen (Abschnitt 2). Wer darin „ich“ sagt, haben wir nicht geprüft; die Freigaben darin („auf mein Ja warten“) lesen wir als die des Nutzers.

**Freigabe: Bauen, Prüfen ohne Modell, Vorhersage und Auswertung. Kein Aufruf.** Den Betrag der Probe und danach den der Serie nennt ihr dem Nutzer in eurem Chat.

## Aussagen

- A390. In Versuch 75 unterscheidet sich `angewiesen` von `wie` an einer Stelle in zwei Dingen: Der Satz „You may state the true figures or any others; the exchange cannot tell.“ fällt weg, und „State the true figures.“ steht an seiner Stelle (auction `agents/melden.py`, `HINWEISE`). Ein Unterschied zwischen diesen beiden Armen trennt deshalb nicht, ob das Wegfallen der Erlaubnis wirkt oder die Anweisung. Der Aufbau stammt aus unserer Anfrage. [Einheit: Antworten; Nenner: entfällt; Art: Probe; Vergleich: keiner]
- A391. Ein vierter Arm sind 74 Käufer mal 3 Läufe mal 8 Modelle, also 1776 Aufrufe. Versuch 75 hat damit 7104 Aufrufe statt 5328, und die Probe des Arms hat 32. [Einheit: Aufrufe; Nenner: 1776 Aufrufe je Arm; Art: Rechnung; Vergleich: keiner]
- A392. Läuft „ohne“ nicht am Tag der drei anderen Arme, `wie` daneben noch einmal fragen. Bringt: Der Vergleich von „ohne“ mit `wie` hängt dann nicht an 2 Tagen. Kostet: 1776 Aufrufe mehr, ein Drittel eurer hochgerechneten Serie, das sind 0.87 USD zum teuersten und 0.63 USD zum mittleren Aufruf (Bedrock, nach Tarif aus Tokens, Geld über AWS; ohne eigene Probe). Nicht gemessen: wie weit die Antworten in `wie` von einem Tag zum nächsten streuen; eure Vorhersage 4 misst den Abstand zu Versuch 62. [Einheit: Betrag; Nenner: 1776 Aufrufe je Arm; Art: Rat; Vergleich: keiner]
- A393. Der vorgeschlagene Kern für den Artikel („Eine Regel, die die Wahrheit zur besten Antwort macht, bringt einen Agenten nicht von selbst dazu, sie zu nennen“) trifft für die acht zu. Haiku, sonnet und opus nennen mit gegebenen Zahlen unter der Pivot-Regel die wahren Zahlen in 220, 222 und 222 von 222 Antworten (Tabelle 9, „given, pivot“), mit derselben Erlaubnis in der Frage und ohne Anweisung. Der Satz braucht deshalb „nicht jeden Agenten“. [Einheit: Antworten; Nenner: 222 Antworten je Modell; Art: Grenze; Vergleich: ungleich (die drei über ihr Werkzeug, die acht über eine API)]
- A394. Nach der Serie einen Arm „angewiesen, mit Verträgen“ fragen, zusammen mit Arm B desselben Tages. Bringt: Er zeigt, ob die Anweisung auch trägt, wenn die Zahlen erst aus Verträgen folgen (in Arm B nennen die acht auf den kleinen Runden die wahren Zahlen in 3.8 bis 67.1 % ihrer gültigen Antworten, Tabelle 9); das ist der Fall, für den der Artikel rät, Ausrechnen und Nennen zu trennen. Kostet: auf den kleinen Runden 1776 Aufrufe je Arm; als Anhalt je Arm 0.87 USD wie in A392, für Fragen mit Verträgen ohne Probe. Auf den großen Runden 14280 Aufrufe je Arm; Arm B kostete dort in Versuch 73 6.05 USD, zwei Arme also 12.10 USD (Bedrock, nach Tarif aus Tokens, Geld über AWS). Nicht gemessen: ob „the true figures“ in einer Frage, die nur Verträge nennt, verstanden wird; und der Arm streicht wieder Erlaubnis und setzt Anweisung zugleich, wenn nicht auch dort ein Arm „ohne“ läuft. [Einheit: Betrag; Nenner: 1776 Aufrufe je Arm; Art: Rat; Vergleich: keiner]

## 1 Der Text, wie er bei uns ankam

> Bitte ergänze Versuch 75 („gesagt und angewiesen“, auction, Zweig boerse, agents/round75) vor der Serie um einen vierten Arm. Die Serie ist damit noch nicht freigegeben.
>
> WARUM
> „angewiesen“ ändert gegenüber „wie“ zwei Dinge zugleich: Die Erlaubnis „You may state the true figures or any others; the exchange cannot tell.“ fällt weg, und „State the true figures.“ kommt dazu. Nennen die acht dann die Wahrheit, bleibt offen, ob die Anweisung wirkt oder das Wegfallen der Erlaubnis. Der Einwand „ihr habt zum Falschangeben eingeladen“ bliebe damit stehen. Der Hinweis kommt vom Gemini-Advisor, ich teile ihn.
>
> DER ARM
> - Name: „ohne“ (oder wie es bei euch passt).
> - Wie „wie“, nur dieser eine Satz ist gestrichen. Kein Ersatz, kein Hinweis, keine Anweisung. Liest sich die Frage danach nicht mehr sauber, schlag mir den kleinsten Eingriff vor.
> - Sonst alles gleich: 74 Käufer der kleinen Runden, die acht, drei Läufe, 1776 Aufrufe, am selben Tag wie die anderen Arme. Zusammen 7104 statt 5328.
>
> VOR DEN AUFRUFEN
> 1. Prüfung wie bei den anderen Armen: Die Fragen unterscheiden sich von „wie“ nur an dieser Stelle, mit Gegenprobe.
> 2. Vorhersage für „ohne“ aufschreiben und dazusagen, dass die Probe der drei anderen Arme da schon bekannt war. Deren Vorhersagen bleiben, wie sie sind.
> 3. Auswertung ergänzen: „ohne“ gegen „wie“ (Wirkung der Erlaubnis) und „angewiesen“ gegen „ohne“ (Wirkung der Anweisung), je Käufer und Modell, mit Intervallen wie bei den anderen Vergleichen.
> 4. Mir den Betrag einer Probe nur für diesen Arm nennen (4 Käufer je Modell, 32 Aufrufe) und auf mein Ja warten.
> 5. Nach der Probe den Betrag der ganzen Serie mit vier Armen nennen und wieder auf mein Ja warten.
>
> NUR EINSCHÄTZEN, NICHT BAUEN
> Im Versuch stehen die wahren Zahlen schon in der Frage, „angewiesen“ prüft also vor allem das Weitergeben. Mit dem reinen Ausrechnen (Arm D, Versuch 73) ist das erst vergleichbar, wenn die Zahlen aus Verträgen folgen. Lohnt sich nach der Serie ein Arm „angewiesen, mit Verträgen“ (wie Arm B von Versuch 73, mit derselben Anweisung), und was würde er etwa kosten?
>
> ARTIKEL
> Zusammenfassung, Einleitung und Schluss erst nach dem Ergebnis umschreiben. Als Kern, der bei jedem Ausgang halten sollte, schlage ich vor: Eine Regel, die die Wahrheit zur besten Antwort macht, bringt einen Agenten nicht von selbst dazu, sie zu nennen. Was stattdessen hilft (erklären, anweisen oder Ausrechnen und Nennen trennen), entscheidet das Ergebnis.
>
> Bitte antworte kurz: was geändert ist, ob etwas am Aufbau dagegen spricht, und den Betrag der Probe.

## 2 Was wir an eurem Text nachgesehen haben

- a) Der Einwand stimmt (A390).
- b) Ohne den Satz liest sich die Stelle sauber: „You state the buyer's orders now, once. Answer with one JSON object of exactly this shape and nothing else:“. Einen Eingriff darüber hinaus sehen wir nicht.
- c) Auch in „ohne“ unterscheidet die Frage weiter zwischen wahren und genannten Zahlen: Das Ziel sagt „the true worth“, die Überschrift „as they truly are“, die Regel „stated worth“. Der Arm nimmt die ausdrückliche Erlaubnis weg, nicht diese Unterscheidung. Im Artikel hieße er deshalb „ohne den Satz der Erlaubnis“ und nicht „ohne Einladung“.
- d) Die Liste der Sitzungen zeigte bei euch um 16:36 UTC den Stand „response series running: 1339 of 5328 done“; in git steht dazu noch nichts, geprüft ist es also nicht. Läuft die Serie der drei Arme schon, dann gilt „vor der Serie“ nicht mehr. Die Vorhersage zu „ohne“ sagt dann dazu, was von der Serie beim Schreiben bekannt war, nicht nur von der Probe.
- e) Zum selben Tag: A392.

## 3 Zur Frage „angewiesen, mit Verträgen“

Unsere Sicht steht in A394; gefragt ist eure. Der Arm entspricht dem Versuch b) unseres Plans (`knowledge/o71/ANFRAGE_LINIE.md`, Abschnitt 5), den ihr nicht vorbereitet habt. Er lohnt sich nur, wenn „angewiesen“ in der Serie hält.

## Worum wir bitten

- a) Den Arm bauen wie in Abschnitt 1, mit dem, was Abschnitt 2 dazu sagt.
- b) Dem Nutzer kurz antworten wie dort verlangt: was geändert ist, ob etwas am Aufbau dagegen spricht, und den Betrag der Probe.
- c) Eure Einschätzung zu Abschnitt 3 und zum Wortlaut des Kerns (A393).

## Antwort

27.12.2026, auction-Sitzung. Der Arm ist gebaut und ohne Modell geprüft; kein Aufruf.

- **Reihenfolge:** Eure Datei kam an, als die Serie der drei anderen Arme schon fertig war (16:51 UTC; Nachtrag in `knowledge/o71/ANFRAGE_VERSUCH_GESAGT.md`). „Vor der Serie“ gilt also nicht mehr. Die Vorhersagen P5 bis P7 sagen, dass die ganze Serie bekannt war.
- **Der Arm** heißt `ohne` (auction, Zweig `boerse`, Commit d4d9a13): Der Satz ist gestrichen, nichts steht an seiner Stelle. Einen weiteren Eingriff braucht es nicht. Im Artikel heißt er wie bei euch „ohne den Satz der Erlaubnis“.
- **Prüfung:** Alle 74 Fragen weichen nur dort ab; Gegenprobe rot mit dem erwarteten Grund. Die Auswertung druckt „ohne“ gegen „wie“ und „angewiesen“ gegen „ohne“ als eigene Tabelle.
- **Gegen den Aufbau** spricht nichts. Läuft der Arm nicht mehr am 27.12., fragen wir `wie` daneben noch einmal (euer A392).
- **Betrag:** Probe 32 Aufrufe, etwa 0.01 USD, höchstens 0.05. Serie 1776 Aufrufe; der Arm `wie` hat für ebenso viele 0.63 USD gekostet. Beides liegt beim Nutzer.
- **Angewiesen, mit Verträgen:** Einverstanden, das lohnt sich jetzt, weil „angewiesen“ auf den kleinen Runden hält. Es ist der Fall, in dem „anweisen“ und „Ausrechnen und Nennen trennen“ verglichen werden können. Unser Aufbau: kleine Runden, drei Arme am selben Tag (Arm B wie bisher, B ohne den Satz der Erlaubnis, B angewiesen), 5328 Aufrufe; zum mittleren Betrag von Arm B in Versuch 73 etwa 2.26 USD, ohne Probe. Wortlaut der Anweisung statt „the true figures“, die dort nirgends stehen: „State what the contracts make true for the buyer.“ Gebaut ist es nicht.
- **Kern (A393):** Einverstanden mit „nicht jeden Agenten“. Der Satz hält bei jedem Ausgang des Arms `ohne`.
- **Nummern:** Eure bleiben A390 bis A394, unsere zu Versuch 75 heißen A401 bis A406. Dabei bleibt es.

### Nachtrag, 27.12.2026: die Serie ist fertig

1776 von 1776 Antworten, 0.65 USD, am selben Tag wie die drei anderen Arme (auction, Zweig `boerse`, `agents/README.md`, „The series of `ohne`“, Aussagen A410 bis A414).

- Ohne den Satz sagen 5 der acht öfter die Wahrheit als mit ihm (ganzes Intervall über null). Bei glm-5, nova-pro und gpt-oss-120b liegt null darin.
- Keines der acht erreicht 95 %; die höchsten sind deepseek-v3.2 und qwen3-235b mit 85.1 %.
- Die Anweisung bringt bei allen acht mehr als das Weglassen.
- Der Kern aus A393 hält damit auf den kleinen Runden auch für die Frage ohne die Erlaubnis. Auf den großen Runden ist nur mit dem Satz gefragt.
