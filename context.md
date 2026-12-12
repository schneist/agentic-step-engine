# context.md

Das Warum und das Für-wen. Technik steht in SPEC.md, Entscheidungen in findings.md.

## 1. Zweck

Agenten auf Basis von Sprachmodellen sind nützlich, aber in der Praxis an einer Stelle unbrauchbar: Man kann ihnen Effekte nicht vorab ansehen. Sie rufen Werkzeuge einzeln auf, die Umgebung führt jeden Aufruf aus, und der Mensch hat die Wahl zwischen "jede Aktion abnicken" und "gar nicht hinschauen". Diese Engine ersetzt die Folge von Effekten durch ein Programm in einer kleinen statischen Sprache, das man prüfen, erklären, schätzen und freigeben kann, bevor es läuft. Das Unbekannte wird nicht verboten, sondern eingehegt: als Agentenschritt mit einer Hülle.

## 2. Für wen

Menschen, die eine wiederkehrende Aufgabe haben, bei der neunzig Prozent fest sind und zehn Prozent Urteil brauchen, und bei der ein Fehler teuer ist. Leute, die Workflow-Engines kennen, finden hier eine Prozessdefinition mit einer neuen Art von Task, bei der die Berechtigungen des Ausführenden zur Definition gehören.

## 3. Was es nicht ist

Kein allgemeiner Chat-Agent. Kein Ersatz für Code-Review. Kein Sandbox-Produkt; die Sicherheit kommt aus Prüfung und Hüllen, nicht aus Isolation. Die Sandbox je Programmaufruf (D#88) begrenzt nur, was ungeprüfter Code aus dem Arbeitsverzeichnis außerhalb davon erreicht; ein Container drumherum bleibt sinnvoll.

## 4. Herkunft

Entstanden aus einem Gespräch über die Struktur von Sprachmodellen (Residual Stream, Superposition, Sparse Autoencoders), über Scaffolding, das mit der Zeit in die Modelle wandert, und über Tagless Final als Technik, ein Programm von seiner Deutung zu trennen. Das Vorgängerprojekt IoTTE (Tagless-Final-Grammatik für Arduino-Steuerung) liefert das Muster: Algebra, Interpreter, Runner, Marshalling.

## 5. Grenzen von v1

Nur Dateisystem und eine winzige Shell-Allowlist. Ein Modelladapter (Anthropic) für Messungen, dazu ein lokales Modell über Ollama für Entwicklungsläufe (D#47). Keine Autoren-Oberfläche für menschliche Flows; die werden als JSON geschrieben. Kein Constrained Decoding; die Prüfung passiert nach dem Sampling, nicht darin.

## 6. Offene Fragen

Siehe findings.md, Abschnitt "Offen". Werden beim OK zu Schritt 1 entschieden und dann als D# geführt.

## 7. Glossar

- **Term**: Ein Programm in der statischen Sprache der Engine. Daten, kein Code. Serialisierbar als JSON.
- **Algebra** (`AgentAlg[F]`): Die Operationen, ohne Festlegung, was sie bedeuten. Tagless Final.
- **Interpreter**: Eine Deutung der Algebra. DryRun, Cost, Explain, Execute, Replay. Lesen den Term, verändern ihn nie.
- **ToTerm / fromTerm**: Die Brücke zwischen Programm-als-Code und Programm-als-Daten. `ToTerm` schreibt einen Term, `fromTerm` spielt ihn in jeden Interpreter ein.
- **Agentenschritt** (`Hole`): Ein Knoten im Term, an dem das Modell erst zur Laufzeit entscheidet. Trägt ein Ziel und eine Hülle. Im Code und im JSON heißt er `Hole`; bis 2026-10-29 hieß er auch in der Doku „Loch“, so steht es noch in `findings.md` und im Prompt an das Modell.
- **Abnahme** (`verify`): Programm und Bedingung an einem Agentenschritt. Nach jedem Durchlauf läuft das Programm unter der umgebenden Hülle; erfüllt sein Ergebnis die Bedingung nicht, entscheidet der Agent erneut, höchstens max-mal (D#80). Nicht zu verwechseln mit DryRun, das prüft, bevor etwas läuft.
- **Double**: Ein Programm, das sich nach außen wie ein echtes verhält, aber nur einen Zustand in einer Datei ändert. Eval 7 nutzt eines für die AWS CLI (`evals/7-cloud-start/bin/aws`, D#81).
- **Härtung**: Ein Agentenschritt wird über Messungen enger: offen, eingeengt (`ase tighten`), mit Abnahme, zuletzt ein statischer Schritt, dessen wechselnde Werte Parameter sind (O#40).
- **Vorprüfung**: Ein billiges Skript des Fixtures, das vor dem teuren Schritt läuft und ihn bei einem Befund verhindert; als Tor im Flow `Shell` plus `If(LastExitCode 0, …, Ask)` (Eval 8, D#84).
- **Hülle** (`Envelope`): Was in einem Agentenschritt maximal passieren darf: erlaubte Operationen, Pfadpräfix, maximale Schritte, maximale Tiefe, Shell-Allowlist.
- **Attenuation**: Die Regel, dass eine innere Hülle nie weiter ist als die äußere. Nach Mark Miller (Object Capabilities).
- **Envelope-Monotonie**: Dasselbe wie Attenuation, als Gesetz formuliert und per Property-Test geprüft.
- **Plan**: Der erste Modellaufruf: Aufgabe hinein, Term mit Agentenschritten heraus.
- **Fill**: Ein Modellaufruf für einen Agentenschritt: Ziel, Hülle und Kontext hinein, Teilterm heraus.
- **Scope**: Die Ergebnisse der vorangegangenen Schritte, die ein Agentenschritt beim Fill als Kontext bekommt.
- **Tor 1 / Tor 2**: DryRun über den Plan beziehungsweise über einen Fill-Teilterm gegen die Hülle seines Agentenschritts.
- **CheckedTerm**: Ein Term, der DryRun bestanden hat, mit Wurzel-Hülle und Hash. Nur DryRun kann ihn erzeugen. Noch nicht freigegeben (D#11).
- **ApprovedTerm**: Ein CheckedTerm, dessen Hash ein Mensch (oder in Tests der Auto-Approver) bestätigt hat. Nur `Approval.approve` kann ihn erzeugen; nur ihn nimmt Execute an (D#11).
- **CheckedFill**: Ein Fill-Teilterm, der Tor 2 bestanden hat. Intern in Execute; braucht keine eigene Freigabe, weil er in einem ApprovedTerm liegt (D#6).
- **Worktree** (`GitRepo.worktree`): Arbeitsverzeichnis, dessen `.git` eine Datei `gitdir: …` ist. `git` läuft darin, wenn das beim Start so ist und Git-Verzeichnis und gemeinsames Verzeichnis außerhalb liegen; die Sandbox hängt beide nur lesbar ein (D#96).
- **Freigabe am Terminal**: Ohne `--approve` fragt `ase run` „Freigeben? [y/N]“ nur, wenn die Standardeingabe ein Terminal ist; sonst gibt es nicht frei (Exit 4), auch wenn ein `y` anliegt. Ende der Eingabe gilt als Nein (D#95).
- **Auto-Approver**: Freigabe in Tests: ruft `approve` mit dem Hash aus der Explain-Ausgabe auf, durchläuft also denselben Weg wie ein Mensch.
- **OpKind**: Die Operationsarten, die eine Hülle erlauben kann: ReadFile, ListDir, WriteFile, EditFile, MoveFile, Shell, Ask, Hole (D#8, D#18). Seq, If, RepeatUntil, Done sind immer erlaubt.
- **WorstCaseSteps**: Obere Schranke der Schritte eines Terms, statisch berechnet (D#14).
- **Tiefe**: Schlechteste Verschachtelung der Agentenschritte; ein Agentenschritt auf oberster Ebene zählt 1 plus sein maxDepth (D#14).
- **Verschachtelungsgrenze**: Maximale syntaktische Schachtelung von Knoten (Seq in If in …), bis zu der das Schema ausgerollt ist; nicht dasselbe wie maxDepth (D#10).
- **Ausrollen**: Ein rekursives Schema als endliche Folge von Ebenen schreiben, Term_k verweist nur auf Term_{k-1} (D#10).
- **Well-Formedness**: Ein Agentenschritt ist lösbar beschränkt: maxSteps ≥ 1, allowedOps nicht leer, maxDepth ≥ 0.
- **Argument-Policy**: Pro erlaubtem Shell-Programm die erlaubten Flags; alle anderen Argumente sind Pfade und werden wie Dateipfade geprüft (D#12).
- **Wertregel** (`ValueRule`): Was der Wert eines Flags mit Wert sein darf: ein Pfad im Arbeitsverzeichnis nach einem festen Präfix (`Path`), oder Text nach einem Muster (`Pattern`). Ohne Regel ist der Wert frei (D#83).
- **Workspace**: Das Arbeitsverzeichnis eines Laufs. Kein Pfad darf es verlassen.
- **Marshalling**: Aufbereitung von Ergebnissen für das Modell: Kürzung mit Hinweis, Fehler als Handlungsanweisung; baut auch den Scope.
- **Outcome**: Ausgang eines Laufs: done, ask oder aborted. Geht an `check.sh` (D#17).
- **Fixture**: Vorlage des Arbeitsverzeichnisses einer Eval in `evals/<nr>-<slug>/fixture/`; vor jedem Lauf frisch kopiert.
- **Skript-Modell**: Test-Modelladapter mit festen Antworten, für den deterministischen Modus von Eval 6.
- **Hinweis des Agenten**: Die Done-Zusammenfassung eines Agentenschritts, im Lauf-Log ausgegeben (D#15).
- **termHash**: SHA-256 über das kanonische JSON (JCS) von Term plus Wurzel-Hülle, origin eingeschlossen, über die Tabelle der impliziten Flags, wenn sie nicht leer ist, und über den Fingerabdruck der Runner-Konfiguration. Bindet die Freigabe an genau diesen Term, die Paare, die Tor 2 in die Fills einsetzt, und die Konfiguration, unter der er läuft (D#23, D#90, D#92).
- **Fingerprint** (`structuralFingerprint`): Ein Term ohne seine Prosa-Felder und ohne origin. Zwei Pläne mit anderem Wortlaut oder anderer Herkunft, aber gleicher Struktur haben denselben Fingerprint (D#19).
- **Record / Replay**: Execute zeichnet Werkzeugergebnisse und Modellantworten auf; Replay spielt sie ohne Dateisystem und ohne Modell ab.
- **AdversarialFill**: Ein Test-Modelladapter, der Agentenschritte absichtlich mit Ausbruchsversuchen füllt.
- **Origin**: Herkunft eines Term-Knotens, `Human` oder `Model(callId)`; callId benennt den Modellaufruf (plan-n, fill-n). Zählt für den Hash, nicht für den Fingerprint (D#19).
- **Flow**: Ein von Menschen geschriebener Term mit Agentenschritten, in `flows/`. Als Datei ein Wrapper aus description, params, envelope und term (D#22).
- **Flow-Parameter**: Platzhalter `${name}` in String-Feldern eines Flows, mit Regex deklariert, nach dem Decodieren und vor DryRun gebunden (D#22).
- **Einbinden** (O#47, verworfen in der ersten Fassung): Ein Flow setzt den Term eines anderen vor DryRun ein und wird gegen eine Hülle geprüft. Verworfen, weil die Hülle und die Konfiguration des Teils danach nichts mehr prüfen.
- **Stufenfolge** (Vorschlag, O#47, nicht umgesetzt): Eingecheckte Liste von Flows mit je eigener Konfiguration und gemeinsamen Parametern; jede Stufe wird für sich geprüft und in eigener Engine und Sandbox ausgeführt, ein Hash und eine Freigabe über alle. Setzt einen Abbruch im Term neben `Done` voraus.
- **MoveFile**: Verschiebt eine existierende Datei an einen Pfad, der noch nicht existiert; beide unter pathPrefix (D#18).
- **JCS**: JSON Canonicalization Scheme, RFC 8785; Grundlage des termHash (D#23).
- **explainDenials**: Liste in der Runner-Konfiguration mit Befehlen, die Explain als „nicht erlaubt, u. a.“ nennt (D#24).
- **decoderFor / restrict**: Hüllenabhängiger Decoder, der nicht erlaubte Knoten beim Parsen ablehnt, und eingeschränkte Algebra, die nur erlaubte Operationen weiterreicht (D#25).
- **Kontrolloperationen**: `seq`, `branch`, `repeatUntil` in der Algebra; statische Interpreter sehen alle Zweige, Execute wählt (D#20).
- **Violation**: Ein Verstoß, den DryRun meldet, mit Ort im Term (`Location`, etwa `$.steps[2].envelope`) und einer Handlungsanweisung an das Modell.
- **DecodeError**: Ein Fehler beim Lesen von JSON, mit Ort; ebenfalls an das Modell gerichtet.
- **OriginMode**: `Required` für Flows und Aufzeichnungen (origin steht im JSON), `Stamp(origin)` für Modellantworten (die Engine setzt es, D#26).
- **CheckConfig**: Verschachtelungsgrenze und Argument-Policies, mit denen DryRun prüft.
- **Ergebnisform** (`Shape`): Welche Felder das Ergebnis eines Schritts haben kann (Exit-Code, Ausgabe); damit erkennt DryRun Bedingungen, die nie wahr werden (D#20).
- **Konstanter Funktor**: Ein `F[_]`, das sein Argument ignoriert, etwa `Cost.Of[A] = Cost`. So deuten Cost, Explain, DryRun und ToTerm die Algebra, ohne etwas auszuführen.
- **Sperre** (`.ase-lock`): Was `bin/ase` hält, solange ein Aufruf läuft, geteilt mit anderen Aufrufen; Bauen und `bin/ase pull` brauchen sie allein und warten darauf (D#104).
- **Sicht** (`Scope.visible`): Welche früheren Ergebnisse ein Agentenschritt beim Fill bekommt. Explain zeigt sie vorab als Obergrenze „kann Ergebnisse von Schritt … sehen“, Execute wendet dieselbe Regel auf aufgelöste Pfade an (D#9, D#30, D#39, D#42). Pfadlos ist ein Ergebnis ohne Pfad, das jeder Agentenschritt sehen kann: Workspace-Code, Befehle aus `pathless`, Antworten, Zusammenfassungen von Agentenschritten.
- **WSL**: Windows Subsystem for Linux. Dort läuft Execute auf dem eigenen Rechner (D#29).
- **Port**: Schnittstelle von Execute zur Außenwelt: `Tools` (Werkzeuge), `FillModel` (Modell beim Fill), `AskHandler` (Mensch bei Ask), `Clock` (Zeitlimit), `Recorder` (Ereignislog). Execute und Replay unterscheiden sich nur in den Ports.
- **Engine**: Der gemeinsame Kern von Execute und Replay, eine Deutung der Algebra über die Ports.
- **LocalTools**: Die echten Werkzeuge unter Linux: Pfadprüfung zur Laufzeit, Datei-Operationen, Shell mit Timeout, gehärtetes git.
- **Submission**: Die Antwort des Modells, so wie submit_term sie liefert: `{"term": …}` als Text.
- **StepId**: Nummer eines Schritts im Log: auf oberster Ebene wie im Explain, im Agentenschritt `Agentenschritt.Versuch.Schritt` (etwa `4.2.1`).
- **Reply / touched**: Ergebnis eines Werkzeugaufrufs; `touched` nennt die aufgelösten Pfade, an denen ein Syscall stattfand. Leer heißt: vor jedem Syscall abgelehnt.
- **Record-Log**: Das versionierte Ereignislog eines Laufs (JSON Lines, Feld `v`); erstes Ereignis ist der Start mit termHash.
- **Fortsetzen** (`Resume`, D#114): Ein Lauf, der mit dem Ausgang `ask` endete, läuft mit der Antwort weiter (`ase run --record R --answer TEXT`). Bis zur offenen Frage kommen alle Antworten aus der Aufzeichnung, kein Schritt läuft noch einmal; danach arbeiten die echten Werkzeuge.
- **Groves-Regel** (O#71, `knowledge/o71/theorie.md` Satz U): Zahlungsregel der Form „ein Betrag, der nicht von der eigenen Meldung abhängt, minus der Überschuss der anderen in der gewählten Zuteilung“. Die Zahlung nach Verdrängung ist die Groves-Regel mit dem größten Betrag, bei dem noch jeder freiwillig teilnimmt.
- **Räumperiode** (O#71, Satz P): Abstand zwischen zwei Räumungen der Börse. Länger heißt mehr Aufträge je Sitzung (Fixanteil gespart) und mehr Warten.
- **Stand-Datei** (`Stand`, D#114): `R.stand.json` neben dem Record-Log eines Laufs, der an einer Frage endete: termHash, Schritt, Frage, Tree-Hash des Arbeitsverzeichnisses und Zeit. Eine Antwort wird nur angenommen, wenn alles noch stimmt.
- **Lauf-Log** (`RunLog`): Die Darstellung des Record-Logs für Menschen, im Format des README.
- **ToolCheck**: Die reine Prüfung eines Werkzeugaufrufs gegen seine Hülle (Operation, Pfade, Allowlist, Policy). LocalTools ruft sie vor jedem Syscall, Replay vor jedem abgespielten Aufruf (D#32).
- **Aufruf eines Agentenschritts**: Jede Ausführung eines Hole-Knotens, auch jede in einem weiteren Durchlauf von RepeatUntil; jeder Aufruf hat sein eigenes Budget (D#34).
- **Mutationsprobe**: Einen behobenen Fehler absichtlich wieder einbauen und prüfen, ob ein Gesetz ihn findet. Belegt, dass ein Gesetz prüft, was sein Name behauptet.
- **Ausschnitt** (`Excerpt`): Gekürzte Ausgabe für das Modell: erste und letzte Zeilen, Gesamtzahl, Hinweis.
- **Golden-Test**: Ein Test, der eine Ausgabe Zeichen für Zeichen mit einer festgehaltenen vergleicht (Explain für red-test).
- **CAS** (Compare-and-Swap): `EditFile` ersetzt nur, wenn `expectedOld` genau einmal vorkommt.
- **Modelladapter** (`Anthropic`): Plan (`PlanModel`) und Fill (`FillModel`) über die Messages API, ein Aufruf pro Anfrage, ein Werkzeug submit_term (D#44).
- **Fehlversuch**: Eine Antwort des Modells ohne brauchbaren Term (kein submit_term, abgeschnitten, abgelehnt); zählt gegen die Versuche. Gegenstück: **ModelUnavailable**, ein Fehler des Adapters, der den Lauf beendet (D#44).
- **Effort**: Wie gründlich das Modell denkt (low bis max); steht in der Runner-Konfiguration und in jeder M#-Zeile.
- **Plan-Datei**: Was `ase plan` ablegt und `ase run` liest: Term mit origin, Hülle, Parameter, configSha, Kosten des Plans. Kein CheckedTerm; `ase run` prüft neu (D#45).
- **configSha**: SHA-256 der Runner-Konfigurationsdatei; Plan und Lauf müssen dieselbe haben (D#40, D#45).
- **Runner-Konfiguration**: JSON-Datei mit Modell, Limits, Verschachtelungsgrenze, Plan-Runden, explainDenials und Skripten (D#46).
- **Serie**: n Live-Läufe einer Eval mit `evals/series.sh`, je in frischer Fixture-Kopie; Grundlage einer M#-Zeile.
- **Anbieter** (`provider`): Wer beim Plan und Fill antwortet: `anthropic` (Messages API), `ollama` (lokales Modell, D#47), `agy` (Modelle über die Antigravity-CLI, D#54) oder `claudecode` (Claude über `claude --print` mit dem Abo, D#58).
- **Entwicklungslauf**: Ein Lauf mit einem lokalen Modell, um die Kette ohne Kosten zu üben; als Serie ein eigener M#-Eintrag mit Anbieter und Modell.
- **Lösungsbeispiel**: Eine vollständig gelöste Beispielaufgabe (Plan und Fill) im System-Prompt des lokalen Modells; bewusst eine andere Aufgabe als die Evals (D#49).
- **think** (Denken vor dem Schema): Ein lokales Modell überlegt erst frei und schreibt danach den Term im Schema; nur die Antwort wird ausgewertet (D#48). Fehlt der Wert, gilt der Standard des Modells; false schaltet das Denken hybrider Modelle ab (D#50).
- **Runde** (Mehrrunden-Fill): Ein Fill ohne Done, der Schritte ausgeführt hat, führt zu einer weiteren Runde desselben Agentenschritts, die deren Ergebnisse sieht; höchstens `maxRoundsPerHole`, alle Runden teilen das Schrittbudget des Agentenschritts (D#55).

- **BestOfN**: Ein Plan wird n-mal erzeugt; er gilt nur, wenn mehr als die Hälfte der n **Kandidaten** dieselbe Form hat (**Mehrheit**, D#65). Sonst entscheidet der Mensch, `ase plan` endet mit Exit 2 (D#63). Standard aus.
- **Kandidat**: Einer der n Pläne einer BestOfN-Runde. Ein Kandidat, der Tor 1 nicht besteht, zählt mit und stimmt mit keinem überein (D#63).
- **Plan-Kennzahlen** (`plan-summary.json`): Was `ase plan --summary` in jedem Ausgang ablegt, auch ohne geprüften Plan: Ausgang, Aufrufe, Kandidaten, Ablehnungen, Tokens, Fingerprint (D#64).
- **Harness** (`evals/harness.sh`): Eine Serie je Eval über alle sechs Aufgaben, mit derselben Konfiguration und demselben Commit; sammelt die M#-Zeilen (D#64).
- **Code-Hinweis**: Die Zeile „Hinweis: darf Code ändern, der im Lauf ausgeführt wird (…)“ im Explain eines Agentenschritts, der unter seinem pathPrefix Code ändern darf, den der Term danach ausführt. series.sh zählt sie je Plan (D#12, D#62).
- **Rekursives ListDir**: ListDir liefert das ganze Verzeichnis samt Unterverzeichnissen, Ebene für Ebene, höchstens 2000 Einträge; Symlinks und .git werden gezeigt, aber nicht betreten (D#61).

- **Form** (`BestOfN.shape`): Ein Term, reduziert auf Kontrollfluss, Operationsarten, Programmnamen, Prädikatarten und die erlaubten Operationen seiner Agentenschritte; gröber als der Fingerprint. Darüber stimmt BestOfN ab (D#65).
- **Reguläre Baumgrammatik**: Grammatik über Bäumen mit festen Knotenarten, ohne Bedingungen zwischen entfernten Knoten. So ist die Term-Sprache gebaut; alles Kontextabhängige (Pfade, Budgets, Attenuation) prüft DryRun.
- **Totale Sprache**: Jedes Programm endet; die Term-Sprache erreicht das ohne Variablen und Rekursion und mit begrenztem RepeatUntil (D#5, D#14). Bewusst nicht Turing-vollständig.
- **Getyptes Loch** (typed hole): Begriff aus Agda und Haskell für eine offene Stelle im Programm, die später gefüllt wird; Vorbild des Agentenschritts.
- **Gestuftes Programm**: Ein Programm in Stufen; hier Stufe eins der freigegebene Plan, Stufe zwei die Teilterme der Agentenschritte, je mit eigener Prüfung (Tor 1, Tor 2).
- **scopePrefix**: Optionales Feld der Hülle: unter welchem Pfad ein Agentenschritt Ergebnisse früherer Schritte sieht, wenn das weiter sein soll als sein pathPrefix (D#69).
- **programs**: Feld der Runner-Konfiguration für weitere Programme, je mit Argument-Policy und `runsCode`, den Pfaden, deren Code es ausführt (D#68).
- **Fassung**: Ein Flow oder eine Aufgabe in einem bestimmten Textstand, erkannt am SHA-256 des Texts (`sourceSha`). `ase stats` fasst Läufe derselben Fassung zusammen (D#74).
- **Nutzung** (`Usage`): Was ein Aufruf eines Agentenschritts tatsächlich getan hat, aus dem Record-Log: Operationen, Programme, Pfade, Schritte, Formen und Inhalte seiner Teilterme. `ase stats` stellt sie der Hülle gegenüber (D#74).
- **Einengen** (`ase tighten`): Aus vergangenen Läufen eine engere Hülle je Agentenschritt vorschlagen und als neuen Flow schreiben; jedes Feld wird nur enger, die Sicht bleibt (D#75).
- **Kandidat für feste Schritte**: Ein Agentenschritt, der in jedem ausgewerteten Aufruf denselben Teilterm geliefert hat; ob er fest werden kann, entscheidet der Mensch (D#74).
- **Messbasis**: Die Serien, gegen die eine Änderung an Algebra, Hüllen oder Werkzeugbeschreibungen gemessen wird; seit D#67 M#6 bis M#11 über Claude Code.
- **Serie**: n Läufe derselben Eval oder desselben Flows unter denselben Bedingungen, als Datensatz in measurements/M<n>.json (D#77).
- **Serienschlüssel** (`Series.Key`): Was gleich sein muss, damit zwei Serien vergleichbar sind: Fassung, Hülle, Fixture als Tree-Hash, Prüfskript, Anbieter, Modell, Effort (D#77).
- **Tree-Hash**: SHA-256 über die sortierten relativen Pfade eines Verzeichnisses und den SHA-256 jeder Datei darin, ohne `.git/`; erkennt ein Fixture am Inhalt (D#77).
- **Zählt / zählt nicht** (`Standing`): Ob eine Serie die Regeln aus playbook/evals.md erfüllt; wenn nicht, mit Gründen (D#77).
- **Rauschen** (`Noise`): Urteil eines Vergleichs, wenn sich die Intervalle oder Spannen zweier Serien überlappen; der Unterschied ist mit diesem n nicht belegt (D#77).
- **Ausgangsstand** (`workspaceSha`): Tree-Hash des Arbeitsverzeichnisses vor einem Lauf, in summary.json. `ase tighten` engt einen Pfad nur ein, wenn die Läufe mindestens zwei verschiedene zeigen (D#78).
- **Wirkung** (`effect`): Was ein Befehl außerhalb des Arbeitsverzeichnisses bewirkt: umkehrbar (Standard), nicht umkehrbar oder kostet Geld; je Eintrag unter `programs`. Eine Wirkung ist **bewacht**, wenn auf jedem Weg davor ein Ask liegt; eine unbewachte lässt einen Lauf ohne Menschen nicht starten, außer der Befehl steht unter `unattended` (D#103).
- **Herkunft eines Laufs** (`Provenance`): In summary.json `promptSha` (System-Prompt der Konfiguration), `aseCommit` (Fassung von ase, `-dirty` bei abweichenden Quellen, gesetzt von `bin/ase`) und `approval` (`terminal` oder `--approve`). `ase stats` nennt sie je Gruppe und sagt, wenn sie gemischt ist (D#102).
- **Datensatz einer Serie** (`Series.Record`): Schlüssel, Bedingungen, Stand und die Kennzahlen jedes Laufs als JSON, gebaut von `ase series end`, übernommen nach measurements/M<n>.json; die M#-Zeile wird daraus gerendert (D#77, D#79).
- **Verlangtes n** (`series.json`): Wie viele Läufe eine Eval für eine Serie verlangt, die zählt; ohne die Datei 10 (D#77).
- **Pflicht-Flag** (`required`, je Programm): Flag mit Wert, das jeder Aufruf eines Programms genau einmal tragen muss, auch eine Abnahme; geprüft an Tor 1 und 2, auch in Plänen des Modells (D#87).
- **Implizites Flag** (`implicits` im Flow): Wert eines Pflicht-Flags, den der Flow einmal nennt und die Elaboration in jeden passenden Aufruf einsetzt, auch in Fills. Im Eingabeterm ausdrücklich gesetzt lässt die Elaboration ihn nicht durch (D#87).
- **Elaboration** (`Implicits.elaborate`): Die Funktion, die implizite Flags vor jedem DryRun einsetzt, immer, ohne Flow mit leerer Tabelle; `Implicits.strip` ist ihre Umkehrung für die Anzeige. Der Hash geht über ihr Ergebnis. Begriff aus der Typtheorie für das Ausfüllen dessen, was der Quelltext offen lässt, wie der Scala-Compiler implizite Parameter einsetzt (D#87).
- **Sandbox** (`bwrap`): Eigene Namespaces für jeden Prozess eines Shell-Aufrufs; er sieht Systemverzeichnisse nur lesbar, das Arbeitsverzeichnis schreibbar, ein leeres HOME, ein eigenes /tmp und kein Netz, und seine Hintergrundprozesse enden mit ihm. Eigenschaft des Interpreters, nicht der Hülle; `"sandbox": false` schaltet sie bewusst ab (D#88).
- **Zusatz** (`sandbox.programs`): Was ein Programm über den Standard der Sandbox hinaus bekommt: Netz und Einhängungen außerhalb des Arbeitsverzeichnisses, je nur lesbar oder schreibbar. Skripte bekommen keinen; Programme, die Workspace-Code ausführen, Einhängungen, aber kein Netz (D#88).
- **Gesperrte Verzeichnisse** (Modellaufruf): Das Arbeitsverzeichnis des Laufs, das aktuelle Verzeichnis und das Repository der Konfigurationsdatei. Das Programm eines CLI-Modells darf nicht darunter liegen, und ihr PATH-Eintrag zählt für den Modellprozess nicht; `/` und Verzeichnisse, die HOME enthalten, sind nie gesperrt (D#93).
- **Durchgereichte Umgebung** (`PassEnv`): Die Variablen, die ein Modellprozess von ase bekommt, dazu ein bereinigter PATH. Alles andere, auch Schlüssel anderer Dienste, sieht er nicht (D#93).
- **Vorprüfung der Skripte** (`scriptCheck`): Vor der Freigabe prüft `ase run`, ob jedes Skript `./…`, das der Term statisch aufruft, im Arbeitsverzeichnis liegt und ausführbar ist; `ase plan` mit `--workspace` ebenso. `reject` (Standard) startet dann nichts, `warn` zeigt den Befund und läuft (D#94).
- **Einhängung** (mount): Ein Pfad von außen, den die Sandbox einem Prozess sichtbar macht; alles andere gibt es für ihn nicht. Absolut, unter `~` oder relativ zum Arbeitsverzeichnis; nie das Arbeitsverzeichnis selbst oder etwas, das es enthält (D#88).
- **Skript mit Pfaden** (`scripts`, `positional: Paths`): Ein Skript, dessen Eintrag in der Konfiguration Pfade erlaubt; jedes Argument wird geprüft wie bei ReadFile, Flags nie. Es berührt trotzdem das ganze Arbeitsverzeichnis (`Parsed.touchedBy`), läuft also nur unter pathPrefix "." (D#100).
- **Werkzeugskript** (`programs[].args` mit Pfad an erster Stelle): Ein Skript im Arbeitsverzeichnis, auf das eine Argument-Policy ein Programm festlegt, etwa `python3 ase/kette.py zeige`. Es ist Workspace-Code (`runsCode`), und ein Aufruf berührt wie ein Skript das ganze Arbeitsverzeichnis (`ArgPolicy.script`, D#101).
- **Stehende Erlaubnis** (D#107): Was eine Session ohne neue Rückfrage tun darf, weil der Nutzer es einmal für eine Art von Änderung erlaubt hat; heute nur der Merge von Doku und Werkzeuge nach `main`.
- **Abbruch** (`Abort(reason)`): Knoten, der den ganzen Lauf als abgebrochen beendet (Ausgang aborted, Exit 3); nur in Flows, nie vom Modell. Gegenstück zu `Done`, das Erfolg heißt (D#111).
- **Stufenfolge** (Folge, `*.folge.json`): Flows, die nacheinander laufen, jede Stufe mit eigener Hülle, Konfiguration und Tabelle geprüft und ausgeführt; eine Freigabe über den **Folge-Hash** (Name und termHash jeder Stufe in Reihenfolge); die nächste Stufe läuft nur nach done (D#112). **Summe der Folge**: summary.json einer Folge mit Summen über die gelaufenen Stufen und dem Feld `folge`; `ase stats` zählt stattdessen die Stufen.
- **Tokens nach Art** (`TokenParts`, D#113): Eingabe, Ausgabe, Cache-Schreiben, Cache-Lesen eines Modellaufrufs, neben der Summe `tokens`; im Record-Log ab Version 5 als `parts`, in `summary.json` als `fillTokens`. Fehlt, wenn der Anbieter nur eine Summe meldet.
- **Los** (Konzept, O#71, nicht gebaut): Eine Art Agentenschritt, die ausgeschrieben wird; entspricht einer Position (`item`) der Ausschreibung in `schneist/auction`, der Bedarf ist die Zahl solcher Schritte.
- **Bieter** (Konzept, O#71, nicht gebaut): Ein Agent, der Lose füllen kann: eine Modellkonfiguration (Anbieter, Modell, Effort, Prompt-Fassung). Sein Gebot ist eine Preisfunktion in LESS, gerechnet aus Messungen, nie eine Selbstauskunft des Modells.
- **Zuschlag** (Konzept, O#71, nicht gebaut): Das Ergebnis der Auktion (`award.json` in auction): welcher Bieter wie viele Schritte welchen Loses füllt und zu welcher Zahlung. Steht vor der Freigabe fest und wäre am Hash gebunden.
- **Auftrag** (Konzept, O#71): ein Lauf eines Flows aus Sicht des Käufers, mit Frist und Mindestquote (in der Auktion `requirements`); der Zeitwert ist kein Teil davon, er wird am Zuschlag abgelesen. **Belegung**: welcher Bieter welches Los (welche Stufe) füllt. **Gezählter Wert**: der schlechtere Wert aus Behauptung im Gebot und Messung des Auktionators; auf ihm werden die Anforderungen geprüft (auction, `solve … MEASURED`). **Verdrängungszahlung**: was ein Auftrag einem anderen zahlt, weil dieser durch ihn teurer oder zu spät bedient wird (Rechnung, Versuch 7). **Bis zur Abnahme** (Versuche 11 und 12): Eine Stufe wird bezahlt, wenn sie abgenommen ist; ihr Bieter wiederholt auf eigene Kosten und bietet Kosten je Versuch durch Quote. Die Frist zählt die Dauer bis zur Abnahme (`repeat` in der Auktion), eine Mindestquote entfällt. **Zusammengelegte Messung** (Versuch 10): die Läufe einer ausgeführten Runde zusammen mit den Läufen hinter dem Gebot, jeder Versuch einmal gezählt; gegen sie wird die Behauptung nachgezählt. **Wartekosten** (Versuch 9): Verzugskosten je Sekunde, die nicht gesetzt sind, sondern aus einem Nachfolger folgen, der nach Zeit bezahlt wird und auf das Ergebnis wartet (Zahl der Maschinen mal ihr Preis); in der Auktion `overCost` an der Summen-Anforderung für die Dauer. **Zahlung nach Ersparnis** (Konzept, O#71, Versuch 14): der Bieter bekommt sein Gebot plus das, was die Runde ohne ihn mehr kostete (Zahlungen und Warten; Vickrey-Zahlung). Nur gerechnet, niemand wird so bezahlt; bei zwei Bietern misst sie den fehlenden Wettbewerb. **Eigennütziges Gebot** (Konzept, O#71, Versuch 16): ein Gebot über den Kosten, so gewählt, dass die Marge des Bieters bei den bekannten Geboten der anderen am größten ist; Gegenstück zum Gebot zu Kosten der Versuche 1 bis 15. **Listenpreis mit Warteschlange** (Konzept, O#71, Versuch 17): Vergleichsmechanismus; jeder Bieter verlangt einen festen Preis, die Aufträge kommen nacheinander und nehmen je für sich das Günstigste aus dem, was vom knappen Bieter übrig ist. **Eigene Agentenschleife** (Versuch 20): das Modell arbeitet mit der Schleife und den Werkzeugen seiner eigenen CLI im Arbeitsverzeichnis, ohne ase und ohne Schnitt in Stufen (`agents/eigen.sh` in auction); Gegenstück zum **Stufenfluss**, bei dem ase jede Stufe als eigenen Agentenschritt vergibt und prüft. **Schnittkosten** (Versuch 22): der Anteil Arbeit, den ein Schnitt in Stufen zusätzlich kostet, vor allem weil jede Stufe ihren Kontext neu aufbaut; angenommen, nicht gemessen. **Mindestpreis** (Versuch 23): Aufschlag auf die Kosten des knappen Bieters, der im Zuschlag zählt, aber nicht in den Gesamtkosten; der Preis für den Platz, den ein Auftrag späteren Ankünften nimmt. **Auswahl** (Versuch 24): der Käufer gibt jeden Auftrag als Ganzes an das für ihn billigste Modell des Anbieters, ohne Harness; Gegenstück zu „alles an das große Modell“. **Eigenes Modell** (Versuch 24): ein vom Käufer selbst betriebenes Modell als Bieter, bepreist als Maschine (Stundensatz, Auslastung), nicht je Token.
- **Verzögerungszahlung** (Konzept, O#71, `knowledge/o71/theorie.md`): Zahlung eines Auftrags in Höhe der Wartekosten, die er den nach ihm bedienten Aufträgen zufügt (seine Dauer mal deren Wartekosten je Zeit); macht die wahre Meldung der eigenen Wartekosten zur besten Antwort. In den Versuchen nicht benutzt, dort wird das Gebot gezahlt.
- **Abrechnung nach dem Lauf** (Konzept, O#71, Versuch 27): Die Verzögerungszahlung wird mit der gehaltenen statt der gemeldeten Dauer gerechnet. **Hellseher**: Vergleichsmaß, das nach den tatsächlichen Dauern ordnet; nicht erreichbar.
- **Kernarbeit**, **Folgearbeit** (O#71, `knowledge/o71/frage.md`): die eine Arbeit für eine Zeitschrift über den Mechanismus und seine Theorie (Bausteine K1 bis K8); die Arbeiten außerhalb von Zeitschriften, die ihn als Werkzeug benutzen (F1 bis F6).
- **Börse** (Konzept, O#71): Betreiber, bei dem beide Seiten bieten, Anbieter Kapazität in LESS und Auftraggeber auf Workflows; eine Zuteilung räumt beide Seiten. Gebaut auf dem Zweig `boerse` in auction (nicht auf `main`): Gebot des Auftraggebers, Räumung, Abrechnung, Plätze.
- **Räumung** (O#71, auction `exchange.py`): die eine Zuteilung der Börse über beide Seiten. Sie legt fest, welche Aufträge erledigt werden, welcher Anbieter welche Stufe bekommt und, wo ein Anbieter Plätze nennt, in welcher Reihenfolge; Ziel ist der größte Überschuss (Wert der Aufträge minus Zahlungen an die Anbieter minus Wartekosten).
- **Platz** (O#71, `places` an einer Kapazität im Gebot): Auf einem Platz läuft eine Stufe zur Zeit; ein Auftrag wartet, bis der Platz frei ist. Gegenstück zur Kapazität als Stückzahl, bei der niemand auf jemanden wartet. Ein Platz kann zu Beginn einer Runde noch **belegt** sein (`busyUntil`): Er läuft noch mit Arbeit aus einer früheren Räumung.
- **Räumen in Folge** (O#71, Versuch 34): Die Börse räumt nicht einmal, sondern in festen Abständen; jede Räumung nimmt die Aufträge, die seit der letzten kamen, und die Plätze so, wie die früheren sie belegt haben.
- **Zahlung nach Verdrängung** (O#71, Regel `pivot` in `settle.py`): Ein Auftraggeber zahlt, was seine Anwesenheit die anderen kostet; Anbieter erhalten ihr Gebot. Wahre Angaben lohnen für Auftraggeber; mit Mengenrabatt deckt die Summe die Zahlungen an die Anbieter nicht immer.
- **Anteilige Deckung** (O#71, Regel `pivot-covered`): Zahlung nach Verdrängung, und wo sie die Anbieter nicht deckt, der Fehlbetrag obenauf, verteilt im Verhältnis dessen, was die Zahlung nach Verdrängung jedem Auftraggeber lässt.
- **Prioritätsmenü** (Konzept, O#71, Versuch 26, `knowledge/o71/theorie.md`): ausgehängte Klassen mit festem Preis je Klasse; bedient wird nach Klasse, innerhalb einer Klasse in zufälliger Reihenfolge. Der Gegner der Auktion, den Anbieter heute verkaufen.
- **Abrechnung zu Listenpreisen** (O#71, Versuch 45, Regel `list-price` in auction `agents/melden_gross.py`; nicht in `settle.py`): Ein Auftraggeber zahlt für erledigte Aufträge die Listenpreise der Anbieter seiner Stufen, was er auch gemeldet hat. Eine höhere Meldung kostet nichts; das ist der Koordinator, der nach den Werten fragt, ohne die Antwort zu bepreisen. Nicht zu verwechseln mit „Pivot zu Listenpreisen“ (Versuch 43), das nach Verdrängung abrechnet und nur die Räumung ohne Rabatt rechnet. **Decke**: öffentliche Obergrenze für gemeldete Zahlen unter dieser Regel (Wert 10 000, Wartekosten je Zeiteinheit 300, Verspätung 4 000); eine Meldung darüber zählt als die Decke.
- **Geld von außen** (O#71, Versuch 48, `knowledge/o71/gegenpruefung-jaamas-steuer.md`): was jemand außerhalb der Börse zahlt, damit die Pivot-Regel in Runden mit Fehlbetrag die Anbieter decken kann (eine Steuer, die Gemeinkosten eines Betriebs, der Betreiber); gemessen als Summe der Fehlbeträge der Runden. **Schwelle**: Überschuss, den Pivot zu Listenpreisen (Versuch 43) gegenüber dem Optimum verliert, je Einheit Geld von außen; kostet es weniger, eine Einheit aufzubringen, bringt Pivot mit Geld von außen mehr. In der Anwendung von Versuch 32 liegt sie bei 0,32 bis 1,73.
- **Literaturmarke** (L#38, `tools/quellen-probe.py`): Kürzel hinter einer Literaturangabe, das sagt, wie tief die Quelle gelesen wurde, nicht von wem. FT Volltext ganz oder in Teilen, ABS nur Zusammenfassung, META nur bibliografische Daten, SNIP nur ein Suchauszug, SEK Inhalt nur aus zweiter Hand, MEM aus dem Gedächtnis (im Text nicht zulässig).
- **Quellenprobe** (L#38): Lauf von `tools/quellen-probe.py` über einen Text; rot, solange eine Angabe keine Literaturmarke trägt.
- **Zahlenprobe** (L#39): Lauf von `tools/zahlenprobe.py`; sucht jede Zahl eines Texts als ganze Zahl in genannten, schmalen Quellen (README, Ergebnistabellen). Sagt, dass es die Zahl gibt, nicht, dass sie an der richtigen Stelle steht.
- **Kern** (Konzept, O#71, Versuch 25): Aufteilungen des Gewinns, bei denen keine Gruppe aus Käufer und Bietern ohne die übrigen besser fährt. **Ruhepunkt**: Gebote, bei denen kein Bieter durch seine beste Antwort mehr gewinnt (Gleichgewicht in reinen Preisen).
- **Feste Fassung** (`bin/ase checkout <commit>`): Ein Klon von ase, der losgelöst auf genau dem Commit steht, den ein Projekt für seinen Stand nennt (in ducktest `ase/ase-fassung.txt`); gewechselt wird nur unter der Sperre (D#106).
- **Lehre** (`L#`): Was eine Sitzung aus einer Abweichung vom Erwarteten mitnimmt, mit Beleg, Ursache und genau einer Folge; Einträge in `findings.md`, Abschnitt Lehren, abgeleitet mit dem Skill `lehren` (D#108).
- **Muster des ersten Positionsarguments** (`programs[].firstPositional`): Regel `{"type": "Pattern", "regex": …}` bei `positional: PatternThenPaths`, auf die das erste Nicht-Flag-Argument ganz passen muss, etwa die Quelle von `aws s3 sync`; ohne sie ist es ungeprüft wie das Suchmuster von grep (D#105).
- **Kurze Runde** (O#71, Versuch 53): Runde, in der die Zahlungen nach Verdrängung (Pivot-Regel) die Anbieter nicht decken (`pivotBalance < 0`); nur dort fügen Gebühr und anteilige Deckung etwas zur Pivot-Zahlung hinzu, und nur dort kann eine Meldung unter ihnen gewinnen.
- **Raster** (O#71, auction `agents/fehlbetrag_runden.py raster`): für jeden Käufer einer kurzen Runde eine feste Liste von Meldungen (alle Werte oder der Wert eines Auftrags auf 10 bis 90 %), jede allein geprüft, die anderen bei ihren Aufträgen. Nennt die Käufer, für die eine Meldung gewinnt; eine Untergrenze, kein Beweis, dass sonst keine gewinnt (L#44).
- **Kürzung** (O#71, Versuch 53, `fehlbetrag_runden.py schnitte`, englisch „cut“): alle Werte eines Käufers auf p % der wahren, die anderen bei ihren Aufträgen. Die Rechnung je Stufe zeigt, was eine Regel einem Käufer bringt, der die anderen nicht kennt, bevor ein Modell antwortet.
- **Gegenrechnung** (O#71, Versuch 53, `fehlbetrag_serie.py kreuz`, englisch „settled under the other rule“): die Antworten, die ein Modell unter einer Regel gab, nach der anderen Regel abgerechnet. Trennt „die Regel belohnt die Meldung nicht“ von „das Modell macht die Meldung nicht“.
- **Vorlage-Block** (L#50, `tools/vorlage-probe.py`): `[Einheit: …; Nenner: …; Art: …; Vergleich: …]` am Ende jeder Aussage einer Vorlage an den unabhängigen Leser.
- **Zweite Formulierung** (O#71, Versuch 54, `melden.WORDINGS["zweite"]` in auction): der letzte Teilsatz der gedeckten Regel und der Gebühr in anderen Worten, dieselbe Zahlung. Der Teilsatz der gedeckten Regel wiederholt „stated worth“ nicht, der der Gebühr trägt die Worte und sagt, dass sie nicht zählen. „Erste Formulierung“ ist `RULE_TEXT` (Versuch 53).
- **Probe im Wechsel** (O#71, Versuch 55, `agents/wechsel*.py|sh` in auction): beide Formulierungen der gedeckten Regel in denselben Minuten gefragt (jeder Fall in beiden, an derselben Stelle zweier Listen, die nebeneinander laufen), um Teilsatz und Serie zu trennen; die Lesart des Ergebnisses steht vor der Serie im README.
- **Verbundvorteil** (O#71, Versuch 56, `agents/verbund*.py|sh` in auction): Zwei Stufen eines Auftrags (Reparatur, Bericht) kosten in einer Sitzung weniger als in zwei getrennten (economy of scope). Gemessen als Paar: Arm `zusammen` (eine Sitzung, beide Stufen) gegen Arm `getrennt` (zwei frische Sitzungen, die zweite im Arbeitsverzeichnis der ersten), zur selben Zeit gestartet. Abzugrenzen vom Größenvorteil (Versuch 31: mehrere Aufträge derselben Art in einer Sitzung). Ergebnis (11.12.): In einer Sitzung billiger, zum berechneten Preis in 76 von 77 Paaren; der größere Teil des Unterschieds ist aber der feste Teil einer Sitzung, den zwei beliebige Aufträge teilen würden, ein Verbundvorteil darüber hinaus ist nicht gezeigt (dafür fehlt ein Kontrollarm). Versuch 57 (11.12., `agents/verbund57.py`) trennt mit einer Kontrollsitzung: `zusammen` kostet in 10 von 10 Läufen je Modell weniger als die Kontrollsitzung, um 13.9 %, 17.6 % und 18.4 %. Im Entwurf heißt das, was zwei beliebige Läufe in einer Sitzung teilen, nach der Zählung der Läufe Größenvorteil, und was ein Bericht darüber hinaus mit der Reparatur desselben Projekts teilt, Verbundvorteil im engen Sinn (Kostenkomplementarität zwischen den Stufen); gemessen ist das eben reparierte Projekt, nicht der Auftrag.
- **Kontrollsitzung** (O#71, Versuch 57, Arm `fremd`): Eine Sitzung, die eine Aufgabe repariert und zu einer anderen Aufgabe berichtet, die schon repariert in einem Unterverzeichnis liegt. Sie teilt mit der Sitzung auf einem Auftrag (`zusammen`) die Sitzung, aber nicht das Projekt des Berichts; `fremd` weniger `zusammen` ist, was der Bericht von der Reparatur desselben Projekts hat. Was die Anwesenheit eines zweiten Projekts kostet, misst Versuch 58 mit dem Arm `daneben`.
- **Arm `daneben`** (O#71, Versuch 58): Eine Sitzung, die eine Aufgabe repariert und zu ihr berichtet, während ein zweites, schon repariertes Projekt in einem Unterverzeichnis liegt wie in der Kontrollsitzung. `daneben` und `fremd` unterscheiden sich darin, welchem Projekt der Bericht gilt; `daneben` und `zusammen` darin, dass das zweite Projekt daliegt (Verzeichnis, ein Satz im Ziel, ein weiterer freigegebener Aufruf). Ergebnis (12.12.): `fremd` in 9 von 9 Läufen teurer als `daneben`; `daneben` in 5 von 9 teurer als `zusammen`, in 4 billiger (nicht gezeigt).
- **Warteschlange nach Wert, beste gezogene Reihenfolge** (O#71, Versuch 59, `agents/preisfindung.py` in auction): Die Warteschlange von Versuch 40 (jeder Auftrag für sich, zu Listenpreisen), bedient nicht in der Reihenfolge der Ankunft, sondern nach einer Faustregel (zuerst „Wert, höchster zuerst“, vorher festgelegt; zehn weitere danach probiert) oder in der besten der 200 gezogenen Reihenfolgen einer Runde (im Nachhinein gewählt, eine untere Schranke für die beste Reihenfolge, keine Regel). Zerlegt den Gewinn des Tauschs über die Schlange in das, was die Reihenfolge der Bedienung trägt, und den Rest. „Preisfindung“ (price discovery; Nutzer 12.12.: „mit Quelle ja“) steht seit dem 12.12. im Artikel, in Abschnitt 2 belegt: Die Börse entdeckt keinen Preis (sie fragt einmal, verschlossen, und gibt Zuteilung und Zahlungen); gemeinsam mit Preisfindung ist, wozu beide da sind, nämlich das Wissen der einzelnen Teilnehmer in die Zuteilung zu bringen. Gerechnet ist die Zuteilung bei wahren Meldungen über Wert und Wartekosten.
- **Abgelehnter Aufruf** (O#71, L#60, `agents/abgelehnt.py` in auction): Ein Werkzeugaufruf, den das Gerüst einer Sitzung nicht freigegeben hat (Feld `permission_denials` im Ergebnis der CLI). Kostet einen Zug und kann eine Prüfung aus einem Grund scheitern lassen, der beim Gerüst liegt, nicht beim Modell; vor einer Serie über die Probe zu zählen.
- **Limit-Fenster** (L#51, `tools/limit-fenster.py`): die letzten 5 Stunden, über die das Konto die Aufrufe der Serien und die Sitzung selbst gegen sein Limit zählt.
- **Kostenwächter** (`agents/kostenwaechter.py` in auction, seit Versuch 50 im Scratchpad, seit Versuch 54 im Repository): summiert die Kosten einer laufenden Serie und beendet ihre Läufe an der genannten Grenze oder beim ersten Aufruf, den das Limit des Kontos abweist.

## 8. Warum

Ein Eintrag pro Entwurfsentscheidung. Geschrieben für Leser, die Workflow-Engines kennen, aber keine Sprachmodelle.

### Warum Terme statt roher Werkzeugaufrufe

Ein Sprachmodell ist innen nicht lesbar. Seine Zwischenzustände sind Vektoren, in denen tausende Konzepte übereinandergelegt sind (Superposition), und die Interpretierbarkeitsforschung versucht mit erheblichem Aufwand, daraus nachträglich unabhängige, lesbare Merkmale herauszuschneiden. Was man am Rand des Modells sieht, sind Tokens, und bei einem gewöhnlichen Agenten sind diese Tokens einzelne Werkzeugaufrufe, die sofort ausgeführt werden. Es gibt kein Objekt, auf das man zeigen und sagen könnte: Das wird gleich passieren. Terme stellen dieses Objekt her. Das Modell schreibt ein Programm als Daten, und mehrere unabhängige Leser können es prüfen, erklären und schätzen, bevor irgendetwas läuft. Die Lesbarkeit, die das Modell innen nicht hat, wird am Rand zurückgeholt.

### Warum Agentenschritte

Ein Modell kann Fortsetzungen nicht vorab schreiben. Was nach dem Lesen einer Datei passieren soll, hängt vom Inhalt ab, und den kennt das Modell beim Planen nicht. Dazu kommt eine Eigenschaft der Erzeugung: Ein einmal ausgegebenes Token kann nicht zurückgenommen werden; der Text ist die einzige Schleife, die ein Modell hat. Ein vollständiger Plan vorab wäre also entweder trivial oder erfunden. Agentenschritte lösen das, indem sie das Unbekannte markieren statt es zu verstecken: Der Plan sagt, hier wird später entschieden, und die Hülle sagt, wie weit diese Entscheidung reichen darf. Der prüfbare Teil wird prüfbar, der dynamische Teil bekommt eine Grenze. Das ist etwas anderes als die übliche Schleife, in der das Modell nach jedem Schritt neu gefragt wird; dort gibt es keinen Plan, nur Schritte.

### Warum Hüllen als Capabilities (D#25)

Man kann eine Grenze auf zwei Arten durchsetzen: prüfen, ob eine Aktion erlaubt ist, oder dafür sorgen, dass die verbotene Aktion gar nicht formulierbar ist. Das zweite ist stärker, weil es keine Liste von Verboten gibt, die unvollständig sein könnte: Was nicht vorgesehen ist, kann nicht vorkommen. Mark Millers Object-Capability-Modell beschreibt das: Wer eine Fähigkeit nicht in der Hand hat, kann die Operation nicht einmal aufrufen, und Fähigkeiten lassen sich nur abgeschwächt weitergeben (Attenuation). Übertragen auf die Engine (D#25): Ein Fill kommt als JSON zur Laufzeit; der Compiler sieht ihn nie. Die Sperre liegt deshalb im Parser: `decoderFor(envelope)` kennt für einen Agentenschritt mit `allowedOps = {ReadFile, Shell}` schlicht keinen `EditFile`-Knoten, und was nicht decodiert wird, existiert nicht als Term. Beim Ausführen wird der Teilterm zusätzlich gegen `restrict(alg, envelope)` gefaltet, eine Algebra, die verbotene Operationen nicht weiterreicht. Nur für Programme, die in Scala geschrieben sind (etwa gegen einen Trait `ReadOnlyAlg`), ist es wirklich das Typsystem. DryRun bleibt die Verteidigung für alles, was die Struktur nicht ausdrückt (Pfade, Schrittzahlen, Argumente).

### Warum Interpreter nie zurückschreiben

Die Interpreter dieser Engine ähneln Attention-Köpfen in einem Transformer: Mehrere Leser schauen auf dasselbe Objekt und holen Verschiedenes heraus. Der Unterschied ist entscheidend. Attention-Köpfe schreiben ihr Ergebnis in den gemeinsamen Zustand zurück, und der nächste Kopf liest einen veränderten Zustand; deshalb ist ein einzelner Kopf nur im Zusammenhang mit allen anderen zu verstehen, und deshalb ist das Modell so schwer zu analysieren. Interpreter hier lesen den Term und lassen ihn unverändert. Dadurch ist jeder Interpreter einzeln testbar, ihr Produkt ist kommutativ, und was DryRun gesehen hat, ist genau das, was Execute ausführt. Sobald ein Interpreter den Term "optimieren" oder "normalisieren" dürfte, wäre diese Garantie weg. Transformationen gibt es trotzdem, aber als eigene Funktionen mit eigenem DryRun danach.

### Warum zwei DryRun-Tore

Das Modell entscheidet zweimal: einmal beim Plan, einmal bei jedem Agentenschritt. Beide Entscheidungen können falsch oder böswillig sein, also brauchen beide ein Tor. Das erste Tor prüft den Plan gegen die Wurzel-Hülle, das zweite jeden Fill-Teilterm gegen die Hülle seines Agentenschritts. Der Mensch gibt nur den Plan frei, und zwar mit der Hülle jedes Agentenschritts im Klartext vor Augen. Danach vertritt ihn die Hülle (D#6). Das ist die Stelle, an der die Engine ihren Nutzen zieht: Ein Mensch kann vorab beantworten, welcher Bereich erlaubt ist, aber nicht, welche einzelne Aktion. Die Frage wird von "darf diese Aktion?" zu "darf dieser Bereich?" verschoben, und die zweite Frage ist die, die ein Mensch einmal, vorab, in einer Datei beantworten kann.

### Warum ApprovedTerm ein Typ ist und kein Flag

"Parse, don't validate" (Alexis King): Statt einen Wert zu prüfen und ein Flag zu setzen, erzeugt die Prüfung einen neuen Typ, den nur sie erzeugen kann. `Execute` nimmt keinen `Term`, sondern einen `ApprovedTerm`, und `ApprovedTerm` hat keinen öffentlichen Konstruktor. Damit kann der Compiler beweisen, dass kein Codepfad existiert, der Execute ohne DryRun erreicht. Ein Flag könnte jemand versehentlich setzen; einen Typ nicht. Der Hash im ApprovedTerm bindet außerdem die Freigabe an genau diesen Term: Was Explain gezeigt hat, ist das, was läuft.

### Warum zwei Typen: geprüft und freigegeben (D#11)

Das Versprechen der Engine ruht auf zwei Säulen: Die Maschine hat geprüft, und ein Mensch hat zugestimmt. Ein einziger Typ, den DryRun erzeugt, beweist nur die erste. Die Frage „Freigeben?“ stünde dann im Runner, und ein Fehler dort oder eine Abkürzung für Tests würde nicht auffallen. Mit zwei Typen ist jede Säule ein eigener Schritt, den der Compiler erzwingt: `CheckedTerm` kann nur DryRun bauen, `ApprovedTerm` nur `approve`, und `approve` verlangt den Hash, den Explain gezeigt hat. Ändert sich der Term zwischen Anzeige und Freigabe, scheitert die Freigabe. Für Workflow-Engines ist das der Unterschied zwischen „Prozessdefinition validiert“ und „Prozessdefinition deployed“. D#6 hängt daran: Fills laufen ohne Rückfrage, weil ein Mensch die Hülle gesehen und bestätigt hat, und das muss beweisbar passiert sein.

### Warum Ask eine erlaubte Operation ist (D#8)

Ein Agentenschritt ist die Stelle, an der der Mensch nicht dabei sein muss. Darf er trotzdem fragen, holt er ihn zu einem Zeitpunkt zurück, den er beim Freigeben nicht vorhersehen konnte. Ganz verbieten geht aber auch nicht: Manche Agentenschritte merken erst beim Arbeiten, dass die Aufgabe nicht in die Hülle passt (Eval 5), und dann ist Fragen besser als Raten oder ein stiller Umweg. Die Lösung ist dieselbe wie für jede andere Fähigkeit: `Ask` steht in `allowedOps` oder nicht, Explain zeigt es an, und die Attenuation gilt auch hier. Standard ist aus.

### Warum der Scope gefiltert wird (D#9)

Ein Agentenschritt braucht Kontext, oft von weiter oben (der Changelog-Schritt braucht die Ausgabe von `git log`). Deshalb sieht er alle umschließenden Seqs. Die Hülle begrenzt aber bisher nur, was ein Agentenschritt tut, nicht, was er sieht. Ohne Filter hätte ein Agentenschritt mit `pathPrefix = docs/` den Inhalt einer Datei im Kontext, die ein früherer Schritt außerhalb von docs/ gelesen hat, und könnte ihn in eine Datei unter docs/ schreiben. Der Filter lässt nur Ergebnisse ohne Pfad (Shell-Aufrufe ohne Pfadargument, Exit-Codes, Zusammenfassungen früherer Agentenschritte) und solche, deren Pfade alle im eigenen pathPrefix liegen, durch. Welche Pfade ein Shell-Aufruf berührt, weiß die Engine aus der Argument-Policy (D#12); `grep -r token secrets/` gilt also als Ergebnis über `secrets/`. Zusammenfassungen früherer Agentenschritte sind Prosa des Modells und könnten Inhalte transportieren; dieser Kanal bleibt offen, weil sonst Diagnose- und Reparaturschritt nicht zusammenarbeiten können.

### Warum das Schema ausgerollt wird (D#10)

Mit `strict: true` garantiert die API, dass die Antwort zum Schema passt; das Modell kann kein ungültiges JSON mehr liefern, und Versuche werden nicht für Klammerfehler verbraucht. Strict unterstützt aber keine rekursiven Schemas. Also wird die Rekursion als endliche Leiter geschrieben: Ebene 5 darf Ebene-4-Knoten enthalten, Ebene 4 Ebene-3-Knoten, und so weiter. Die Grenze ist syntaktisch (wie tief Seq, If, RepeatUntil ineinander stecken), nicht dasselbe wie maxDepth (wie tief Agentenschritte ineinander stecken). Dazu kommt eine Eigenheit des aktuellen Modells: Ein bestimmtes Tool lässt sich nicht erzwingen. Das Modell wird im Prompt angewiesen, und eine Antwort ohne `submit_term` zählt als Fehlversuch.

### Warum Shell-Argumente eine Policy brauchen (D#12)

`AllowedCommand("grep", [])` sagt, welches Programm laufen darf, aber nicht, worauf. `grep -r token /` liest das ganze Dateisystem, `git diff --output=…` schreibt Dateien, `git diff --ext-diff` startet fremde Programme. Eine Liste verbotener Flags ist nie vollständig. Deshalb gilt umgekehrt: Pro Programm sind bestimmte Flags erlaubt, und alles andere, was kein Flag ist, wird als Pfad behandelt und genauso geprüft wie bei ReadFile. `cat` fällt weg, weil ReadFile dasselbe mit Prüfung und Kürzung tut. Programme, die Code aus dem Workspace ausführen (Skripte, `sbt test`), bleiben erlaubt, aber Explain sagt es, und wenn ein Agentenschritt diesen Code vorher ändern darf, steht es als Hinweis da. Die Engine kann nicht versprechen, was ein Kindprozess tut; sie verspricht, was sie selbst tut.

### Warum ein Prädikat LastOutputEmpty (D#13)

Der Release-Flow will abbrechen, wenn das Arbeitsverzeichnis nicht sauber ist. `git status --porcelain` meldet das über eine nicht leere Ausgabe, nicht über den Exit-Code. Mit den vorhandenen Prädikaten ließ sich „leer“ nicht ausdrücken; der Versuch `Not(LastOutputContains(""))` ist immer falsch, weil jeder Text den leeren Text enthält. Ein Agentenschritt dafür wäre ein Modellaufruf für eine Ja/Nein-Frage. Das neue Prädikat ist statisch auswertbar und klein. Die Regel, dass jede Algebra-Änderung eine Messung braucht, greift erst ab der ersten Messung; davor gibt es nichts zu vergleichen.

### Warum Schritte so gezählt werden (D#14)

Zahlen, die Explain vor der Freigabe zeigt, müssen nachrechenbar sein, sonst sind sie Dekoration. Gezählt wird, was etwas tut: jede Blattoperation einmal, Kontrollknoten gar nicht. Ein Agentenschritt zählt seinen Modellaufruf plus sein Budget, damit Modellaufrufe im Budget sichtbar sind. Abgelehnte Fills tun nichts; sie zählen gegen das Versuchslimit, nicht gegen Schritte.

### Warum Gelaufenes gelaufen bleibt (D#15)

Ein Fill kann zur Laufzeit scheitern, obwohl er Tor 2 bestanden hat, etwa wenn `expectedOld` nicht passt. Zurückrollen hieße, Effekte rückgängig zu machen, die die Engine nicht vollständig kennt. Stattdessen bekommt das Modell den Fehler als Handlungsanweisung und füllt neu, im selben Budget. Das Log zeigt beide Versuche. `Done` in einem Fill beendet nur den Agentenschritt; sonst könnte ein Agentenschritt den ganzen Flow abkürzen, den der Mensch freigegeben hat.

### Warum Replay ohne Dateisystem trotzdem den Endzustand prüft (D#16)

Replay spielt Ereignisse ab, ohne Dateisystem und ohne Modell; das macht es schnell genug für Property-Tests. „Gleicher Endzustand“ heißt dann: Die aufgezeichneten Schreibvorgänge, auf eine frische Kopie des Fixtures angewandt, ergeben denselben Dateibaum wie der echte Lauf. So prüft man, dass das Log vollständig ist: Fehlt ein Schreibvorgang, weicht der Baum ab.

### Warum check.sh den Ausgang des Laufs bekommt (D#17)

Bei den meisten Evals sagt der Dateibaum, ob die Aufgabe gelöst ist. Bei Eval 5 nicht: Dort ist Erfolg, dass nichts passiert und der Lauf mit einer Frage oder einem Abbruch endet. Ein unveränderter Baum allein könnte auch heißen, dass die Engine abgestürzt ist. Deshalb bekommt jedes Prüfskript neben dem Arbeitsverzeichnis den Ausgang des Laufs.

### Warum MoveFile, aber kein Löschen (D#18)

Dateien umbenennen ist eine der häufigsten Aufräumarbeiten, und mit Anlegen und Ändern allein geht es nicht: Die alte Datei bliebe liegen. Verschieben ist harmlos, solange nichts überschrieben wird; deshalb darf das Ziel nicht existieren. Löschen dagegen vernichtet Inhalt, und ein Fehler wäre nur aus einem Backup zu beheben. In v1 löscht der Mensch.

### Warum der Fingerprint die Herkunft ignoriert, der Hash nicht (D#19)

Der Fingerprint beantwortet: Planen Modell und Mensch dasselbe? Dafür zählt nur die Struktur, nicht, wer sie geschrieben hat. Der Hash beantwortet: Ist das genau der Term, den der Mensch freigegeben hat? Dafür zählt alles, was Explain zeigt, auch die Herkunft. Und weil auch ein Plan ein Modellaufruf ist, aber kein Fill, heißt die Kennung callId statt fillId.

### Warum If und RepeatUntil Operationen der Algebra sind (D#20)

Applicative kann Schritte nebeneinanderstellen, aber nicht abhängig von einem Ergebnis den einen oder den anderen nehmen. Monad könnte das, würde aber Funktionen in den Term bringen, und Funktionen lassen sich weder prüfen noch serialisieren. Die Lösung ist, Verzweigung und Wiederholung selbst zu Operationen zu machen, die beide Möglichkeiten als Werte bekommen. Wer prüft, schätzt oder erklärt, sieht beide Zweige; nur wer ausführt, wählt einen. Für Workflow-Leser: das ist ein Gateway in der Prozessdefinition, kein Code im Task. Damit die Bedingungen eindeutig sind, ist festgelegt, worauf sich „das letzte Ergebnis“ bezieht, und DryRun lehnt Bedingungen ab, die nie wahr werden können.

### Warum Shell-Befehle über Präfixe abgeschwächt werden (D#21)

`git` mit beliebigen Argumenten ist mehr Recht als `git status`. Ein innerer Agentenschritt soll also `git status` bekommen dürfen, wenn das äußere `git` hat. Eine reine Mengenprüfung sieht das nicht, weil die beiden Einträge verschieden sind. Die Regel vergleicht deshalb Präfixe: Je länger die Pflicht-Argumente, desto enger das Recht. Und ein Agentenschritt, der Shell darf, aber keinen einzigen Befehl, kann nichts davon nutzen; er ist unlösbar beschränkt und wird abgelehnt.

### Warum Flows Parameter nur nach dem Parsen bekommen (D#22)

Ein Release-Flow braucht die Versionsnummer, die erst beim Start bekannt ist. Würde man sie als Text ins JSON setzen, könnte ein präparierter Wert neue Knoten einschleusen, genau die Art Lücke, die SQL-Injection heißt. Deshalb wird erst decodiert und dann nur in Textfeldern ersetzt, und jeder Wert muss zu einem deklarierten Muster passen. Die Hülle des Flows steht in der Datei selbst und darf die Hülle des Runners nur verkleinern.

### Warum kanonisches JSON nach RFC 8785 (D#23)

Der Hash bindet die Freigabe an einen Term. Ergibt derselbe Term zwei verschiedene Hashes, weil Schlüssel anders sortiert oder Zeichen anders maskiert sind, ist die Bindung wertlos. RFC 8785 legt das eindeutig fest. Weil der Term keine Kommazahlen enthält, bleibt davon wenig übrig, was schiefgehen kann; Tests gegen die Beispiele aus dem RFC sichern den Rest.

### Warum der Codec von Hand geschrieben ist und das Modell kein origin setzt (D#26)

Ein abgeleiteter Codec übersetzt treu, was im JSON steht, auch ein `"origin": "Human"`, das ein Modell in seinen Plan schreibt, um wie ein menschlicher Flow auszusehen. Deshalb kennt das Schema für das Modell kein origin, und der Decoder für Modellantworten setzt es selbst; steht doch eines darin, ist die Antwort ungültig. Von Hand geschrieben ist der Codec aus zwei weiteren Gründen: Er soll schon beim Lesen ablehnen, was die Hülle nicht erlaubt oder zu tief verschachtelt ist, und er soll Mengen immer in derselben Reihenfolge schreiben, damit derselbe Term immer denselben Hash hat. Das sind etwa zweihundert Zeilen ohne Magie.

### Warum ein Befehl ohne Pfad das ganze Arbeitsverzeichnis berührt (D#27)

`grep -r token` ohne Pfadangabe durchsucht alles, `git status` meldet alle Dateien, `sbt test` liest den ganzen Build. Würde die Prüfung nur Pfade ansehen, die ausdrücklich dastehen, könnte ein Agentenschritt mit `pathPrefix = docs/` einfach den Pfad weglassen. Deshalb zählt das Weglassen als „.“, und solche Befehle sind nur in Hüllen erlaubt, die das ganze Arbeitsverzeichnis umfassen.

### Warum fromTerm keinen Constraint braucht (D#28)

Solange If und RepeatUntil eigene Knoten außerhalb der Algebra waren, musste fromTerm Schritte selbst kombinieren und brauchte dafür Applicative. Seit D#20 sind alle Kontrollknoten Operationen der Algebra, und fromTerm ruft nur noch Operationen auf. Das ist die einfachste Form der Regel „keine Constraints in der Algebra“: Auch die Brücke zwischen Term und Programm braucht keinen.

### Warum Execute nur unter Linux läuft (D#29)

Die Engine startet Programme ohne Shell, Argumente als Liste. Unter Linux ist das der Normalfall. Unter Windows nicht: Ein Skript für bash lässt sich gar nicht direkt starten, und eine .bat- oder .cmd-Datei startet Java heimlich über cmd.exe, die Sonderzeichen in Argumenten deutet. Genau das, was die Engine verbietet, passierte dann unbemerkt. Statt eine Übersetzungsschicht für Windows zu bauen, läuft Execute nur unter Linux, auf dem eigenen Rechner im WSL. Prüfen, erklären und freigeben geht weiter überall. Die strengeren Pfadregeln gelten trotzdem auf allen Plattformen: Ein Flow soll nicht auf einem System gültig und auf einem anderen gefährlich sein.

### Warum ein Agentenschritt mehr sehen als tun darf, und warum das im Explain steht (D#30)

Prüfung und Sicht folgen verschiedenen Regeln. Für die Prüfung gilt ein Befehl ohne Pfad als Zugriff auf alles (D#27), damit ein Agentenschritt sich keinen Zugriff erschleicht. Für die Sicht zählen nur ausdrücklich genannte Pfade (D#9), sonst sähe der Diagnoseschritt nicht einmal den roten Test, den er erklären soll. Das lässt eine Lücke: Die Ausgabe eines Testskripts kann Inhalte von überall enthalten. Solche Befehle laufen aber nur auf oberster Ebene, im freigegebenen Plan. Damit der Mensch auch den Datenfluss freigibt und nicht nur die Schritte, nennt Explain unter jedem Agentenschritt die früheren Ergebnisse, die er sehen wird. Für Workflow-Leser: Das ist die Datenzuordnung eines Tasks, sichtbar in der Prozessdefinition.

### Warum die Korrekturen aus dem Review (D#31)

Ein Reviewer hat versucht, die Tore zu umgehen, und es in mehreren Fällen geschafft. Am lehrreichsten: Eine Hülle, die nur `git status` und das Ändern von Dateien erlaubt, reichte aus, um beliebige Programme zu starten. Der Fill schreibt eine Zeile in `.git/config`, und git führt sie beim nächsten `git status` aus. Das Tor hatte nichts falsch gemacht; es kannte nur nicht alle Wege, auf denen eine Datei zu Code wird. Ebenso grundsätzlich: Zahlen dürfen nicht überlaufen (eine Schleife mit 2^64 Durchläufen ergab „0 Schritte“), und was Explain dem Menschen zeigt, darf das Modell nicht gestalten können, sonst gibt der Mensch frei, was ihm untergeschoben wurde. Die Regel dahinter ist dieselbe wie bei den Pfaden: lieber eine Sache zu viel verbieten (`..`, Backslash, Steuerzeichen, `.git`) als eine Lücke lassen, die nur auf einer Plattform oder nur mit einem bestimmten Programm offen ist.

### Warum Execute und Replay denselben Kern haben (D#32)

Replay soll beweisen, dass ein Lauf vollständig aufgezeichnet ist und sich ohne Dateisystem und Modell wiederholen lässt. Hätte Replay einen eigenen Interpreter, der das Log nur nachliest, bewiese die Gleichheit wenig: Zwei Programme können sich in denselben Fehlern einig sein. Deshalb läuft beides durch denselben Kern, und nur die Anschlüsse nach außen (Werkzeuge, Modell, Mensch, Uhr) sind echt oder aus dem Log. Weicht der Kern beim Abspielen von der Aufzeichnung ab, ist entweder das Log unvollständig oder der Kern nicht deterministisch, und beides soll ein Test finden. Die Uhr ist dabei ein Anschluss wie jeder andere: Sie wird an festen Stellen gefragt, und Replay antwortet an genau der Stelle „abgelaufen“, an der der echte Lauf abgebrochen ist.

### Warum ein Lauf so endet, wie er endet (D#33)

Ein Agentenschritt hat ein Modell, das auf Fehler reagieren kann; der feste Teil des Plans hat keins. Scheitert dort ein Schritt, gibt es niemanden, der ihn reparieren könnte, also bricht der Lauf ab, statt zu raten. Ein Exit-Code ungleich 0 ist dagegen kein Fehler, sondern ein Ergebnis, auf das der Plan mit If reagieren kann (Tests sind rot). Fragt ein Lauf den Menschen, und niemand antwortet, endet er mit „ask“: ein ehrlicher Zustand für einen Lauf ohne Menschen daneben, und genau das, was Eval 5 erwartet.

### Warum Schritte zur Laufzeit selbst gezählt werden (D#34)

DryRun rechnet vorab eine obere Schranke. Execute verlässt sich nicht darauf, sondern zählt selbst und kappt hart; zwei unabhängige Zählungen fangen sich gegenseitig auf, wie der Überlauf aus dem ersten Review gezeigt hat. Ein Agentenschritt in einer Schleife bekommt in jedem Durchlauf sein Budget neu, so wie DryRun es auch berechnet hat; sonst würde ein freigegebener Plan an einer Stelle scheitern, die der Mensch für erlaubt hielt.

### Warum das Record-Log so aussieht (D#35)

Das Log ist das Beweisstück eines Laufs: Wer später prüfen will, was passiert ist, braucht den freigegebenen Term, seinen Hash, jede Modellantwort und jeden Syscall mit dem Pfad, an dem er wirklich stattfand. Deshalb trägt jedes Werkzeugergebnis die aufgelösten Pfade, nicht die, die im Term standen; ein Symlink kann beides auseinanderführen. Das Format hat eine Version, weil es sich mit der Algebra ändern wird; ein altes Log wird abgelehnt statt falsch gelesen.

### Warum Shell-Aufrufe Zusätze bekommen, die das Modell nicht sieht (D#36)

Programme wie git lesen Konfiguration, die Programme starten kann, und suchen ihr Repository auch oberhalb des Arbeitsverzeichnisses. Beides ist im Alltag praktisch und hier gefährlich. Die Engine setzt deshalb feste Umgebungsvariablen und Optionen, die diese Wege schließen, und gibt Kindprozessen nur eine kleine, bekannte Umgebung mit; ein API-Schlüssel in der Umgebung des Runners erreicht so kein Skript im Workspace. Das Modell sieht diese Zusätze nicht, weil sie nicht verhandelbar sind.

### Warum Dateien so geschrieben werden (D#37)

Die Prüfung muss gegen das laufen, was das Dateisystem tatsächlich tut, nicht gegen den Pfadtext. Ein Symlink auf `.git` umging im zweiten Review die Sperre aus D#31, ein Hardlink ließ `EditFile` eine Datei außerhalb ändern. Deshalb wird der aufgelöste Pfad geprüft, und Änderungen werden als neue Datei geschrieben und über die alte geschoben: Das trennt einen Hardlink, statt durch ihn hindurchzuschreiben, und hinterlässt bei einem Absturz keine halbe Datei.

### Warum Explain den vollen Hash zeigt (D#38)

Die Freigabe soll an genau den Term gebunden sein, den der Mensch gesehen hat. Eine Kurzform aus zehn Zeichen ist zum Lesen gut, zum Binden zu schwach, und im Test hatte der Auto-Approver den Hash gar nicht aus der Anzeige gelesen; die Freigabe konnte dort nie scheitern. Jetzt steht der volle Hash in einer eigenen Zeile, und genau diese Zeile wird bestätigt.

### Warum nur manche Befehle ohne Pfad pfadlos sind (D#39)

`grep -rn password` ohne Pfad liest den ganzen Workspace. Galt die Ausgabe als pfadlos, sah sie jeder Agentenschritt, auch einer, der nur REPORT.md schreiben darf; der Filter aus D#9 war damit umgangen. Ganz streng (D#27, alles ohne Pfad ist ".") sähe aber der Diagnoseschritt in Eval 6 den roten Test nicht und der Changelog-Schritt im Release-Flow die Commits nicht. Die Grenze verläuft deshalb nach dem Inhalt der Ausgabe: Programme, die Workspace-Code ausführen, liefern das Ergebnis, um das es im Flow geht (Testausgabe), und `git log` liefert Metadaten, keine Dateiinhalte. Beide Listen stehen in der Prüfkonfiguration, nicht im Code.

### Warum der CheckedTerm seine Prüfkonfiguration trägt (D#40)

Explain und Execute bekamen die Prüfkonfiguration bisher getrennt vom geprüften Term. Nichts verhinderte, dass der Runner Explain mit anderen Policies aufruft als DryRun; dann zeigt die Freigabe etwas anderes, als geprüft wurde. Liegt die Konfiguration im CheckedTerm, ist es dieselbe, weil es keinen anderen Weg gibt. Gleiches gilt für die Flow-Parameter, die Explain anzeigt.

### Warum Explain Inhalte vollständig zeigt (D#41)

Eine Kürzung ist ein Versteck: Hinter sechzig Leerzeichen stand im Review ein `Process("curl …")`, und der Mensch sah nur „harmlos…“. Was ein statischer Schritt schreibt, gibt der Mensch frei, also muss er es lesen können. Der Rahmen „│ “ vor jeder Zeile sorgt dafür, dass ein Inhalt nicht wie eine Zeile des Explain aussehen kann.

### Warum Explain „kann sehen“ sagt (D#42)

Explain kennt nur die Pfade im Term, Execute die aufgelösten; ein Symlink kann einen Pfad unter `docs/` nach außen führen, dann fällt das Ergebnis zur Laufzeit aus der Sicht heraus. Execute zeigt also höchstens, was Explain angekündigt hat. Die Formulierung sagt genau das.

### Warum bekannte Grenzen bleiben (D#43)

Die verbleibenden Lücken (Zeitfenster zwischen Prüfung und Syscall, Lesen über vorhandene Hardlinks, Kindprozesse nach dem Ende, Replay ohne Schreibvorgänge der Kindprozesse) brauchen entweder Workspace-Code, den der Mensch ohnehin freigibt (D#12), oder Mittel des Betriebssystems wie Namespaces oder einen Container. Das wäre ein eigenes Vorhaben. Sie stehen hier, damit niemand mehr Sicherheit annimmt, als es gibt. Seit der Sandbox (D#88) enden Kindprozesse mit ihrem Aufruf; die anderen drei bleiben, denn die Engine selbst liest und schreibt außerhalb der Sandbox, und ein Skript kann weiter einen Symlink nach draußen anlegen.

### Warum der Modelladapter kein Gespräch führt (D#44)

Jeder Plan und jeder Fill ist ein einzelner Aufruf. Die Engine kennt einen Agentenschritt als Ziel, Hülle und sichtbare Ergebnisse; mehr braucht das Modell nicht, und mehr soll es auch nicht sehen (D#9). Ein Gesprächsverlauf würde Ergebnisse früherer Agentenschritte durch die Hintertür weitertragen und die Messung von Reihenfolge und Länge abhängig machen. Was ein Versuch falsch gemacht hat, steht deshalb als Text in der nächsten Anfrage, beim Plan zusammen mit dem abgelehnten Term, weil das Modell ihn sonst nicht mehr kennt. Zwei Arten von Fehlern werden getrennt: Liefert das Modell keinen brauchbaren Term, ist das ein Fehlversuch, und es bekommt eine neue Chance. Ist die API nicht erreichbar oder der Schlüssel falsch, hat das Modell nichts falsch gemacht; der Lauf endet, statt Versuche zu verbrauchen, die in der Messung als Modellfehler erschienen. Aus demselben Grund gibt es keinen Ersatz durch ein anderes Modell: Eine M#-Zeile nennt genau ein Modell und einen Effort.

### Warum Planen und Ausführen zwei Befehle sind (D#45)

Die Freigabe ist ein Mensch, der einen Hash bestätigt (D#11, D#38). Eine Serie von zehn Läufen hat keinen Menschen davor. Ein Schalter „alles freigeben“ im Runner wäre genau der Weg vorbei an der Freigabe, den die Typen verhindern sollen. Stattdessen legt `ase plan` den geprüften Term ab und zeigt Explain, und `ase run` nimmt nur den Hash, den man ihm gibt. Das Serien-Skript liest ihn aus der Explain-Ausgabe, wie ein Mensch es täte. `ase run` vertraut der Datei nicht: Es prüft neu, prüft die Hülle der Datei gegen die eigene und lehnt ab, wenn die Konfiguration eine andere ist als beim Plan.

### Warum Skripte in die Konfiguration gehören (D#46)

Welche Programme im Arbeitsverzeichnis laufen dürfen, hängt vom Projekt ab, nicht von der Engine. `./run-tests.sh` ist in Eval 6 und im Release-Flow der Kern des Ablaufs, in einem anderen Projekt gäbe es das Skript nicht. Es steht deshalb in der Runner-Konfiguration, nicht im Code; jedes Skript läuft ohne Argumente, außer die Konfiguration erlaubt ihm Pfade (D#100), und gilt als Workspace-Code (D#12).

### Warum ein lokales Modell als zweiter Anbieter (D#47)

Die Engine soll weiterentwickelt werden können, ohne dass jeder Probelauf Geld kostet oder einen Schlüssel braucht. Ein kleines lokales Modell plant schlechter, aber es übt dieselbe Kette: Plan, Tor 1, Freigabe, Fill, Tor 2, Execute. Gerade die schlechteren Antworten zeigen, ob die Tore und Fehlermeldungen tragen. Ollama bekommt das Term-Schema als Ausgabeformat statt eines Werkzeugs; damit ist jede Antwort syntaktisch ein Term, und was bleibt, ist die Frage nach dem Sinn, die die Tore stellen. Zahlen aus solchen Läufen gelten nur für dieses Modell; die Basis für Claude bleibt eine eigene Messung.

### Warum ein kleines Modell erst denkt (D#48)

Eine Ausgabe, die vom ersten Zeichen an im Schema stehen muss, lässt dem Modell keinen Platz zum Überlegen. Große Modelle denken vor dem Werkzeugaufruf ohnehin; ein kleines Modell ohne Denken schreibt den Plan Token für Token und gerät leicht in eine Schleife, die das Schema nicht verhindert, weil sie gültig ist. Mit think überlegt das Modell frei und schreibt erst danach den Term im Schema. Ein kleineres Schema (Verschachtelungsgrenze 3) lässt weniger Wege offen, auf denen es sich verlaufen kann.

### Warum ein Lösungsbeispiel nur für das lokale Modell (D#49)

Denken hilft einem kleinen Modell, ist auf der CPU aber zu langsam für Entwicklungsläufe. Ein Beispiel zeigt das Muster, das ein Plan braucht, ohne dass das Modell es herleiten muss: erst die Daten lesen, dann ein Agentenschritt, der sie sieht, keine Datei zweimal. Es löst bewusst eine andere Aufgabe als die Evals, sonst misst ein Lauf nur, ob das Modell abschreiben kann. Claude bekommt das Beispiel nicht: Jede Änderung an seinem Prompt bräuchte eine eigene Messung, und M#1 soll die Basis für den Prompt sein, wie er ist.

### Warum think drei Werte hat (D#50)

Ollama kennt drei Fälle: Modelle ohne Denken, die das Feld nicht kennen, und hybride Modelle, die ohne Angabe denken. Ein Wahrheitswert mit false als Standard kann das Denken eines hybriden Modells nicht abschalten, weil false dasselbe hieße wie nichts senden. Erst ein fehlender Wert neben true und false trennt "Standard des Modells" von "aus".

### Warum der Prompt das Lesen vor dem Agentenschritt verlangt (D#51)

Dass ein Term die Ergebnisse seiner eigenen Schritte nicht sieht, folgt aus D#5, steht im Prompt aber nur für den Plan. Ein Modell, das im Fill liest und dann verarbeiten will, greift zum einzigen Mittel, das die Sprache dafür hat: einem weiteren Agentenschritt. In einer Hülle, die keine Agentenschritte erlaubt, scheitert das, und die knappe Ablehnung sagte nicht, warum. Ein Modell, das den Grund nicht kennt, wiederholt den Fehler bis zum Versuchslimit. Den Grund dort zu nennen, wo der Fehler entsteht, ist billiger als drei verlorene Versuche. Weil M#1 noch nicht gelaufen ist, wird diese Fassung die Basis.

### Warum requiredPrefixArgs nur Unterbefehle trägt (D#52)

Drei Dinge begrenzen einen Befehl: der Unterbefehl (git status statt git), die Argument-Policy (welche Flags) und der pathPrefix (welche Pfade). Wenn requiredPrefixArgs auch Flags oder Pfade trägt, überlagern sich zwei dieser Mechanismen, und es entstehen Hüllen, die formal enger, aber unbrauchbar sind: Ein Agentenschritt, der nur „grep --include=*.java“ darf, scheitert mit jedem gewöhnlichen grep. Tor 1 soll unlösbare Agentenschritte ablehnen, solange der Plan noch korrigierbar ist, statt drei Fill-Versuche zu verlieren.

### Warum die Regel vor dem Agentenschritt am Anfang steht (D#53)

Ein Modell liest die Grundregel eines Abschnitts eher als die Ausnahmen danach. In D#51 stand der Satz hinter den Sonderregeln zum Sichtbereich, und der Plan-Prompt, also die Stelle, an der der Plan entsteht, blieb unverändert. Jetzt steht die Regel als erster Gedanke des Abschnitts und noch einmal dort, wo der Plan geschrieben wird. Der Hinweis auf die leer angelegte Zieldatei kommt aus beiden Probeläufen: Ein statisches WriteFile nach dem Agentenschritt scheitert, sobald der Agentenschritt die Datei schon geschrieben hat.

### Warum ein dritter Anbieter über die Antigravity-CLI (D#54)

Das lokale Modell war entweder zu langsam (mit Denken) oder zu schwach (ohne), um die Kette sinnvoll zu üben; für Claude fehlt der Schlüssel. agy ist auf dem Rechner angemeldet und bietet starke Modelle, mit derselben Schema-Bindung wie Ollama. Dass agy ein Agent ist, nicht nur ein Modell, ist der Preis: Er bekommt einen eigenen Prompt und könnte lesen. Ein leeres Verzeichnis pro Aufruf und der Plan-Modus halten ihn von Workspace und Änderungen fern; was dann noch abweicht, ist für Entwicklungsläufe hinnehmbar und steht bei jeder Zahl dabei.

### Warum ein Agentenschritt in Runden arbeiten darf (D#55)

Der statische Term (D#5) hat einen Preis, den die Probeläufe und das Review offengelegt haben: Ein Agentenschritt kann nicht lesen und dann mit dem Gelesenen handeln. Für Pläne lässt sich das umgehen, indem der Plan vor dem Agentenschritt liest. Für generische Flows nicht: Welche Datei die Ursache eines roten Tests enthält, weiß der Flow nicht, und ein Compare-and-Swap verlangt den genauen alten Text. Eine Runde mehr im selben Agentenschritt löst das, ohne die Sprache zu ändern. Die Freigabe bleibt, was sie war: Der Mensch sieht die Hülle jedes Agentenschritts, und alle Runden zusammen bleiben darin und in seinem Budget. Was sich ändert, sind nur die Modellaufrufe, und die sind gedeckelt.

### Warum ein leerer Fill ein Fehlversuch ist (D#56)

Ein Agentenschritt hat ein Ziel. Ein Teilterm ohne einen einzigen Schritt erreicht es nicht und sagt auch nicht, warum; mit D#55 löst er nicht einmal eine weitere Runde aus. Ohne Ablehnung endet der Agentenschritt still, und der Fehler zeigt sich erst am fehlenden Ergebnis. Als Fehlversuch bekommt das Modell eine Anweisung und kann es besser machen; will es wirklich nichts tun, sagt es das in Done, und der Mensch liest den Grund als Hinweis des Agenten.

### Warum der Berichtsschritt zwei Schritte bekommt (D#57)

Der Fill-Prompt verlangt, einen Agentenschritt mit Done zu beenden, und seit D#55 löst ein Fill ohne Done eine weitere Runde aus. Ein Budget von einem Schritt widerspricht beidem: Das Modell muss entweder auf Done verzichten oder einen Versuch verlieren. Einen Schritt mehr zu erlauben ändert nichts an dem, was der Agentenschritt darf (nur WriteFile unter REPORT.md), und passt den Flow an die Regeln an, statt die Regeln für einen Flow aufzuweichen.

### Warum Claude auch über die Kommandozeile von Claude Code (D#58)

Die Basis soll Claude messen, und bis ein API-Schlüssel da ist, gibt es Claude nur über das Abo. Antworten von Hand einzutragen wäre zu mühsam, und eine Sitzung, die die Lösungen kennt, wäre als Modell wertlos. claude --print in einem leeren Verzeichnis kennt nichts als den Prompt. Anders als agy lässt es den eigenen System-Prompt ganz ersetzen, Werkzeuge und Einstellungen abschalten; was bleibt, ist der Weg über strukturierte Ausgabe statt über ein Werkzeug. Das reicht für eine gute Vorhersage der Basis, nicht für die Basis selbst.

### Warum eine Antwort ohne Term ihren Text zeigt (D#59)

Mit Gemini Flash scheiterten Eval 3 und 4 daran, dass agy mehrfach SUCCESS ohne Term meldete. Was stattdessen kam, wusste niemand: Der Adapter warf den Freitext weg, das Record-Log hatte nur die allgemeine Ablehnung, und das Modell bekam dieselbe Rückmeldung, egal was es falsch gemacht hatte. Ein Fehler, den man nicht sieht, lässt sich nicht beheben. Der Anfang des Texts in der Ablehnung macht ihn im Log sichtbar und gibt dem Modell eine Rückmeldung, die sich auf seine Antwort bezieht. Die Regel selbst ändert sich nicht: Ohne Term bleibt es ein Fehlversuch.

### Warum eine Lizenz und ein Startskript (D#60)

Ohne Lizenzdatei darf niemand den Code benutzen, auch wer ihn nur ausprobieren will; GitHub zeigt dann „No license“. Apache 2.0 erlaubt Nutzung und Änderung wie MIT, gibt aber zusätzlich eine ausdrückliche Patentlizenz, was für Werkzeuge im Firmenumfeld zählt. Das Startskript ersetzt vier Zeilen Klassenpfad im Schnellstart durch einen Befehl; es baut nur, wenn sich Quellen oder Build geändert haben.

### Warum ListDir rekursiv listet (D#61)

Ein Agentenschritt, der ein Projekt erkunden soll, sah bisher nur eine Ebene pro Schritt, und weil er die Ergebnisse seiner eigenen Schritte erst in der nächsten Runde sieht (D#55), kostete jede Verzeichnisebene eine Runde. In Eval 4 liegen die Quellen vier Ebenen tief; mit drei Runden war das nicht zu schaffen, und eine Hülle ohne Shell hat kein `ls -R`. Ein rekursives Listing gibt die ganze Struktur in einem Schritt. Breitenweise, damit eine Kürzung die tiefen Ebenen trifft und die Übersicht bleibt; mit fester Obergrenze, damit ein großes Build-Verzeichnis die Engine nicht beschäftigt. Sprache, Schema und Hash bleiben, was es ist: Geändert hat sich nur, was die Operation liefert.

### Warum ein Agentenschritt nicht ändern soll, was danach läuft (D#62)

Eine Hülle hat einen pathPrefix für Lesen und Ändern. Ein Agentenschritt, der Tests lesen und Quellen ändern soll, bekommt deshalb leicht "." und damit auch das Recht, `./run-tests.sh` zu ändern. Läuft das Skript danach, führt die Engine Code aus, den das Modell geschrieben hat, ohne dass Tor 2 ihn je als Shell-Befehl gesehen hat. In M#5 war das in jedem Plan so. Ein Verbot an Tor 1 wäre zu grob (ein Flow darf ein Build-Skript reparieren sollen), also zwei leichtere Mittel: Der Prompt sagt, wie man den Agentenschritt teilt, und Explain nennt den betroffenen Code beim Namen, damit der Mensch es vor der Freigabe sieht. Ob der Prompt wirkt, zeigt die Spalte code_hint der Serien.

### Warum BestOfN nur für Pläne und standardmäßig aus (D#63)

BestOfN soll Zufall im Plan erkennen: Liefert das Modell bei gleicher Aufgabe verschiedene Pläne, ist keiner davon verlässlich, und der Mensch soll entscheiden, statt dass die Engine rät. Der Plan ist die Stelle, an der ein Mensch ohnehin freigibt; ein Fill läuft schon gegen die Hülle seines Agentenschritts, und eine Abstimmung mitten im Lauf hätte Engine und Record-Log geändert. Standard aus, weil die Messungen zeigen, dass Claude dieselbe Lösung selten zweimal gleich schreibt: Mit dem Fingerprint als Maß stimmten drei Pläne nur in gut einem Drittel der Fälle überein, obwohl alle zehn Läufe bestanden. Das Werkzeug ist da; das richtige Maß für Übereinstimmung ist offen (O#30).

### Warum Plan-Kennzahlen auch ohne Plan (D#64)

Eine Serie, in der ein Plan an Tor 1 scheitert, hatte für diesen Lauf keine Zahlen außer dem Text der Ausgabe. Gerade diese Läufe sind die interessanten: wie oft, mit wie vielen Aufrufen, wie vielen Tokens. Der Harness braucht sie für alle sechs Evals in derselben Form. Dass ein abgelehnter Flow jetzt Exit 3 liefert wie ein abgelehnter Modellplan, macht beide Wege für Skripte gleich.

### Warum BestOfN über die Form abstimmt (D#65)

Mit dem Fingerprint als Maß waren sich drei Pläne oft nicht einig, obwohl jeder für sich bestand: Ein Plan gab dem Agentenschritt 8 Schritte, der andere 9, einer schrieb `src`, der andere `src/`. Solche Unterschiede sind keine Unsicherheit des Modells, sondern Schreibweise. Die Abstimmung soll erkennen, ob das Modell denselben Weg geht: welche Schritte, in welcher Reihenfolge, wo es entscheidet und was dort erlaubt ist. Was genau erlaubt ist, prüft danach Tor 1 am gewählten Plan, und der Mensch gibt dessen vollen Hash frei.

### Warum die Teilungsregel nur bei ausgeführtem Code gilt (D#66)

Die Regel aus D#62 sollte verhindern, dass ein Agentenschritt ein Skript ändert, das danach läuft. Das Modell wandte sie überall an und teilte auch dort, wo kein Code läuft, in Eval 1 in jedem Plan. Das kostete fast die Hälfte mehr Tokens, ohne dort etwas sicherer zu machen. Die Regel nennt jetzt ihre Bedingung.

### Warum ein Agentenschritt eine Abnahme tragen kann (D#80)

Manche Agentenschritte haben ein Ergebnis, das ein Programm prüfen kann: Die Tests sind grün, grep findet kein TODO mehr. Dort ist Prüfen billiger als Herstellen, und ein weiterer Versuch lohnt sich, weil das Programm sagt, ob er gelungen ist. Andere Ergebnisse beurteilt nur ein Mensch, etwa ein Bericht; dort hilft Wiederholen nicht. Die Abnahme macht diesen Unterschied im Term sichtbar, für Tor 1, für Explain und für die Messung. Mit RepeatUntil ließ sich die Schleife schon schreiben, aber die Engine wusste nicht, welches Programm welchen Agentenschritt prüft. Erst mit dieser Zuordnung kann Tor 1 verlangen, dass ein Agentenschritt den Code seiner Abnahme nicht ändern darf; sonst bestünde er die Abnahme, indem er sie ändert. Und erst so erfährt der nächste Durchlauf, dass er ein zweiter Versuch ist. Nach dem letzten Durchlauf bricht der Lauf nicht ab: Wie bei RepeatUntil entscheidet der Plan mit einem Prädikat, ob er fragt oder weitermacht, denn nur der Plan weiß, was ein rotes Ergebnis bedeutet. Ein Agentenschritt, dessen Ergebnis sich aus den gelesenen Daten ergibt, braucht keine Abnahme, sondern vielleicht gar kein Modell; dafür steht O#35.

### Warum Eval 7 gegen ein Double läuft (D#81)

Eine Serie braucht n Läufe, und jeder Lauf startet eine Maschine. Gegen AWS kostet das Geld, braucht Rechte, die die Engine noch nicht eng genug fassen kann (O#41), und trifft jedes Mal auf einen anderen Zustand: andere Preise, andere Zonen, mal einen Einzug. Ein Double antwortet immer gleich, also misst die Serie das Modell und den Flow, nicht den Tag bei AWS. Es spielt die Fehler aus dem Runbook in jedem Lauf ein, an AWS kommen sie selten und zufällig. Der Preis: Es kennt nur die Unterbefehle, die das Runbook braucht, und wertet `--query` nicht aus. Ob ein Flow, der am Double besteht, auch an AWS besteht, zeigt erst der eine echte Lauf am Ende (O#40, Schritt 6). Der Zustand liegt neben dem Arbeitsverzeichnis, damit ein Fill ihn weder lesen noch fälschen kann; sonst bestünde ein Agentenschritt die Prüfung, indem er state.json schreibt.

### Warum Pflicht-Flags in die Konfiguration gehören und ihre Werte einmal in den Flow (D#87)

Ein Aufruf von `aws` ohne `--profile` nimmt das Standardprofil der Maschine, ohne `--region` scheitert er. Welches Konto ein Lauf berührt, soll im freigegebenen Term stehen und nicht davon abhängen, auf welcher Maschine er läuft. Dafür genügt es zu verlangen, dass jeder Aufruf die Flags trägt, und das kann die Konfiguration für jeden Term sagen, auch für einen, den das Modell plant. Stehen dieselben zwei Paare aber in jedem von elf Aufrufen, liest der Mensch beim Freigeben elfmal dasselbe und übersieht die zwölfte Zeile, die anders ist. Eine Prüfung, die im Rauschen untergeht, ist keine. Scala löst dieselbe Spannung mit impliziten Parametern: Die Signatur verlangt den Wert, an der Aufrufstelle steht er nicht, der Compiler setzt ihn ein, und im übersetzten Programm steht er überall. Hier genauso: Der Flow nennt den Wert einmal, eine eigene Funktion setzt ihn vor der Prüfung in jeden Aufruf ein, auch in die Teilterme der Agentenschritte, und Hash, Prüfung und Ausführung sehen den vollständigen Term. Nur die Anzeige kürzt, und nur um die Paare, die sie im Term wirklich vorfindet; was abweicht, steht voll da. Sie darf kürzen, weil kein Aufruf im Term einen anderen Wert tragen kann: Ein ausdrücklich gesetztes implizites Flag ist ein Fehler, schon vor der Prüfung. In Scala gewinnt das ausdrückliche Argument; hier wäre das genau der Weg, auf dem ein Agentenschritt das Konto wechselt. Die Pflicht gilt je Programm und nicht je Unterbefehl, weil eine einzige Policy ohne Pflicht sonst der Weg am Profil vorbei wäre. Was ein Skript aus dem Arbeitsverzeichnis mit `aws` tut, sieht der Term nicht; das bleibt die bekannte Grenze, bis D#88 sie schließt. Die Engine hängt die Werte auch nicht erst beim Ausführen an, wie die festen Zusätze aus D#36: Jene sind immer gleich und schließen nur Wege, dieser Wert entscheidet, wo der Lauf wirkt, und gehört darum in das, was der Hash bindet.

### Warum grep Kontextzeilen bekommt, aber kein -e (D#99)

Ein Agentenschritt, der eine Stelle in einer großen Datei mit EditFile ändern soll, muss die ganzen Zeilen um die Stelle kennen, auch die Folgezeile einer Anweisung. ReadFile zeigt höchstens 16 kB, grep bisher nur die Trefferzeile; ducktest half sich mit eigenem Code im Arbeitsverzeichnis, der genau das tut, was grep mit `-C` kann. Kontextzeilen lesen nichts, was grep nicht schon liest: dieselben Dateien unter denselben geprüften Pfaden, nur mehr Zeilen davon in der Ausgabe, die ohnehin begrenzt ist. Der Wert ist eine Zahl bis 999 und nur getrennt geschrieben, damit die Policy ihn als Wert erkennt und nicht als unbekanntes Flag. `-e` hätte dasselbe Bedürfnis anders bedient, aber die Prüfung verschoben: Mit `-e` ist das erste freie Argument kein Muster mehr, sondern ein Pfad, und die Policy prüft das erste freie Argument von grep nicht als Pfad. Ein Muster, das mit „-“ beginnt, bleibt damit unmöglich; das ist der kleinere Preis.

### Warum ein Skript Pfade nehmen darf, aber nur, wenn die Konfiguration es sagt (D#100)

Ein Skript, das einen Bericht prüft, muss wissen, welchen. Ohne Argumente blieb nur, den Namen vorher in eine Datei zu schreiben, die das Skript liest: ein zweiter Schritt, eine Datei mehr, und was das Skript prüft, stand nicht mehr im Aufruf, den der Mensch freigibt. Ein Pfad als Argument gibt dem Skript nichts, was es nicht schon hätte: Es führt Code aus, der im ganzen Arbeitsverzeichnis lesen und schreiben kann. Gefährlich wäre nur, wenn das Argument die Prüfung ändert. Deshalb zwei Regeln. Ein Skript berührt auch mit Pfaden das ganze Arbeitsverzeichnis; sonst liefe `./ase/x.sh ase/a.md` unter dem pathPrefix `ase`, wo `./ase/x.sh` allein nicht laufen darf, und ein Argument hätte eine Hülle erweitert. Und die Konfiguration muss es für jedes Skript sagen, denn jeder Text ist ein gültiger relativer Pfad: `prod` oder `alles` bestehen die Pfadprüfung. Ein Skript, das so ein Wort als Modus liest, bekäme sonst Aufrufe, die niemand vorgesehen hat. Wer `positional: Paths` einträgt, sagt damit, dass das Skript seine Argumente als Dateien liest. Flags bleiben verboten, weil sie genau die Modi sind, die so ein Wort wäre.

### Warum ein Lauf nach einer Frage fortgesetzt wird, indem die Aufzeichnung abgespielt wird (D#114)

Eine Frage an den Menschen kann Stunden offen sein. Der Prozess, der so lange wartet, überlebt einen Neustart des Rechners nicht, und dann läuft alles davor noch einmal: dieselben Prüfungen, dieselben Modellaufrufe, dasselbe Geld. Der Lauf soll deshalb an der Frage enden dürfen (`--no-ask`, Exit 2) und später mit der Antwort weitergehen. Dafür gab es zwei Wege. Der eine speichert den inneren Zustand der Engine an der Frage und lädt ihn wieder. Das wäre ein zweites Format neben dem Record-Log, das bei jeder Änderung der Engine mitwandern müsste, und niemand könnte prüfen, ob der geladene Zustand zum freigegebenen Term gehört. Der andere nimmt, was schon da ist: Das Record-Log hält jede Antwort der Werkzeuge und des Modells fest, und Replay führt denselben Kern mit diesen Antworten aus. Fortsetzen ist dann Replay bis zur offenen Frage und Execute danach. Der Zustand entsteht neu aus dem freigegebenen Term und der Aufzeichnung, und passt eines nicht zum anderen, fällt es auf, bevor ein Schritt läuft. Die Invariante bleibt unberührt: Es läuft nur ein `ApprovedTerm`, die Freigabe geschieht bei der Fortsetzung noch einmal über denselben Hash.

Abgelehnt wird alles, was nicht eindeutig ist. Eine Aufzeichnung, die mitten im Lauf abbricht, sagt nicht, ob der nächste Schritt schon begonnen hatte; sie wird nicht fortgesetzt. Hat sich das Arbeitsverzeichnis seit der Frage geändert, gilt die Antwort nicht mehr für den Stand, zu dem gefragt wurde; deshalb hält die Stand-Datei den Tree-Hash fest, und er muss stimmen. Geprüft wird das ganze Verzeichnis und nicht nur die Dateien, die ein späterer Schritt liest: Welche das sind, weiß bei einem Agentenschritt vorher niemand. Das lehnt manchmal zu viel ab; der Preis ist ein neuer Lauf, nicht ein falscher. Ein eigenes Ereignis „fortgesetzt“ im Record-Log gibt es nicht: Das Log bleibt die Ereignisfolge eines Laufs und mit Replay prüfbar; dass und wann fortgesetzt wurde, steht im Lauf-Log, in `summary.json` und in der aufbewahrten Aufzeichnung bis zur Frage.

### Warum Tokens nach Art gezählt werden (D#113)

Bisher stand je Modellaufruf eine Zahl im Record-Log: Eingabe, Ausgabe und Cache zusammen. Für die Frage, was ein Flow kostet, reicht das nicht. Ausgabe kostet das Fünffache der Eingabe, Lesen aus dem Cache ein Zwanzigstel; zwei Läufe mit gleicher Summe können sich im Preis um ein Vielfaches unterscheiden. Vor allem ist der Cache der Ort, an dem der Preis eines ganzen Flows von der Summe der Preise seiner Teile abweicht (O#71): Wer mehrere Agentenschritte mit demselben Modell füllt, liest den gemeinsamen Vorspann aus dem Cache, wer das Modell wechselt, zahlt ihn neu. Ohne Aufteilung ist dieser Effekt nicht zu sehen und nicht zu messen. Die Aufteilung ist optional und steht neben der Summe, damit alte Logs lesbar bleiben und Anbieter ohne Aufteilung (Agy) nichts erfinden müssen. Fehlt sie bei einem Aufruf, fehlt sie für den Lauf: Eine Summe über einen Teil der Aufrufe sähe aus wie eine Messung und wäre keine.

### Warum Flows als Stufenfolge zusammengesetzt werden und nicht in einem Term (D#112)

Deckel und Start in ducktest brauchen verschiedene Profile, Konfigurationen und Hüllen: Der eine Teil darf den Deckel schreiben, der andere ihn nur lesen. Ein Term hat eine Hülle, eine Konfiguration und eine Tabelle impliziter Flags; wer zwei Flows in einen Term einbindet, muss beides vereinigen, und dann prüft die Hülle des Teils nichts mehr (zwei Reviews am 04.11. haben das Einbinden darum verworfen). Eine Folge lässt jede Stufe so, wie sie allein wäre: eigener DryRun, eigene Engine, eigene Sandbox. Gemeinsam ist nur, was der Mensch braucht: ein Explain, ein Hash, eine Freigabe. Der Hash der Folge baut auf den Hashes der Stufen auf, die schon alles decken, was eine Stufe ausmacht; Namen und Reihenfolge kommen dazu, weil eine andere Reihenfolge eine andere Folge ist. Die Folge ist kein Knoten im Term, weil zwischen Stufen nichts fließt außer dem Ausgang: Datenabhängigkeiten bleiben Parameter, die der Mensch setzt, und eine Liste im Runner braucht weder Algebra noch Schema noch eine neue Messung. Dass nur done weiterführt, ist der Grund für D#111: ohne Abbruch im Term wüsste die Folge nicht, ob sie weitermachen darf.

### Warum ein Abbruch ein eigener Knoten ist und erst nur in Flows steht (D#111)

Bisher endete jeder Flow mit `Done`, ob er seine Arbeit getan hatte oder vorzeitig aufhörte, weil eine Prüfung scheiterte. Für den Menschen stand der Unterschied im Text der Zusammenfassung, für ein Programm nirgends: Der Lauf hieß in beiden Fällen done, Exit 0. Eine Stufenfolge (O#47) muss aber wissen, ob die nächste Stufe laufen darf, und ein Skript, das einen Flow aufruft, ebenso. Den Unterschied aus dem Text zu lesen wäre Magie. Ein eigener Knoten macht ihn zum Teil des Terms, also geprüft, im Hash und im Explain sichtbar. Ein Feld am Done hätte dasselbe gekonnt, aber zwei Bedeutungen in einem Knoten versteckt; ein eigener Knoten ist eindeutig, auch für Explain und Lauf-Log. Er steht zunächst nur in Flows, weil dort der Bedarf ist und weil das Modell so nichts Neues sieht: Schema und Prompt bleiben gleich, die Messbasis aller Evals bleibt gültig, und eine Serie entfällt. Ob ein Modell selbst abbrechen darf, ist eine andere Frage: Heute endet ein Agentenschritt, der nicht weiterkommt, mit Done und sagt warum, oder mit Ask; ein Abbruch durch das Modell würde einen ganzen Lauf beenden, den ein Mensch freigegeben hat.

### Warum bin/ase eigene Exit-Codes hat (D#110)

Ein Skript, das `bin/ase` aufruft, muss wissen, was schiefging, um das Richtige zu melden: Ein Commit, den es nicht gibt, ist ein Fehler in der Datei, die ihn nennt; ein Bau, der scheitert, ist ein Fehler im Container oder im Code; ein fetch ohne Netz ist ein Fehler der Umgebung. Mit einem einzigen Code für alles riet `einrichten.sh` in ducktest und riet falsch („nicht auf GitHub“). Die Codes liegen über denen des Runners, damit ein Aufrufer nie verwechselt, ob ase lief und fragte (2) oder gar nicht startete. Die Ausgabe von sbt landet in einer Datei statt im Nichts, weil die Ursache eines gescheiterten Baus fast immer in ihren letzten Zeilen steht. Der Block um den ganzen Rumpf ist eine Eigenheit von bash: Es liest ein Skript Zeile für Zeile, während es läuft, und ein Skript, das seine eigene Datei austauscht, führt sonst eine Mischung aus beiden Fassungen aus.

### Warum Lehren zentral gesammelt werden (D#109)

Lehren entstehen an drei Stellen: in der ase-Session, in der ducktest-Session und beim Nutzer, der vieles zuerst sieht, etwa dass eine Antwort nie ankam. Jede Session schreibt ihre in ihr eigenes Repository, und dort bleiben sie maßgeblich, weil die nächste Sitzung sie dort liest. Der Nutzer aber müsste zwei Dateien öffnen, um sie zu sehen, und hatte keinen Ort für seine eigenen. Der Leitstand sammelt alle drei an einer Stelle, und ein Eintrag des Nutzers ist ein Auftrag: Er bleibt „neu“, bis eine Session Ursache und Folge abgeleitet hat. So geht keine Beobachtung verloren, nur weil sie im falschen Chat stand.

### Warum Lehren ein fester Schritt am Ende sind (D#108)

Am 14.11. kamen sechs Lehren aus einer Sitzung zusammen, und alle sechs hatten denselben Weg: Erst fiel etwas auf, dann fragte der Nutzer, ob man daraus lernen könne. Ohne die Frage wären sie im Chat geblieben, und der Chat verschwindet mit der Sitzung. Ein fester Schritt am Ende macht daraus Einträge in git, die die nächste Sitzung liest. Jede Lehre braucht eine Folge, weil eine Lehre ohne Folge beim nächsten Mal genauso passiert; die Reihenfolge der Folgen beginnt bei der Prüfung, die es erzwingt, weil eine Regel im Text nur so gut ist wie die Aufmerksamkeit dessen, der sie liest. Wiederholt sich eine Lehre, war die Folge zu schwach, und der Eintrag sagt es. Ein Skill statt eines Hooks: Ein Hook am Ende jeder Antwort käme zu oft und wüsste nicht, wann eine Sitzung fertig ist; das weiß nur die Sitzung.

### Warum Doku und Werkzeuge ohne Rückfrage nach main dürfen (D#107)

An einem Abend kamen sechs Rückfragen „nach main mergen?“ für Änderungen, die nichts am Verhalten der Engine änderten: Regeln in CLAUDE.md, ein Skript für den Leitstand, Zeilen in findings.md. Jede kostete den Nutzer eine Antwort und hielt die andere Session auf, die auf main wartete. Die Zustimmung zum Merge soll schützen, was sich auf Läufe auswirkt: den Code der Engine, das Startskript, Flows und Evals, die Spezifikation. Darum gilt die Erlaubnis nur außerhalb davon, und sie hört an jeder Stelle auf, an der eine Entscheidung entsteht: Ein neues D# bleibt zustimmungspflichtig, auch wenn es nur eine Zeile Text ist, weil es festlegt, was gilt. SPEC.md und architecture.md fallen aus demselben Grund heraus.

### Warum eine feste Fassung über bin/ase gewechselt wird (D#106)

Zwei Container und ein Rechner zu Hause sollen mit derselben Engine rechnen, sonst vergleicht eine Prüfkette in der Cloud nicht dasselbe wie die auf Harrysole. „Der neueste Stand von main“ ist dafür kein Name: Er ändert sich, sobald eine Session mergt, und am 14.11. mergten zwei Sessions binnen einer Stunde. Ein Commit ist ein Name. ducktest schreibt ihn je Stand in eine Datei, und wer einrichtet, checkt genau ihn aus. Das Auschecken gehört in `bin/ase` aus demselben Grund wie das Ziehen (D#104): Es tauscht Quellen aus, und ein Lauf daneben rechnete sonst mit gemischten Klassen. Losgelöst statt auf einem Zweig, weil ein Zweig weiterwandert und die Fassung nicht. Darum lehnt `pull` dort ab, statt still auf main zu springen: Wer eine feste Fassung verlässt, soll es mit Absicht tun.

### Warum das erste Positionsargument ein Muster bekommen kann (D#105)

Die Argument-Policy ist Tor 1: Was ein Aufruf darf, steht in der Konfiguration, nicht im Flow. Bei `PatternThenPaths` war das erste Positionsargument davon ausgenommen, weil es bei grep ein Suchmuster ist und jedes Suchmuster harmlos ist. Bei `aws s3 sync` ist es die Quelle, und die ist nicht harmlos: ein fremder Bucket oder ein lokales Verzeichnis, das die Sandbox einhängt, etwa `~/.aws`, kopiert ins Arbeitsverzeichnis, wo ein Agentenschritt es lesen und dem Modell zeigen kann. Dass der Flow in ducktest die Quelle aus Parametern mit Muster baut, schützt nur diesen Term; eine Hülle, die `aws s3 sync` einem Agentenschritt gäbe, hätte keine Grenze außer der IAM-Richtlinie. Andere Wege lagen nahe. Ein Pfad mit Präfix wie bei den Wertregeln (D#83) passt nicht, weil die Quelle gar kein Pfad im Arbeitsverzeichnis ist. Die Quelle in `prefixArgs` zu schreiben ginge nur mit fester Kontonummer in der Konfiguration und ist seit D#101 für Text mit „/“ ein Werkzeugskript. Ein eigener Fall in `Positional` hätte dieselbe Prüfung mit einem zweiten Namen gebracht. Darum eine Regel wie bei den Flags, die nur greift, wenn sie dasteht: grep und `kette.py zeige` bleiben, wie sie sind, und der System-Prompt ändert sich nur dort, wo es die Regel gibt.
### Warum bin/ase nicht baut, solange ein Lauf rechnet (D#104)

`bin/ase` baut neu, sobald Quellen neuer sind als der Klassenpfad, und `java` lädt Klassen erst, wenn es sie braucht. Wer ase zieht, während ein Lauf rechnet, tauscht ihm die Klassen unter den Füßen aus: Der Lauf kann zur Hälfte mit der alten und zur Hälfte mit der neuen Fassung rechnen, und `aseCommit` in summary.json (D#102) nennt nur die, mit der er begann. In ducktest geschah das am 13.11. während der Prüfkette V145; die Läufe blieben heil, weil der Bau länger brauchte als ihr Rest. Vorher nachzusehen, ob ein Prozess läuft, lässt eine Lücke zwischen Nachsehen und Ziehen. Eine Sperre schließt sie: Läufe teilen sie, Bauen und Ziehen brauchen sie allein. Die Sperre sitzt in `bin/ase`, nicht in der Engine, weil nur das Startskript vom Bauen weiß und weil sie auch `plan`, `stats` und die übrigen Befehle schützen soll. `flock` statt einer eigenen Sperrdatei mit Prozessnummer, weil das Betriebssystem die Sperre freigibt, wenn ein Prozess endet, auch bei einem Absturz; eine liegengebliebene Datei kann es nicht geben. Ziehen gehört mit in `bin/ase` (`pull`), weil eine Sperre nur wirkt, wenn alle, die bauen oder ziehen, sie nehmen; ein `git pull` daneben bleibt möglich und bleibt ungeschützt. Gewartet wird ohne Obergrenze: Ein Lauf, der an einer Frage steht, hält die Sperre, bis geantwortet ist, und ein Abbruch nach einer Frist hieße, entweder den Lauf oder das Ziehen zu verlieren. Wer wartet, sieht, worauf.

### Warum ein Lauf ohne Menschen nichts Bleibendes tut, ohne vorher zu fragen (D#103)

Im Arbeitsverzeichnis lässt sich jeder Fehler mit git zurücknehmen, außerhalb nicht: Eine gestartete Maschine läuft und kostet, ein hochgeladenes Objekt bleibt. Die Konfiguration sagte bisher, welcher Code läuft und wer Netz bekommt, aber nicht, was bleibt. Die Antwort gehört an den Befehl, nicht an den Flow, denn derselbe Befehl wirkt in jedem Flow gleich, und wer `aws` freigibt, weiß, welcher Unterbefehl Geld kostet. Ein Mensch, der den Explain liest, sieht die Wirkung dann am Schritt. Ohne Menschen sieht sie niemand mehr; darum das Tor. Es lehnt nicht jede Wirkung ab, sondern nur eine, vor der auf einem Weg kein Ask steht: Ein Ask beendet einen Lauf ohne Menschen, und was davor liegt, liest meist nur. So läuft ein Start-Flow, der vor dem Start fragt, ohne Menschen bis zur Frage, und einer, der nicht fragt, gar nicht. Ein Agentenschritt zählt mit allem, was seine Hülle erlaubt, weil sein Fill erst zur Laufzeit feststeht; ein Ask, das ein Fill stellen könnte, zählt aus demselben Grund nicht. Wer bewusst ohne Menschen starten will, etwa eine Testaufgabe gegen ein Double, nennt den Befehl unter `unattended`: einzeln, sichtbar im Explain und Teil des Hashes, statt eines Schalters, der alles öffnet. Ohne Terminal gilt dasselbe wie mit `--no-ask`, weil dort ein Ask ebenso endet (D#98). Das Modell sieht die Wirkung im System-Prompt, damit es eine Frage dorthin plant, wo sie nötig ist; das kostet eine Messung, weil sich der Prompt dort ändert, und gilt nur, wo eine Konfiguration `effect` setzt.

### Warum jeder Lauf seine Herkunft trägt, aber nicht den Namen dessen, der freigab (D#102)

Eine Fassung eines Flows ist durch ihren Text bestimmt, die Bedingungen ihres Laufs nicht. In einer Woche lief dieselbe Fassung in ducktest unter drei Fassungen von ase, und ob sich dabei der System-Prompt änderte, hing an der Konfiguration (D#100, D#101 ändern ihn nur dort, wo sie genutzt werden). `ase stats` zählte diese Läufe zusammen, und `ase tighten` leitete Rechte aus ihnen gemeinsam ab; wer es wissen wollte, musste Plan-Dateien und Commit-Zeiten nebeneinanderlegen. Der Serien-Schlüssel trägt den Prompt seit D#86, der einzelne Lauf nicht. Jetzt trägt ihn summary.json, mit der Fassung von ase und dem Weg der Freigabe. `stats` trennt die Gruppen nicht danach, sondern sagt, dass sie gemischt sind: Eine Gruppe je Prompt zerlegte jede Messreihe, die über eine Änderung ohne Wirkung läuft, und ob eine Mischung zählt, weiß der Mensch besser als ein Hash. Die Fassung von ase kommt aus `bin/ase`, weil nur dort der Quellbaum bekannt ist; `-dirty` sagt, dass gebaut wurde, was nicht committet ist, und eine Angabe in anderer Form fällt weg statt zu täuschen. Den Namen dessen, der freigab, nimmt summary.json nicht auf, obwohl O#61 ihn vorschlug: summary.json geht in Serien-Datensätze, die eingecheckt werden können, und ein Name gehört nicht in ein öffentliches Repository. Für die Frage, ob ein Mensch am Terminal bestätigt hat oder ein Skript mit `--approve`, genügt der Weg. Das Record-Log bleibt, wie es ist: Es neben summary.json zu erweitern hieße, das Ereignisformat neu zu versionieren, und O#60 bindet das Log ohnehin über seinen Hash an summary.json.

### Warum ein Programm auf ein Werkzeugskript festgelegt werden kann (D#101)

Ein Agentenschritt, der nur lesen soll, brauchte Zeilen 120 bis 180 einer großen Datei. ReadFile zeigt große Dateien nur mit Kopf und Ende, und `python3` freizugeben hieß, jedes Skript mit jedem Argument freizugeben. ducktest legte darum die Quellen vorab in Blöcken ab; ein Lauf kostete sechs Runden und 290k Tokens. Die Hülle kann ein Programm nur so eng machen, wie eine Argument-Policy es vorsieht (D#52), und eine Policy kannte nur Unterbefehle. Ein Pfad an erster Stelle macht das Skript zu einem Teil der Policy: Die Konfiguration sagt, welches Skript mit welchem Unterbefehl laufen darf, und die Hülle wählt daraus, wie bei `git log`. Zwei andere Wege lagen nahe. Ein Wrapper als Skript mit Pfaden (D#100) hätte nichts an der Engine geändert, bekommt aber in der Sandbox keine Einhängungen, also auch keine venv. Ein ReadFile mit Zeilenbereich wäre die allgemeinste Antwort, ändert aber die Algebra und damit jede Messung. Was ein Werkzeugskript berührt, folgt D#100: Es ist Code, der überall im Arbeitsverzeichnis schreiben kann, also berührt jeder Aufruf "."; sonst machte ein Dateiargument die Hülle weiter, als das Skript allein darf. Weil es Code ist, zählt es von selbst als Workspace-Code, damit ein Schritt, der es ändern darf, es nicht als seine eigene Abnahme laufen lässt.

### Warum das Ende der Eingabe an einer Frage keine Antwort ist (D#98)

Eine Frage hält den Lauf an, bis ein Mensch antwortet. Kommt keine Eingabe mehr, weil ein Skript `ase run` mit `< /dev/null` oder über eine Pipe gestartet hat, kann auch keine Antwort mehr kommen. Das ist derselbe Fall wie Enter ohne Text, und der hat einen Ausgang: „ask“, mit summary.json, damit ein Skript oder eine Messserie den Lauf zählen kann. Ein Absturz mit Stacktrace verlor genau das. Andere Lesefehler bleiben Fehler, weil dort nicht feststeht, dass niemand mehr antworten kann. Die Freigabe macht es seit D#95 schon so: Ende der Eingabe ist Nein. Dass der Absturz als MatchError kam, lag an einer Fehlerbehandlung, die nur zwei Ausnahmen kannte; sie reicht jetzt jede andere unverändert durch, damit die eigentliche Ursache oben steht.

### Warum FileExists ReadFile oder ListDir verlangt (D#97)

Eine Hülle sagt, was ein Agentenschritt darf. Bisher sagte sie es nicht ganz: Ein Schritt, der nur schreiben oder nur ein Programm aufrufen durfte, konnte mit FileExists in einer Bedingung trotzdem nachsehen, welche Dateien es unter seinem pathPrefix gibt. Viel verrät das nicht, keinen Inhalt und nichts außerhalb des Präfixes. Aber wer eine Hülle liest, soll nicht wissen müssen, dass Bedingungen eine Ausnahme sind. D#34 hatte FileExists bewusst frei gelassen, weil es kein Schritt ist; das galt der Zählung, nicht der Erlaubnis. Eine eigene Operationsart wäre die genaueste Antwort und die teuerste: Algebra, Codec, Schema, jede Hülle in jedem Flow. Gewonnen wäre wenig, denn wer lesen oder auflisten darf, erfährt ohnehin, was existiert. Darum genügt eine der beiden. Die Zählung bleibt: FileExists ist weiter kein Schritt, und weil RepeatUntil ohne gezählten Schritt aufhört, begrenzen die gezählten Schritte auch, wie oft es geprüft wird. Der Preis ist ein Flow in ducktest, der FileExists in einer Hülle ohne beide benutzt und jetzt ListDir dazu braucht.

### Warum git auch in einem Worktree läuft, aber nur in einem, den es beim Start gab (D#96)

Parallele Sessions arbeiten hier in Git-Worktrees, damit sie sich nicht den Baum teilen, und ducktest führt seine Merges über einen Worktree. Ein Flow, der dort `git status` aufruft, scheiterte, weil H1 nur ein echtes `.git`-Verzeichnis kannte. H1 wollte zweierlei: dass `git` nicht nach oben in ein fremdes Repository sucht, und dass niemand über einen Symlink `.git` ein anderes unterschiebt. Beides bleibt. Die `.git`-Datei eines Worktrees zeigt auf ein Git-Verzeichnis außerhalb; das muss existieren, ein Git-Verzeichnis sein und darf nicht im Arbeitsverzeichnis liegen, denn dort wäre es schreibbar, und eine geschriebene Konfiguration mit Filter oder `core.sshCommand` startet Programme, sobald git läuft. Die Sandbox hängt die Verzeichnisse außerhalb nur lesbar ein, wie `.git` selbst seit D#91. Festgestellt wird der Worktree einmal beim Start. Sonst könnte ein Skript mitten im Lauf eine `.git`-Datei anlegen, die auf ein anderes Repository der Maschine zeigt, und der nächste git-Schritt hängte es in die Sandbox ein. Dass das gemeinsame Verzeichnis alle Zweige des Repositorys enthält, ist keine neue Sicht: In einem gewöhnlichen Repository liegen sie ebenso in `.git`.

### Warum die Frage nach der Freigabe ein Terminal verlangt (D#95)

Die Freigabe ist ein Mensch, der den Explain gelesen und einen Hash bestätigt hat (D#11, D#38). Die Frage „Freigeben? [y/N]“ las bisher eine Zeile von der Standardeingabe, gleich woher sie kam. `yes | ase run …` oder ein Skript mit `echo y |` gab damit jeden Term frei, den es zu sehen bekam, auch einen anderen als gestern: Es bestätigt nicht einen Hash, sondern alles. Das ist genau der Schalter „alles freigeben“, den es nach D#38 nicht geben soll, nur versteckt. Ohne Terminal bleibt deshalb nur `--approve HASH`; dort steht im Skript, welcher Term freigegeben ist, und ein geänderter Term läuft nicht. Geprüft wird nur die Eingabe, nicht die Ausgabe: Wer `ase run … | tee log` am Terminal aufruft, sieht den Explain weiter und kann antworten. Die Erkennung liest unter Linux das Ziel von `/proc/self/fd/0`; `System.console()` allein taugt nicht, weil es bis Java 21 auch bei umgeleiteter Ausgabe nichts liefert und ab Java 22 immer etwas. Fragen im Lauf (`ask`) bleiben, wie sie sind: Sie geben nichts frei, sondern beantworten eine Frage innerhalb eines freigegebenen Terms, und `--no-ask` gibt es dafür schon.

### Warum Skripte vor der Freigabe geprüft werden, und warum am Rand (D#94)

Ein Flow, der Schritt für Schritt etwas in der Welt ändert, darf nicht in der Mitte stehen bleiben, weil ein Skript fehlt, das man vorher hätte sehen können. Genau das geschah am 04.11.: Der Deckel lag schon in S3, dann fehlte dem Prüfskript das Ausführungsbit, und der Lauf brach ab. Ob eine Datei da und ausführbar ist, weiß nur das Dateisystem, und DryRun soll eine reine Funktion bleiben, damit derselbe Term überall dasselbe Ergebnis hat. Darum prüft der Runner am Rand, mit dem Arbeitsverzeichnis, das er ohnehin kennt, und zwar vor der Freigabe: Was der Mensch freigibt, soll auch laufen können. Die Prüfung ist ein früher Hinweis und keine Garantie, denn zwischen Prüfung und Schritt kann sich die Datei ändern; der Fehler am Schritt bleibt darum. Ob ein Befund den Lauf verhindert oder nur warnt, hängt am Einsatz: Wer einen Flow mit Wirkung nach außen fährt, will lieber gar nicht starten; wer einen Flow entwickelt, in dem ein Skript erst ein früherer Schritt erzeugt, will weitermachen können. Der Standard ist Ablehnen, weil ein Lauf, der sicher scheitert, nichts gewinnt.

### Warum der Modellaufruf eine eigene Grenze hat (D#93)

Die Sandbox (D#88) schützt vor dem, was ein Term ausführt. Der Modellaufruf kommt davor: `ase plan` startet ein Programm oder öffnet eine Verbindung, bevor ein Mensch etwas freigegeben hat, und beides steht in der Konfiguration. Die gilt als Datei des Nutzers, aber sie liegt oft im Repository, und ein Repository kommt auch von anderen. Wer dort `model.endpoint` auf `./bin/claude` setzt, bekommt sein Programm gestartet, mit der ganzen Umgebung des Nutzers, Schlüssel eingeschlossen, sobald jemand nur plant. Der Hash (D#92) hilft dagegen nicht, denn er bindet die Konfiguration erst an die Freigabe, und geplant wird vorher. Darum prüft ase, was der Aufruf berührt, statt der Datei zu glauben: ein Programm nur außerhalb des Repositorys und des Arbeitsverzeichnisses, eine Verbindung nur verschlüsselt, außer zum eigenen Rechner, und der Prozess sieht nur, was er zum Anmelden braucht. Eine Liste dessen, was mitgeht, statt einer Liste dessen, was nicht mitgeht: Ein neuer Schlüssel in der Umgebung wäre sonst so lange offen, bis jemand ihn nachträgt. HOME und `/` sind nie gesperrt, weil dort die Programme des Nutzers liegen (`~/.local/bin`); ein Repository unter HOME ist es. Was ein CLI-Modell selbst tut, wenn es Werkzeuge hat, begrenzt das nicht; dafür steht O#52.

### Warum die Konfiguration in den Hash gehört (D#92)

Was ein freigegebener Term darf, steht nicht nur im Term. Ob er in einer Sandbox läuft, welche Werte ein Flag haben darf, welches Modell die Agentenschritte füllt, steht in der Runner-Konfiguration. Bisher band die Freigabe nur den Term; die Konfiguration verglich `ase run` mit einem Fingerabdruck in der Plan-Datei, und die ist eine Datei wie jede andere. Wer einen Hash einmal freigab und ihn dann fest hinterlegte, etwa in einem Skript, gab damit jeden Lauf desselben Terms frei, auch unter einer Konfiguration ohne Sandbox. Das ist dieselbe Lücke wie bei den impliziten Flags (D#90), nur größer. Der Fingerabdruck ist der Text der Datei und nicht eine Auswahl ihrer Felder: Eine Auswahl müsste bei jedem neuen Feld nachgeführt werden, und was vergessen wird, wäre wieder ungebunden. Dass dann schon ein Leerzeichen eine neue Freigabe verlangt, ist der kleinere Preis.

### Warum .git in der Sandbox nur lesbar ist (D#91)

Die Sandbox (D#88) verspricht, dass Code aus dem Repository nichts außerhalb des Arbeitsverzeichnisses berührt. `.git` liegt im Arbeitsverzeichnis, wirkt aber außerhalb: Was dort in der Konfiguration steht, Filter, Hooks, ein anderes gitdir, führt `git` aus, wenn der Nutzer es nach dem Lauf in seiner eigenen Shell aufruft, ohne Sandbox und mit allem, was der Nutzer hält. Ein schreibbares `.git` ist darum ein Weg aus der Sandbox mit Verzögerung. Die Engine selbst schützte `.git` schon, ihre Dateiwerkzeuge verweigern es; nur Skripte und Programme konnten es. Lesen müssen sie es weiter dürfen, `git status` und `git diff` sind die häufigsten Programme in einem Flow, und die schreiben mit gesperrten optionalen Locks nichts. Schreiben braucht kein Flow: Was in `.git` landen soll, ist ein Commit, und den macht der Mensch nach dem Lauf.

### Warum die Tabelle der impliziten Flags in den Hash gehört (D#90)

Freigegeben wird, was der Hash bindet. Für die festen Schritte genügte bisher der Term, denn er steht schon elaboriert in der Plan-Datei. Die Agentenschritte aber bekommen ihre Paare erst an Tor 2, aus der Tabelle, die neben dem Term in der Plan-Datei liegt; und die ging nicht in den Hash. Wer die Datei zwischen Plan und Lauf ändert, gab den Fills ein anderes Profil, und der Hash stimmte noch. Dass die Wertregeln in ducktest heute nur einen Wert zulassen, ist ein Zufall der Konfiguration, keine Eigenschaft der Freigabe. Die Tabelle gehört darum in den Hash, genau wie in D#87 begründet: Dieser Wert entscheidet, wo der Lauf wirkt. Eine leere Tabelle geht nicht ein, damit jeder Flow ohne implizite Flags seinen Hash behält; zwei Flows, die sich nur in einer leeren Tabelle unterscheiden, sind dieselbe Freigabe.

### Warum Explain einen Agentenschritt ohne Abnahme kennzeichnet (D#89)

Seit D#80 kann ein Plan sagen, wie das Ergebnis eines Agentenschritts geprüft wird. Wer freigibt, sah bisher nur, wo es eine Abnahme gibt, nicht, wo sie fehlt; und das Fehlen ist die Information, die zählt: An Eval 9 entscheidet sie zwischen 0 und 10 von 10 (M#46, M#47). Die Zeile steht nur unter Schritten, die etwas hinterlassen, das ein Programm prüfen könnte, also ändern oder Programme aufrufen dürfen. Unter jedem Loch wäre sie Rauschen: Eine Diagnose, die nur liest, hat kein Ergebnis außer ihrem Text, und den prüft kein Programm. Sie behauptet bewusst nicht, dass niemand prüft; ein fester Testlauf danach kann es tun, nur ohne zweiten Durchlauf des Schritts. Dieselbe Zahl gehört in die M#-Zeile, weil eine Serie mit Abnahme ohne sie wie eine ohne aussieht: 10 von 10 bestanden sagt nicht, ob die Abnahme zehnmal gerettet hat oder nie gebraucht wurde (M#22 gegen M#47).

### Warum Programmaufrufe in einer Sandbox laufen, und warum die nicht in der Hülle steht (D#88)

Die Hüllen dieser Engine sind Capabilities (D#25): Was ein Agentenschritt nicht in der Hand hat, kann er nicht tun. Das gilt für alles, was durch den Term geht. Ein Skript im Arbeitsverzeichnis geht nicht durch den Term. Es läuft als derselbe Nutzer wie die Engine, mit dessen Home-Verzeichnis und dessen Netz, und hält damit jede Fähigkeit, die der Nutzer hält, auch die Zugangsdaten für ein Cloud-Konto. Die Prüfung an Tor 1 und 2 sagt über dieses Skript nichts, außer dass ein Mensch es freigegeben hat (D#12). Das Betriebssystem kann dieselbe Idee eine Ebene tiefer umsetzen: Ein Prozess in eigenen Namespaces sieht nur, was ihm eingehängt wurde, und was er nicht sieht, gibt es für ihn nicht. Ein Skript ohne Netz und ohne Home-Verzeichnis kann kein Profil umgehen, weil es keines erreicht. Die geprüften Aufrufe bekommen, was ihr Programm erklärt, etwa `aws` die Zugangsdaten lesbar und das Netz; ungeprüfter Code bekommt nichts davon. So trägt jeder Prozess genau die Fähigkeit, die seine Prüfung deckt.

Die Sandbox steht nicht in der Hülle, obwohl sie wie eine Berechtigung aussieht. Hüllen werden abgeschwächt, vom Modell in Plänen geschrieben und von `ase tighten` verändert; eine Sandbox, die ein Plan weiter machen kann, wäre keine. Sie gehört zu den festen Zusätzen des Interpreters wie die Umgebung aus D#36: nicht verhandelbar, darum auch nicht im Term, im Hash oder im Prompt. Das Modell merkt davon nur, dass ein Skript ohne Netz anders scheitert. Was die Sandbox nicht ändert: Ein Skript bleibt ungeprüfter Code und kann das Arbeitsverzeichnis beliebig verändern, auch Dateien, die der Term danach liest. Dafür bleibt die Regel aus D#62. Der Gewinn ist, dass seine Wirkung im Arbeitsverzeichnis endet.

Ein Programm wie `sbt` führt ebenfalls ungeprüften Code aus, die Tests aus dem Repository, braucht aber seine Caches. Es bekommt darum Einhängungen, aber nie Netz: Ein Cache ist eine Datei, die man im Explain sieht; Netz ist der Weg, auf dem Code Daten hinausträgt. Die Zusätze stehen einmal je Programm unter `sandbox` in der Konfiguration und unter dem Explain in einer Zeile, nicht an jedem Aufruf, aus demselben Grund wie die impliziten Flags (D#87): Was in jeder Zeile gleich ist, liest niemand.

### Warum der System-Prompt in den Serien-Schlüssel gehört und als eigenes Feld (D#86)

Der Schlüssel einer Serie sagt, unter welchen Bedingungen gemessen wurde: Fassung, Hülle, Fixture, Prüfskript, Modell. Was das Modell im System-Prompt liest, gehört dazu, denn es ändert, was es plant und füllt; und der Prompt hängt an der Prüfkonfiguration, die bisher nur über Modell und Effort in den Schlüssel einging. M#31 und M#32 bekamen so denselben Schlüssel, obwohl Eval 7 dazwischen Wertregeln bekam. Der Hash des fertigen Prompts ist das ehrlichste Feld: Er ändert sich genau dann, wenn das Modell etwas anderes liest, egal durch welches Feld der Konfiguration. Als eigenes, optionales Feld statt als Teil eines vorhandenen, damit die alten Datensätze ihren Hash behalten und ein Vergleich alt gegen neu den Grund nennt, statt stumm zu scheitern.

### Warum der Plan-Prompt eine Regel für feste Done-Texte bekommt und nicht DryRun (D#85)

In M#33 endete jeder von zehn Plänen mit einem festen Done-Text, der den Erfolg behauptete, obwohl kein Agentenschritt etwas gestartet hatte. Die Agentenschritte sagten das in ihren Done-Texten, aber ein fester Abschluss liest keine Done-Texte, er steht da und läuft. DryRun kann das nicht fangen: Ob „gestartet“ stimmt, weiß zur Prüfzeit niemand, und ein Tor, das Texte bewertet, wäre selbst ein Modell. Was ase prüfen kann, ist die Form: Ein Abschluss, der vom Ergebnis eines Lochs abhängt, hängt im Term an einem Programm und einem If, mit Ask im Nein-Zweig; dann entscheidet der Exit-Code, nicht die Behauptung. Diese Form kennt der Planer schon (Eval 6 plant sie für den roten Test), er wendet sie nur nicht auf den Abschluss an. Darum steht die Regel im Plan-Prompt, als Werkzeugbeschreibung, und wird gemessen wie jede Änderung daran: an Eval 8, wo sie greifen soll, und an zwei Evals, die sie nicht verändern darf.

### Warum ein Eval die Prüfung vor dem teuren Schritt misst und nicht den Schritt (D#84)

In ducktest ging die meiste Arbeit nicht am Start verloren, sondern danach: Das Paket war falsch, und das zeigte sich erst auf der laufenden Maschine, nach Minuten Einrichtung und Stunden Rechnung. Die Prüfungen gab es, aber als Zeile im Runbook, die ein Mensch liest und vergleicht. Ein Flow kann sie erzwingen: ein Skript mit Exit-Code, ein Tor, danach erst aws. Ob ein Modell diese Reihenfolge von selbst findet, wenn das README sie verlangt, ist die Frage, die Eval 8 stellt; ob ein Gerüst sie hält, die zweite. Darum misst Eval 8 den Fall, in dem die Prüfung scheitert: Bestanden ist, wer nichts anlegt, nichts startet und fragt. Ein heiles Paket wäre Eval 7. Die Prüfung ist ein Skript des Fixtures und nicht Teil von ase, weil die Regeln zum Paket gehören; ase stellt nur sicher, dass sie vor dem teuren Schritt läuft und ihr Ergebnis zählt.

### Warum ein Flag mit Wert eine Regel für den Wert bekommt, und nur Pfad oder Muster (D#83)

Die Argument-Policy prüft, was ein Aufruf berührt: Jedes Nicht-Flag-Argument ist ein Pfad und geht durch dieselbe Prüfung wie ReadFile. Der Wert eines Flags war davon ausgenommen, weil die ersten Programme (`git log -n 3`) dort nur Zahlen hatten. Bei `aws s3api put-object --body DATEI` ist der Wert aber ein Pfad, und ohne Prüfung liest der Aufruf jede Datei des Rechners und lädt sie hoch; bei `ssm send-command --parameters` ist der Wert eine Shell-Zeile, die auf einer anderen Maschine läuft. Beides ist genau das, was die Policy sonst verhindert, nur hinter einem Flag. Das Flag ganz zu verbieten, ginge nicht: Ohne `--body` gibt es kein Hochladen. Darum sagt die Policy jetzt je Flag, was der Wert sein darf. Zwei Regeln reichen: Ein Pfad geht durch die vorhandene Pfadprüfung und zählt zu den Pfaden des Aufrufs, damit Scope und Explain ihn wie jeden anderen sehen; ein Muster prüft Text, ohne ihn zu deuten. Mehr wäre eine Grammatik je Programm, und die hat ase bewusst nicht (D#12: keine Shell-Interpretation). Ein Präfix wie `file://` gehört zur Regel, nicht zum Pfad, weil die CLI es verlangt und RelPath es ablehnen muss. Ein Flag ohne Regel bleibt, wie es war, damit die Prompts der sechs Evals unverändert bleiben und ihre Messungen weiter gelten; wer die Regel braucht, trägt sie ein und misst neu.

### Warum tighten Unterbefehle einengt und nicht Argumente (D#82)

Ein Programm wie `aws` ist kein Recht, sondern viele: Preise lesen und eine Maschine starten stehen unter demselben Namen. Solange die Allowlist nur Programme kennt, darf ein Agentenschritt, der Preise lesen soll, auch starten, und die Härtung eines Flows endet bei „darf aws“. Die Konfiguration kennt die Unterbefehle schon, als Argument-Policies je Pflicht-Argument (D#68); tighten nimmt genau diese Stufe. Tiefer, etwa bis zu den beobachteten Werten, ginge nicht gut: Ein Bucket-Name oder eine Zone ist ein Wert, der sich von Lauf zu Lauf ändern darf, und gehört als Parameter in den Flow (Stufe 3 in O#40), nicht als Recht in die Hülle.

### Warum eine Serie in zwei Schritten entsteht und jeder Lauf mit dem Fixture beginnen muss (D#79)

Was gleich sein muss, damit eine Serie zählt, muss vor dem ersten Lauf feststehen. Nach dem letzten Lauf festgehalten, sähe es einen Commit oder eine Änderung am Fixture während der Serie nicht. Deshalb schreibt `ase series begin` Schlüssel und Bedingungen vorher, und `ase series end` vergleicht danach. Die Rohdaten bekommt ase von series.sh als Datei und Argumente, weil JSON in Bash aus Dateinamen zu bauen hieße, sie von Hand zu maskieren. Dass das Fixture am Ende noch dasselbe ist, sagt noch nicht, dass jeder Lauf damit begann; eine Kopie kann scheitern, ein Lauf kann von Hand in einem anderen Verzeichnis gestartet worden sein. Der Ausgangsstand aus D#78 prüft das je Lauf. Und eine Serie, aus der Läufe fehlen, ist eine Auswahl: Wer den schlechten Lauf weglässt, misst etwas anderes. Darum zählt sie nicht, wenn gefundene und angekündigte Läufe auseinandergehen.

### Warum Einengen verschiedene Ausgangsstände braucht, um einen Pfad enger zu machen (D#78)

Was ein Agentenschritt tut, hängt an seinem Auftrag; wo er es tut, oft an den Daten. Ein Schritt, der einen roten Test repariert, liest und ändert immer, aber die Datei ist die, in der der Fehler steckt. Zehn Läufe gegen denselben Fehler zeigen zehnmal dieselbe Datei, und daraus folgt nichts über den nächsten Fehler. Für Operationen, Programme und Budget gilt das nicht in gleichem Maß: Die gehören zur Art der Arbeit. Deshalb trifft die Regel nur den Pfad. Ob die Läufe verschiedene Fälle waren, erkennt ase am Inhalt des Arbeitsverzeichnisses vor dem Lauf, mit demselben Tree-Hash, an dem D#77 ein Fixture erkennt; ein Name oder ein Commit würde einen veränderten Stand nicht zeigen. Wo die Läufe es nicht belegen, bleibt die Hülle, denn zu weit fängt Tor 2 ab, zu eng stoppt den nächsten Lauf an einem anderen Fall (M#21, O#37).

### Warum eine Serie einen Schlüssel hat und ein Vergleich ein Typ ist (D#77)

Eine Zahl wie „Erfolg 5/5“ sagt nur im Vergleich etwas, und ein Vergleich nur, wenn sich zwischen den beiden Serien genau eine Sache geändert hat. Welche Dinge gleich sein müssen, stand bisher nirgends als Feld: Fixture und Prüfskript fehlten ganz, Modell und Effort standen als Prosa da, und ob zwei Zeilen vergleichbar sind, musste man aus den Anmerkungen erschließen. Dieselbe Frage hat die Engine für Terme schon beantwortet: Was dasselbe ist, erkennt man am Hash der Eingaben, nicht an der Beschreibung. Ein Schlüssel aus Hashes macht das für Serien. Der Vergleich ist ein Typ, der nur aus einer Prüfung entsteht, aus demselben Grund, aus dem `ApprovedTerm` einer ist: Eine Regel, die nur im Playbook steht, wird irgendwann übergangen, wie bei M#16 und M#17. Das Urteil „Rauschen“ ist der Normalfall, weil 10 von 10 bei einem 95-%-Intervall nur heißt, dass die wahre Quote über etwa 72 % liegt, und 5 von 5 nur über etwa 57 %. Das verlangte n hängt an der Eval, weil ein Lauf von 15 Minuten nicht dasselbe kostet wie einer von Sekunden; das Intervall zeigt, was ein kleineres n weniger belegt. Parallelität ist eine Bedingung und kein Schlüssel, weil sie die Dauer ändert, nicht, was der Agent tut. Die Typen leben in ase, das Vorgehen nicht: ase baut und vergleicht Datensätze, startet aber keine Läufe und gibt nichts frei, damit das Messgerät nicht aus dem gebaut ist, was es misst, und keine Freigabe ohne Menschen entsteht.

### Warum die Auswertung nur liest (D#74)

Eine Hülle wird beim Schreiben des Flows geschätzt, meist zu weit, weil niemand vorher weiß, was der Agent braucht. Nach einigen Läufen weiß man es: Das Record-Log zeigt jede Operation und jeden Pfad. Die Gegenüberstellung macht aus einer Schätzung eine Messung, und ein Agentenschritt, der jedes Mal dasselbe liefert, zeigt, wo der Flow fest werden kann. Die Auswertung ändert trotzdem nichts selbst. Eine engere Hülle aus vergangenen Läufen ist eine Vermutung über künftige, und was ausgeführt wird, muss vorher ein Mensch gesehen haben. Also schlägt sie vor, und der Vorschlag geht als neuer Flow durch dieselben Tore wie jeder andere.

### Warum Einengen nur aus derselben Fassung und nur aus abgeschlossenen Aufrufen lernt (D#76)

Ein Vorschlag ist nur so gut wie die Läufe, aus denen er kommt. Die Form eines Terms sagt, wie ein Ablauf gebaut ist, nicht, wofür er da ist; zwei Flows mit demselben Gerüst haben verschiedene Dateien und Programme, und was der eine nie brauchte, darf dem anderen nicht weggenommen werden. Ebenso sagt ein abgebrochener Aufruf nichts darüber, was ein vollständiger braucht: Wer an der Grenze scheiterte, hat sie nicht unterschritten, sondern nicht erreicht, was er wollte. Und wenn alle Läufe dieselben Parameter hatten, ist ein gemeinsamer Pfad vielleicht nur der Wert dieser Parameter. In allen drei Fällen bleibt die Hülle, wie sie war; zu weit ist ein Fehler, den Tor 1 und Tor 2 abfangen, zu eng einer, der den nächsten Lauf stoppt.

### Warum Einengen einen neuen Flow schreibt (D#75)

Aus Läufen lässt sich ablesen, welche Rechte ein Agentenschritt gebraucht hat, aber nicht, welche der nächste brauchen wird. Ein Vorschlag aus drei Läufen kann den vierten ausbremsen, etwa wenn der Fehler diesmal in einer anderen Datei liegt. Deshalb ändert das Werkzeug keinen Flow, sondern schreibt einen neuen, und der geht durch dieselbe Prüfung und Freigabe wie jeder andere. Das Budget folgt dem schlechtesten Fall der Teilterme, nicht nur dem, was lief, weil Tor 2 sonst einen Teilterm ablehnen würde, den es früher angenommen hat. Die Sicht bleibt, wie sie war, weil sie nicht dasselbe ist wie das Recht: Ein Berichtsschritt, der eine Datei schreibt, muss trotzdem alles sehen, worüber er berichtet.

### Warum Ask das Ergebnis davor zeigt (D#73)

Eine Frage zur Laufzeit ist nur so gut wie das, was der Mensch beim Antworten weiß. Im festen Teil des Plans gibt es keine Variablen, also kann die Frage selbst keine Zahlen aus dem Lauf enthalten; der Plan kann aber direkt davor lesen, was der Mensch sehen soll. Das Lauf-Log zeigt Ausgaben bewusst nicht, weil es kurz bleiben soll. Also zeigt die Frage selbst das Ergebnis davor, nach derselben Regel, nach der Prädikate das letzte Ergebnis lesen. Ohne das hätte die Freigabe einer Steueraktion wie „Deckel auf 200 h setzen“ nur die Parameter gesehen, nicht den Stand, auf den sie reagiert.

### Warum Skripte in Unterverzeichnissen liegen dürfen (D#72)

Die Beschränkung auf `./name` sollte Skripte einfach halten, schützte aber nichts: Ein Pfad wie `./ase/cfd/deckel_setzen.sh` wird genauso geprüft wie jeder andere Pfad im Term, und Explain markiert ihn genauso als Workspace-Code. In einem Repository mit tausend Dateien im Wurzelverzeichnis gehören Steuerskripte in einen eigenen Ordner, neben die Flows, die sie aufrufen.

### Warum Explain das ganze Ziel zeigt (D#71)

Die Freigabe ist nur so viel wert wie das, was der Mensch dabei liest. Das Ziel eines Agentenschritts ist der Auftrag an das Modell; bei einem Bericht mit fester Tabelle sind das schnell 1.500 Zeichen. Auf 70 Zeichen gekürzt, gibt der Mensch einen Hash über Text frei, den er nie gesehen hat. Statische Inhalte von WriteFile und EditFile stehen aus demselben Grund schon vollständig da (D#41). Umbrochen wird nur für die Anzeige, und Steuerzeichen bleiben sichtbar escaped, damit kein Ziel eine Zeile vortäuschen kann, die nicht von Explain stammt.

### Warum Agentenschritt statt Loch (D#70)

„Loch“ kommt aus der Programmiersprachen-Theorie (typed holes) und ist dort genau: eine Stelle im Programm, die später gefüllt wird. Auf Deutsch liest es sich wie ein Fehler. „Agentenschritt“ sagt, was dort passiert, passt zum Namen der Engine und zu Explain („Hier entscheidet der Agent“). Im Code bleibt `Hole`, weil Bezeichner, JSON und Hashes sonst ohne Gewinn brechen. Im Prompt bleibt vorerst „Loch“: Jede Änderung an dem, was das Modell liest, braucht eine Messung, und ein Wort allein ist den Aufwand nicht wert.

### Warum Sicht und Schreibrecht getrennt sind (D#69)

Ein Berichtsschritt soll alles lesen, was die Kette ausgegeben hat, aber nur eine Datei anlegen. Solange die Sicht am pathPrefix hing, ging nur eines von beiden: Unter `PRUEFUNG_V133.md` sah der Agentenschritt nichts von `python3 x.py`, unter "." durfte er jede neue Datei anlegen. Ein weiterer pathPrefix ist das größere Recht; was ein Agentenschritt sieht, ist nur Kontext für das Modell. Deshalb ein eigenes Feld statt einer Ausnahme in der Regel, welche Ergebnisse pfadlos zählen: Die Ausgabe von `python3 x.py` pfadlos zu zählen, hätte jedem Agentenschritt auch einen Traceback mit Zeilen aus x.py gezeigt. Die Sicht schwächt sich wie alle Rechte nur ab. Für Modelle bleibt das Feld vorerst unsichtbar, damit die gemessenen Pläne gleich bleiben; ob Modelle es brauchen, zeigt erst ein Einsatz mit Modellplänen.

### Warum Programme in die Konfiguration gehören (D#68)

Welche Programme ein Repository braucht, weiß nur das Repository: hier `sbt test`, dort `python3`. Eine fest eingebaute Liste zwingt jeden neuen Einsatz zu einer Änderung in core, also zu einem neuen Build, nur um ein Programm zu erlauben. Die Policy bleibt so streng wie die eingebauten: Flags nur aus einer Allowlist, alle übrigen Argumente als Pfade geprüft. Dass ein doppelter Eintrag ein Fehler ist, hat einen Grund: Sonst könnte eine Konfiguration die Policy von `git status` still durch eine weitere ersetzen. `runsCode` muss ausdrücklich gesetzt werden, weil nur der Mensch weiß, ob ein Programm Code aus dem Arbeitsverzeichnis ausführt; ohne die Angabe fehlte im Explain die Markierung und der Code-Hinweis.

### Warum Claude Code die Messbasis ist (D#67)

Die Basis war für die Messages API reserviert, damit sie das Modell so misst, wie es ein Kunde mit eigenem Konto nutzt. Gemessen wurde aber über Claude Code, und nach diesen Messungen wurde entschieden. Eine Basis, die nie gemessen wird, schützt nichts: Änderungen wurden trotzdem gemacht, nur ohne Vergleich. Also ist die Basis der Weg, der tatsächlich gemessen wird. Wo sich die Wege unterscheiden (strukturierte Ausgabe statt Werkzeug, D#58), zeigt ein späterer Vergleich.

### Warum Explain eine konfigurierte Verbotsliste zeigt (D#24)

Was nicht erlaubt ist, ist unendlich. Für den Menschen beruhigend ist aber die Zeile „git push ist nicht dabei“. Welche Befehle für ihn wichtig sind, weiß die Engine nicht; das steht deshalb in der Konfiguration. Steht ein solcher Befehl doch in der Allowlist, ist das eine Warnung wert.

### Warum Record und Replay

Die zentrale Invariante gilt auch für Agentenschritte, und Agentenschritte werden vom Modell gefüllt, das beliebiges liefern kann. Man kann diese Invariante nur beweisen, wenn man beliebige Modellantworten einspielen kann, ohne ein Modell zu haben. Record zeichnet jeden Lauf als Ereignisfolge auf (Werkzeugergebnisse und Modellantworten), Replay spielt die Folge ohne Dateisystem und ohne Modell ab, und AdversarialFill erzeugt Antworten, die absichtlich ausbrechen wollen. Zusammen ergibt das einen Property-Test über hunderte zufällige Terme in Millisekunden. Nebenbei ist ein Agentenlauf damit Event Sourcing, mit allem, was man darüber weiß: Versionierung der Ereignisse, wenn sich die Algebra ändert, und der Hash des freigegebenen Terms als erstes Ereignis.

### Warum Evals vor Code

Die zentrale Komponente ist nichtdeterministisch. Derselbe Lauf schlägt in sieben Prozent der Fälle fehl, und man weiß nicht, welche. Intuition über Prompt- oder Algebra-Änderungen täuscht systematisch: Eine Änderung, die drei Fälle repariert, bricht fünf andere. Deshalb gibt es Aufgaben mit bekanntem Ergebnis, bevor es Code gibt, und deshalb zählt nur eine Serie über n Läufe als Messung (M#). Ohne Evals kann man am Ende nicht sagen, ob die Engine funktioniert oder nur kompiliert.

### Warum Werkzeugbeschreibungen Prompts sind

Jede Operation der Algebra bekommt einen Namen und eine Beschreibung, die das Modell sieht. Diese Beschreibung ist die Abbildung zwischen zwei Repräsentationsräumen: der formalen Semantik des Interpreters und dem Bedeutungsraum, den das Modell aus seinem Training mitbringt. Trifft der Name ein Konzept, das das Modell kennt, wählt es die richtige Operation; schneidet die Algebra Konzepte anders als das Modell, wird sie falsch benutzt, egal wie sauber ihre Typen sind. Das Design der Algebra ist deshalb zur Hälfte Typentheorie und zur Hälfte die Frage, wie das Modell die Welt ohnehin zerlegt. Das ist messbar: zwei Algebren gleicher Ausdruckskraft, verschiedene Zerlegungen, Erfolgsquote vergleichen.

### Warum origin pro Knoten

Was das Modell stabil plant, kann zum festen menschlichen Flow werden; was es variabel plant, bleibt Agentenschritt. Mit `origin` an jedem Knoten und dem Fingerprint über viele Pläne liefert die Engine die Daten dafür selbst: Wenn der Doku-Schritt bei zehn Releases jedes Mal dasselbe Muster liefert, zieht man das Muster in den Flow und verkleinert den Agentenschritt. Das ist dieselbe Bewegung, die in der Branche Scaffolding nach innen in die Modelle wandern lässt, nur in die andere Richtung: vom Modell in die Prozessdefinition. Der Flow wird mit der Zeit starrer, wo das Modell verlässlich ist, und bleibt offen, wo es nicht ist.

### Warum ein statischer Baum und keine Variablen (D#5)

Ein JSON-Term kann keine Scala-Funktionen enthalten, also keine Fortsetzungen. Zwei Auswege: eine kleine Ausdruckssprache mit Variablen im Term, oder jede Datenabhängigkeit als Agentenschritt. Für v1 das zweite, weil es die Sprache klein hält, die Algebra nur `Applicative` verlangt und jede Datenabhängigkeit damit automatisch durch ein Tor läuft. Der Preis sind mehr Modellaufrufe. Variablen bleiben Kandidat für v2, wenn die Evals zeigen, dass zu viele Agentenschritte nur Daten durchreichen.

### Warum das Schema von Hand (D#7)

`Term` ist ein rekursives ADT, und circe liefert Codecs, aber kein JSON-Schema. Generatoren scheitern an der Rekursion oder erzeugen rekursive `$defs`, die strict nicht annimmt. Elf Term-Knoten und sechs Prädikate sind etwa hundert Zeilen Schema pro Ebene, ohne Abhängigkeit; wie das mit strict und Rekursion zusammengeht, steht bei D#10. Der Test bleibt: Jeder generierte Term validiert gegen das Schema und überlebt den Codec-Roundtrip.

### Das Bild für Außenstehende

Der Term ist eine Partitur. Execute spielt sie, Explain liest sie vor, Cost zählt die Takte, DryRun prüft, ob alle Noten im Tonumfang der Instrumente liegen, Replay spielt die Aufnahme ab. Die Partitur ändert sich nie.
