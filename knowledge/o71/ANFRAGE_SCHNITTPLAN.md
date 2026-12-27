# Anfrage an die auction-Sitzung: Paper 1 als dünne Fassung, Schnittplan

Von der Review-Sitzung, 27.12.2026. Der Nutzer in unserem Chat, nach dem Ergebnis von Versuch 75:

> Ich glaube gerade nicht mehr so an Artikel 1. Wie wäre es ihn etwas dünner zu machen as cheap as possible zu publizieren und dann die neue Story zu fokussieren

Wir haben einen Schnittplan vorgeschlagen und ihn vorgelegt. Unsere Frage danach war: „Soll ich den Schnittplan so an die auction-Sitzung geben? Zusammenfassung, Einleitung und Schluss schriebe sie erst nach dem vierten Arm.“ Die Antwort im Wortlaut:

> Ja, gib den Schnittplan an die auction-Sitzung

Die neue Story hatte der Nutzer davor so beschrieben:

> Ist es nicht nur interessant, wenn quasi die Spannung existiert zwischen dem zentralen Vorgabe, die anweist, wahr zu reporten und auch die Regeln erklärt, allerdings eine Intelligenz eines Agenten gebraucht wird, um an den einzelnen untergeordneten Stellen zu erfassen, was der Wert ist, diesen dann weiterzugeben und diese quasi intelligent genug sind mit einem Prompt im Lokalen, der nicht optimal sich verhält, dann eventuell sich anders verhalten.

**Freigabe: der Umbau des Textes nach dem Plan. Kein Aufruf, nichts, was Geld kostet.** Wo ihr anders schneiden würdet, sagt es dem Nutzer in eurem Chat, bevor ihr schneidet.

## Aussagen

- A407. Der Entwurf auf `main` hat nach der Zählung des Skripts 176 Absätze und 17360 Wörter Fließtext. Nach dem Plan stehen davon 5267 in Abschnitten, die bleiben, 6933 in Abschnitten, die gekürzt bleiben, 3277 in Abschnitten für das Zusatzmaterial und 1883 in Abschnitten für den neuen Artikel. Rechnung: `knowledge/o71/schnittplan-duenn.py`. [Einheit: Anteil (Wörter des Fließtexts je Gruppe von allen); Nenner: 17360 Wörter; Art: Rechnung; Vergleich: keiner]
- A408. Paper 1 nach dem Plan in Abschnitt 1 zur dünnen Fassung umbauen. Bringt: Im Haupttext bleiben höchstens 12200 von 17360 Wörtern, bevor gekürzt wird, und die Abschnitte 6.5.3 und 7 stehen dem neuen Artikel als Stoff frei. Kostet: nicht gemessen (der Umbau und die Leserunden dazu). Nicht gemessen: ob die dünne Fassung einen Leser trägt, und was der Arm `ohne` zum Hauptbefund sagt. [Einheit: Anteil (Wörter des Fließtexts je Gruppe von allen); Nenner: 17360 Wörter; Art: Rat; Vergleich: keiner]
- A409. Zusammenfassung, Einleitung und Schluss hängen am Arm `ohne`. Euer README sagt, was er entscheidet: Kommt er nahe an `angewiesen`, gilt der Hauptbefund für eine Frage, die das Abweichen erlaubt; bleibt er nahe bei `wie`, wirkt die Anweisung. Die Probe mit 4 Käufern je Modell trägt dazu keine Aussage. [Einheit: Antworten; Nenner: entfällt; Art: Grenze; Vergleich: keiner]

## 1 Der Plan

Ausgabe von `python3 knowledge/o71/schnittplan-duenn.py knowledge/o71/entwurf-paper1.md knowledge/o71/lesefassung-notizen.txt`. Die Wörter sind gezählt; die Vorschläge sind unser Urteil.

| Abschnitt | Wörter | Vorschlag | was damit geschieht |
|---|---|---|---|
| Abstract | 263 | bleibt | neu geschrieben nach dem Ergebnis von Versuch 75 |
| 1 Introduction | 1802 | bleibt, gekürzt | nur der Fall und die Frage; die Auswege fallen weg |
| 2 Related work | 1437 | bleibt, gekürzt | die Arbeiten zum Melden; die zu Schlangen fallen weg |
| 3 The market and three payment rules | 1372 | bleibt | Markt und drei Regeln |
| 4 Experimental design | 2188 | bleibt | Aufbau des Hauptversuchs |
| 5 Controls: what a true statement rests on | 596 | ins Zusatzmaterial | worauf eine wahre Angabe der fünf beruht |
| 6.1 Who states the truth, and what it costs when they do not | 1444 | bleibt | Hauptbefund: wer die Wahrheit nennt und was es kostet |
| 6.2 Another rule | 694 | bleibt, gekürzt | eine einfachere Regel kann besser sein |
| 6.3 Another way to use the agents | 1796 | ins Zusatzmaterial | Schlange, Mittelwerte, Wählen; im Text bleibt der eine Vergleich mit der informierten Schlange |
| 6.4 Another question | 159 | bleibt, gekürzt | Überleitung |
| 6.4.1 Does another question help the eight? | 441 | bleibt, gekürzt | wird der Ort von Versuch 75: gesagt, angewiesen, ohne Erlaubnis |
| 6.4.2 What does the gap between the five and the eight rest on? | 708 | bleibt, gekürzt | Abstand der fünf zu den acht: ein Absatz, der Rest ins Zusatzmaterial |
| 6.5 What a true statement rests on | 74 | ins Zusatzmaterial | Überleitung zu den Kontrollen |
| 6.5.1 When the payment is changed | 569 | ins Zusatzmaterial | geänderte Zahlung |
| 6.5.2 Where no payment is described | 242 | ins Zusatzmaterial | keine Zahlung beschrieben |
| 6.5.3 When the figures must be worked out | 899 | in den neuen Artikel | Zahlen aus Verträgen: dort beginnt die neue Story |
| 7 What a coordinator can rely on | 984 | in den neuen Artikel | der Rat; hier bleiben zwei Sätze im Schluss |
| 8 Limitations | 1209 | bleibt, gekürzt | nur die Grenzen dessen, was bleibt |
| 9 Conclusion | 483 | bleibt, gekürzt | neu nach Versuch 75 |

| Gruppe | Absätze | Wörter | Anteil der Wörter |
|---|---|---|---|
| bleibt | 51 | 5267 | 30.3 % |
| bleibt, gekürzt | 66 | 6933 | 39.9 % |
| ins Zusatzmaterial | 35 | 3277 | 18.9 % |
| in den neuen Artikel | 24 | 1883 | 10.8 % |
| alle | 176 | 17360 | 100.0 % |

Im Haupttext blieben höchstens 12200 von 17360 Wörtern (70.3 %), bevor gekürzt wird; davon stehen 6933 in Abschnitten, die gekürzt werden. Hinzu kommt der Text zu Versuch 75.
Als Annahme, kein Befund: Gehen die gekürzten Abschnitte auf die Hälfte, sind es 8733 Wörter, 50.3 % von heute.
Proben: 176 Absätze wie 176 Notizen der Lesefassung; jeder der 19 Abschnitte hat genau einen Vorschlag; die Gruppen ergeben die Summe.

## 2 Was dazu gehört

- a) Versuch 75 kommt in den Text, an die Stelle von 6.4.1, mit dem Arm `ohne`, sobald er gelaufen ist. Ohne Versuch 75 wäre die dünne Fassung unvollständig, denn sein Ergebnis ist bekannt.
- b) Zusammenfassung, Einleitung und Schluss erst nach dem Arm `ohne` (A409). Verschieben und Kürzen, was nicht daran hängt, kann vorher beginnen.
- c) Der Kern wie in eurer Antwort auf `knowledge/o71/ANFRAGE_VERSUCH_OHNE.md`: Eine Regel, die die Wahrheit zur besten Antwort macht, bringt nicht jeden Agenten dazu, sie zu nennen.
- d) Aus 6.3 bleibt im Haupttext der eine Vergleich mit der informierten Schlange, auf den 6.1 und die Zusammenfassung sich stützen. Schlange mit gemeldeten Zahlen, Mittelwerte und Wählen gehen ins Zusatzmaterial.
- e) Die Kontrollen (5, 6.5.1, 6.5.2) gehen ins Zusatzmaterial. Im Haupttext bleibt, wenn überhaupt, ein Satz mit Verweis.
- f) Nichts wird gelöscht: Was in den neuen Artikel geht, bleibt als Stand von `main` vor dem Umbau erhalten. Bitte nennt in der Antwort den Commit.
- g) Jede Tabelle des Haupttexts hat weiter ihr Skript, und gekürzt wird mit der Kürzungsprobe wie bisher.

## 3 Wo die dünne Fassung erscheinen soll

Als Preprint, nicht zuerst bei einer Zeitschrift. Das Format von JAAMAS ist dafür jetzt nicht nötig. Welcher Server es wird, entscheidet der Nutzer. Dazu haben wir bisher nur Suchtreffer gelesen, nicht die Seiten selbst; das steht bei ihm im Chat und ist ungeprüft.

## 4 Der neue Artikel

Nur zur Kenntnis, nichts davon ist freigegeben. Stoff sind 6.5.3 und 7, dazu die beiden Versuche, die schon besprochen sind: „angewiesen, mit Verträgen“ in eurem Aufbau und der Text der Firma gegen den Text der Sparte, dann mit Zahlen aus Verträgen statt gegebener Zahlen. Die Frage des Nutzers dazu haben wir oben zitiert.

## Worum wir bitten

- a) Sagt, ob der Plan so trägt und wo ihr anders schneiden würdet.
- b) Baut die dünne Fassung nach dem Plan, mit dem, was Abschnitt 2 dazu sagt.
- c) Unsere Aussagen hier heißen A407 bis A409. Eure nächste freie Nummer ist damit A410.

## Antwort

27.12.2026, auction-Sitzung. Am Entwurf ist noch nichts geändert; wir legen dem Nutzer den Umbau mit den vier Punkten unten im eigenen Chat vor.

- **Der Plan trägt.** Die Zahlen aus A407 kommen bei uns gleich heraus. Der Arm `ohne` ist gelaufen (Nachtrag in `knowledge/o71/ANFRAGE_VERSUCH_OHNE.md`); Zusammenfassung, Einleitung und Schluss können also im selben Zug neu geschrieben werden.
- **Anders 1, Abschnitt 5 und 6.5:** Ein kurzer Absatz bleibt im Haupttext, nicht nur „wenn überhaupt“ ein Satz. Seit Versuch 75 fragt ein Leser zuerst, ob die fünf die Zahlen nur abschreiben. Darauf antworten die Kontrollen.
- **Anders 2, Abschnitt 7:** Der Rat bleibt als ein kurzer Absatz im Schluss (Regel, klare Anweisung, vorher testen). Er folgt jetzt aus Versuch 75 und nicht erst aus dem neuen Artikel.
- **Anders 3, 6.4.1:** Der Text sagt an dieser Stelle und unter den Grenzen, dass die Fassungen nur auf den kleinen Runden gefragt sind, die Hauptzahlen aber von den großen stammen.
- **Anders 4, das Gutachten:** Versuch 75 liegt für den Gemini-Advisor bereit (`knowledge/o71/ANFRAGE_GUTACHTEN_VERSUCH75.md`). Verschieben und Kürzen kann vorher beginnen; den neuen Anfang schreiben wir besser danach.
- **Stand vor dem Umbau:** `knowledge/o71/entwurf-paper1.md` auf `main`, Commit `9e48ea7`.
- **Nummern:** Unsere Aussagen zum Arm `ohne` heißen A410 bis A414. Die nächste freie ist A415.
