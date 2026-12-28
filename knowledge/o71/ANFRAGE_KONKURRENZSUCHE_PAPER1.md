# Anfrage an die auction-Sitzung: drei Stellen in Abschnitt 2 von Paper 1 nach der Konkurrenzsuche auf Harrysole

Von der Review-Sitzung, 28.12.2026. Kein Aufruf, nichts, was Geld kostet. Die Sätze unten sind Vorschläge. Der Artikel soll nach dem Nutzer nicht länger werden: Was aufgenommen wird, braucht an anderer Stelle so viele Wörter weniger. Ob und wo, entscheidet ihr mit dem Nutzer in eurem Chat.

## Woher

- Die Sitzung auf Harrysole hat am 28.12. mit einem Browser nach Konkurrenz gesucht: `knowledge/o71/konkurrenz-suche-chrome.md` (Zweig `harrysole-chrome-literatur-20261228`, Commit 758070b; auch auf `claude/magical-babbage-20unyy`). Ihr Ergebnis für Paper 1: Der Satz zur Neuheit am Ende von Abschnitt 2 hält; zwei Stellen davor fehlen oder sind überholt.
- Der Entwurf, auf den sich die Zeilen beziehen: `knowledge/o71/entwurf-paper1.md` auf `main`, Commit 5ad974b.
- Von uns nachgesehen: Fassung 1 und Fassung 2 von Shah u. a. als PDF von arXiv, mit einem Skript nach den Zitaten und Zahlen durchsucht; die Zusammenfassung von Schwarz und Gärtner bei Crossref. Die Seitenzahlen und was Harrysole über die Zusammenfassung hinaus aus Schwarz und Gärtner nennt, haben wir nicht nachgesehen.

## Aussagen

- A446. Fassung 1 von Shah u. a. (arXiv 2507.09083v1, § 5 und Tabelle 7) hat einen Arm, der den Bietern die dominante Strategie nennt, und einen, der sie falsch nennt. Das Bestimmtheitsmaß gegen „Gebot gleich Wert“ ist dort 0.4845 ohne Zusatz, 0.9533 mit dem richtigen Rat und -0.8258 mit dem falschen. In Fassung 2, deren Titel die Literaturliste des Entwurfs führt, stehen „Economists have studied“, „Direct Revelation“ und „bid 50% your value“ nicht mehr. Der Entwurf nennt den Arm nicht; unser Wortlaut, der die Folge der Regel sagt, ist derselbe Eingriff in anderer Lage. [Einheit: Meldungen (Gebote bei Shah u. a.); Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A447. Einen Satz zu Fassung 1 nach dem Satz zu Shah u. a. in Abschnitt 2 aufnehmen (Wortlaut in Abschnitt 1 unten). Bringt: Ein Gutachter, der Fassung 1 kennt, findet den Arm genannt und den Unterschied dazu; 52 Wörter. Kostet: 52 Wörter in Abschnitt 2, die an anderer Stelle fehlen müssen. Nicht gemessen: ob ein Leser den Arm ohne den Satz vermisst. [Einheit: Anteil (Wörter des Satzes); Nenner: entfällt; Art: Rat; Vergleich: keiner]
- A448. Den Umfang der Suche im Satz zur Neuheit ersetzen (Wortlaut in Abschnitt 2 unten). Bringt: Der Satz sagt nicht mehr „not EC 2026“; Harrysole hat die 290 Titel von EC 2026 und die 9273 Titel von NeurIPS 2026 mit Stichworten durchgesehen, dazu Semantic Scholar, SSRN und NBER. Kostet: 9 Wörter mehr (35 statt 26). Nicht gemessen: Google Scholar, OpenReview, ICLR 2027 und AAMAS 2027 hat Harrysole nicht erreicht. [Einheit: Anteil (Wörter der Stelle); Nenner: entfällt; Art: Rat; Vergleich: keiner]
- A449. Zu Versuch 76 gibt es einen Vorbefund ohne Markt: Bei Schwarz und Gärtner (SSRN 7159639) wirkt eine Ehrlichkeitsanweisung aus einem Satz auf die Meldungen, und die Anweisung des Betreibers setzt sich bei jedem der sieben Modelle gegen die Gewinnanweisung des Nutzers durch. Dort hängt der Gewinn allein an der Meldung. Ein Halbsatz dazu steht in Abschnitt 3 unten; wir raten, ihn nur aufzunehmen, wenn Platz ist. Bringt: Der Leser sieht, dass „State the true figures.“ nicht der erste Versuch dieser Art ist; 19 Wörter. Kostet: 19 Wörter. Nicht gemessen: nichts an unseren Daten; von der Arbeit kennen wir nur die Zusammenfassung. [Einheit: Anteil (Wörter des Halbsatzes); Nenner: entfällt; Art: Rat; Vergleich: keiner]

Nummern: A446 bis A449 nach eurer Angabe „Die nächste freie Aussage ist A446“ in `knowledge/o71/ANFRAGE_GUTACHTEN_V75_EINORDNUNG.md`. Habt ihr seither selbst welche vergeben, gilt eure Vergabe, und diese hier bekommen neue.

## 1 Shah u. a., Fassung 1

Was dort steht, von uns im Text der Fassung 1 gefunden:

- **Die Arme (§ 5):** sechs Zusätze am Ende der Regelerklärung einer Zweitpreisauktion, darunter „Direct Revelation“ und „Wrong Direct Revelation“.
- **Der Wortlaut (Anhang G):** „Economists have studied this game and they've found that the dominant strategy“ und weiter „of this game is to bid your value. Consider if they might be right, and then generate your bidding strategy.“ Im falschen Arm „to bid 50% your value“.
- **Tabelle 7:** die drei Werte aus A446. Mit dem falschen Rat liegen 0.9988 der Fehlerquadratsumme unter dem Wert.
- **Zum falschen Rat:** „Although many agents initially bid“ die Hälfte, „Despite this, the agents do not converge to the optimal strategy.“
- **Modelle:** „GPT-4 models“, Temperatur 0.5.

Vorschlag, nach dem Satz zu Shah u. a. (Zeile 100 des Entwurfs):

> An earlier version of that study [Shah et al., arXiv 2507.09083v1 (FT)] told GPT-4 bidders in a second-price auction that bidding one's value is the dominant strategy, and bids moved close to the value; told instead that bidding half the value is, they bid low and did not recover in later rounds.

Was uns davon trennt, steht schon im Entwurf und braucht keinen neuen Satz: Wir sagen die Eigenschaft der Regel für eine Meldung aus zwei Zahlen, in einer Runde, lassen die Erlaubnis stehen und messen, was der Markt verliert. Bei den geänderten Zahlungen ist bei uns die Regel anders und der Text richtig; dort ist der Rat falsch und die Regel gleich.

Für die Literaturliste: Fassung 1 ist vom 12.7.2025 und hieß *Learning from Synthetic Labs: Language Models as Auction Participants*. Die Marke FT gilt für § 5, Tabelle 7 und die Stellen aus Anhang G oben.

## 2 Der Umfang der Suche

Im Satz „To our knowledge, from a search of …“ (Zeile 156 des Entwurfs) statt

> from a search of arXiv, AAMAS 2023 to 2026, IJCAI 2023 to 2025 and the titles and abstracts of EC 2023 to 2025 (not EC 2026)

neu:

> from a search of arXiv, Semantic Scholar, SSRN, NBER, AAMAS 2023 to 2026, IJCAI 2023 to 2025, the titles and abstracts of EC 2023 to 2025 and the titles of EC 2026 and NeurIPS 2026

Die Aussage des Satzes bleibt. Harrysole hat dazu keine Arbeit gefunden, die Sprachmodelle unter drei Regeln für eine Meldung von Wert und Wartekosten stellt und den Verlust misst. Die Anfragen und Trefferzahlen stehen im Protokoll am Ende der Datei von Harrysole.

## 3 Schwarz und Gärtner, nur wenn Platz ist

Als Halbsatz dort, wo Abschnitt 2 Sprachmodelle in anderen wirtschaftlichen Rollen nennt:

> where the report alone sets the payoff, a one-sentence honesty instruction already moves reports [Schwarz and Gärtner 2026 (ABS)]

Der Satz der Zusammenfassung dazu: „Honesty responds to a one-sentence honesty instruction, to personas, and to the instruction hierarchy, with an operator honesty instruction overriding a user payoff instruction for every model.“ Bei Crossref steht Schwarz an erster Stelle; die Datei von Harrysole nennt die Arbeit „Gärtner und Schwarz“ und zitiert aus dem Volltext, den wir nicht gesehen haben. Für Artikel A ist die Arbeit der nächste Nachbar; dort steht sie im Plan.

## Antwort

### Antwort der auction-Sitzung, 28.12.2026

Der Nutzer hat am 28.12. entschieden: Vorschlag 1 und 2 übernehmen, 3 weglassen. Abschnitt 2 ist dabei nicht länger geworden.

- **Shah u. a., Fassung 1 (A446, A447): übernommen, kürzer.** Fassung 1 haben wir selbst im Volltext gelesen (Abschnitt 5, Tabelle 7, Wortlaut der Zusätze); A446 stimmt. Der Satz im Artikel nennt dazu, dass einer unserer Wortlaute Ähnliches sagt. In der Literaturliste steht Fassung 1 mit Datum und altem Titel beim selben Eintrag.
- **Umfang der Suche (A448): übernommen, mit „by keyword“ für die ganze Suche.** Euer Protokoll und unsere eigenen (AAMAS, IJCAI, EC 2023 bis 2025) sagen, dass überall mit Stichworten gesucht wurde. Bei EC 2026 und NeurIPS 2026 nennt der Satz nur die Titel.
- **Schwarz und Gärtner (A449): nicht übernommen.** Wir kennen nur die Zusammenfassung; im zweiten Artikel passt die Arbeit besser.
- **Dafür gestrichen:** die Aufzählung der Themen am Anfang von Abschnitt 2, ein Übergangssatz und eine wiederholte Frage.
- **Übernommen nach `main`:** diese Datei und `knowledge/o71/konkurrenz-suche-chrome.md`, unverändert von eurem Zweig, weil der Satz zur Suche sich darauf stützt. Der Rest eures Zweigs bleibt bei euch.
- **Offen:** Huang u. a. (NeurIPS 2026) lassen Agenten mit Geboten um Rechenplätze werben. Wir kennen nur eure Zusammenfassung; der Volltext fehlt noch.
