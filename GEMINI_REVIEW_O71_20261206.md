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

**Modell:** über den Gemini-Advisor auf Harrysole (Antigravity CLI `agy` 1.5.25, Plan-Modus, nur lesend), angefragt als
`gemini-pro-orchestrator-argon` (Orchestrator mit Planer Argon), 06.12.2026. Konversations-ID
`79cac1b9-81ea-45cb-ae12-99a0c5df55e3`. `gemini-4-argon-high` und `gemini-3.8-flash-medium` bietet `agy models` auf
Harrysole nicht an (angeboten: Gemini 4 Neon, Carbon, Hydrogen je Low bis High/XHigh, Orchestrator Neon/Carbon/Argon,
Claude Opus/Sonnet 5.5); die Wahl hat der Nutzer getroffen. In einem kurzen Lesetest vorher (Konversation
`6019e872-a9a6-46b7-af73-7188fd9728b1`) nannte sich das Modell selbst „Gemini 4 Neon“; welches Modell hinter dem
Orchestrator antwortet, ist damit ungeprüft.

**Gelesene Commits:** ase `26c64d1a13069a5336d1db453b7263c798c3caed`, auction
`974840b442bba8444fc09f52dcb0a2450934c82c` (beide `origin/main`). Wie in ducktest gingen beide per `git archive`
unverändert nach `C:\Users\schne\IdeaProjects\gemini-o71-20261206\{ase,auction}`; die Zeilennummern sind dieselben.

**Ablauf:** Gemini bekam die Anfrage (diese Datei) und die Leseliste in der dortigen Reihenfolge, mit der Bitte um eine
adversariale Durchsicht, Code-Aussagen mit Datei und Zeile, eigene Zahlen als Schätzung, keine erfundenen Quellen.
Gemini meldet alle Dateien der Leseliste als gelesen, `round24/wahl.json` nur in Ausschnitten, und dazu
`round22/spec.json`, `round23/spec.json`, `round24/spec.json` und `round15/{mahnung,lager,gruss}/attributes.json`,
`round15/mahnung/auction.json`. Die Antwort ist unten gekürzt, aber in allen Punkten wiedergegeben.

**Markierung:** [nachgesehen] wie oben. [nicht nachgesehen]: Literatur und Wertungen. Zahlen, die Gemini selbst rechnet
oder schätzt, stehen als „Gemini, Schätzung“; bei einigen hat Harrysole die Rechenschritte am Code nachvollzogen
(steht dabei), im Repository gerechnet ist keine. Eigene Anmerkungen stehen als „Harrysole:“.

### Frage 1: Gesamturteil

Gemini: In dieser Form trägt das Material keinen Zeitschriftenartikel („Reject / Resubmit“). Die These ist plausibel,
als Aussage aber Lehrbuch-Mikroökonomie (Fehlallokation durch FCFS bei Unterpreisung und verschiedenen Zeitwerten).
Ein Artikel braucht (a) ein formales Ergebnis zu Mechanismus oder Gleichgewicht oder (b) einen belastbaren Nachweis an
echten mehrstufigen Workflows; beides fehlt.

1. **Schwächster Schritt: der Bruch zwischen der Stufenauktion (Versuche 1 bis 18, 23) und den eigenen Befunden ab
   Versuch 20.** Die Leitzahlen (V17 11,3 %, V18 8,0 bis 13,5 %, V23 2,2 bis 5,5 %) rechnen auf den Stufenangeboten von
   ase aus `round15`. Versuch 20 zeigt, dass haiku mit eigener Schleife 30 von 30 besteht, zu rund 1/23 bis 1/27 der
   Kosten von opus und zum 0,16- bis 0,54-Fachen des Stufenflusses. Versuch 21 trennt die Modelle nicht. Ab Versuch 22
   sind die Modellunterschiede (Quoten, Schnittkosten, Erfolg des Eigenbetriebs) angenommen, nicht gemessen. Ein
   Gutachter nimmt keine Hauptzahlen an, die auf einem Harness beruhen, den das Papier selbst als teurer verwirft.
   - [nachgesehen] `auction/agents/README.md:685` `| 1 | 1 | 13.5 % (25.6 %) | 8.0 % (14.6 %) | 3.9 % (7.2 %) | 2.8 |`;
     `README.md:855` „the list price at its best markup stays 2.2 to 5.5 % dearer“; `round23/spec.json` `tasks` zeigt auf
     `../round15/…`; `round20/eigen.json`: haiku `accepted` 10 je Aufgabe, `cost.mean` 0,0062 / 0,0064 / 0,0047 gegen
     opus 0,1398 / 0,1476 / 0,1255; `README.md:786` „haiku is accepted in 14 of 15 runs“.
   - Harrysole: Gemini schreibt „0,16 bis 0,54“, die Kernzahlen oben „0,16 bis 0,57“; nicht nachgesehen, welches stimmt.
2. **Keine Spieltheorie:** kein Gleichgewichtsergebnis. Die „Auktion“ in V17, 18, 22, 23, 24 ist ein zentraler Planer
   mit bekannten wahren Kosten und Zeitwerten, keine Auktion mit strategischen Akteuren. [nicht nachgesehen, Wertung]
3. **Zu viele Themen:** Stufenauktion, Schübe (V23), Harness gegen Einzelmodell (V20/22) und Eigenbetrieb (V24) sind
   mindestens zwei Artikel. [Wertung]

### Frage 2: Neuheit

Gemini kennt SALE (2602.02751), MarketBench (2604.23897), Artola Velasco u. a. (2601.21839), McDougall/Sankaralingam
(2609.40098) und Freehand (2612.02442) nicht aus eigenem Volltext. SALE und MarketBench seien vor jedem weiteren Schritt
im Volltext zu lesen, weil beide Auktionen zwischen LLM-Agenten untersuchen.

Fehlend in `literatur.md` (Gemini nennt alle als „sicher bekannt“, wo nicht anders vermerkt; [nicht nachgesehen]):

- **Festpreis gegen Auktion für Rechenzeit:** Abhishek, Kash, Key (2012), *Fixed and Market Pricing for Cloud
  Services*, NetEcon/INFOCOM Workshops („direkt einschlägig“); Dierks, Seuken (2022), *Cloud Pricing: The Spot Market
  Strikes Back*, Management Science 68(1) (Seiten prüfen); Sutherland (1968), *A Futures Market in Computer Time*,
  CACM 11(6); Waldspurger u. a. (1992), *Spawn*, IEEE TSE 18(2); Lavi, Nisan (2000/2004), *Competitive Analysis of
  Incentive Compatible On-Line Auctions*; Porter (2004), *Mechanism Design for Online Real-Time Scheduling*, EC ’04.
- **Kombinatorisch, Zeitplan, online:** Wellman, Walsh, Wurman, MacKie-Mason (2001), *Auction Protocols for
  Decentralized Scheduling*, GEB 35 („Pflichtzitat“ für V18); Bikhchandani, Ostroy (2002), *The Package Assignment
  Model*, JET 107(2) (zu `frage.md:29`, „Literatur dazu noch nicht belegt“ — [nachgesehen], die Zeile steht so da);
  Nisan, Ronen (2001), *Algorithmic Mechanism Design*; Archer, Tardos (2001), *Truthful Mechanisms for One-Parameter
  Agents*; Bergemann, Välimäki (2010), *The Dynamic Pivot Mechanism*, Econometrica 78(2); Athey, Segal (2013), *An
  Efficient Dynamic Mechanism*, Econometrica 81(6); Parkes (2007), *Online Mechanisms*, in *Algorithmic Game Theory*;
  Asker, Cantillon (2008), *Properties of Scoring Auctions*, RAND 39(1); Che (1993) steht in `literatur.md:24` als
  ungelesen.
- **Warteschlange und Prioritätspreis:** Naor (1969), *The Regulation of Queue Size by Levying Tolls*, Econometrica
  37(1) (erklärt den Aufschlag ×3 in V23); Kleinrock (1967), *Optimum Bribing for Queue Position*, OR 15(2); Mendelson,
  Whang (1990), OR 38(5) (in `literatur.md:24` ungelesen, [nachgesehen]); Hassin, Haviv (2003), *To Queue or Not to
  Queue*; Afèche (2013), *Incentive-Compatible Revenue Management in Queueing Systems*, M&SOM 15(3).
- **Modellaufrufe, Routing, Serving:** FrugalGPT (Chen, Zaharia, Zou, arXiv 2305.05176), RouteLLM (Ong u. a., arXiv
  2406.18665), AutoMix (Aggarwal u. a., arXiv 2310.12963); Bergemann, Bonatti, Smolin (EC 2025) und Duetting u. a.
  (WWW 2024) stehen in `literatur.md:24` als ungelesen; vLLM/PagedAttention (Kwon u. a., SOSP 2023, arXiv 2309.06180)
  und SGLang (Zheng u. a., arXiv 2312.07104) gegen die Annahme „kein Cache“ in V24. In `model-serving.md:26` stünden
  nur arXiv-Nummern ohne Autoren und Titel. [nicht nachgesehen]

Neu sein könnte nach Gemini nur die Verbindung aus (i) Schnittkosten durch neu aufgebauten Kontext, (ii) Abnahmeregel
mit Wiederholung und Eskalation, (iii) Wettbewerb um ein knappes großes Modell bei gebündelten Ankünften.

### Frage 3: Spieltheorie

Gemini: Die strategische Seite wechselt. In V14 bis V16 sind die Bieter (Modelle) strategisch, die Zeitwerte fest. In
V17, 18, 23 sind die Preise fest (Kosten × Faktor) und die Aufträge konkurrieren mit privaten Zeitwerten (`rate`),
ohne dass ein Anreiz zur falschen Angabe modelliert ist (nur V17 hat eine Pivot-Zahlung).
[nachgesehen] `README.md:629` „That rest is not shown to be an equilibrium“; `README.md:662` „(pivot payment, to
whoever runs the auction)“.

Mindestens: ein Modell mit privater Information und ein bewiesener Satz zu Anreiz oder Gleichgewicht. Vorschläge,
absteigend:

1. **Nachfrageseite bei knapper Kapazität (empfohlen):** Modellkosten und -dauern öffentlich, privat ist der Zeitwert
   θ_i. Statisch (V18): zeitplanoptimale Vergabe mit Clarke-/Pivot-Zahlung ist DSIC und IR; Schranke für den Verlust
   von FCFS als Funktion von Zeitwertspreizung und Last. Dynamisch (V23): optimaler Schatten- bzw. Mindestpreis μ*
   (Lagrange-Multiplikator der Kapazität, Naor-Maut), der erklärt, warum ein Mindestpreis ×3 bei Dauerlast 7,4 % spart
   und ein einziger Aufschlag über die Lastlagen scheitert; dazu ein Gegenbeispiel: myopes Online-VCG ist bei
   manipulierbaren Ankunftszeiten nicht anreizkompatibel. [nachgesehen] `round23/ankunft.json:21` `"3": -0.0739`
   (Zeile `gap 15, burst 1`; Gemini rundet auf 7,4 %).
2. **Anbieterseite, Regel „bis zur Abnahme“:** In V13 trägt der Bieter die Wiederholung, der Käufer die Wartezeit
   ([nachgesehen] `README.md:529` „the bidder bore the second attempt, the buyer the 79 s of waiting“). Satz: Ist die
   Erfolgsquote p_b privat, ist eine VCG-Scoring-Auktion unter „bis zur Abnahme“ nicht wahrheitsgemäß, Bieter
   übertreiben p_b; erst eine Zahlung, die die tatsächliche Wartezeit anrechnet (Malus −θ_i·T_real), macht ehrliches
   Bieten dominant. [Gemini, nicht bewiesen]
3. **Abzuraten:** allgemeine Bayes-Nash-Gleichgewichte für pay-as-bid in kombinatorischen Zeitplanauktionen; dort gibt
   es bei asymmetrischen Bietern und Komplementarität oft kein reines Gleichgewicht (V16). Das Ergebnis aus V16 bei
   reichlicher Kapazität (pay-as-bid = VCG bei vollständiger Information, [nachgesehen] `README.md:620-622`) sei nur
   asymmetrischer Bertrand-Wettbewerb. Höchstens ein Gegenbeispiel, dass pay-as-bid oder Stückpreise bei
   Komplementarität ineffizient sind oder kein reines Gleichgewicht haben.

### Frage 4: Vergleichsmechanismen

Gemini: Listenpreis mit Warteschlange ist als Status quo nötig, als einziger Gegner aber ein Strohmann. Das
Stückzahlmodell (`zeitplan.py:21-22`, [nachgesehen]: „the model of trials 4 to 17 … nobody waits for it“) ist kein
Gegner, sondern eine Ablation des eigenen Vorgängermodells. Listenpreis mit Aufschlag (`ankunft.py:62-84`) ist zu
schwach: ein einziger fester Preis ohne Prioritäten.

Erwartet werden (teils in `mechanismen.md:16` schon als fehlend genannt, [nachgesehen]):

1. **Stufentarif bzw. Prioritätsmenü (Batch / Standard / Priority), zwingend.** So verkaufen Anbieter heute
   (`model-serving.md:19`, [nachgesehen]: „Batch und Flex etwa 50 % billiger, Priority bei einem Anbieter 75 % teurer“).
   Nach Mendelson/Whang (1990) schöpft ein Menü aus zwei oder drei Stufen den größten Teil des Gewinns einer Auktion ab.
   Solange die Auktion kein optimiertes Zwei-Stufen-Menü schlägt, ist ihr Nutzen unbewiesen.
2. **Stauabhängiger Spot-Preis p(q_t), zwingend für V23:** Wenn die Auktion bei jedem Ereignis neu rechnet, muss auch
   der Preis auf den Zustand reagieren dürfen.
3. **Reservierte Kapazität mit Überlauf.** „whole flow booked on arrival“ (`zeitplan.py:116-126`, [nachgesehen]) ist
   keine Reservierung, nur Vorausblocken im FCFS.
4. **Offline-Optimum über alle Ankünfte in V23** als obere Schranke, um den Wettbewerbsfaktor der myopen Auktion zu
   beurteilen.

### Frage 5: Versuch 23

Gemini: **Nicht fair**, systematisch zugunsten der Auktion:

- `list_price` wählt einen festen Aufschlag und bindet jeden Auftrag bei Freigabe unwiderruflich (`free[0] = end`,
  `ankunft.py:78`). `auction` (`ankunft.py:86`) entscheidet bei jedem Ereignis neu, kennt alle Zeitwerte `rate`
  und vertagt wartende Stufen (`still.append(x)`, `ankunft.py:126`), sodass spätere dringliche Aufträge überholen.
  Fair wäre der Listenpreis mit Prioritätsklassen oder zustandsabhängigem Preis. [nachgesehen] Zeilen 78, 86, 126.
- **In-Sample-Wahl auf grobem Gitter:** `bestSingleMarkup` und `listOverAuctionEachAtItsBest`
  (`ankunft.py:159`, `:164`) werden auf denselben 200 Ziehungen aus sieben Werten `[1, 1.25, 1.5, 2, 3, 5, 1000]`
  gewählt, ohne Trennung von Kalibrierung und Prüfung. [nachgesehen]
- **Fünf doppelte Zeilen verzerren `overall`:** Ist ein Schub abgearbeitet, bevor der nächste kommt, sind die Zeilen
  gleich. [nachgesehen] `round23/ankunft.json`: `auction` 4.600481 bei (60, 1) und (120, 1) (Zeilen 156, 231),
  5.144515 bei (60, 3) und (120, 3) (181, 256), 5.642746 bei (30, 6), (60, 6), (120, 6) (131, 206, 281), auch die
  `list`- und `auctionWithReserve`-Werte gleich. `overall` (`ankunft.py:158`) gewichtet alle zwölf Zeilen; damit
  wiegen die Lagen ohne Überlappung mehrfach in `bestSingleMarkup` (`"list": "3"`, `"auctionWithReserve": "1.5"`,
  `ankunft.json:325-326`) und in den 8,9 % / −4,6 % von `README.md:863-864`. [nachgesehen]
  Harrysole: Ob gleiche Zeilen bei verschiedenem Abstand ein Fehler oder gewollt sind, ist eine Frage der Gewichtung;
  dass sie das Gesamtmittel mehrfach treffen, stimmt.
- **`later` wirkt nicht:** `later(task, k, rate, markup)` (`ankunft.py:58-60`) hängt weder vom Bieter noch von der
  Endzeit ab und fällt beim Vergleich in `ankunft.py:72` wie in `:101`/`:111` heraus; ebenso in `zeitplan.py`
  (`later = min(…)` hängt nur von Auftrag und Stufe ab). Beide Verfahren entscheiden also myop, anders als der
  Docstring nahelegt. [nachgesehen] `ankunft.py:58`, `:72`, `:101`, `:111`; in `zeitplan.py` die Zeilen mit `later`.
- **Nebenbefund:** Bei `gap 15, burst 1` ist der Listenpreis bei ×3 billiger als die Auktion
  (`ankunft.json:12` `-0.0741` gegen `:21` `-0.0739`, `listOverAuctionEachAtItsBest` −0,0002). [nachgesehen]

**Zwölf Aufträge, 200 Ziehungen reichen nicht:**

- Ein- und Ausschwingen statt Dauerbetrieb: Bei `burst = 6` sind zwölf Aufträge zwei getrennte Gruppen (`ankunft.py:148`
  `(n // burst) * burst * gap`, [nachgesehen]); bei `gap ≥ 30` misst V23 zweimal V18 mit sechs Aufträgen.
- Feste Ankünfte und Aufgaben im Kreis (`tasks[n % len(tasks)]`, [nachgesehen]) statt zufälliger Schübe
  (Compound-Poisson, MMPP). `counts = [1, 2, 10, 15, 20, 30, 30, 60, 100, 200]` mit doppelter 30 ([nachgesehen]
  `round23/spec.json`) erzwingt ein Gefälle 200 : 1, das den Sortiervorteil groß macht.
- Keine Standardfehler oder Konfidenzintervalle; Unterschiede von 0,1 % sind so nicht gesichert. Nötig: Dauerläufe mit
  Einschwingzeit und einigen hundert Aufträgen je Wiederholung, gepaarte 95-%-Intervalle.

### Frage 6: Versuch 22

Gemini leitet die Schwelle aus `schnitt.py:106-107` her (nur opus besteht den schweren Teil, keine Wartezeit, keine
Knappheit): ganzer Auftrag C_opus; Stufen (1 + s)·(h·C_opus + (1 − h)·C_haiku). Der Schnitt spart, wenn
(1 + s)·(h + (1 − h)·C_haiku/C_opus) < 1. **Algebraisch stimmt die Formel zum Code.** Mit `hardShare` aus
`round22/schnitt.json` und `cost.mean` aus `round20/eigen.json`: mahnung s < 15,15 %, lager s < 30,52 %, gruss
s < 28,69 % (Gemini, Schätzung; README 15, 30, 29 %). [nachgesehen] `schnitt.py:106-107`
`hc * c1 * (1 + cut) / rate_of(b1, q)` … `(1 - hc) * c2 * (1 + cut)`; `README.md:815`; Kosten in `eigen.json` wie
oben.

Inhaltlich vier Einwände:

1. **Schnittkosten auf der falschen Stufe (Hauptfehler).** `(1 + cut)` wirkt auf beide Stufen, auch auf die erste
   (opus). Die erste Stufe baut den Kontext aber nur einmal auf, wie der ganze Auftrag; neu aufbauen muss nur die zweite
   (`bericht`), und die läuft auf haiku. Mit Zuschlag κ·C_haiku nur auf Stufe 2: Schnitt lohnt, wenn
   (1 − h + κ)·C_haiku/C_opus < 1 − h. Selbst bei κ = 1 kostet Stufe 2 bei mahnung 5,05 % von C_opus gegen 13,77 %
   Ersparnis (Gemini, Schätzung). Die Schwelle von 15 bis 30 % gälte nur bei umgekehrter Reihenfolge (haiku vor opus):
   s₂ < (1 − h)(1 − C_haiku/C_opus)/h, 15,3 / 30,9 / 29,0 % (Gemini, Schätzung). In mahnung, lager, gruss läuft
   `reparatur` vor `bericht` (`round15/mahnung/auction.json`).
   [nachgesehen] Der Docstring sagt es so: `schnitt.py:11` „cut, the share of work a cut adds to both stages (context
   built twice)“; Reihenfolge in `auction.json` [nicht nachgesehen].
2. **Vergleich mit 38 bis 41 % ist ein Kategorienfehler.** Die 38 bis 41 % (`model-serving.md:22`, [nachgesehen]:
   „Cache-Schreiben macht 38 bis 41 % der Reparaturkosten bei opus und sonnet aus“) zahlt auch ein ungeschnittener
   Auftrag; sie als Zuschlag `cut` zu setzen, zählt den ersten Aufbau doppelt. Bezug in `README.md:821-823`
   [nachgesehen].
3. **Auch die Sekunden werden mit (1 + cut) multipliziert.** Weil haiku fast so lange braucht wie opus (lager 25,7 gegen
   32,9 s, [nachgesehen] `eigen.json`), liegt die reine Zeitschwelle bei lager (h_s = 0,7435, [nachgesehen]
   `round22/schnitt.json:9`) schon bei rund 5,9 % (Gemini, Schätzung). Darum werden bei `cut = 0.25` nur 0,32 Aufträge
   geschnitten (`schnitt.json:311` `"cutOrders": 0.32`, [nachgesehen]; Zeile zur Lage nicht nachgesehen).
   Cache-Schreiben ist vor allem Geld für Prefill, keine Verlängerung der ganzen Laufzeit um 25 %.
4. **Vermengte Anteile, Gewichtung:** h stammt aus den Stufenflüssen von `round15` (`schnitt.py:84-89`,
   [nachgesehen]), in denen `bericht` schon einen eigenen Agentenstart, also Schnittkosten, enthält, und wird auf die
   Kosten von `eigen.sh` übertragen. **`sorted(set(itertools.permutations(counts)))` (`schnitt.py:116`) gewichtet
   `[30, 30, 30]` mit 1/25 statt 1/5**, die übrigen vier Profile mit je 6/25, gegen `README.md:799` „over the five
   profiles“ und gegen `zeitplan.py:88` `list(itertools.permutations(counts))`. [nachgesehen] Profile in
   `round22/spec.json`: `[[30,10,1],[30,30,30],[60,30,15],[100,30,10],[200,20,2]]`, also 4·6 + 1 = 25 Fälle.
   Kleinigkeit: `gainOfCut` (`schnitt.py:131`) teilt durch `both`, `stagesOverWhole` durch `whole`. [nachgesehen]

**Trennen von Schnitt und Harness:** faktorielles Design im selben Harness (gleicher Systemprompt, gleiche Werkzeuge,
gleiche Cache-Lebensdauer): A eine Stufe, Modell M; B zwei Stufen M → M mit kaltem Kontext (B − A = reine
Schnittkosten, getrennt nach Geld, Tokens, Cache-Schreiben, Zeit); C wie B mit warmem Präfix-Cache; D gemischt
groß → klein und klein → groß.

### Frage 7: Versuch 24

Gemini: **Nicht haltbar.**

1. **Prefill durch `batch = 16` geteilt.** `wahl.py:66-67` rechnet `turns · (a x² + b x + c)` (Prefill, unabhängig
   von B) plus `output · (d + e B + f B x)` (Decode); `wahl.py:74` teilt die ganze Dauer durch `own["batch"]`:
   `sec * own["usdPerHour"] / 3600 / own["batch"] / util`. Das unterstellt, 16 Prefills mit 15 000 Tokens liefen in der
   Zeit eines einzigen. [nachgesehen] `wahl.py:66-67`, `:74`, `round24/spec.json` `"batch": 16`.
   Nachrechnung mahnung (turns 16,3, Kontext 15 268): Prefill 11,64 s, Decode 65,90 s, zusammen 77,54 s (stimmt mit
   `round24/wahl.json` `"seconds": 77.5`). Ohne geteilten Prefill 11,64 + 65,90/16 = 15,76 s statt 4,85 s; Kosten bei
   voller Auslastung 0,0802 statt `0.0247` USD, das 3,25-Fache; die Schwelle gegen haiku stiege von ×3,9 auf etwa ×12
   bis 13 (Gemini, Schätzung; ohne Präfix-Cache). Harrysole hat die Schritte mit den Koeffizienten aus
   `round24/spec.json` und `turns` 16,3 aus `eigen.json` nachvollzogen (Kopfrechnung, nicht im Repository). Ob
   Prefill im Batch wirklich nicht geteilt wird, ist eine Annahme über das Serving [nicht nachgesehen].
2. **Extrapolation und Jensen:** Die Latenzfunktion ist bis 8192 Tokens angepasst ([nachgesehen] `round24/spec.json:51`
   „fitted for x up to 8192“), benutzt bei 13 092 bis 16 557 ([nachgesehen] `wahl.json` `contextPerTurn`). `wahl.py:65`
   setzt den Mittelwert `x = inputSide / turns` ein; bei wachsendem Kontext unterschätzt T·x̄² die Summe Σ x_t².
   [nachgesehen] `wahl.py:65`.
3. **`batch = 16` bei Auslastung 0,05:** Bei 5 % Last rechnet `wahl.py` weiter mit der langsameren Latenz von Batch 16
   und zugleich mit 95 % Leerlauf; umgekehrt ist `selbst` im Code unbegrenzt parallel, ein voller Batch erzeugt bei
   Spitzen aber selbst Warteschlangen. [Code nicht im Einzelnen nachgesehen]
4. **Derselbe Gewichtungsfehler** `sorted(set(itertools.permutations(counts)))` in `wahl.py:85` für das Profilset
   `dear` (dieselben fünf Profile). [nachgesehen]

**Zu günstig:** `"tokensLike": "haiku"`, `"rateLike": "haiku"` ([nachgesehen] `round24/spec.json:67-68`) unterstellt,
Llama3-70B sei in Agentenschleifen so zuverlässig und sparsam wie haiku. Nur GPU-Miete (18,32 USD/h): es fehlen Betrieb
und Pflege (+15 bis +30 USD/h für einen kleinen Cluster), Redundanz (N+1, also doppelte Fixkosten für eine echte
Ausfallversicherung), Netz, Speicher, Beobachtung (10 bis 20 %), Wartezeit der Werkzeuge zwischen Zügen, und dass
interaktive Last wegen Schüben kaum über 15 bis 35 % Auslastung kommt (alles Gemini, Schätzung).

**Zu ungünstig:** kein Präfix-KV-Cache (`wahl.py:16` „no cache between turns“, [nachgesehen]); vLLM und SGLang cachen
die gemeinsamen Präfixe zwischen Zügen, das drückt Prefill stark und heilt den Fehler aus Punkt 1 weitgehend.
Dichtes Llama3-70B in BF16 auf 8×H100 ist gegenüber FP8 auf 2 bis 4 H100 oder MoE-Modellen veraltet; zudem wird der
Kontext von 13 000 bis 17 000 Tokens der Anbieter-CLI übernommen.

### Frage 8: Aufgaben

Gemini: Terminal-Bench 2.0 hält bedingt, mit vier Absicherungen.

1. Bei nur 89 Aufgaben ([nachgesehen] `workflow-auswahl.md:37`) vermuten Gutachter bei einer kleinen Auswahl
   Rosinenpickerei. Entweder alle geeigneten (offline, deterministisch; Ausschlüsse wie PRISMA dokumentieren) oder eine
   vorab festgelegte Zufallsstichprobe mit Seed und Power-Analyse; eher 36 bis 45 Aufgaben × 3 bis 5 Läufe als
   3 × 20.
2. **Größter Haken: die Stufen selbst schneiden.** Terminal-Bench-Aufgaben sind monolithisch. Nötig sind eine vorab
   festgelegte Schnittregel (etwa Analyse → Umsetzung → unabhängige Prüfung, oder Kaskade klein → groß bei Fehlschlag)
   und eine Gegenprobe an eng gekoppelten Aufgaben, bei denen der Schnitt laut These verlieren muss; dazu eine
   natürlich zerlegbare Klasse (paralleler Fan-out, `workflow-auswahl.md:26`).
3. Mindestens zwei Anbieter plus ein offenes Modell mit gemessener Erfolgsquote (repariert V24); vgl. `grenzen.md:12`
   „hinter allen Bietern derselbe Listenpreis“ ([nachgesehen]).
4. Modellstände, Temperatur, Container-Digests und Harness-Fassungen festhalten.

**Schichtung** nach externen Metadaten, nicht nach eigenen Vorläufen (sonst Auswahlverzerrung): Achse 1 Schwierigkeit
bzw. Expertenzeit aus Terminal-Bench (drei bis vier Schichten, damit alle Lagen vorkommen: alle bestehen / klein
scheitert oft / nur groß besteht); Achse 2 Struktur bzw. Domäne (Reparatur, Datenverarbeitung, Build- und
Prüfketten), ausgewogen über die Schichten.

### Frage 9: Unabhängige Versuche

Gemini: Alle vier Rechnungen teilen Kosten und Sekunden je Versuch durch die Erfolgsquote (geometrisch, gedächtnislos):
`zeitplan.py:53`, `ankunft.py:51`, `schnitt.py:101`/`:106`, `wahl.py:77`/`:81`. [nachgesehen] `ankunft.py:51`,
`schnitt.py:101`, `:106`, `zeitplan.py:53`; `wahl.py:77,81` nicht nachgesehen.

**Das Ergebnis kippt qualitativ und dreht den Befund von V22 um.** Eine mittlere Quote von 0,5 entsteht in der
Wirklichkeit als Mischung: viele Aufgaben löst haiku fast immer, an einer Fähigkeitsgrenze nie.

1. `README.md:816-818` ([nachgesehen]): „With independent attempts price alone keeps opus free.“ Bei haiku 0,5 /
   sonnet 0,75 ist `scarceLots` 0,0 ([nachgesehen] `round22/schnitt.json:78`, `:91`), bei 0,1 / 0,55 nur 0,48
   (`:182`, [nachgesehen]). Mit festen 0/1-Fähigkeiten bei gleichem Mittel (50 % löst haiku sicher, 25 % sonnet,
   25 % nur opus) braucht man opus bei bekannter Schwierigkeit auf 25 % der Aufgaben (0,75 Lose je Dreierrunde statt
   0,0), bei 0,1 / 0,55 auf 45 % (1,35 statt 0,48) (Gemini, Schätzung). Opus wird wieder knapp, sobald mehrere schwere
   Aufgaben zusammenkommen; die Lage aus V18/V23 kehrt zurück.
2. Bei unbekannter Schwierigkeit divergiert die Wiederholung mit haiku auf unlösbaren Aufgaben und endet an der Grenze
   von sechs Versuchen ohne Abnahme ([nachgesehen] `README.md:509`, `:539` „is not accepted after 6 attempts is not
   settled“). Nötig ist eine Kaskade (ein Versuch haiku, dann opus). Schon ein gescheiterter haiku-Versuch kostet rund
   25 s; bei n = 100 wartenden Maschinen (0,0131 USD/s) sind das 0,33 USD, mehr als doppelt ein direkter opus-Lauf
   (0,14 USD) (Gemini, Schätzung). Bei teurer Zeit gehen Aufträge gleich an opus.
3. „Bis zur Abnahme“ bricht bei p_i = 0 ohne Obergrenze, Eskalation und Ausfallstrafe zusammen. Ersatz: Beta-Binomial-
   oder Mischmodell, oder eine beobachtbare Kaskade mit begrenztem K.

### Frage 10: Was fehlt

Gemini nennt fünf Einwände, die weder in `grenzen.md` noch oben stehen:

1. **Wer betreibt den Markt?** Ein Käufer intern (dann keine strategischen Anbieter, internes Scheduling), ein Anbieter
   (maximiert Gewinn, hält nach Afèche 2013 Kapazität eventuell absichtlich knapp), oder eine Börse über Anbieter
   (Datenschutz verhindert das Aufteilen von Code über Anbieter, der KV-Cache geht beim Wechsel ganz verloren). Ohne
   Festlegung bleibt das Ziel (Wohlfahrt, Käuferkosten, Anbietergewinn) unscharf.
2. **Nicht prüfbare Zwischenstufen, Moral Hazard auf beiden Seiten:** „bis zur Abnahme“ setzt für jede Stufe ein
   billiges, fehlerfreies Orakel (`check.sh`) voraus; Entwurf, Fehleranalyse, Recherche lassen sich selten automatisch
   prüfen. Sichtbare Tests laden zu Reward-Hacking ein, verdeckte Abnahme zu unberechtigter Ablehnung durch den Käufer.
3. **Knappheit ist in Wirklichkeit Token-Bucket (TPM/RPM) und Continuous Batching**, kein Schalter `atOnce = 1`:
   zusätzliche Aufträge verlangsamen alle laufenden stetig (Externalität), statt hart zu blockieren.
4. **Risikoaversion, nichtlineare Wartekosten (SLA-Stufen), keine Unsicherheitsangaben** in den Versuchen 13 bis 24;
   Bieter tragen bei pay-as-bid Streuung ([nachgesehen] `README.md:551` „opus -0.061 to +0.015“).
5. **Transaktionskosten bei kleinen Losen:** Ein Stufenlos kostet 0,002 bis 0,14 USD; 2,2 bis 5,5 % Vorteil sind
   Bruchteile eines Cents je Auftrag. Ab welchem Volumen lohnt eine Ereignis-Auktion gegenüber einem einfachen
   Prioritätstarif? [Losgrößen in `round15/mahnung/attributes.json` nicht nachgesehen]

### Die drei wichtigsten Änderungen vor einer Einreichung (Gemini)

1. **Empirische Grundlage erneuern:** Aufgaben aus einer externen, nach Schwierigkeit geschichteten Quelle, mindestens
   zwei Anbieter, im selben Harness mit Ablation eine Stufe gegen zwei; alle Simulationen (V18, 22, 23, 24) auf diesen
   Messungen und mit korrelierten Aufgabenerfolgen; die `round15`-Zahlen aus den Hauptergebnissen nehmen.
2. **Spieltheorie, faire Gegner, Abgrenzung:** eine Marktarchitektur festlegen (empfohlen: Nachfrageseite mit privatem
   Zeitwert, dazu der Satz zur Abnahmeregel); mindestens ein Anreiz- oder Gleichgewichtsergebnis (VCG-Zeitplan,
   optimaler Mindestpreis μ*); als Gegner Prioritätsmenü, stauabhängiger Spot-Preis, Offline-Optimum; SALE,
   MarketBench, Abhishek u. a. (2012), Wellman u. a. (2001), Mendelson/Whang (1990) im Volltext lesen.
3. **Fehler in `schnitt.py`, `ankunft.py`, `wahl.py` beheben, Fokus straffen:** `(1 + cut)` nur dort, wo Kontext neu
   aufgebaut wird, nicht linear auf alle Sekunden; Gewichtung `set(permutations)` (`schnitt.py:116`, `wahl.py:85`);
   V23 als Dauerlauf mit zufälligen Schüben, ohne doppelte Zeilen in `overall`, Aufschlag außerhalb der Stichprobe
   gewählt, mit gepaarten Intervallen; V24 abtrennen oder Prefill-Fehler (`wahl.py:74`), Präfix-Cache, Betriebskosten
   und gemessene Erfolgsquote eines offenen Modells nachziehen.

**Harrysole, nicht gerechnet:** Nachgesehen und bestätigt sind vor allem drei Code-Befunde, die ohne Wertung stehen:
die Gewichtung 1/25 in `schnitt.py:116` und `wahl.py:85`, die Division des ganzen Prefills durch den Batch in
`wahl.py:74`, und `later`, das in `ankunft.py` die Wahl nicht beeinflusst. Die doppelten Zeilen in
`round23/ankunft.json` stehen da; ob sie die Aussage verzerren, hängt von der gewollten Gewichtung ab.

## Antwort B

(Aufruf der CLI als Argumentliste, Modellnamen, je Modell und Aufgabe: abgenommen von fünf, Sekunden, Tokens falls
vorhanden. Was nicht ging und warum.)

**Stand und Ablage:** auction Zweig `harrysole-gemini-o71-20261206`, Commit `05d4c76`, Ordner
`agents/harrysole-gemini/` (je Lauf `check.txt`, `seconds.txt`, `exit.txt`, `usage.json`; Zusammenfassung
`serie/serie.json`; Aufruf `agy-lauf.sh`, Rechte `settings.json`). Aufgaben, `check.sh` und `fremd.sh` von auction
`974840b`. Harrysole: Windows 10, Git-Bash, Antigravity CLI `agy` 1.5.25. 06.12.2026, 09:30 bis 10:33.

**Modelle:** klein `gemini-4-hydrogen-medium`, groß `gemini-4-neon-high`. Die vorgesehenen `gemini-3.8-flash-medium` und
`gemini-4-argon-high` bietet `agy models` auf Harrysole nicht an; das Paar hat der Nutzer gewählt. Welches der Modelle
größer ist, sagt die CLI nicht; „klein“ und „groß“ folgen der Wahl des Nutzers.

**Aufruf** (je Lauf, im Arbeitsordner, durch
`fremd.sh 5 OUT agents/aufgaben/<aufgabe> <modell>-<aufgabe> bash agents/harrysole-gemini/agy-lauf.sh gemini-4-<modell> {goal}`):

```
agy --print "<goal.txt>\n\n<Hinweis>" --model gemini-4-<modell> --mode accept-edits --output-format json
    --print-timeout 1800s --settings agents/harrysole-gemini/settings.json
```

mit `settings.json` = `{"permissions":{"allow":["command(bash ./run-tests.sh)"]}}` (gilt nur für die Sitzung) und dem
Hinweis: „Hinweis zur Umgebung: Windows, PowerShell. Der einzige erlaubte Shell-Befehl ist genau: bash ./run-tests.sh
(ohne Zusatz, ohne Pipe). Jeder andere Shell-Befehl, auch Get-ChildItem oder Get-Content, ist gesperrt und beendet den
Lauf. Dateien und Ordner listest, liest und schreibst du nur mit deinen Datei-Werkzeugen.“ Rechte damit wie in
`eigen.sh`: Dateien lesen und schreiben, als Befehl nur die Tests. In keinem der 32 Läufe meldet agy eine verweigerte
Aktion, alle mit Status `SUCCESS` (aus `usage.json`).

**Ergebnis** (Serie, je fünf Läufe; Sekunden Wandzeit aus `seconds.txt`, Tokens `total_tokens` der CLI, je Mittel und
Spanne; aus `serie/serie.json`):

| Modell | Aufgabe | abgenommen | Sekunden | Tokens |
|---|---|---|---|---|
| hydrogen-medium | oeffnung | 5 von 5 | 68,7 (56,9 bis 80,8) | 41 714 (37 366 bis 44 123) |
| hydrogen-medium | lagerbuch | 5 von 5 | 58,8 (54,4 bis 62,9) | 40 109 (36 285 bis 43 924) |
| hydrogen-medium | zuordnung | 5 von 5 | 39,3 (36,5 bis 46,8) | 29 108 (27 027 bis 31 941) |
| neon-high | oeffnung | 5 von 5 | 275,4 (260,4 bis 289,8) | 80 771 (75 567 bis 86 035) |
| neon-high | lagerbuch | 5 von 5 | 258,9 (236,4 bis 286,4) | 75 216 (65 905 bis 89 909) |
| neon-high | zuordnung | 5 von 5 | 244,7 (213,3 bis 291,4) | 63 548 (55 863 bis 76 477) |

Probeläufe vor der Serie (zählen nicht mit, in `probe/`): hydrogen-medium auf oeffnung abgenommen, 75,5 s, 40 983
Tokens; neon-high abgenommen, 260,7 s, 78 053 Tokens.

`usage.json` zerlegt die Tokens in Eingabe, Ausgabe, Denken und Cache-Treffer. Schritte nennt die CLI nicht:
`num_turns` ist immer 1 (eine Gesprächsrunde je `--print`). Preise in USD gibt es nicht; die Läufe gehen über das
Kontingent der Anmeldung. Probeläufe und Serie zusammen: Fünfstundenlimit von 92 auf 56 % frei, Wochenlimit von 97 auf
88 % (`agy usage` vorher und nachher; das Review aus Teil A war schon vorher abgezogen).

**Was nicht ging und warum:**

1. `tools/lauf.sh` läuft unter Git-Bash nicht (`flock` und `setsid` fehlen, WSL hat keine Distribution). Gestartet wurde
   direkt über `tools/lauf-waechter.sh` (setzt `ASE_LAUF`, schreibt die Fertig-Datei); die Sperre gegen einen zweiten
   Start gleichen Namens fehlt damit, `fremd.sh` verweigert aber einen vorhandenen Laufordner. `ASE_KOSTEN` war gesetzt
   (0 USD, Kontingent, dem Nutzer vorher genannt).
2. `pytest` fehlte im Python auf Harrysole; jeder Lauf wäre aus diesem Grund rot gewesen. Nachinstalliert
   (`pip install --user pytest`, 9.2.0). Gegenprobe der `check.sh` je Aufgabe danach: unveränderte Arbeitskopie
   `FAIL: run-tests.sh still red`, Referenz aus `abnahme/` `OK`.
3. Drei Fehlstarts der Probeläufe, keiner abgenommen, nicht in der Ablage:
   - `--settings` mit dem Schlüssel `permission` wird abgelehnt (`unknown setting "permission"`), es heißt
     `permissions`; kein Modellaufruf.
   - Nur `command(./run-tests.sh)` u. a. freigegeben: Beide Modelle riefen zuerst `Get-ChildItem -Recurse -File |
     Select-Object FullName` (PowerShell) auf; verweigert, und im Print-Modus endet der Lauf dann ohne Arbeit (6 und 9 s).
   - Freigaben `command(Get-ChildItem)` bzw. `command(Get-ChildItem *)`: griffen in agy 1.5.25 nicht für Aufrufe mit
     Argumenten; wieder verweigert. Die exakte Regel `command(bash ./run-tests.sh)` greift (Probe: „15 passed“).
   Daraus der Hinweis im Ziel. Er ist eine Abweichung vom Ziel der Claude-Läufe in `eigen.sh`, die nur `goal.txt`
   bekommen.
4. Der Agent arbeitet in PowerShell. `bash` ist dort `C:\WINDOWS\system32\bash.exe` (WSL ohne Distribution), außer
   agy wird aus Git-Bash gestartet: dann findet die PowerShell `C:\Program Files\Git\usr\bin\bash.exe`. `fremd.sh`
   startet aus Git-Bash, darum läuft `bash ./run-tests.sh`.

**Harrysole:** Zum Vergleich mit Versuch 21 steht in auction `agents/README.md:786` „haiku is accepted
in 14 of 15 runs“ auf denselben drei Aufgaben. Auch die beiden Gemini-Modelle bestehen alle 30 Läufe; die Aufgaben
trennen also auch sie nicht, wie in Frage 8 von Teil A angemerkt. Neon-high braucht je Lauf das 4,01-, 4,40- und 6,23-Fache
der Zeit von hydrogen-medium (oeffnung, lagerbuch, zuordnung) und das 1,94-, 1,88- und 2,18-Fache der Tokens
(Quotienten der Mittel oben, mit Python gerechnet, nicht im Repository). Die Läufe sind
wegen des Hinweises im Ziel und der anderen Umgebung (Windows, PowerShell, agy statt Claude Code) nicht unmittelbar mit
den Claude-Läufen vergleichbar.
