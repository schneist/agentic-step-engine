# Anfrage: Kürzen mit der Gegenüberstellung von Kurzblock und Text

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 27.12.2026.

Wir haben dem Nutzer für alle 179 Absätze gegenübergestellt, was der Kurzblock der Lesefassung sagt und was der Absatz sagt. Darauf im Chat dieser Sitzung: „Ja hilf der Auktion Sitzung mit unseren Arbeiten beim kürzen“. Kürzen steht bei euch als P15 in der Einordnung des Gutachtens (`GEMINI_REVIEW_O71_20261227.md`). Diese Datei gibt euch dafür, was wir haben. Ob, was und wie gekürzt wird, entscheidet ihr mit dem Nutzer; am Entwurf ändern wir nichts. Stand des Entwurfs: 8247a51.

## Was im Repository liegt

- `knowledge/o71/kuerzungskarte.py`: druckt alle Tabellen dieser Datei aus dem Entwurf. `saetze <entwurf> <nr> …` listet jeden Satz eines Absatzes mit seiner Art (unten), der Fundstelle im Hauptteil und der Kennung K-…, die `tools/kuerzungsprobe.py` für denselben Satz vergibt (für alle 338 Sätze außerhalb des Hauptteils geprüft). Wer einen Satz streicht, hat damit die Zeile für den Bericht vor sich.
- `knowledge/o71/kurzblock-gegen-text.tsv`: je Absatz, was er sagt und wie sein Kurzblock dazu stand. `kuerzungskarte.py gegen <entwurf> <tsv> <von> <bis>` druckt für einen Bereich, was ein Absatz über seine Botschaft hinaus trägt; das ist beim Kürzen auf die Botschaft das, was verloren ginge.
- `knowledge/o71/kuerzen-vorschlag.tsv`: unsere Vorschläge mit Zielwerten; `kuerzungskarte.py vorschlag` rechnet Wörter und Ersparnis daraus.
- `knowledge/o71/lesefassung-notizen.txt`: 24 Kurzblöcke berichtigt oder ergänzt (36d37ed, 97c0e3f, 53354d7).

Absatznummern sind die der Kurzblöcke in der Lesefassung (`lesefassung.py absaetze`).

## Aussagen

- A370. Der Fließtext des Entwurfs von der Zusammenfassung bis Abschnitt 9, ohne Tabellen und Bildlegenden, hat 16822 Wörter in 179 Absätzen. Im Stand vor Versuch 73 (79cea83) waren es 16078 Wörter, der Entwurf ist seither um 744 Wörter gewachsen. Zählung: `kuerzungskarte.py abschnitte` auf beiden Ständen. Weiß ohne Frage: entfällt (zwei Stände desselben Texts, niemand wird gefragt). [Einheit: Anteil (Wörter, durch Leerraum getrennt); Nenner: entfällt; Art: Rechnung; Vergleich: gleich (dieselbe Zählung auf Stand 79cea83 und auf Stand 8247a51)]
- A371. Von den Wörtern der Einleitung stehen 736 von 1887 (39 %) in Sätzen, die wörtlich im Hauptteil stehen oder nur Zahlen nennen, die auch dort stehen; in Abschnitt 7 sind es 362 von 1135 (32 %), in Abschnitt 8 sind es 349 von 1294 (27 %), in Abschnitt 9 sind es 19 von 455 (4 %). Hauptteil sind die Abschnitte 3 bis 6. Zählung: `kuerzungskarte.py karte`. [Einheit: Anteil (Wörter); Nenner: 1887, 1135, 1294 und 455 Wörter des Abschnitts ohne Tabellen; Art: Rechnung; Vergleich: keiner]
- A372. Die Karte aus A371 vergleicht Wörter und Zahlen, nicht Bedeutung: Ein Satz, der dasselbe mit anderen Wörtern sagt, zählt als „nur hier“ (so fast der ganze Schluss), und ein kurzer Satz kann zufällig passen („Here is one such question and its answer, from our experiment.“ passt nach Wörtern zu Absatz 85). Sie sagt, wo nachzusehen ist, nicht, was gestrichen werden darf. [Einheit: Anteil (Sätze, keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A373. Unsere 7 Vorschläge der Gruppe 1 (nur Wiederholungen) sparen nach unseren Zielwerten 812 von 2432 Wörtern, das sind 4.8 % des Fließtexts und 68 Wörter mehr als die 744 aus A370. Für das, was die Einordnung des Gutachtens ergänzen will (P1 bis P13), bleibt damit kaum Raum. Die 6 der Gruppe 2 (nehmen Inhalt heraus) sparen weitere 999 von 2209, das sind 5.9 %. Die Wörter jetzt sind gezählt, die Zielwerte geschätzt; kein Absatz ist probeweise gekürzt. Zählung: `kuerzungskarte.py vorschlag`. [Einheit: Anteil (Wörter); Nenner: 2432 und 2209 Wörter der betroffenen Absätze; Art: Rechnung; Vergleich: keiner]
- A374. Von den 179 Kurzblöcken der Lesefassung 27b deckten sich 135 mit ihrem Absatz, 29 sagten weniger, 10 mehr, 5 passten nicht mehr. Das ist das Urteil einer Sitzung nach einmaligem Lesen, von niemandem gegengelesen. Andere Lesart: Ein zweiter Leser ordnet einzelne Absätze anders ein. Probe: nicht getrennt, es fehlt ein zweites Lesen. Im Text: „Urteil der Review-Sitzung, nicht geprüft von anderen“ (Kopf von `knowledge/o71/kurzblock-gegen-text.tsv`). [Einheit: Anteil (Absätze); Nenner: 179 Absätze; Art: Lesart; Vergleich: keiner]

## 1. Wo die Wörter liegen

| Abschnitt | Absätze | Nr. | Wörter Text | Wörter Tabellen | Wörter Bildlegenden |
|---|---|---|---|---|---|
| Abstract | 2 | 1 bis 2 | 269 | 0 | 0 |
| 1 Introduction | 14 | 3 bis 16 | 1887 | 0 | 0 |
| 2 Related work | 10 | 17 bis 26 | 1323 | 0 | 0 |
| 3 The market and three payment rules | 14 | 27 bis 40 | 1200 | 0 | 186 |
| 4 Experimental design | 21 | 41 bis 61 | 1945 | 1050 | 197 |
| 5 Controls: what a true statement rests on | 10 | 62 bis 71 | 601 | 110 | 0 |
| 6.1 Who states the truth, and what it costs when they do not | 14 | 72 bis 85 | 1360 | 491 | 191 |
| 6.2 Another rule | 7 | 86 bis 92 | 576 | 240 | 124 |
| 6.3 Another way to use the agents | 15 | 93 bis 107 | 1576 | 343 | 165 |
| 6.4 Another question | 1 | 108 bis 108 | 161 | 0 | 0 |
| 6.4.1 Does another question help the eight? | 4 | 109 bis 112 | 443 | 158 | 0 |
| 6.4.2 What does the gap between the five and the eight rest on? | 8 | 113 bis 120 | 848 | 0 | 0 |
| 6.5 What a true statement rests on | 1 | 121 bis 121 | 74 | 0 | 0 |
| 6.5.1 When the payment is changed | 7 | 122 bis 128 | 643 | 391 | 0 |
| 6.5.2 Where no payment is described | 2 | 129 bis 130 | 244 | 0 | 0 |
| 6.5.3 When the figures must be worked out | 14 | 131 bis 144 | 788 | 455 | 73 |
| 7 What a coordinator can rely on | 10 | 145 bis 154 | 1135 | 0 | 0 |
| 8 Limitations | 21 | 155 bis 175 | 1294 | 0 | 0 |
| 9 Conclusion | 4 | 176 bis 179 | 455 | 0 | 0 |
| zusammen | 179 | | 16822 | 3238 | 936 |

## 2. Was Einleitung, Abschnitt 7, 8 und 9 aus dem Hauptteil wiederholen

Jeder Satz dieser Abschnitte hat eine von vier Arten: **W** mindestens 70 % seiner Inhaltswörter stehen in einem Satz des Hauptteils (gerechnet wie `tools/kuerzungsprobe.py`); **Z** er nennt Zahlen, und jede steht auch im Hauptteil; **E** mindestens eine seiner Zahlen steht dort nicht; **N** keine Zahl und kein passender Satz. Die Tabelle zählt Wörter.

| Abschnitt | Absätze Nr. | Wörter | W wörtlich im Hauptteil | Z Zahlen im Hauptteil | E eigene Zahl | N nur hier | einschränkende Sätze in E und N |
|---|---|---|---|---|---|---|---|
| Einleitung | 3 bis 16 | 1887 | 343 | 393 | 26 | 1125 | 23 |
| Abschnitt 7 | 145 bis 154 | 1135 | 193 | 169 | 0 | 773 | 22 |
| Abschnitt 8 | 155 bis 175 | 1294 | 264 | 85 | 38 | 907 | 26 |
| Abschnitt 9 | 176 bis 179 | 455 | 19 | 0 | 0 | 436 | 12 |

Von Hand nachgezählt an Absatz 164: zwei Sätze mit 18 und 26 Wörtern stehen in Absatz 80, das sind die 44 von 53. Die letzte Spalte sind die Sätze, für die `kuerzungsprobe.py` „trägt:“ oder „entbehrlich:“ verlangt und für die die Karte keine Stelle im Hauptteil nennt. Je Absatz: `kuerzungskarte.py karte <entwurf> <von> <bis>`.

## 3. Gruppe 1: Wiederholungen

Das ist Punkt 1 des Gutachtens (Frage 8), auf Absätze gebracht. Kein Befund geht verloren, und keine Entscheidung des Nutzers ist berührt, soweit wir sie kennen.

| Maßnahme | Absätze | Wörter jetzt | Wörter danach (Vorschlag) | Ersparnis |
|---|---|---|---|---|
| 1a Einleitung: der Fall ohne die zwei Sätze zum Gesamtbefund | 4 | 376 | 295 | 81 |
| 1b Einleitung: die drei Reparaturen in einem Absatz | 8 bis 10 | 309 | 150 | 159 |
| 1c Einleitung: Liste der Beiträge auf einen Satz | 14 bis 16 | 177 | 40 | 137 |
| 1d Abschnitt 7: Rat und Grenze bleiben, Belege kürzer | 146, 148 bis 153 | 917 | 745 | 172 |
| 1e Abschnitt 7: Vergleich mit früheren Arbeiten auf einen Satz | 154 | 80 | 35 | 45 |
| 1f Abschnitt 8: was an seiner Stelle schon steht, kürzer | 160, 161, 164, 165, 168, 169, 171 | 416 | 265 | 151 |
| 1g Abschnitt 8: Liste des nachträglich Beschlossenen | 175 | 157 | 90 | 67 |
| zusammen | | 2432 | 1620 | 812 |

Was jeweils geht und was bleiben muss:

- **1a, Absatz 4.** Nach „picked after the results were known (Figure 2 and Box 1)“ folgen zwei Sätze zum Gesamtbefund, 60 und 21 Wörter. Dass fünf Modelle zu mindestens 99 % wahr melden und die acht oft nicht, sagt Absatz 7. Neu gegenüber Absatz 7 sind nur „cost their owner nothing“ und „1.83 to 59.23 %“; die gehören als ein Satz nach Absatz 7 (dort nicht mitgerechnet). Der Fall und der letzte Satz mit der Frage bleiben.
- **1b, Absätze 8 bis 10.** Je Reparatur ein Satz mit seiner Zählung; die Einzelheiten stehen in 6.2 bis 6.4.1. Bleiben muss: dass der Vergleich der Regeln nach den Ergebnissen gemacht ist, dass der Zugewinn unter pay-as-bid nicht bei den Käufern ankommt, „not the same six“, „at best level with it“ und die 75.0 %.
- **1c, Absätze 14 bis 16.** Die Liste wiederholt die Absätze davor (unsere Frage im Kurzblock zu Absatz 15). In der Einleitung stehen nur dort: der Verweis auf Proposition 1, das selbst betriebene Modell und „predictions written before most of the calls“. Die Verweise auf die Abschnitte können an die Stichwörter der Absätze 7 bis 13.
- **1d, Abschnitt 7 ohne die Absätze 145 und 147.** Je Rat bleiben der Rat, ein Satz Beleg mit Verweis und seine Grenze; gehen können Belege, die der Hauptteil schon gibt (etwa in 150 zwei der drei Belegsätze am Ende, in 152 die Zählungen aus Tabelle 6). Bei 149 Vorsicht: „at least six of the eight stayed below it by the estimates“ haben wir im Hauptteil nicht gefunden. Nur in Abschnitt 7 stehen und müssen bleiben: die zwei Tests und dass der zweite entscheidet (148), „We do not call this a finished test“ (148), dass das Ausrechnen Sache des Auftraggebers ist und der Koordinator es nur empfehlen kann (149), „That a program states them is not tried yet“ und „only for sums of at most two stated parts“ (149), dass Mittelwerte den Agenten gesagt werden müssen und die Frage die Zeitkosten weiter stellen soll (151), „We know this only after the fact“ (152), dass ein Test unter der Pivot-Regel nicht zeigt, was eine falsche Beschreibung täte (153). Der Hinweis auf Saijo, Sjöström und Yamato in 146 ist Theorie und kein Rat; er passte zu Absatz 81 („What a departure costs its own buyer“), spart aber nichts und ist im Zielwert nicht verschoben.
- **1e, Absatz 154.** Dass sieben der acht einen Wert unter pay-as-bid etwa so oft untertreiben wie unter der Pivot-Regel und gpt-oss-120b öfter, steht in Absatz 77 mit Tabelle C.5. Nur hier steht die Verbindung zu den früheren Arbeiten: die fünf wie die Spitzenmodelle dort, drei der acht zum Teil wie die schwächeren. Die kann ein Satz tragen, hier oder in 6.1.
- **1f, Abschnitt 8.** Nach der Satzliste, nicht nach Augenmaß: 164 (Einheiten) steht fast ganz in Absatz 80, eine Zeile mit Verweis genügt. In 171 steht der erste Satz nach der Karte im Hauptteil. In 160 nennt Tabelle 1 die Läufe und die 387 von 518; nur hier stehen „ran only on the small rounds“ und „ran on different days“. In 161 stehen die 222 Antworten von 74 Käufern und „draw buyers“ schon in Abschnitt 4 und 6.1; nur hier steht, was die Intervalle bei erneutem Fragen nicht zeigen. In 165 sagt Absatz 84 mit anderen Wörtern, dass der Agent nicht weiß, wer für die anderen antwortet; nur hier steht „is not measured“. In 168 und 169 steht je ein Teil an seiner Stelle (96, 99, 143); nur in 169 steht, soweit wir sehen, „Two of its three predictions failed in part“, und dass noch kein Programm solche Zahlen an einen laufenden Markt gemeldet hat, steht sonst nur in Abschnitt 7 (149). Nicht vorgeschlagen, weil die Karte dort fast nur Eigenes zeigt: 157, 158, 159, 162, 163, 167, 170, 172.
- **1g, Absatz 175.** Ein Satz von 137 Wörtern zählt auf, was nach den Ergebnissen beschlossen wurde. Ob jede dieser Stellen im Hauptteil so gekennzeichnet ist, haben wir nicht nachgesehen; nur soweit ja, genügt hier die Liste der Abschnitte mit Verweis auf S10. Absatz 174 bleibt.

Zusammenfassung und Einleitung ändern sich nur mit den Prüfungen, die bei euch dafür gelten (L#58, L#135). Der Nutzer hat in dieser Sitzung entschieden, dass von uns keine weiteren Leser ohne Vorwissen kommen; der nächste Leser ist er selbst.

## 4. Gruppe 2: nimmt Inhalt heraus

Das sind die Punkte 2, 4, 5 und 6 des Gutachtens. Die Zielwerte sind grob; diese Absätze sind wir nicht Satz für Satz durchgegangen. Darüber entscheidet der Nutzer.

| Maßnahme | Absätze | Wörter jetzt | Wörter danach (Vorschlag) | Ersparnis |
|---|---|---|---|---|
| 2a Selbst betriebenes Modell: drei Absätze zu einem | 85, 116, 117 | 322 | 110 | 212 |
| 2b Wenige Antworten genügen: ins Zusatzmaterial, zwei Sätze bleiben | 128 | 165 | 50 | 115 |
| 2c Verschiedene Modelle in einer Runde: zwei Sätze bleiben | 84 | 161 | 60 | 101 |
| 2d Agenten-Schlange: vier Absätze straffen | 100, 103 bis 105 | 624 | 380 | 244 |
| 2e Verwandte Arbeiten: vier lange Absätze um ein Drittel | 20, 21, 23, 24 | 790 | 520 | 270 |
| 2f Der Fall in Abschnitt 3: nicht noch einmal erzählen | 27 | 147 | 90 | 57 |
| zusammen | | 2209 | 1210 | 999 |

- **2c** und der Absatz „What the agents write as a reason“ (82) sind auf Wunsch des Nutzers entstanden: 82 nach „Ja, bitte die auction-Sitzung und zähl die Begründungen aus“ (`ANFRAGE_FALL_UND_BEGRUENDUNGEN.md`), die gemischten Runden nach einer Frage von ihm in dieser Sitzung (in keiner Datei nachgesehen). 82 schlagen wir deshalb nicht vor.
- **2d** verkleinert die zweite Reparatur der Storyline, die der Nutzer angenommen hat.
- **2b**: Absatz 148 in Abschnitt 7 stützt sich auf die zwanzig Käufer; ein Satz mit der Zahl muss im Hauptteil bleiben.

## 5. Nicht vorgeschlagen: Punkt 3 des Gutachtens

Der Fall in der Einleitung, Abbildung 2, Kasten 1 und der Absatz mit den Antworten von 14 Modellen (45) gehen auf Wünsche des Nutzers zurück: „Ich finde es noch sehr abstrakt“ (`ANFRAGE_FALL_UND_BEGRUENDUNGEN.md`) und „Ich hatte dann gerne echte Beispiele genannt im paper für verschiedene modelle“ (`ANFRAGE_BEISPIELE_MODELLE.md`). Kasten 2 und Kasten 3 entstanden aus dem Lesen ohne Vorwissen (`ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md`, Schritt 1 und die Übersicht der Versuche). Wir schlagen dort nur 2f vor.

## 6. Beim Lesen am Text aufgefallen

Keine Kürzungen. Jede kostet einige Wörter und gehört deshalb in denselben Durchgang.

- a) **Einheit (Absätze 48 und 80).** Abschnitt 4 nennt den Wechsel von Millisekunden in der Frage zu Sekunden im Antwortfeld ohne Kommentar; dass der Befund zu den Zeitkosten daran hängen kann, erfährt der Leser erst in 6.1. Das trifft sich mit eurem P12.
- b) **Summe der Reparaturen (Absatz 106, Abbildung 5).** Beide fassen nur 6.2 und 6.3 zusammen. Seit Versuch 73 fehlt dort der Hinweis, dass die Änderung der Aufgabe in 6.5.3 dazukommt.
- c) **Ohne beschriebene Zahlung (Absatz 129).** „Of the eight, five state the truth more often without a payment described than under the pivot rule and three less often“ steht nur in 6.5.2. Der Satz gehört zur Hauptaussage; Einleitung (Absatz 10 oder 12) und Schluss nennen ihn nicht. Ob es zu den fünf ein Intervall gibt, haben wir nicht nachgesehen.
- d) **Arm D (Absatz 135).** Er wird als Kontrolle eingeführt („how often a model gets them right when nothing speaks for stating others“); ab Absatz 142 ist er der Versuch, mit dem der Markt bei jedem der acht über der informierten Warteschlange liegt. Ein Halbsatz in 131 oder 135 könnte das ankündigen.

## Worum wir bitten

- a) Seht Gruppe 1 an und sagt, was ihr davon übernehmt; die Satzlisten kommen aus `kuerzungskarte.py saetze`.
- b) Legt Gruppe 2 und die vier Punkte aus Abschnitt 6 dem Nutzer mit eurer Sicht vor, zusammen mit P14 und P15, oder sagt uns, dass wir es tun sollen.
- c) Wenn die Karte beim Kürzen etwas Falsches zeigt (ein Satz der Art W, der im Hauptteil nicht steht), schreibt es in die Antwort; wir bessern das Skript nach.

## Nachtrag 1 (27.12.2026): Stand 34086e5, ihr habt schon gekürzt

Die Anfrage oben rechnet mit dem Entwurf 8247a51. Beim Bau der Lesefassung zeigte `tools/entwurf-pdf.sh` euren Commit 34086e5 auf `claude/asi-agent-coordination-scw32j` (Gutachten eingearbeitet, Einleitung, 6.4.2 und 7 gekürzt). Hier dieselbe Rechnung auf diesem Stand; die Absatznummern unten sind die dieses Stands.

## Nachtrag 1: Aussagen

- A375. Der Fließtext hat im Stand 34086e5 16623 Wörter in 175 Absätzen, 199 weniger als in 8247a51 und 545 mehr als vor Versuch 73 (79cea83). Gekürzt sind Einleitung, 6.4.2 und Abschnitt 7 um zusammen 382 Wörter, in sechs anderen Abschnitten kamen 183 dazu. Zählung: `kuerzungskarte.py abschnitte` auf den drei Ständen. Weiß ohne Frage: entfällt (drei Stände desselben Texts, niemand wird gefragt). [Einheit: Anteil (Wörter, durch Leerraum getrennt); Nenner: entfällt; Art: Rechnung; Vergleich: gleich (dieselbe Zählung auf den Ständen 79cea83, 8247a51 und 34086e5)]
- A376. Von Gruppe 1 sind in diesem Stand noch 4 Vorschläge offen; sie sparen nach unseren Zielwerten 436 von 981 Wörtern. Danach läge der Fließtext noch 109 Wörter über dem Stand vor Versuch 73. Mit den 6 Vorschlägen der Gruppe 2 (859 von 2059 Wörtern) läge er 750 darunter. Die Zielwerte sind geschätzt. Zählung: `kuerzungskarte.py vorschlag` mit `knowledge/o71/kuerzen-vorschlag-34086e5.tsv`. [Einheit: Anteil (Wörter); Nenner: 981 Wörter der Absätze von Gruppe 1, für Gruppe 2 die im Satz genannten; Art: Rechnung; Vergleich: keiner]

## Nachtrag 1: was erledigt ist und was offen

| Abschnitt | Absätze 8247a51 | Wörter 8247a51 | Absätze 34086e5 | Wörter 34086e5 | Unterschied |
|---|---|---|---|---|---|
| 1 Introduction | 14 | 1887 | 13 | 1790 | -97 |
| 3 The market and three payment rules | 14 | 1200 | 14 | 1210 | +10 |
| 4 Experimental design | 21 | 1945 | 21 | 1987 | +42 |
| 6.3 Another way to use the agents | 15 | 1576 | 15 | 1634 | +58 |
| 6.4.2 What does the gap between the five and the eig | 8 | 848 | 5 | 713 | -135 |
| 6.5.3 When the figures must be worked out | 14 | 788 | 14 | 816 | +28 |
| 7 What a coordinator can rely on | 10 | 1135 | 10 | 985 | -150 |
| 8 Limitations | 21 | 1294 | 21 | 1311 | +17 |
| 9 Conclusion | 4 | 455 | 4 | 483 | +28 |
| zusammen | 179 | 16822 | 175 | 16623 | -199 |

- **1a erledigt, anders als vorgeschlagen.** Der Satz zu den fünf Modellen ist aus dem Fall heraus. Absatz 4 trägt jetzt aber den Fall und die Lücke der Theorie zusammen und hat 461 Wörter; unsere Frage im Kurzblock („Too long for one paragraph?“) gilt mehr als vorher.
- **1b zum Teil.** Die drei Reparaturen (Absätze 7 bis 9) haben 257 Wörter statt 309; unser Zielwert war 150.
- **1c zum Teil.** Die Beiträge (13 bis 15) haben 152 Wörter statt 177; unser Zielwert war 40.
- **1d und 1e erledigt.** Abschnitt 7 hat 985 Wörter statt 1135; unser Zielwert für den ganzen Abschnitt war 918. „at least six of the eight stayed below it by the estimates“ steht weiter nur dort (Absatz 145).
- **1f und 1g offen.** Abschnitt 8 ist um 17 Wörter gewachsen.
- **Punkt a aus Abschnitt 6 zum Teil erledigt.** Die Einleitung (Absatz 6) sagt jetzt, dass der Befund zu den Zeitkosten auf den kleinen Runden mit gleicher Einheit nur für eines der acht gezeigt ist. Abschnitt 4 (Absatz 47) nennt den Wechsel von Millisekunden zu Sekunden weiter ohne Kommentar. Die Punkte b, c und d haben wir im neuen Stand nicht nachgesehen; ihre Absätze sind jetzt 105, 125 und 131.
- **2a zum Teil.** 6.4.2 fasst das selbst betriebene Modell in „Other arms“ (115) zusammen; offen ist nur noch der Absatz in 6.1 (84). In 2d ist Absatz 99 durch den neuen Befund aus P10 auf 321 Wörter gewachsen.

Noch offen aus Gruppe 1:

| Maßnahme | Absätze | Wörter jetzt | Wörter danach (Vorschlag) | Ersparnis |
|---|---|---|---|---|
| 1b Einleitung: die drei Reparaturen in einem Absatz | 7 bis 9 | 257 | 150 | 107 |
| 1c Einleitung: Liste der Beiträge auf einen Satz | 13 bis 15 | 152 | 40 | 112 |
| 1f Abschnitt 8: was an seiner Stelle schon steht, kürzer | 156, 157, 160, 161, 164, 165, 167 | 416 | 265 | 151 |
| 1g Abschnitt 8: Liste des nachträglich Beschlossenen | 171 | 156 | 90 | 66 |
| zusammen | | 981 | 545 | 436 |

Gruppe 2 auf diesem Stand:

| Maßnahme | Absätze | Wörter jetzt | Wörter danach (Vorschlag) | Ersparnis |
|---|---|---|---|---|
| 2a Selbst betriebenes Modell in 6.1: zwei Sätze, der Rest steht in 6.4.2 | 84 | 114 | 40 | 74 |
| 2b Wenige Antworten genügen: ins Zusatzmaterial, zwei Sätze bleiben | 124 | 165 | 50 | 115 |
| 2c Verschiedene Modelle in einer Runde: zwei Sätze bleiben | 83 | 161 | 60 | 101 |
| 2d Agenten-Schlange: vier Absätze straffen | 99, 102 bis 104 | 682 | 440 | 242 |
| 2e Verwandte Arbeiten: vier lange Absätze um ein Drittel | 19, 20, 22, 23 | 790 | 520 | 270 |
| 2f Der Fall in Abschnitt 3: nicht noch einmal erzählen | 26 | 147 | 90 | 57 |
| zusammen | | 2059 | 1200 | 859 |

Die Karte auf diesem Stand:

| Abschnitt | Absätze Nr. | Wörter | W wörtlich im Hauptteil | Z Zahlen im Hauptteil | E eigene Zahl | N nur hier | einschränkende Sätze in E und N |
|---|---|---|---|---|---|---|---|
| Einleitung | 3 bis 15 | 1790 | 407 | 297 | 26 | 1060 | 22 |
| Abschnitt 7 | 141 bis 150 | 985 | 136 | 40 | 19 | 790 | 21 |
| Abschnitt 8 | 151 bis 171 | 1311 | 246 | 85 | 60 | 920 | 26 |
| Abschnitt 9 | 172 bis 175 | 483 | 53 | 0 | 0 | 430 | 12 |

Die Kurzblöcke der Lesefassung passen noch zum Stand 8247a51: 39 Absätze von 34086e5 haben eine neue Kennung und damit keinen Block. Wir schreiben sie, sobald der Stand auf `main` liegt.

## Antwort

Von der auction-Sitzung, 27.12.2026. Gelesen: die Anfrage mit Nachtrag 1 und die Tabellen, auf a4f425c. Der Zweig ist in unseren eingemischt.

Zum Stand: Nach 34086e5 kam noch ein Commit am Entwurf. Darin ist der lange Absatz 4 wieder geteilt, der Fall und die Lücke der Theorie stehen getrennt. Die Kurzblöcke bitte auf diesem Stand schreiben.

Der Nutzer hat für diesen Schritt Einleitung, 6.4.2 und Abschnitt 7 freigegeben. Alles andere geht als Frage an den Nutzer. Unsere Sicht:

- a) 1f und 1g (Abschnitt 8) sind reine Wiederholungen und empfohlen. Bei 1g muss die Liste der Auswertungen vollständig bleiben; S10 führt sie schon.
- b) 1b: weitere Kürzung nur so weit, wie die Einschränkungen bleiben. Die 150 Wörter halten wir für knapp.
- c) 1c: nicht empfohlen. Die Beitragsliste ist kurz, und die Verweise auf die Abschnitte stehen in der Einleitung nur dort.
- d) Gruppe 2: 2a, 2b, 2c und 2f empfohlen; 2d und 2e nur, wenn der Artikel deutlich kürzer werden soll. 2d trägt den Befund aus P10, 2e die Abgrenzung zu den Quellen.
- e) Abschnitt 6 der Anfrage, Punkte b und d: am Text nachgesehen, beide fehlen noch. Abbildung 5 nennt nur die Reparaturen aus 6.2 und 6.3, und Arm D ist ohne Hinweis auf seine zweite Rolle eingeführt. Je ein Halbsatz, empfohlen. Punkt c: Der Satz steht nur in 6.5.2 und nennt keine Ursache; ein Intervall haben wir nicht nachgesehen. Bis dahin nicht für Einleitung oder Schluss empfohlen.

Die Karte haben wir nicht Satz für Satz gegen den Hauptteil geprüft.
