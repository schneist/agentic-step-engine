# Review-Anfrage an Gemini: Papier zu O#71, Auktion von Stufen eines Agenten-Workflows (06.12.2026)

Nutzer 06.12.2026: „Beides Gemini advisor wie in Ducktest und zusätzlich kleines oder grosses Modell“. Muster:
`GEMINI_REVIEW_20261128.md` in ducktest. Die Datei hat zwei Teile: **A** eine Durchsicht durch Gemini, **B** eine
Messung, bei der ein kleines und ein großes Gemini-Modell dieselben Aufgaben bearbeiten wie die Claude-Modelle.

**Stand:** `schneist/agentic-step-engine`, Zweig `main`, mit dieser Datei. `schneist/auction`, Zweig `main`, mit
`agents/fremd.sh`. Die Commits stehen in der Nachricht an den Nutzer; in der Antwort bitte die gelesenen nennen.

**Für die Session auf Harrysole:**

1. Beide Repositories holen (`git fetch origin main`), je einen eigenen Strang anlegen:
   `harrysole-gemini-o71-20261206` von `origin/main`, in einem eigenen Worktree.
2. Teil A: Gemini diese Datei und die Leseliste geben. Beim Review in ducktest durfte Gemini den Worktree nicht lesen;
   dort gingen die Dateien per `git archive` unverändert in einen Ordner, den Gemini lesen darf.
3. Teil B nur, wenn Teil A eingetragen ist, und in der Reihenfolge, die dort steht (erst ein Probelauf je Modell).
4. Antworten unten unter „Antwort A“ und „Antwort B“ eintragen. In ase nur diese Datei committen, in auction nur
   Dateien unter `agents/harrysole-gemini/`. Pushen, beide Stränge.

Nichts sonst im Baum ändern. Was Gemini an Zahlen nennt, steht als „Gemini, Schätzung“ da, bis es eine Rechnung im
Repository gibt. Keine Schlüssel in eine Datei. Ob auf Harrysole Klone von ase und auction liegen, ist von hier aus
ungeprüft.

## Worum es geht

Ziel ist ein Artikel für eine wissenschaftliche Zeitschrift, wenn möglich mit einer spieltheoretischen Frage. Frage:
**In welchem Bereich schlägt die Auktion von Stufen eines Agenten-Workflows den Listenpreis und die Vergabe ganzer
Aufträge?** These: Der Treiber ist Knappheit bei einem Preis, der den Markt nicht räumt. Drei Größen begrenzen den
Bereich: die Knappheit des großen Modells, der Zeitwert im Verhältnis zum Rechenpreis, der Vorteil der Mischung von
Modellen gegenüber den Kosten des Schnitts in Stufen. Gefragt ist eine Durchsicht, die Fehler und Lücken sucht, keine
Bestätigung.

## Was zu lesen ist (in dieser Reihenfolge)

| Repository | Datei | Inhalt |
|---|---|---|
| ase | `knowledge/o71/frage.md` | Forschungsfrage, These, drei Lagen |
| ase | `knowledge/o71/versuche.md` | Versuche 1 bis 24, je Ergebnis und Grenze |
| ase | `knowledge/o71/mechanismen.md` | Auktion, Listenpreis, Warteschlange, Stückzahlmodell |
| ase | `knowledge/o71/harness-gegen-modell.md` | eigene Schleife gegen Stufenfluss, Wert der Wahl in Geld |
| ase | `knowledge/o71/workflow-auswahl.md` | welche Workflows, woher die Aufgaben (Recherche, am Volltext ungeprüft) |
| ase | `knowledge/o71/literatur.md`, `model-serving.md` | Literatur, Kostenfunktion des Servings |
| ase | `knowledge/o71/grenzen.md` | Grenzen und offene Punkte |
| auction | `agents/README.md` ab „Trial 13“ | die Versuche mit Zahlen und Aufruf |
| auction | `agents/zeitplan.py`, `schnitt.py`, `ankunft.py`, `wahl.py` | die Rechnungen der Versuche 18, 22, 23, 24 |
| auction | `agents/round18/zeitplan.json`, `round22/schnitt.json`, `round23/ankunft.json`, `round24/wahl.json` | ihre Ergebnisse |
| auction | `agents/round20/eigen.json` | 90 Läufe mit eigener Schleife |

## Kernzahlen (aus den Dateien, zum Gegenlesen)

- **Versuch 17:** Listenpreis mit Warteschlange im Mittel 11,3 % teurer als die Auktion; bei Preisen mal 5 noch 0,3 %.
- **Versuch 18** (ein Platz für opus, Preise mal 1): ganzer Flow gebucht 13,5 % teurer (höchstens 25,6 %), Stufe für
  Stufe gekauft 8,0 % (14,6 %), Stückzahlmodell 3,9 % (7,2 %).
- **Versuch 20:** 90 von 90 Läufen mit der eigenen Schleife des Modells abgenommen. Kosten je Auftrag: haiku 0,0047 bis
  0,0064, sonnet 0,047 bis 0,062, opus 0,126 bis 0,148 USD. Die eigene Schleife kostet bei haiku und sonnet das 0,16-
  bis 0,57-Fache des Stufenflusses.
- **Versuch 21** (Probe): haiku besteht 14 von 15 Läufen auf drei größeren, selbst geschriebenen Aufgaben.
- **Versuch 22:** Der Schnitt bringt nichts, solange alle Modelle den ganzen Auftrag bestehen. Kann nur opus den
  schweren Teil, lohnt er bis 15 %, 30 % und 29 % Zusatzarbeit je Aufgabe; gemessen sind 38 bis 41 % (Cache-Schreiben).
- **Versuch 23:** Einzeln ankommende Aufträge: Listenpreis beim besten Aufschlag 0,0 bis 0,1 % über der Auktion. In
  Gruppen: 2,2 bis 5,5 % (beim jeweils besten Aufschlag), 2,8 bis 13,8 % zu Kosten. Bester Aufschlag je Last mal 1 bis
  mal 3.
- **Versuch 24:** Die Auswahl unter Modellen kostet 41 % (Zeit teuer) oder 6 % (Zeit billig) von „alles an opus“. Ein
  Harness bringt darüber 0 bis 3,9 % oder 0 bis 11,1 %. Ein selbst betriebenes Modell (Llama3-70B auf 8×H100 zu
  18,32 USD/h, Latenzfunktion aus arXiv 2609.40098) ist so teuer wie haiku bei Anbieterpreisen mal 3,9 (volle
  Auslastung), mal 15,6 (25 %), mal 78 (5 %). Annahme: Es besteht die Aufgaben so oft wie haiku; nicht gemessen.

## Teil A: Fragen an Gemini

1. **Gesamturteil:** Trägt die These (Knappheit bei nicht räumendem Preis, drei Lagen, drei begrenzende Größen) einen
   Zeitschriftenartikel? Welcher Schritt ist am schwächsten?
2. **Neuheit:** Was davon steht schon in der Literatur? Genannt sind SALE (arXiv 2602.02751) und MarketBench (arXiv
   2604.23897), beide hier nicht im Volltext gelesen. Welche Arbeiten zu Auktionen für Rechenzeit, zu kombinatorischen
   Auktionen mit Zeitplan und zu Preisen für Modellaufrufe fehlen in `literatur.md`?
3. **Spieltheorie:** Die Auktion ist pay-as-bid, die Bieter bieten in den Versuchen Kosten oder einen festen Satz.
   Welches Gleichgewichtsergebnis ließe sich mit vertretbarem Aufwand zeigen (etwa Anreize unter Knappheit, VCG gegen
   pay-as-bid, Mindestpreis in der wiederholten Auktion)? Welches wäre für Gutachter das Mindeste?
4. **Vergleichsmechanismen:** Sind Listenpreis mit Warteschlange, Stückzahlmodell und Listenpreis mit Aufschlag die
   richtigen Gegner? Fehlt einer, den ein Gutachter erwartet (Stufentarif, Reservierung, Spot-Preis)?
5. **Versuch 23:** Ist der Vergleich fair, wenn der Listenpreis den Aufschlag einmal wählt und die Auktion bei jedem
   Ereignis neu vergibt? Zwölf Aufträge, 200 Ziehungen: Reicht das für die Aussage über Schübe?
6. **Versuch 22:** Ist die Schwelle `(1 + Schnitt) · (h + (1 − h) · haiku/opus) < 1` richtig hergeleitet (`schnitt.py`)?
   Schnittkosten und Harness sind in den Messungen vermengt; wie ließe sich das trennen?
7. **Versuch 24:** Ist die Kostenrechnung des selbst betriebenen Modells haltbar? Die Latenzfunktion ist bis 8192
   Tokens Kontext angepasst und wird bei 13 000 bis 17 000 benutzt. Was fehlt in der Rechnung, was ist zu günstig?
8. **Aufgaben:** Selbst geschriebene Aufgaben trennen die Modelle nicht (Versuch 21). Vorschlag: geschichtete
   Stichprobe aus Terminal-Bench 2.0. Hält das vor Gutachtern, und welche Schichtung?
9. **Unabhängige Versuche:** Die Rechnungen nehmen an, dass Wiederholungen unabhängig gelingen. Wie stark kippt das
   Ergebnis, wenn ein Modell an einer Aufgabe immer scheitert?
10. **Was fehlt:** Welcher Einwand eines Gutachters steht weder in `grenzen.md` noch oben?

## Teil B: Gemini als Bieter, klein und groß

Zweck: zwei Bieter eines zweiten Anbieters auf den Aufgaben von Versuch 21 (`agents/aufgaben/oeffnung`, `lagerbuch`,
`zuordnung`), damit die Auswahl im Papier nicht nur Modelle eines Anbieters enthält.

- **Modelle:** klein `gemini-3.8-flash-medium` (Standard von D#54), groß `gemini-4-argon-high` (Review in ducktest).
  Was die Antigravity-CLI heute anbietet, ist von hier aus ungeprüft; bitte die benutzten Namen nennen.
- **Werkzeug:** `agents/fremd.sh N OUT TASK NAME CMD [ARG...]` in auction. Es kopiert `TASK/fixture` nach
  `OUT/NAME/run-<i>/work`, ruft dort `CMD ARG...` auf (das Ziel aus `TASK/goal.txt` ersetzt jedes Argument `{goal}`,
  sonst wird es angehängt) und prüft mit `TASK/check.sh`. Es startet nur unter `tools/lauf.sh` von ase. `OUT` darf dort
  liegen, wo Gemini schreiben darf.
- **Aufruf der CLI:** D#54 benutzt `--print <prompt> --mode plan`, das nur liest. Welcher Modus Dateien ändern und
  `./run-tests.sh` ausführen darf, ist hier ungeprüft. Der Agent soll in der Arbeitskopie lesen, schreiben und nur
  `./run-tests.sh` ausführen dürfen, wie die Claude-Modelle in `agents/eigen.sh`.
- **Reihenfolge:** erst ein Lauf je Modell auf `oeffnung`. Wenn `check.txt`, `stdout.txt` und `seconds.txt` da sind:
  je Modell und Aufgabe fünf Läufe, zusammen 30. Kostet das mehr als das Kontingent der Anmeldung, vorher den Nutzer
  fragen.
- **Abgeben:** je Lauf `check.txt`, `seconds.txt`, `exit.txt` und, falls die CLI sie nennt, Tokens und Schritte, unter
  `agents/harrysole-gemini/` in auction. Keine Arbeitskopien, keine vollständigen Ausgaben der CLI.

## Antwort A

(Modellname, Konversation, gelesene Commits. Je Frage die Antwort. [nachgesehen] heißt: Harrysole hat Datei und Zeile
geöffnet und den zitierten Wert dort gefunden; sonst [nicht nachgesehen].)

## Antwort B

(Aufruf der CLI als Argumentliste, Modellnamen, je Modell und Aufgabe: abgenommen von fünf, Sekunden, Tokens falls
vorhanden. Was nicht ging und warum.)
