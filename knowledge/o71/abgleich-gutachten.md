---
type: note
title: "Entwurf Paper 1 (cedb85f) gegen das Gutachten vom 22. Dezember"
status: draft
updated: 2026-12-22
topic: O#71
---

# Abgleich: Entwurf cedb85f gegen das Gutachten

Von der Review-Sitzung, für die auction-Sitzung, die den Entwurf ändert. Gelesen: Titel bis Anhangsliste von [entwurf-paper1.md](entwurf-paper1.md), ohne die Anhänge B und C; Zahlen nicht neu gerechnet. Punkte wie in [gutachten-fable-2026-12-22.md](gutachten-fable-2026-12-22.md).

| Punkt | Stand | Was fehlt |
|---|---|---|
| 1 Höhe der acht hängt am Wortlaut | teils | Steht in Abschnitt 8, nicht in Zusammenfassung und Schluss |
| 2 Intervalle | erledigt | – |
| 3 Warteschlange | fast | „true figures“ und „under 4 points“ stehen da; der Vergleich steht weiter in der Zusammenfassung |
| 4 Vierzehntes Modell | offen | Fehlt in Zusammenfassung und Einleitung; der Schluss nennt nur seinen Rückgang mit „room to reason“ |
| 5 Einfachere Regeln | erledigt | Jetzt Hauptaussage, mit Tabelle 4b |
| 6 „two of the five“ | teils | Einschränkung nur in der Einleitung, nicht in Abschnitt 7 und 9 |
| 7 Proposition 1, Folgerung | Text liegt bereit | [anhang-a-paper1.md](anhang-a-paper1.md) samt drei Sätzen für Abschnitt 3 und 4 |
| 8 Anhänge | B erledigt | Anhangsliste verweist noch auf `anhang-a.md` |
| 9 Literatur, EC | fast | Marken entfernen (31 im Text); Groves: letzte Seite; McDougall: Tagungsband |
| 10 Kleine Unstimmigkeiten | teils | Unten, 1 bis 4 |
| 11 Lesbarkeit | offen | Unten |
| 12 Reproduzierbarkeit, Erklärungen | teils | Voreinstellungen der Aufrufe; fester Stand (Release); Finanzierung |

## Kleine Stellen

1. „near the spread between runs“ steht zweimal in 6.2, die Streuung selbst steht nirgends. Zahl nennen oder streichen.
2. Einleitung, vierter Absatz: „All five state the true figures under the pivot rule in almost every case“ wiederholt den ersten Satz des Absatzes.
3. 6.4: „218 and 222 of 222“ für sonnet und haiku sind die Zeilen ohne den Text des Werkzeugs; so benennen. „Under the stated pivot rule all five state the given figures in every one of these answers“ gilt nur für diese Zeilen, mit dem Text sind es bei haiku 220 von 222.
4. 7: „For the five models of the tools it held in every way we called them“ ist zu stark: haiku 220 von 222 (Tabelle 2), Arm A 217, 214 und 213 von 222 (Tabelle 6). Vorschlag: „in almost every answer, in every way we called them“.
5. 7: „with four of the eight a simpler rule did better“ ohne „3 with all 16 comparisons tested at once“, das sonst überall dabeisteht.
6. Anbieter: „a cloud platform“ und „a second provider“ sind ungenannt, Modellnamen, „Converse“ und EC2 verraten sie. Einheitlich nennen, sofern kein Grund dagegen spricht.

## Zusammenfassung: Vorschlag zu 1, 3 und 4

Sie hat 249 Wörter, die Zeitschrift erlaubt 250; Neues braucht Streichungen. Vorschlag (damit 248 Wörter), noch nicht vom Leser gelesen, mit Commit an der Vorlage (L#58):

- Statt „; for six of them, misstated costs of time alone cost more surplus than misstated worths alone.“: „; on smaller rounds a short system text moved one by 34.23 points. A fourteenth, self-hosted without system text or reasoning, did so in 83.5 % on larger ones.“
- Streichen: „The 4 stayed below a queue whose buyers choose by their true figures.“

Beides bleibt in Einleitung, 6.3 und Schluss. Dafür spricht: Die Höhe der acht ist die Zahl, die ein Leser mitnimmt, und beide Sätze grenzen sie ein. Dagegen: Der Befund zu den Zeitkosten rückt aus der Zusammenfassung. Zum vierzehnten Modell hatte ein früheres Lesen das Weglassen empfohlen; das Gutachten widerspricht.

Schluss, nach „on the large rounds“: „a fourteenth model, self-hosted without system text or reasoning, in 83.5 %“. Bei „two of the five stated less than the worth“: „(opus only without its tool's text; gemini-neon-high on the 41 buyers it reached)“, ebenso in 7.

## Länge

Titel bis Schluss: 13559 Wörter ohne Tabellen, vorher (07e684f) 11418. Abschnitt 6.2: 2173, vorher 2148. Vorschlag für 6.2: im Text bleiben Tabelle 3 und 3b, je Arm ein Absatz mit höchstens drei Zahlen und der letzte Absatz („Each arm shows …“). In das ergänzende Material: „Two probes on reasoning and the tool“, die Maschinen und Tage der gekreuzten Reihe, die ausgeschriebenen Rangkorrelationen und die Vorhersagen im Wortlaut. Ebenso aus 6.5 die Wiederholung im anderen Konto, falls die Harrysole-Serie sie ablöst, und aus 8 der Stromausfall.

## Nach der Harrysole-Serie

Sie läuft (Nutzer 22.12.; `CLAUDE_O71_20261222.md`). Danach zu ändern: Tabelle 1 (Text vor der Frage), Tabelle 2 und 4 (weitere Zeilen), 6.4 (ob die Richtlinien opus bei den Zahlen hielten), 6.5, 8 (erster Punkt), Finanzierung.

## Zweites Lesen: Fassung 812a5fc (22. Dezember, abends)

Gelesen: Titel bis Anhangsliste, S1 bis S3 und das Informationsblatt; Anhang A nur im Vergleich mit dem Vorschlag, Anhänge B und C nicht (nur Tabelle C.9). Die Tabelle oben gilt für `cedb85f`; hier steht, was sich geändert hat.

| Punkt | Stand |
|---|---|
| 1 Höhe der acht hängt am Wortlaut | teils: weiter nur in 6.2 und 8, nicht in Zusammenfassung und Schluss |
| 2, 3, 5 | erledigt; Punkt 3 bewusst so belassen (`gegenpruefung-jaamas-paper1.md`) |
| 4 Vierzehntes Modell | im Schluss, nicht in der Zusammenfassung (begründet) |
| 6 „two of the five“ | erledigt in 1, 7 und 9 |
| 7 Proposition 1, Folgerung | erledigt, vom Leser geprüft |
| 8 Anhänge | A und B erledigt; ergänzendes Material unvollständig (unten, 1) |
| 9 Literatur | fast: Marken im Text entfernen; 4 Volltexte liest der Nutzer |
| 10 Kleine Stellen | 1 bis 5 erledigt; 6 (Anbieter nennen) offen |
| 11 Lesbarkeit | 6.2 von 2173 auf 1347 Wörter; jetzt ist 6.3 mit 2081 am längsten |
| 12 Reproduzierbarkeit | offen: Voreinstellungen, fester Stand |

### Neu gefunden

1. **Ergänzendes Material fehlt zum Teil, ohne TODO.** Abschnitt 5 sagt „The cost of every series is in the supplementary material“, die Anhangsliste nennt dazu Dauer, Warteschlange, Wiederholungen auf 16 Runden, Tokens und den Lauf mit Rückmeldung. In `zusatz-paper1.md` stehen nur S1 bis S3 (der Kopf dort sagt es). Schreiben oder die Verweise streichen.
2. **Finanzierung.** „the organisation in whose account part of the trials ran … did not pay for them“ braucht eine Bestätigung des Nutzers: Der Zugang zum Assistenten kommt von der Organisation (Nutzer 22.12.). Dass der Assistent selbst über diesen Zugang lief, steht nirgends.
3. **7, letzter Absatz:** „seven understate a worth about as often under pay-as-bid as under the pivot rule, which fits that finding“ (schwächere Modelle bieten unter jeder Regel zu niedrig). Nach Tabelle C.9 untertreiben vier der acht unter der Pivot-Regel einen Wert in höchstens 7.1 % der Antworten (deepseek-v3.2 6.9, qwen3-235b 5.8, nova-pro 7.1, gemma3-27b 3.1). Gleich oft heißt dort: fast nie. Vorschlag: „which fits that finding for the models that understate at all; four of the eight understate a worth in at most 7.1 % of their answers under the pivot rule.“
4. **8, „One family of wordings“** trägt Punkt 1 des Gutachtens. Für den Schluss, nach „did not close the gap for the eight“: „though the system text alone moved single models by up to 34.23 points“.
5. **6.3 kürzen:** Der Absatz „A self-hosted model“ wiederholt Zahlen aus Tabelle 4 und Abschnitt 6.2. Im Text genügen 83.5 %, 92.92 % mit Intervall und dass die Zählung nicht zeigt, ob das Modell der Regel folgt; der Rest ins ergänzende Material.

Die Sätze unter 3 und 4 hat kein unabhängiger Leser gelesen.

### Nachtrag zu 2, Finanzierung (Nutzer 22.12.)

Auf die Frage, wer das Konto bezahlt hat, in dem ein Teil der Versuche lief, wählte der Nutzer: „Nobody paid extra for the trials, because they ran on an account the organisation already provides.“ „did not pay for them“ verschweigt das. Vorschlag für den Absatz:

> **Funding.** This work received no external funding. Part of the trials (Section 5) ran in an account that an organisation provides and that permits private use; they caused no extra charge. The author paid for all other model calls and for the rented machines.

„permits private use“: Nutzer 22.12. („für private Nutzung vorgegeben“). Der Satz bleibt auch nach der Harrysole-Serie richtig, solange der Artikel Ergebnisse aus diesem Konto nennt; sonst fällt er weg.
