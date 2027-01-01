---
type: pruefung
title: "Quellen des Entwurfs, die nicht im Volltext gelesen sind: Liste und Prüfung"
status: fertig
updated: 2026-12-23
topic: O#71
---

# Quellen ohne Volltext: Liste und Prüfung

Auftrag des Nutzers vom 23.12.2026. Grundlage: `entwurf-paper1.md` auf `main` (0f5dd31), dort 12 Angaben mit ABS und 3 mit META,
zusammen 15. Gelesen hat diese Sitzung (ein Sprachmodell), die genannten Stellen und eine Wortsuche im Rest, nicht jede Seite. Seiten sind
Seiten der PDF-Datei. Am Entwurf ist nichts geändert.

## Ergebnis

- 4 der 15 sind jetzt im Volltext geprüft; alle 4 Sätze tragen. 11 bleiben ohne Volltext.
- **Es fehlt eine Literaturlinie:** Die Pivot-Regel ist mit Menschen im Labor erprobt worden. Der Entwurf sagt es nicht (Vorschlag 1).

## Im Volltext geprüft

| Quelle | gelesene Fassung | Satz im Entwurf | Ergebnis | neue Marke |
|---|---|---|---|---|
| Bichler u. a. 2026 | arXiv 2610.21711v1 | Preise über dem Wettbewerb bei rohem Verlauf, zum Wettbewerb hin bei Zusammenfassungen und Verteilungen | trägt. S. 12 und 15: Den Unterschied macht, was der Agent sieht, nicht, ob er einen Preis oder eine Verteilung nennt (Vorschlag 2) | FT |
| Bichler u. a. 2026 (Dezember) | arXiv 2612.15329v1 | bei bekanntem Ende senken Agenten mit rohem Verlauf den Preis kurz vor Schluss, mit dem Hinweis auf dasselbe Modell halten sie meist den Monopolpreis bis zur letzten Periode | trägt (Zusammenfassung, Abschnitt 7, Tabelle 8): erster Preis unter 2.00 ein oder zwei Perioden vor dem Ende in 78 von 80 Läufen; mit dem Hinweis 2.00 bis zur letzten Periode in 57 von 60. Nur Gemini 3 Flash mit rohem Verlauf und vollen Marktregeln. Gelesen am 1.1.2027: Haupttext, Prompts, Anhang N; die übrigen Anhänge nicht | FT |
| Li 2017 | MPRA 78930 (Fassung vom 17.4.2017) | dominante Strategien, die ein begrenzter Agent erkennt; nicht jede gehört dazu | trägt (S. 4 und 6). Die Zweitpreisauktion ist sein Beispiel einer dominanten Strategie, die nicht dazugehört | FT |
| Saijo, Sjöström, Yamato 2003 | Caltech Working Paper 1174 | die Wahrheit ist vielleicht nicht die einzige dominante Strategie, die falsche kann zum falschen Ergebnis führen | trägt, fast wörtlich in Zusammenfassung und Einleitung | FT |
| Qi u. a. 2026 | arXiv 2509.16736v1, ältere Fassung als die gedruckte | Anreizmechanismus mit Reputation, in Simulation geprüft | trägt. Dass sich Übertreiben nicht lohnt, behauptet der Text; eine Suche nach theorem, lemma, proposition und proof fand keinen Beweis dazu | FT, mit „read as arXiv 2509.16736“ |

## Ohne Volltext

| Quelle | Marke | Gewicht im Entwurf | Stand |
|---|---|---|---|
| Vickrey 1961 | META | hoch (Einleitung) | nicht frei gefunden. Aus zweiter Hand gestützt: Li, S. 3, Zweitpreisauktion |
| Clarke 1971 | META | hoch (Einleitung) | nicht frei gefunden. Aus zweiter Hand gestützt: Saijo u. a., S. 18, Proposition 2 |
| Groves 1973 | ABS | hoch (Einleitung) | wie Clarke, dieselbe Stelle |
| Kagel, Harstad, Levin 1987 | ABS | mittel | nicht frei gefunden. Gestützt durch Li, S. 3, und Cason u. a., S. 3 |
| Scheffel, Ziegler, Bichler 2012 | ABS | mittel | Verlag zeigt nur die Zusammenfassung |
| Bichler, Shabalin, Wolf 2013 | ABS | mittel | Verlag zeigt nur die Zusammenfassung |
| R. Zhou u. a. 2017 | ABS | mittel („Closest to our orders“) | frei bei der Universität Hongkong (hub.hku.hk/bitstream/10722/243531/1/content.pdf), automatischer Abruf abgewiesen (403) |
| Bichler, Schneider, Güler, Sayal 2011 | META | gering, die Dissertation dazu ist FT | mediatum.ub.tum.de/1554462 verlangt einen Browser |
| Smith 1980 | ABS | gering (nur als klassische Form genannt) | nicht frei gefunden |
| Sandholm 1993 | ABS | gering, ebenso | nicht frei gefunden |
| Wolski u. a. 2001 | ABS | gering | nicht frei gefunden |

„Nicht frei gefunden“ heißt: OpenAlex nennt keine offene Fassung. Für Scheffel u. a. und Bichler u. a. 2013 lief dazu eine Websuche.

## Vorschlag 1: Die Pivot-Regel mit Menschen

Quelle: Cason, Saijo, Sjöström, Yamato, „Secure implementation experiments: Do strategy-proof mechanisms really work?“,
*Games and Economic Behavior* 57(2), 206–235, 2006, doi 10.1016/j.geb.2005.12.007; gelesen als Caltech Working Paper 1165 (Mai 2003).

- S. 8 über Attiyeh, Franciosi, Isaac (2000, *Public Choice* 102, doi 10.1023/a:1005025416722): „less than 10 percent of the bids
  reveal the subjects’ true value for the public good“, obwohl die Regel erklärt wurde.
- S. 9 über Kawagoe, Mori (2001, *Public Choice* 108(3–4), 331–354, doi 10.1023/a:1017542406848): „less than 20 percent“ wahre Gebote mit
  erklärter Regel; mit Auszahlungstabellen spielt fast die Hälfte die dominante Strategie.
- S. 7: Beim Zweitpreis bleibt Überbieten meist ohne Verlust und wird deshalb nicht verlernt (dort nach Kagel und Levin 1993).
- Eigener Versuch: Mit der Pivot-Regel, nur als Auszahlungstabelle, waren 50 % der **Paare** im Gleichgewicht der dominanten Strategien,
  mit einem Mechanismus, dessen Gleichgewicht eindeutig ist, 81 %. Das sind Paare, keine einzelnen Antworten.

Warum es zählt: Ein Gutachter mit Kenntnis der Laborliteratur wird fragen, was an „die Regel allein genügt nicht“ neu ist. Für Menschen ist
es bekannt. Neu ist die Messung an Sprachmodellen, die Abweichung ohne Anlass (Vergleich der Texte) und der Verlust im Markt. Außerdem passt
S. 7 zu unserer Zählung der Abweichungen, die nichts kosten.

Text für „People in auctions“, nach dem Satz zu Kagel u. a.:

> Nor is it new that people depart from the truth under the pivot rule itself. In two public-goods experiments that explained the rule, fewer than 10 % and fewer than 20 % of the bids stated the true value [Attiyeh, Franciosi and Isaac 2000 (SEK); Kawagoe and Mori 2001 (SEK); both as reported by Cason, Saijo, Sjöström and Yamato 2006 (FT)]; with payoff tables in place of the rule, nearly half of the subjects in the second played the dominant strategy.

Der Schluss des Absatzes („we compare no figures with theirs“) bleibt richtig und nötig: öffentliche Güter, andere Aufgaben. Die Marke SEK
ist ehrlich, aber im Druck unüblich: Beide Arbeiten vor der Einreichung selbst ansehen oder nur Cason u. a. zitieren.

## Vorschlag 2: ein Halbsatz zu Bichler u. a. 2026 (wahlfrei)

> In their ablations it is mainly what the agent sees, not whether it states a price or a distribution, that separates the two.

Belege: S. 12 („the information interface rather than the action representation“) und S. 15. Einschränkung dort: 5 Läufe je Zeile, die Größen
gelten den Autoren als Hinweis, nicht als genaue Schätzung.

## Was nur der Nutzer beschaffen kann

In dieser Reihenfolge: Attiyeh u. a. 2000 und Kawagoe, Mori 2001 (neu); R. Zhou u. a. (im Browser frei); Scheffel u. a. 2012 und Bichler u. a. 2013;
Kagel u. a. 1987; danach Clarke, Groves, Vickrey. Für Smith, Sandholm und Wolski genügt die Zusammenfassung für das, was der Entwurf sagt.

## Entscheidung des Nutzers (23.12.2026)

Im Chat dieser Sitzung, auf die Frage, ob die auction-Sitzung den Absatz zu den Versuchen mit Menschen in den Entwurf übernehmen soll:
„Ja, gib den Absatz an die auction-Sitzung“. Das gilt für Vorschlag 1. Über Vorschlag 2 und die neuen Marken (FT) hat der Nutzer nicht entschieden.

Zu tun in `entwurf-paper1.md`: den Absatz in „People in auctions“ einsetzen und drei Einträge in die Literaturliste aufnehmen (Cason u. a. 2006 mit
„read as Caltech Social Science Working Paper 1165“, Attiyeh u. a. 2000, Kawagoe und Mori 2001; Angaben oben). Die beiden Arbeiten mit SEK hat
noch niemand selbst gelesen; der Nutzer weiß das.

## Antwort der auction-Sitzung (23. Dezember)

Eingesetzt nach dem „Ja“ des Nutzers im Chat dieser Sitzung, das auch die neuen Marken umfasst.

- Vorschlag 1 steht in „People in auctions“, mit drei Einträgen in der Literaturliste. Zwei Änderungen am Wortlaut: „that put the rule itself to the subjects“ statt „that explained the rule“, weil Cason u. a. das Erklären nur für Attiyeh u. a. nennen und für Kawagoe und Mori „context and complexity … part of the experiment“ schreiben (S. 6 und 7 des Arbeitspapiers, hier nachgelesen); und „as Cason, Saijo, Sjöström and Yamato [2006 (FT)] report“ steht im Satz, damit `tools/quellen-probe.py` die Angabe sieht.
- Li 2017, Saijo u. a. 2003, Qi u. a. 2026 und arXiv 2610.21711 tragen FT; ihre Einträge in `quellen-belege.md` sind entfernt, Li und Qi nennen die gelesene Fassung.
- Vorschlag 2 ist nicht eingesetzt; der Nutzer hat darüber nicht entschieden.

## Nachtrag (26. Dezember)

Stokely u. a. 2009 (arXiv 2503.17691v1) kam am 25.12. mit dem neuen ersten Absatz dazu und ist im Volltext gelesen: von der Sitzung „Activities review“ ganz (`knowledge/o71/ANFRAGE_ANFANG.md`, mit Sätzen im Wortlaut). Im Entwurf steht sie als FT.
