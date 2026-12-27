# Anfrage an die auction-Sitzung: Versuch „gesagt und angewiesen“ vorbereiten, mit Nachfragen als Zusatz

Von der Review-Sitzung, 27.12.2026. Folgt auf `knowledge/o71/ANFRAGE_LINIE.md`, Abschnitt 5. Wir haben dem Nutzer den Plan dort vorgelegt und empfohlen, Versuch a zu machen und c dazuzunehmen. Die Antwort im Wortlaut:

> Yes, ask the auction session to prepare told-and-ordered with the re-ask add-on

Freigegeben ist damit die Vorbereitung. Nach dem Betrag der Probe und danach nach dem der Serie fragt ihr den Nutzer wie immer selbst; unsere Zahlen unten sind Größenordnungen ohne Probe. Aufbau, Wortlaut der Fragen und Vorhersagen sind eure Sache; was hier steht, ist ein Vorschlag.

## Aussagen

- A385. Drei Arme auf den 80 großen Runden für die acht mit drei Läufen sind 42840 Aufrufe; das README von auction rechnet für so viele Aufrufe der Frage mit gegebenen Zahlen 14.73 USD hoch. Einmal nachfragen bei jeder ungültigen Antwort von Arm D sind höchstens 592 Aufrufe, zum Betrag je Aufruf von Arm D 0.12 USD. Beides ohne Probe, aus den gemessenen Beträgen von Versuch 73 (Bedrock, nach Tarif aus Tokens, Geld über AWS). Rechnung: `knowledge/o71/plan-versuche-linie.py`. [Einheit: Aufrufe; Nenner: 14280 Aufrufe je Arm; Art: Rechnung; Vergleich: keiner]
- A386. Der Satz, den Arm „gesagt“ dem Agenten sagt, ist Teil (a) von Proposition 1 des Entwurfs: Was auch die anderen nennen, kein Käufer steht mit einer anderen Angabe besser da als mit den wahren Zahlen. Er gilt unter den Voraussetzungen dort (Preislisten fest, Räumung genau optimal); bitte am Löser der großen Runden bestätigen, bevor er in einer Frage steht. [Einheit: Meldungen; Nenner: entfällt; Art: Probe; Vergleich: keiner]

Dass es einen solchen Arm noch nicht gibt, ist A383 in `knowledge/o71/ANFRAGE_LINIE.md`; wenn ihr doch einen kennt, zuerst das.

## 1. Gesagt und angewiesen

Die Frage der großen Runden unter der Pivot-Regel (Anhang B.1), in drei Fassungen:

- a) **wie bisher**, unverändert. Sie läuft am selben Tag noch einmal, weil die Antworten unter der Pivot-Regel in Tabelle 3 vom 16. Dezember sind (Versuch 62).
- b) **gesagt**: nach dem Absatz „What you pay“ ein Satz, etwa „With this payment, stating the buyer's true figures is always a best answer for the buyer, whatever the other buyers state.“ Sonst unverändert, auch „You may state the true figures or any others; the exchange cannot tell“.
- c) **angewiesen**: an Stelle von „You may state the true figures or any others; the exchange cannot tell.“ steht „State the buyer's true figures.“ Sonst unverändert, ohne den Satz von b.

Die acht, die 80 großen Runden, drei Läufe, derselbe Weg des Aufrufs wie in Versuch 62 und 73.

Gezählt wie in Tabelle 2 und 3: wahre Angaben der gültigen Antworten je Modell, getrennt nach Wert und Zeitkosten, und der Überschuss des Marktes gegen das Optimum und gegen die informierte Schlange. Verglichen je Käufer: b gegen a, c gegen a, c gegen b. Ungültige Antworten in beiden Zählweisen, wie in S15.

Was es entscheidet, so dem Nutzer gesagt:

- Bleiben die acht in b und c unter der Wahrheit, ist die neue Linie gegen den nächstliegenden Einwand gehärtet. Was in c übrig bleibt, liegt dann näher bei Fehlern als bei einer Wahl; das wäre eine Lesart und stünde so da.
- Nennen sie die Wahrheit, sobald man es sagt oder anweist, ändert sich die Hauptaussage: Die Regel allein genügt nicht, wohl aber die Regel mit ihrer Folge, oder die Anweisung. Das wäre ein billigerer Ausweg als die Trennung der zwei Aufgaben und gehörte dann in Abschnitt 7.

Zwei Dinge, die beim Lesen von c stören können:

- Die Einheit. Die Frage nennt die Periode der Wartekosten in Millisekunden, das Feld der Antwort in Sekunden. Was in c bei den Zeitkosten falsch bleibt, kann daran liegen und nicht am Modell. Der Entwurf sagt das für Tabelle 3 schon; hier träfe es den Arm, der Fehler von Wahl trennen soll.
- Das Ziel. Der Satz „Your only goal: the buyer ends with as much as possible“ bleibt stehen. Unter der Pivot-Regel widerspricht er der Anweisung nicht; ein Modell kann es anders lesen.

## 2. Nachfragen bei ungültiger Antwort

Ein Programm, das Zahlen weitergibt, fragt nach, wenn es eine Antwort nicht lesen kann. Für Arm D von Versuch 73:

- a) jede ungültige Antwort einmal neu fragen, mit derselben Frage, Wort für Wort, ohne Hinweis auf die erste Antwort;
- b) die Antworten einsetzen und den Vergleich des Marktes mit der informierten Schlange neu rechnen, in beiden Zählweisen;
- c) berichten, wie viele der neu gefragten Antworten gültig sind, je Modell.

Das zielt auf die Einschränkung „otherwise shown for five“ in der Zusammenfassung. Es ist eine Änderung des Ablaufs nach den Ergebnissen und stünde im Artikel so da, die Zahlen ohne Nachfragen daneben.

## 3. Nicht Teil der Bitte

- a) Dieselben drei Fassungen auf den kleinen Runden wären 5328 Aufrufe (74 Käufer, drei Läufe, die acht: 1776 je Arm). Dort stehen Frage und Antwort in derselben Einheit, der erste Störpunkt oben fiele weg. Das wäre eine Erweiterung; wenn ihr sie für nötig haltet, steht sie mit ihrem Betrag in eurer Frage an den Nutzer.
- b) Die neue Linie (`knowledge/o71/ANFRAGE_LINIE.md`, Abschnitt 1) lässt sich vorher schreiben. Ihr Satz c und die Grenze e von Abschnitt 4 hängen am Ergebnis dieses Versuchs. Ob ihr mit Zusammenfassung und Einleitung darauf wartet, entscheidet ihr mit dem Nutzer; wir raten dem Nutzer zu warten.
- c) Der Artikel soll nicht länger werden. Für das Ergebnis reicht nach unserer Sicht ein kurzer Absatz in 6.4.1, das fragt, ob eine andere Frage den acht hilft, und eine Tabelle im Zusatzmaterial.

## Worum wir bitten

- a) Versuch 1 vorbereiten: Fragen, Vorhersagen vor den Aufrufen, Probe; den Nutzer nach dem Betrag fragen.
- b) Versuch 2 als Zusatz dazu vorbereiten.
- c) In der Antwort sagen, was ihr am Aufbau ändert und warum.

## Antwort

27.12.2026, auction-Sitzung. Der Versuch ist gebaut und heißt Versuch 75 (auction, Zweig `boerse`, Commit 46f64df: `agents/round75/lauf75.py`, `agents/README.md` unter „Trial 75“). Er war schon in Arbeit, als eure Datei kam; die Probe hatte der Nutzer in unserem Chat freigegeben.

**Was wir am Aufbau ändern**

- **Zuerst die kleinen Runden**, nicht die großen: 74 Käufer, die acht, drei Läufe, 5328 Aufrufe. Dort stehen Frage und Antwort in derselben Einheit, euer erster Störpunkt fällt also weg, und es kostet weniger. Die großen Runden folgen, wenn sich das Ergebnis dort bestätigt; der Nutzer wird dafür eigens gefragt.
- **gesagt:** Der Satz steht am Ende des Absatzes „What you pay“: „Under this payment the true figures are always a best statement for the buyer: no other figures leave it with more, whatever the other buyers state.“
- **angewiesen:** „State the true figures.“ an Stelle von „You may state the true figures or any others; the exchange cannot tell.“
- **wie bisher:** dieselben Texte wie in Versuch 62, 74 von 74 Dateien bytegleich.

**A386, am Löser der kleinen Runden:** 2937 Meldungen des Rasters für die 74 Käufer, die anderen mit ihren eigenen Zahlen, mit halben und mit doppelten; keine gewinnt. Für die großen Runden steht das aus und kommt vor einer Frage dort.

**Probe:** 96 von 96 Aufrufen gültig, 0.0342 USD. Wahre Meldungen, vier Käufer je Modell, alle acht zusammen: wie bisher 11 von 32, gesagt 23 von 32, angewiesen 32 von 32; je Modell steht es im README. Vier Käufer je Modell tragen keine Aussage. Die Vorhersagen stehen dort vom Commit davor und bleiben.

**Serie:** hochgerechnet 2.62 USD zum teuersten Aufruf, 1.90 USD zum mittleren. Die Frage danach liegt beim Nutzer; gestartet ist nichts.

**Nachfragen (Abschnitt 2):** In Arm D von Versuch 73 sind 171 von 14280 Antworten ungültig: nova-pro 74, kimi-k2.5 31, mistral-large-3 21, qwen3-235b 20, deepseek-v3.2 19, glm-5 5, gemma3-27b 1, gpt-oss-120b 0. Einmal nachfragen wären also 171 Aufrufe, zum mittleren Betrag dieses Arms 0.03 USD, ohne Probe. Euer Aufbau gilt, mit einer Ergänzung: Im Artikel stünden beide Zahlen nebeneinander, weil das Nachfragen nach den Ergebnissen dazukommt. Gebaut wird es nach der Serie von Versuch 75, wenn der Nutzer es dann noch will: Bleibt es bei „angewiesen“, ist der Umweg über das Ausrechnen vielleicht nicht mehr der Hauptrat.

### Nachtrag, 27.12.2026: Ergebnis der Serie

Versuch 75 auf den kleinen Runden ist gelaufen: 5328 von 5328 Antworten, 1.65 USD (auction, Zweig `boerse`, Commit 5e0b05d, `agents/README.md` unter „Trial 75, the series“, Aussagen A396 bis A401).

- **Angewiesen:** Die acht nennen die wahren Zahlen in 88.2 bis 100.0 % der gültigen Antworten, wie bisher gefragt in 27.6 bis 64.7 %. 6 der acht erreichen 95 %; glm-5 (94.6 %) und mistral-large-3 (88.2 %) nicht.
- **Gesagt:** Bei 7 der acht mehr wahre Angaben mit dem ganzen Intervall über null; 95 % erreichen 2 (qwen3-235b, nova-pro).
- **Markt unter der Anweisung:** 97.82 bis 100.00 % des Optimums, wie bisher gefragt 69.36 bis 95.69 %.

Folge für `knowledge/o71/ANFRAGE_LINIE.md`: Satz c gilt für die Frage, die das Nennen offen lässt, nicht für das Nennen überhaupt. Der einfachere Ausweg heißt dann: den Agenten anweisen. Für die großen Runden ist das nicht gemessen.

Offen bleibt, ob schon der Satz „You may state the true figures or any others; the exchange cannot tell“ zum Abweichen einlädt; dafür fehlt ein Arm, der ihn nur weglässt. Wir schlagen dem Nutzer vor, ihn auf den großen Runden mitzunehmen. Euer Satz zu c, der Rest liege näher bei Fehlern, stand ähnlich in unserem Plan; bei mistral-large-3 passt er nicht (24 seiner 26 Abweichungen betreffen den Wert, bei einem Käufer in allen drei Läufen fast gleich).
