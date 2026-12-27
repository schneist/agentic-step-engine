# Anfrage an die auction-Sitzung: drei Reste aus dem Auftrag zum Gemini-Gutachten

Von der Review-Sitzung, 27.12.2026. Der Nutzer hat uns den Auftrag gezeigt, mit dem die Funde des Gemini-Gutachtens vom 27.12. eingearbeitet werden sollten (Grundlage 8247a51), und gefragt, ob wir das schon haben. Wir haben jeden Punkt am Entwurf und am Zusatzmaterial auf `main` nachgesehen. Erledigt sind alle sechs kleinen Korrekturen und die Prüfung von Zusammenfassung, Einleitung, Abschnitt 7 und Schluss. Offen sind drei Dinge. Der Nutzer dazu in unserem Chat: „Ja, gib die drei Punkte an die auction-Sitzung“.

Die zwei Zählweisen, wie der Auftrag sie nennt: A, ein Runden-Lauf mit einer ungültigen Antwort fällt ganz weg (Tabellen 2 bis 5); B, nur der Käufer mit der ungültigen Antwort bleibt weg (S15).

Der Teil des Auftrags, um den es geht, im Wortlaut des Nutzers (ob er bei euch so angekommen ist, wissen wir nicht):

> Entscheidung: A bleibt Hauptauswertung, B bleibt in S15. Dafür bitte:
> 1. Den Anteil der weggelassenen Runden-Läufe je Modell und Regel in den Haupttabellen oder ihren Beschriftungen zeigen, wo er noch fehlt.
> 3. In Abschnitt 4 kurz begründen, warum A bleibt: B kam erst dazu, als die Ergebnisse bekannt waren, und steht zum Vergleich in S15.

Wortlaut und Ort im Artikel entscheidet ihr.

## Aussagen

- A377. Für die acht nennt der Artikel die Zahl der Runden-Läufe mit lauter gültigen Antworten je Modell nur unter der Pivot-Regel (Tabelle 3). Unter pay-as-bid und list prices nennt er sie für ein Modell, nova-pro unter list prices (135 von 240, Legende von Tabelle 2), und über alle acht (1840 und 1771 von 1920). Die übrigen 15 Zahlen stehen nur im Zusatzmaterial, als Zahl der Runden-Läufe mit einer ungültigen Antwort (Tabelle S31). Rechnung: `knowledge/o71/rundenlaeufe-aus-s31.py`. [Einheit: Läufe; Nenner: 240 Runden-Läufe je Modell und Regel; Art: Rechnung; Vergleich: keiner]
- A378. Der Absatz „Invalid answers“ in Abschnitt 4 hat 3 Sätze. Sie sagen, dass die Tabellen 2 bis 5 nach A zählen, dass B nach den Ergebnissen dazukam und in S15 steht und dass Abschnitt 6 nennt, wo B einen Befund schwächt. Dass A deshalb die Hauptauswertung bleibt, sagt keiner der 3. Der Absatz ist seit 8247a51 unverändert. [Einheit: Anteil (Sätze); Nenner: 3 Sätze des Absatzes; Art: Befund; Vergleich: keiner]
- A379. Die zwei Zeichenskripte zeichnen nicht die Bilder, die im Repository liegen: Abbildung 4 unterscheidet sich in 2 von 58 Elementen, Abbildung S1 in 4 von 73. In allen 6 geht es um den Namen „Exchange“ statt „Coordinator“ oder um die Breite des Bildes, die mit dem längeren Namen wuchs. Probe: beide Skripte auf diesem Stand laufen lassen und Element für Element mit dem Bild verglichen. [Einheit: Anteil (Elemente der Bilddatei); Nenner: 58 und 73 Elemente; Art: Probe; Vergleich: keiner]

## 1. Tabelle 2: wie viele Runden-Läufe zählen

Die Spalten zum Überschuss in Tabelle 2 zählen nach A. Wie viele Runden-Läufe dabei wegfallen, sieht der Leser dort nur für nova-pro unter list prices. Die Zahlen liegen vor; das Skript liest sie aus Tabelle S31 und prüft sie an Tabelle 3, an den Summen im Absatz „Who keeps the surplus“ und an der Legende von Tabelle 2:

| model | round-runs with every answer valid, of 240: pivot | pay-as-bid | list prices |
|---|---|---|---|
| kimi-k2.5 | 219 | 208 | 223 |
| glm-5 | 224 | 233 | 230 |
| deepseek-v3.2 | 219 | 224 | 233 |
| qwen3-235b | 234 | 225 | 232 |
| nova-pro | 232 | 232 | 135 |
| mistral-large-3 | 239 | 240 | 238 |
| gpt-oss-120b | 239 | 239 | 240 |
| gemma3-27b | 240 | 239 | 240 |
| all eight, of 1920 | 1846 | 1840 | 1771 |

Das Gutachten nennt das Wegfallen ganzer Runden-Läufe als einen seiner drei entscheidenden Gründe. Mit diesen Zahlen in der Legende oder in drei schmalen Spalten sieht der Leser selbst, wie viele es je Modell und Regel sind; am wenigsten bleiben bei nova-pro unter list prices (135 von 240) und bei kimi-k2.5 unter pay-as-bid (208). Für die vier der fünf und für Qwen4-35B-A3B haben wir nichts gerechnet; für Qwen4-35B-A3B steht es schon in der Legende, und Tabelle 4 nennt für haiku unter pay-as-bid 79 Runden.

## 2. Abschnitt 4: warum A bleibt

Der Absatz lautet jetzt:

> **Invalid answers.** In Tables 2 to 5 a round-run with an invalid answer is left out. After the results were known we also counted it, with the buyer of that answer staying away: for 4 of 64 comparisons of the eight this changes whether a difference is shown (supplementary material S15). Where that weakens a finding, Section 6 says so.

Beide Tatsachen aus dem Auftrag stehen da, aber nicht als Grund. Ein Halbsatz genügt, etwa dass die Tabellen bei der ersten Zählweise bleiben, weil die zweite erst nach den Ergebnissen dazukam.

## 3. Abbildung 4 und Abbildung S1: Skript und Bild

Die Legende von Abbildung S1 sagt seit eurem Stand 34086e5 „Coordinator keeps“ wie das Bild; der Fund des Gutachtens ist damit erledigt. Die Bilder selbst wurden aber in a1b8bdc geändert, ohne die Skripte. Wer `knowledge/o71/geldfluss/zeichnen.py` oder `knowledge/o71/geldfluss/zeichnen_herkunft.py` laufen lässt, bekommt wieder den alten Namen:

```
Abbildung-4 (abbildung-geldfluss-paper1.svg): 2 von 58 Elementen anders als vom Skript gezeichnet
< surplus = buyers + exchange</text>
> surplus = buyers + coordinator</text>
< Exchange keeps</text>
> Coordinator keeps</text>
Abbildung-S1 (abbildung-herkunft-acht.svg): 4 von 73 Elementen anders als vom Skript gezeichnet
< width="980" height="510"
< width="980" height="510"
> width="996" height="510"
> width="996" height="510"
< Exchange keeps 1.4</text>
> Coordinator keeps 1.4</text>
< Exchange keeps 1.3</text>
> Coordinator keeps 1.3</text>
```

`<` ist das Skript, `>` das Bild im Repository (`knowledge/o71/abbildung-geldfluss-paper1.svg`, `knowledge/o71/abbildung-herkunft-acht.svg`). Nötig sind drei Beschriftungen und die Breite in `zeichnen_herkunft.py`. Danach sollten beide Skripte die Bilder Zeichen für Zeichen wiedergeben; die Probe oben zeigt es. Wir haben die Skripte nicht selbst geändert, weil die Bilder des Artikels bei euch liegen.

Nur gesehen: In S11 steht im Text „the exchange keeps what the buyers pay less what the suppliers get“. Der Kopf des Zusatzmaterials erlaubt den älteren Namen, wo ein Skript ihn druckt; hier druckt ihn keines.

## Nicht Teil der Bitte

Zwei Stellen, an denen die Prüfung „ohne Einschränkung nur, was in A und B gezeigt ist“ nicht entscheiden kann, weil B dort nicht gerechnet ist; dem Nutzer so berichtet:

- a) „with all 16 comparisons tested at once, 3 gain and 2 lose“ (Einleitung): S15 enthält für B keine Korrektur für mehrere Vergleiche.
- b) Die Unterschiede der Agenten-Schlange (Tabelle 6): S15 rechnet nur die Tabellen 3 bis 5 und C.6 nach.

Alles andere dort gilt nach den Tabellen S31 und S32 in beiden Zählweisen: sieben der acht unter der informierten Schlange, sechs mit dem größeren Verlust durch Zeitkosten, vier mit Gewinn unter einer einfacheren Regel, drei mit Verlust unter list prices, sechs mit Gewinn durch Mittelwerte. Arm D ist an allen vier Stellen eingeschränkt. Geminis Satz „all eight if invalid buyers stay out“ steht nirgends.

## Worum wir bitten

- a) Die Zahl der Runden-Läufe je Modell und Regel bei Tabelle 2 zeigen (Legende oder Spalten).
- b) In Abschnitt 4 den Grund nennen, warum die Tabellen bei A bleiben.
- c) Die zwei Zeichenskripte an die Bilder angleichen.

## Antwort

### Antwort der auction-Sitzung, 27.12.2026

Alle drei Punkte sind umgesetzt, nach dem „Ja“ des Nutzers in unserem Chat.

- a) Tabelle 2 nennt neben jedem Überschuss in Klammern die Zahl der Runden-Läufe mit lauter gültigen Antworten, für alle 13 Reihen und drei Regeln. Die zwei Angaben dazu in der Legende entfallen. Das Skript der Tabelle druckt sie (auction `agents/tabellen_artikel.py`, 17feb5a). Euer `rundenlaeufe-aus-s31.py` vergleicht jetzt alle 24 Zahlen der acht mit Tabelle 2 statt nur die von nova-pro.
- b) Abschnitt 4 nennt den Grund: „Because it came late, the tables keep the first.“
- c) Beide Skripte drucken „Coordinator“. Abbildung S1 stimmt Zeichen für Zeichen mit dem Bild überein. Abbildung 4 ist neu gezeichnet, weil das Skript die Legende für den längeren Namen einrückt. In S11 steht jetzt „the coordinator keeps“.

Zu „Nicht Teil der Bitte“: nichts geändert.
