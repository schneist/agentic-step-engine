# architecture.md

Nur Entscheidungen mit echten Alternativen und Umkehrkosten. Alles andere ist eine Zeile in findings.md. Begründung im Detail: context.md §8.

## D#1 Agentenschritte statt Per-Schritt-Schleife

Alternativen: (a) Per-Schritt: Modell liefert pro Runde einen kleinen Term, Engine führt aus, Ergebnis zurück. (b) Terme mit Agentenschritten. (c) Hybrid, erst a, dann b.
Gewählt: b. Nur so entsteht ein Plan, den man vorab prüfen und freigeben kann; a ist das heutige Tool-Use-Muster mit DryRun davor und bringt wenig Neues.
Umkehrkosten: hoch. Die Hüllen-Semantik, Tor 2, Record/Replay und die Evals bauen darauf auf.

## D#2 Ein Tool `submit_term` statt Tool pro Operation

Alternativen: (a) Ein Tool pro Operation (readFile, editFile, …), wie Modelle es gewohnt sind. (b) Ein Tool, das einen ganzen Term entgegennimmt. (c) Beides, mit Eval-Vergleich.
Gewählt: b, weil D#1 den Term braucht. Bekanntes Risiko: Modelle sind auf Einzel-Tools trainiert; die Trefferquote könnte niedriger sein. Wird mit Eval 1–6 gemessen; wenn schlecht, ist c der nächste Schritt.
Umkehrkosten: mittel. Modelladapter und Schema betroffen, Engine nicht.

## D#3 Shell mit Allowlist bereits in v1

Alternativen: (a) Nur Fake-Modell und Replay. (b) Nur Dateisystem. (c) Dateisystem plus Shell mit Allowlist.
Gewählt: c. Ohne Shell sind die Evals nicht realistisch (Tests laufen lassen, grep). Risiko begrenzt durch `AllowedCommand(binary, requiredPrefixArgs)`, keine Shell-Interpretation, Timeout, Ausgabelimit.
Umkehrkosten: niedrig. Shell ist eine Operation und eine Allowlist; entfernen ist leicht.

## D#4 Tagless-Final-Algebra plus Term-ADT als Doppelrepräsentation

Alternativen: (a) Nur Free-Monad/ADT. (b) Nur Tagless Final. (c) Beides, mit ToTerm und fromTerm als Brücke.
Gewählt: c. Das ADT ist nötig für Serialisierung und Inspektion; die Algebra für Interpreter-Komposition und eingeschränkte Teil-Algebren (Capabilities). Kiselyovs Final-Initial-Isomorphismus ist die theoretische Grundlage.
Umkehrkosten: hoch. Jeder Interpreter hängt daran.

## D#5 Statischer Baum ohne Fortsetzungen; Algebra verlangt nur Applicative

Alternativen: (a) Monadische Programme mit flatMap, nicht serialisierbar. (b) Variablen/Let im Term. (c) Jede Datenabhängigkeit ist ein Agentenschritt; Term ist Seq/If/RepeatUntil/Hole.
Gewählt: c für v1. Hält die Sprache klein, zwingt jede Datenabhängigkeit durch Tor 2. b ist Kandidat für v2, wenn Evals zeigen, dass zu viele Agentenschritte nur Daten durchreichen.
Umkehrkosten: mittel. Variablen hinzufügen ist additiv; Monad einführen würde die Serialisierung brechen.

## D#6 Fill-Teilterme laufen ohne erneute Nutzer-Freigabe

Alternativen: (a) Jeden Fill vom Menschen freigeben lassen. (b) Fill läuft, wenn er die freigegebene Hülle des Agentenschritts einhält.
Gewählt: b. Die Hülle ist das Sicherheitsversprechen; a würde den Nutzen der Engine aufheben (der Mensch sitzt wieder daneben). Der Mensch sieht beim Plan jede Hülle im Klartext und gibt damit alle Fills frei, die darin bleiben.
Umkehrkosten: niedrig technisch (ein Hook im Runner), hoch konzeptionell.

## D#7 JSON-Schema für `submit_term` von Hand, nicht generiert

Alternativen: (a) tapir oder anderes Schema-Framework. (b) Handgeschrieben mit `$defs`.
Gewählt: b. Elf Term-Knoten und sechs Prädikate, etwa hundert Zeilen pro Ebene, keine Abhängigkeit. Rekursion und strict: siehe D#10. Gesetz: jeder generierte Term validiert und überlebt den Codec-Roundtrip.
Umkehrkosten: niedrig.

## D#8 `Ask` im Agentenschritt nur als erlaubte Operation

Alternativen: (a) Ask nur auf oberster Ebene; der Agentenschritt endet mit einem Ergebnis, der Flow fragt per If. (b) Ask im Agentenschritt, wenn `Ask ∈ allowedOps`. (c) Ask überall.
Gewählt: b. Eine Regel für alle Operationen; Eval 5 braucht einen Agentenschritt, der merkt, dass die Aufgabe nicht in die Hülle passt. Standard ist aus, Explain zeigt „darf nachfragen“.
Umkehrkosten: niedrig. Eine OpKind weniger.

## D#9 Scope: alle umschließenden Seqs, gefiltert nach pathPrefix

Alternativen: (a) nur die eigene Seq. (b) alle umschließenden Seqs. (c) explizit benannte Schritte (braucht Referenzen, D#5).
Gewählt: b mit Filter. Agentenschritte brauchen oft Ausgaben von weiter oben (git log im Release-Flow); der Filter verhindert, dass ein Agentenschritt Dateiinhalte außerhalb seiner Hülle sieht.
Umkehrkosten: niedrig. Eine Funktion im Marshalling; messbar über die Evals.

## D#10 Strict-Schema, ausgerollt bis zu einer Verschachtelungsgrenze

Alternativen: (a) rekursives Schema ohne `strict`; Gültigkeit nur durch Decoder und Wiederholung. (b) ausgerolltes Schema mit `strict: true`. (c) Structured Outputs statt Tool (gleiche Rekursionsgrenze).
Gewählt: b. Strict garantiert gültiges JSON und spart Versuche; Rekursion ist in strict ausgeschlossen. Preis: eine Verschachtelungsgrenze, die Generator, Decoder und DryRun kennen müssen.
Umkehrkosten: niedrig. `termSchema(nesting)` kann beide Formen erzeugen.

## D#11 `CheckedTerm` und `ApprovedTerm` getrennt

Alternativen: (a) ein Typ `ApprovedTerm` aus DryRun, Freigabe im Runner. (b) zwei Typen, Freigabe als Funktion mit Hash-Bestätigung.
Gewählt: b. Erst dann beweist der Compiler beide Säulen: geprüft und freigegeben. Die Freigabe ist an den gezeigten Hash gebunden.
Umkehrkosten: niedrig technisch, hoch konzeptionell (D#6 stützt sich darauf).

## D#12 Argument-Policy pro Shell-Befehl

Alternativen: (a) Denylist gefährlicher Flags. (b) Allowlist der Flags pro Befehl, Nicht-Flag-Argumente als Pfade geprüft. (c) Shell streichen.
Gewählt: b. Eine Denylist ist nie vollständig; ohne Pfadprüfung der Argumente umgehen `cat`/`grep` den pathPrefix.
Umkehrkosten: mittel. Policy-Format und Explain hängen daran.

## D#18 `MoveFile` als neue Operation

Alternativen: (a) keine neue Operation, Eval 2 als Symbol-Umbenennung. (b) `MoveFile` ohne Überschreiben. (c) `MoveFile` plus `DeleteFile`.
Gewählt: b. Umbenennen ist eine alltägliche Aufgabe und mit WriteFile/EditFile nicht lösbar. Verschieben verliert nichts; Löschen schon, deshalb nicht in v1.
Umkehrkosten: mittel. Algebra, ADT, Schema, Interpreter und Tests bekommen einen Fall mehr.

## D#20 Kontrollknoten als Operationen der Algebra

Alternativen: (a) `seq`/`branch`/`repeatUntil` als Algebra-Operationen. (b) eigene Typklasse Selective. (c) Monad.
Gewählt: a. Statische Interpreter sehen beide Zweige als Werte, nur Execute wählt; die Algebra bleibt ohne Constraints. b bringt bei zwei Knoten nur Abstraktion, c bricht Serialisierung und CLAUDE.md.
Umkehrkosten: hoch. Jeder Interpreter implementiert diese Operationen.

## D#22 Flow als Wrapper mit typisierten Parametern

Alternativen: (a) Textersetzung im JSON vor dem Parsen. (b) Wrapper `{description, params, envelope, term}`, Ersetzung nach dem Decodieren in String-Blättern, Werte gegen Regex geprüft.
Gewählt: b. a erlaubt Injection neuer Knoten über Parameterwerte. Die Hülle gehört in die Datei, nicht in einen Kommentar.
Umkehrkosten: niedrig. Ein Datenformat und eine Funktion.

## D#29 Execute nur unter Linux

Alternativen: (a) Programmnamen in der Runner-Konfiguration auf feste Aufrufe abbilden, .bat/.cmd verbieten, Windows nativ unterstützen. (b) Execute nur unter Linux (WSL oder CI). (c) Alles im Container.
Gewählt: b. Hält Execute schlicht: keine Programmauflösung, keine cmd.exe-Falle, ein Prozessmodell. Unter Windows bleiben Prüfung und Explain nutzbar.
Umkehrkosten: mittel. a ließe sich später als Schicht in der Runner-Konfiguration nachrüsten; Execute selbst bliebe gleich.

## D#30 Sicht großzügig, Prüfung streng, Datenfluss im Explain

Alternativen: (a) Scope nach D#9, Lücke dokumentiert. (b) Scope nach D#27, auch Ausgaben ohne Pfad gelten als ".". (c) Sicht pro Schritt im Flow markieren (braucht Verweise, D#5). (d) wie a, aber Explain zeigt pro Agentenschritt, was er sieht.
Gewählt: d. b bricht den Diagnoseschritt in Eval 6; c ist v2. Mit d gibt der Mensch den Datenfluss bewusst frei.
Umkehrkosten: niedrig. Eine Funktion (Scope.visible) und eine Zeile im Explain.
Nachtrag D#39: Ohne Pfadargument sind nur Workspace-Code und Befehle aus `pathless` (git log) pfadlos; grep, ls, git status zählen als ".".

## D#32 Execute und Replay über einen Kern mit Ports

Alternativen: (a) Execute als eigener Interpreter, Replay liest das Log getrennt nach. (b) Ein Kern (Engine), austauschbare Ports für Werkzeuge, Modell, Mensch, Uhr und Recorder.
Gewählt: b. Nur dann ist Replay(Record(t)) == Execute(t) ein Gesetz über Vollständigkeit des Logs und Determinismus des Kerns; dieselben Ports tragen die Tests ohne Dateisystem und den Modelladapter in Schritt 4.
Umkehrkosten: hoch. Engine, Replay, Tests und der Adapter hängen an den Port-Signaturen.

## D#25 Capabilities über Decoder und eingeschränkte Algebra

Alternativen: (a) feste Teil-Traits pro erlaubter Teilmenge (ReadOnlyAlg …). (b) `decoderFor(envelope)` plus `restrict(alg, envelope)` zur Laufzeit.
Gewählt: b. Fills kommen als JSON, der Compiler sieht sie nie; 2⁸ Teilmengen sind keine Traits. Die Sperre liegt trotzdem in der Struktur: Was der Decoder nicht annimmt, gibt es nicht.
Umkehrkosten: niedrig. Beide Funktionen sind lokal.

## D#55 Mehrrunden-Fill im Agentenschritt

Alternativen: (a) Nichts ändern; Pläne und Flows lesen vor dem Agentenschritt (D#51, D#53). (b) Ergebnisse eines Agentenschritts bleiben für spätere Geschwister-Agentenschritte sichtbar. (c) Ein Fill ohne Done führt zu einer weiteren Runde desselben Agentenschritts, die die Ergebnisse der Runden davor sieht.
Gewählt: c. a geht für generische Flows nicht, wenn die Datei vorher unbekannt ist (Eval 6, Release-Flow); b heilt nicht, dass ein Agentenschritt lesen und dann per Compare-and-Swap ändern muss. c ändert weder Sprache noch Hüllen noch Freigabe: Jede Runde geht durch Decoder und Tor 2, alle Runden teilen das Budget des Agentenschritts. Innerhalb der freigegebenen Hülle ist das eine begrenzte Per-Schritt-Schleife (vgl. D#1 a), der Plan bleibt statisch prüfbar.
Umkehrkosten: mittel. Engine, Record-Log (Version 3), Replay, Cost, Fill-Prompt und die Messbasis ab M#1 hängen daran.

## D#61 ListDir listet rekursiv

Alternativen: (a) ListDir mit einem Feld für die Tiefe (neues Feld im Term, ändert Sprache, Schema, Codec und alle Hashes). (b) Mehr Runden je Agentenschritt (kostet je Verzeichnisebene einen Modellaufruf und Schrittbudget). (c) Ein Hinweis im Plan-Prompt, die Struktur vorab zu listen (der Plan kennt die Tiefe nicht). (d) ListDir liefert das ganze Verzeichnis, breitenweise und begrenzt.
Gewählt: d. Nur d löst Eval 4 in einem Schritt, ohne die Sprache zu ändern; breitenweise und mit Obergrenze, damit große Build-Verzeichnisse die Übersicht nicht verdrängen.
Umkehrkosten: niedrig im Code (LocalTools, ExecSupport, eine Zeile Prompt und Explain), mittel in der Messbasis: Serien ab D#61 sehen eine andere ListDir-Ausgabe als M#4 und M#5.

## D#63 BestOfN nur für Pläne, standardmäßig aus

Alternativen: (a) BestOfN für Plan und Fill, wie SPEC es offenlässt. (b) Nur für Pläne, Mehrheit über alle n Kandidaten, abgelehnte zählen mit. (c) Nur für Pläne, Mehrheit nur unter den geprüften Kandidaten.
Gewählt: b, mit bestOfN = 1 als Standard. a braucht ask mitten im Lauf (Engine, Record-Log, Replay); c würde einen einzigen geprüften von drei Kandidaten als Mehrheit nehmen, obwohl zwei Antworten unbrauchbar waren. Standard aus, weil der Fingerprint für Claude zu fein ist (O#30).
Umkehrkosten: niedrig. Eine reine Funktion in core, die Plan-Schleife und Version 2 der Plan-Datei.

## D#65 BestOfN stimmt über die Form ab

Alternativen: (a) Fingerprint wie in D#63. (b) Abstimmung über das Ergebnis: jeden Kandidaten ausführen und die Arbeitsverzeichnisse vergleichen (n Ausführungen, nur in Kopien möglich, und Fills machen auch das Ergebnis zufällig). (c) Eine gröbere Form: Kontrollfluss, Operationsarten, Programmnamen, erlaubte Operationen der Agentenschritte.
Gewählt: c. a ist zu fein (O#30), b kostet n Läufe und braucht eine Sandbox. Die Form entscheidet nur über Einigkeit; was gilt, prüft Tor 1 am gewählten Kandidaten, freigegeben wird dessen Hash.
Umkehrkosten: niedrig. Eine Funktion in core; die Plan-Datei speichert nur die Zahlen.

## D#67 Claude Code als Messbasis

Alternativen: (a) Die Basis bleibt für die Messages API reserviert, bis ein Schlüssel da ist. (b) Die Serien über `claude --print` sind die Basis.
Gewählt: b. a ließ Änderungen ohne Vergleich zu, weil die Basis nie gemessen wurde; nach den Serien über Claude Code wurde ohnehin entschieden.
Umkehrkosten: niedrig. Eine Serie über die Messages API ist ein Vergleich; wer die API als Basis will, misst neu und notiert es als D#.

## D#80 Abnahme als Feld des Agentenschritts

Alternativen: (a) Keine Änderung der Algebra: RepeatUntil(Seq(Hole, Shell), until, max) als Muster, das der Prompt beschreibt. (b) Optionales Feld verify am Hole. (c) Eigener Kontrollknoten Verified(body, verify) für beliebige Teilbäume. (d) Abnahme als Teil der Hülle.
Gewählt: b. Bei a weiß Tor 1 nicht, welches Programm welchen Agentenschritt prüft, kann also nicht verlangen, dass er dessen Code nicht ändert, und der nächste Durchlauf erfährt nicht, dass er ein zweiter Versuch ist. c ist allgemeiner, aber ein statischer Teilbaum ist schon geprüft und braucht keine Abnahme, und Tor 1 müsste die Hüllen aller Agentenschritte im Teilbaum gegen das Programm halten. d würde mit der Hülle abgeschwächt und von tighten verändert, obwohl eine Abnahme keine Berechtigung ist.
Umkehrkosten: mittel. Schema, Codec, Record-Log Version 4 und Prompt; Terme ohne verify behalten ihren Hash.

## D#77 Serien als Datensatz mit Schlüssel

Alternativen: (a) Handgeschriebene M#-Zeile wie bisher, Regeln nur im Playbook. (b) Datensatz, aber außerhalb von ase, gebaut von series.sh (awk, jq). (c) Datensatz mit Typen in ase (`Series.Key`, `Standing`, `Comparison`); series.sh führt weiter die Läufe aus. (d) Die ganze Serie als Befehl in ase, samt Freigabe der Pläne.
Gewählt: c. a ist nicht vergleichbar (D#77, Basis). b hält die Hashes nicht kanonisch wie termHash und prüft „Was nicht zählt“ in einer Sprache ohne Typen. d hieße, dass ase Terme freigibt, deren Hash erst zur Laufzeit feststeht (D#11).
Umkehrkosten: mittel. Das Schema wird committet und versioniert; wer zurück will, rendert die Zeilen weiter aus den Datensätzen und lässt `ase compare` fallen.

## D#87 Pflicht-Flags und implizite Flags

Alternativen: (a) Nur Pflicht-Flags in der Policy; jeder Aufruf schreibt `--profile` und `--region` aus. (b) Die Engine hängt die Werte beim Ausführen an, wie die festen Zusätze aus D#36. (c) Werte in der Umgebung (`AWS_PROFILE`, `AWS_REGION`) über die Liste von D#36. (d) Implizite Werte in der Hülle, vererbt an die Agentenschritte. (e) Pflicht-Flags in der Konfiguration, Werte einmal im Flow, eingesetzt von einer eigenen Funktion Term => Term vor jedem DryRun; der Hash geht über das Ergebnis, Explain zeigt die Bindung einmal.
Gewählt: e. a ist sicher, aber der Explain wiederholt in jeder Zeile dieselben Paare, eine abweichende Zeile fällt zwischen elf gleichen nicht auf, und das Modell muss die Paare in jedem Fill selbst schreiben. b und c führen etwas aus, das nicht im Term steht: Hash, Record-Log, Replay und tighten sähen einen anderen Aufruf als den gelaufenen, und anders als bei D#36 ist der Wert nicht fest, sondern bestimmt das Konto. d legt Werte in etwas, das abgeschwächt, vom Modell in Plänen geschrieben und von tighten verändert wird; was „schwächer“ für einen Wert heißt, ist nicht definiert.
Umkehrkosten: mittel. Konfiguration, Flow-Format, CheckedTerm, Plan-Datei Version 4, Explain und Prompt. Flows ohne `implicits` behalten ihren Hash; wer zurück will, schreibt die elaborierten Terme als Flows ohne `implicits`.

## D#88 Sandbox je Programmaufruf

Alternativen: (a) Keine Sandbox; Isolation bleibt Sache eines Containers um `ase run` herum (Stand bis D#88, context.md §3). (b) Ein Container um den ganzen Lauf, von ase gestartet. (c) bubblewrap je Prozess aus LocalTools, Standard eng, Zusätze je Programm in der Konfiguration, nichts davon in der Hülle. (d) Wie c, aber die Zusätze als Feld der Hülle, abschwächbar und von tighten einengbar. (e) seccomp- oder Landlock-Regeln je Prozess statt Namespaces.
Gewählt: c. a lässt ein Skript alles halten, was der Nutzer hält, und macht die impliziten Flags aus D#87 für Skripte wirkungslos. b isoliert den Lauf, aber nicht die Aufrufe voneinander: Im selben Container sähe ein Skript dieselben Zugangsdaten wie `aws`, denn beide brauchen den Container. d macht die Sandbox verhandelbar; was ein Plan weiter machen kann, ist keine Grenze, und „schwächer“ ist für Einhängungen nicht definiert. e kann Netz und Pfade begrenzen, aber nicht ausblenden; ein Prozess sieht, was es gibt, und Landlock braucht einen neueren Kernel als WSL2 ihn sicher hat. Namespaces blenden aus, und bwrap ist dafür klein, ohne Daemon und ohne Root.
Umkehrkosten: niedrig bis mittel. Eine Funktion in LocalTools, ein Konfigurationsfeld, ein Satz im Explain. `"sandbox": false` ist der Rückweg je Lauf; wer ganz zurück will, entfernt die Funktion und die Sätze in README und context.md.

## O#47 Flows zusammensetzen (entschieden: e, Stufenfolge, D#112)

Stand 2026-11-17: Die Voraussetzung unten (Abbruch im Term) ist D#111, als Knoten `Abort(reason)`, zunächst nur in Flows. Der Nutzer hat die Stufenfolge (e) für Deckel und Start gewollt; Spotpreise bleiben ein eigener Lauf, weil zwischen Stufen keine Daten fließen. Der konkrete Entwurf kommt als eigene Entscheidung. Entschieden 2026-11-17 als D#112 (Format, Befehle und Grenzen in findings.md); `ase tighten` und Serien-Schlüssel für Folgen sind noch nicht gebaut.

Anlass: Der erste echte Start in ducktest waren drei Flows mit drei Freigaben (O#47). `deckel.json` und `start.json` brauchen verschiedene Profile, verschiedene Konfigurationen (Argument-Policies, Skripte, Einhängungen) und verschiedene Hüllen; ein Flow hat eine Tabelle impliziter Flags (D#87), ein Lauf eine Konfiguration.

Alternativen: (a) Nichts ändern; ein Skript oder der Mensch ruft die Flows nacheinander auf. (b) Einbinden im Flow-Format: ein Knoten `Include` (Flow-Datei, Parameter), vor DryRun durch den Term des Teils ersetzt, ein DryRun gegen die umgebende Hülle, ein Hash. (c) Aufruf zur Laufzeit: ein Term-Knoten `RunFlow` mit DryRun und Freigabe mitten im Lauf. (d) Mehrere Flows auf der Kommandozeile (`ase plan --flow A --flow B`), verkettet zu einem Seq. (e) Stufenfolge: Eine eingecheckte Datei nennt Stufen (Flow, Konfiguration, Parameter) und gemeinsame Parameter. `ase plan` prüft jede Stufe für sich, mit ihrer Hülle, ihrer Konfiguration und ihrer Tabelle, wie heute einen einzelnen Flow; ein Hash über die geordnete Liste aus Konfiguration, Hülle, Tabelle und Term jeder Stufe; eine Freigabe. `ase run` führt die Stufen nacheinander in je eigener Engine und Sandbox aus und hört nach der ersten auf, die nicht mit Erfolg endet.
Die erste Fassung schlug b vor. Nach zwei adversarischen Reviews (eigenes und Gemini, 04.11.2026) ist b in dieser Form verworfen. Vorschlag ist e, aber erst nach der Voraussetzung unten. c bleibt verworfen (Hash erst zur Laufzeit, zweite Freigabe im Lauf, D#11). d hat alle Mängel von b und steht nicht im Repository.

Warum b scheitert (beide Reviews, im Code nachgesehen):
- Die Hülle des Teils ist nach dem Einsetzen tot. DryRun prüft gegen eine Wurzelhülle, der Hash enthält nur sie (`TermHash.of(term, root)`), `ase run` prüft `file.term` gegen `file.envelope`. Dass die Hülle des Teils die umgebende abschwächt, sagt nichts über die Schritte des Teils; die umgebende muss die Vereinigung aller Teile sein. Ein Schritt, den der Teil allein nicht dürfte, ginge im Ganzen durch.
- Die vereinigte Konfiguration hebt die Trennung der Profile auf. Heute erlaubt `ase-start.json` für `--profile` nur `^ducktest-start$`, `ase-cfd.json` nur `^ducktest-ase$`. Vereinigt ließe jede Policy beide zu, dazu die Skripte und Unterbefehle beider Teile, auch für Agentenschritte. (Die Einhängung `~/.aws` zeigt in beiden Konfigurationen schon heute alle Profile; die Trennung liegt in den Wertregeln.) Mit beiden Werten erlaubt greift auch O#48: Die Tabelle in der Plan-Datei ließe sich tauschen, ohne dass sich der Hash ändert.
- Die Elaboration bricht. Sie lehnt einen Aufruf ab, der ein implizites Flag schon trägt (`ImplicitFlagGiven`); ein eingesetzter, schon elaborierter Teil scheitert an der Tabelle des umgebenden Flows, wenn beide dasselbe Programm nennen. Bei Schachtelung prüfte die Regel „Tabelle des Teils gleich der umgebenden“ gegen die falsche Ebene, denn die Engine setzt die Tabelle der Wurzel in jeden Fill.
- Explain kann mit einer Tabelle die Paare der Teile nicht ausblenden, und die Grenzen der Teile stünden außerhalb des Terms und damit außerhalb des Hashes.
- `Done` als Baustein-Konvention ist weder tragfähig noch prüfbar. `If(Not ok, Done, …)` (Abbruch) und `If(Not nötig, Done, …)` (nichts zu tun) sind derselbe Baum, und beide beenden den ganzen Lauf als Erfolg. Auch ein Fill kann `Done` enthalten.
- Weiter offen in b: Bindung gleichnamiger Parameter über Ebenen; Größe nach dem Einsetzen (Tiefe begrenzt nicht die Zahl der Knoten); Symlinks in Pfaden.

Voraussetzung für jede Zusammensetzung (b, d, e): Erfolg und Abbruch müssen im Term verschieden sein. Heute endet jeder Flow mit `Done`, ob er gesetzt oder abgebrochen hat; eine Stufenfolge wüsste nicht, ob sie weitermachen darf. Möglich ist ein Knoten `Abort(summary)` neben `Done` oder eine Art am `Done`. Das ändert Algebra, Schema und Prompt und braucht ein M# an den Evals 1 bis 6; Flows ohne den neuen Knoten behalten ihren Hash. Eine Unterscheidung über den Text des Done wäre Magie.

Was e kostet: `Execute` nimmt dann eine nichtleere Liste freigegebener Stufen, alle vor dem ersten Schritt freigegeben; die Invariante „nichts läuft ungeprüft“ bleibt, ihr Typ ändert sich. Dazu Plan-Datei und Record-Log je Stufe, Explain mit Stufenköpfen und eigener Tabelle je Stufe, ein Serien-Schlüssel über die Liste. `ase tighten` weiß, welche Datei zu welcher Stufe gehört. Datenabhängigkeiten bleiben Parameter: Die Zone wählt weiter der Mensch, und gemeinsame Parameter der Stufenfolge tragen sie in Deckel und Start.

Was keine der Alternativen liefert: Tests von Flows gegen ein `aws`-Double. Das Double kommt über Konfiguration und PATH, nicht über den Term, und ein Test-Flow, der einen Teil einbindet, prüft nicht den Flow, der wirklich läuft. Das gehört in eingecheckte Testfälle neben den Flows (ducktest ANFRAGE_FLOW_TESTS.md) oder später in einen Befehl, der einen unveränderten Flow mit einer Testkonfiguration laufen lässt.

Aus den Reviews nicht übernommen: „`ase run` führt nach einer Korrektur am Teil den alten Term aus.“ Das ist gewollt: Freigegeben ist der Term in der Plan-Datei, nicht die Datei auf der Platte; ein neuer Stand braucht einen neuen Plan.

Umkehrkosten, falls e gewählt: mittel. Neues Dateiformat, Execute über eine Liste, Plan-Datei und Record-Log je Stufe, Explain, Serien-Schlüssel. Einzelne Flows bleiben unverändert und behalten ihren Hash. Die Voraussetzung (Abbruch im Term) ist eine eigene Entscheidung mit eigenem M#.

## O#71 Agenten über Auktionen koordinieren (Konzept, offen; Versuche 1 bis 34 gelaufen)

Stand 2026-12-03: Entwurf, in der Engine nichts gebaut, kein `D#`. Alternative b ist einmal ausprobiert (Abschnitt „Versuch 1“ am Ende). Auftrag des Nutzers: ase soll zwischen Agenten koordinieren und den Preis dafür über die Auktionen aus `schneist/auction` finden; zuerst ein Konzept, die Engine eingeschlossen. Was unten über den heutigen Stand steht, ist im Code oder in den Dateien nachgesehen; was die Vergabe bringt, ist eine Annahme und ungemessen.

Was es heute gibt:
- ase: Ein Lauf hat genau ein Modell (`model` in der Runner-Konfiguration, `ModelConfig`; Anbieter Anthropic, Ollama, Agy, ClaudeCode, seit D#117 auch Bedrock). Jeder Agentenschritt eines Laufs wird von diesem Modell gefüllt. Eine Stufenfolge (D#112) kann je Stufe eine eigene Konfiguration nennen, also schon heute je Stufe ein anderes Modell. Tokens stehen je Modellantwort im Record-Log (`ModelReply.Answer(…, tokens)`); `ase stats` weist sie je Agentenschritt aus, als Summe über die Läufe einer Gruppe (`RunStats`, Zeile „Modell“).
- auction: Einkaufsauktion. Die Ausschreibung nennt Positionen mit Bedarf, jeder Bieter eine Preisfunktion in LESS (Grundpreis und Höchstmenge je Position, Rabatte und Aufschläge nach Menge oder Umsatz, auch über Positionen hinweg). `solve` wählt Lieferanten und Mengen zum kleinsten Gesamtpreis (SQS auf HiGHS), `check-award` prüft den Zuschlag ohne den Löser, bezahlt wird das eigene Gebot. Beides läuft als ase-Flow; der Rundenflow hat keinen Agentenschritt. Offen dort: Nebenbedingungen und Preisrückmeldung (Dissertation §4.2), verdeckte Abgabe, Regel bei Gleichstand.
- Messungen: Von 63 M#-Einträgen nennen 61 `claude-opus-5-5`, einer `gemini-3.8-flash-medium`, einer kein Modell (M#64). Für eine Vergabe zwischen Modellen fehlt die Datenbasis.

Die Abbildung: Ein **Los** ist eine Art Agentenschritt (etwa „Changelog formulieren“), der Bedarf die Zahl solcher Schritte in einem Lauf oder einer Serie. Ein **Bieter** ist ein Agent: ein Modell mit Anbieter, Effort und Prompt-Fassung, also eine Modellkonfiguration. Sein Gebot ist der Preis je Schritt in Cent (Tokens mal Tarif), die Höchstmenge seine Kapazität. LESS trägt, was zwischen Agenten wirklich vorkommt: Mengenrabatt (Cache ab dem zweiten Schritt im selben Kontext), Verbundrabatt (wer Los A hat, kennt den Kontext für Los B), Aufschlag über einer Grenze (Ratenlimit). Der **Zuschlag** nennt je Los, welcher Agent wie viele Schritte füllt, und was das kostet. Der „Koordinierungspreis“ ist dann zweierlei: die Zahlung des Zuschlags je Los, und der Wert eines Agenten für das Ganze (Gesamtpreis ohne ihn minus mit ihm, durch erneutes Lösen). Lineare Preise je Los gibt ein ganzzahliges Modell mit Rabatten im Allgemeinen nicht her; die Preisrückmeldung der Dissertation ist in auction offen.

Zwei Fragen entscheiden mehr als der Ort im Code:

1. Woher kommen die Gebote? (i) Gemessen: Ein Programm rechnet aus Record-Logs Tokens je Agentenschritt und Modell in Cent um und schreibt `bid.json`; kein Modell beteiligt. (ii) Erklärt: Der Betreiber eines Agenten beschreibt Preis und Rabatte in eigenen Worten, der bestehende Bieterflow übersetzt und er bestätigt den Hash. (iii) Selbstauskunft: Das Modell schätzt zur Laufzeit, was es kosten wird. Vorschlag: i, ii als Ergänzung für Tarife und Kapazität. iii ist verworfen: Ein Modell hat kein Budget und trägt keine Folge, sein Gebot ist eine Behauptung ohne Einsatz; bei „bezahlt wird das Gebot“ lohnt sich Übertreiben ohnehin. Erst die Abrechnung gegen das Record-Log (Gebot gegen tatsächlich verbrauchte Tokens, das nächste Gebot folgt der Messung) macht aus dem Gebot einen Preis.
2. Was ist mit Qualität? SQS minimiert die Zahlung; der billigste Agent ist nicht der, der die Arbeit richtig macht. Möglich: (i) Zulassung: Bieten darf für ein Los nur, wer dort eine gemessene Erfolgsquote über einer Schwelle hat (M# je Modell und Los). (ii) Der Preis je Schritt wird durch die Erfolgsquote geteilt (erwartete Kosten bis zum Erfolg). (iii) Lose nur für Agentenschritte mit Abnahme (D#80), gezahlt wird je bestandener Abnahme. Vorschlag: i, und iii als Bedingung dafür, dass ein Schritt überhaupt Los wird. Eine Höchstquote je Agent („nicht alles an einen“) wäre eine Nebenbedingung nach §4.2 und fehlt in auction.

Alternativen für den Ort:
(a) Nichts in der Engine. Ausschreibung, Gebote und Runde liegen in auction; ein Mensch oder ein Skript liest den Zuschlag und wählt danach die Konfiguration für `ase run`.
(b) Zuschlag je Stufe. Die Auktion läuft vor dem Plan als Rundenflow. Ein Werkzeug (`Zuschlag => Folge`, außerhalb der Engine) schreibt aus `award.json` eine Stufenfolge, in der jede Stufe die Konfiguration ihres Gewinners nennt. `ase plan --folge` prüft sie wie heute; der Folge-Hash bindet die Konfigurationen und damit den Zuschlag. Die Engine bleibt unverändert, ein Los ist eine Stufe.
(c) Zuschlag je Agentenschritt. Die Konfiguration nennt mehrere Modelle mit Namen; der Zuschlag ist eine Datei, die `ase plan` mitliest (`--vergabe`), und sein Hash geht in den Hash der Freigabe. Explain nennt bei jedem Agentenschritt, wer ihn füllt und zu welchem Preis; das Record-Log nennt das Modell je Fill. Dafür braucht ein Agentenschritt einen Losnamen (neues Feld am `Hole`: ändert Term, Schema, Hash und Prompt) oder die Datei ordnet nach Schrittnummer zu (kein neuer Knoten, bricht aber bei jeder Änderung am Flow).
(d) Auktion zur Laufzeit. Ein Knoten im Term oder die Engine selbst holt an jedem Agentenschritt Gebote von mehreren Modellen, löst und vergibt.
(e) Vergabe zwischen Sitzungen. Lose sind Anfragen (`ANFRAGE_*.md`), Bieter die Cloud-Sitzungen (ase, ducktest), der Zuschlag steht im Leitstand.
(f) Knappe Mittel versteigern (Token-Budget, AWS-Deckel, Rechner) statt Arbeit vergeben.

Vorschlag: b, danach c nur, wenn eine Messung es trägt. Reihenfolge:
1. Messbasis: die Evals 1 bis 6 mit mindestens zwei weiteren Modellen messen (je n=10, eigene M#); Tokens je Agentenschritt zeigt `ase stats` schon. Ohne Messungen mit mehr als einem Modell gibt es nichts zu bieten.
2. Gebote aus Messungen (Programm in auction), Runde mit dem bestehenden Rundenflow, Zuschlag als Stufenfolge (b). Messung: dieselbe Folge mit Zuschlag gegen alles mit Opus, Erfolg und Kosten.
3. Erst wenn 2 bei gleichem Erfolg messbar spart: c als `D#`, mit Losnamen am Agentenschritt und M# an den Evals 1 bis 6.

Warum nicht die anderen:
- d widerspricht der Invariante an derselben Stelle wie O#47 c: Wer füllt und was es kostet, stünde erst im Lauf fest, nach der Freigabe (D#11). Die Gebote wären Selbstauskunft (oben iii). Die Algebra bekäme einen Effekt, den statische Interpreter nicht ansehen können, und jeder Agentenschritt kostete so viele Modellaufrufe wie es Bieter gibt, bevor einer arbeitet. BestOfN (D#63) ist aus ähnlichem Grund nur für Pläne und standardmäßig aus.
- e hat zwei Bieter, beide ohne eigene Kosten und mit getrennten Rollen (CLAUDE.md, „Andere Sitzungen“); eine Auktion entscheidet dort nichts, was die Rollen nicht schon entscheiden.
- f ist eine Verkaufsauktion; SQS ist eine Einkaufsauktion und müsste umgekehrt werden. Läufe von ase laufen heute nacheinander und teilen kein Budget, um das sie konkurrieren könnten.
- a ist der Stand, den b nur um ein Werkzeug und eine Messung ergänzt; als Ausgangspunkt richtig, als Ergebnis zu wenig, weil der Zuschlag dann an keinem Hash hängt.

Was dabei gilt, gleich welche Alternative: Kein Modell sieht ein Gebot (wie im Rundenflow). Der Zuschlag steht vor der Freigabe fest und ist am Hash gebunden. Die Hülle eines Agentenschritts hängt nicht vom Gewinner ab; ein billigerer Agent bekommt nicht mehr Rechte, und ein Gebot kann keine verlangen. Ein CLI-Modell als Bieter läuft ohne Sandbox um seine eigenen Werkzeuge (O#52); bis das geschlossen ist, wäre es als Bieter nur zugelassen, wenn der Nutzer das ausdrücklich will.

Was offen bleibt und der Nutzer entscheiden muss: ob der Preis echte Kosten in Cent sein soll (Tarife als eingecheckte Tabelle, lokale Modelle mit Rechenzeit) oder Tokens; ob Zulassung nach Erfolgsquote (Schwelle) reicht; ob für Schritt 1 Geld für Messungen mit weiteren Modellen ausgegeben wird; ob das Werkzeug aus b in ase (`tools/`) oder in auction liegt.

Umkehrkosten: a und b niedrig (nichts in der Engine; ein Werkzeug und ein Programm für Gebote, beide löschbar). c mittel bis hoch: Feld am `Hole` (Term, Codec, Schema, Prompt, Hash aller Flows, die es nutzen), mehrere Modelle in der Konfiguration, Explain, Record-Log, Serien-Schlüssel. d hoch und gegen D#5 und D#11.

Versuch 1 zu b (2026-12-03, Nutzer: „Probier deinen Vorschlag aus“). Alles liegt in `schneist/auction` unter `agents/` (Commit b55e72c, Zweig claude/asi-agent-coordination-scw32j), ase unverändert auf 560e2b8, Modelle über `claude --print`, effort high. Zwei Lose auf dem Fixture von Eval 9: `reparatur` (Diagnose und Reparatur mit Abnahme, aus `mit-abnahme.json`) und `bericht` (Abnahmebericht, ein Agentenschritt). Drei Bieter: Opus 5.5, Sonnet 5.5, Haiku 5.5. Das sind Serien eines Versuchs in auction, keine M# (keine Änderung an ase gemessen); die Datensätze liegen dort unter `agents/results/` und `agents/results-folge/`.
- Je Los und Bieter n=10: reparatur Opus 10/10 mit ø 53.9k Tokens, Sonnet 10/10 mit 106.2k, Haiku 9/10 mit 81.9k; bericht Opus 10/10 mit 13.8k, Sonnet 10/10 mit 31.0k, Haiku 10/10 mit 18.4k.
- Gebote rechnet `agents/vergabe.py bids` aus den Datensätzen (ø Tokens mal Listenpreis für Eingabe je Million Tokens, zugelassen ab 9 von 10). Die Runde lief mit dem unveränderten Rundenflow von auction. Zuschlag: Haiku beide Lose, 0,1010 USD für 20 Läufe. Ohne Haiku wäre der Zuschlag gemischt (Sonnet repariert, Opus berichtet) bei 2,6770 USD; der Wert von Haiku für das Ganze ist also 2,5760 USD, der von Opus und Sonnet 0.
- `agents/vergabe.py folge` schreibt aus dem Zuschlag eine Stufenfolge. Vergleich je n=10: nach Zuschlag 10/10, 826k Tokens, nach Tarif 0,083 USD, Median 56 s; alles mit Opus 10/10, 676k Tokens, 2,706 USD, Median 34 s. Gleicher Erfolg (bei n=10 heißt das nur: beide über etwa 72 %), etwa ein Dreiunddreißigstel der Kosten nach Tarif, 22 % mehr Tokens, 1,6-fache Dauer.

Was der Versuch für das Konzept heißt:
- Die Kette trägt ohne Änderung an der Engine: Serien, Gebote, Rundenflow, Zuschlag, Stufenfolge, freigegebener Lauf.
- Die Auktion hat hier nichts entschieden, was eine Sortierung nicht auch entschieden hätte. Die Gebote sind Preise je Lauf ohne Regeln, die Lose unabhängige Stufen, keine Kapazität bindet; SQS wird zu „billigster zugelassener Bieter je Los“. Gewirkt haben die Messung mit weiteren Modellen und die Schwelle der Zulassung. Der Preisabstand zwischen den Modellen (Faktor 20 bis 40 im Tarif) ist größer als alles, was Rabatte ausdrücken könnten. Ein Grund für c (Zuschlag je Agentenschritt, `D#`) ist das nicht; Schritt 3 des Vorschlags bleibt zurückgestellt.
- Wo die Auktion mehr wäre als eine Sortierung, ist ungeprüft: wenn Kapazitäten binden (Ratenlimits, dann teilt der Zuschlag ein Los), wenn Preise die Erfolgsquote tragen, oder wenn Lose Kontext teilen. Der letzte Fall kommt mit Stufen nicht vor: Zwischen Stufen fließen keine Daten (D#112).
- Tokens sind keine Kosten: Sonnet brauchte in beiden Losen etwa doppelt so viele Tokens wie Opus und lag im Preis fast gleich. Der Tarif ist eine Näherung, weil das Record-Log je Modellantwort eine Summe führt (Eingabe, Ausgabe und Cache zusammen).
- Grenzen von b: Ein zwischen Bietern geteiltes Los ist keine Stufe (eine Konfiguration je Stufe); `vergabe.py folge` lehnt das ab. Eine Folge mit verschiedenen Modellen je Stufe plant und läuft (ein Lauf des Zuschlags ohne Haiku: done, Prüfung bestanden), aber `ase series begin --folge` lehnt sie ab („Stufen mit verschiedenem Modell … als Serie nicht messbar“, D#112 Nachtrag); ein gemischter Zuschlag ist damit heute nicht als Serie messbar.
- Die erste Fassung der Prüfung des Berichts nahm nur „0 failed“ an und ließ drei von zehn Berichten von Opus mit „0 fehlgeschlagen“ durchfallen. Korrigiert mit Gegenprobe (ohne Ergebnis rot, „10 fehlgeschlagen“ rot); die Serien des Berichts und beide Vergleiche sind wiederholt, die Zahlen oben stammen aus der Wiederholung.

Versuch 2: der Preis des ganzen Flows (2026-12-03, Nutzer: „Es entscheidet der Preis für den ase-Gesamtflow … nicht einfach die Summe der geringsten Preise“, „mit Fehlschlägen und Dauer“). Preis einer Belegung (welcher Bieter füllt welches Los) = (mittlere Kosten je Versuch + Zeitwert × mittlere Dauer je Versuch) ÷ Anteil abgenommener Läufe; Kosten aus Tokens nach Art (D#113) mal Tarif der Art, gescheiterte Versuche eingeschlossen. Gemessen am ganzen Flow, vier Belegungen von Haiku und Opus auf reparatur und bericht, je n=10, ase 38b949f; Skripte, Tarif und Ergebnis in `schneist/auction` unter `agents/` (`belegung.sh`, `preis.py`, `tarif-arten.json`, `results-belegung/preis.json`, README „Trial 2“).

| reparatur-bericht | abgenommen | Preis (Zeitwert 0), USD | Sekunden bis abgenommen |
|---|---|---|---|
| haiku-haiku | 9/10 | 0,0093 | 87 |
| haiku-opus | 10/10 | 0,0276 | 70 |
| opus-haiku | 9/10 | 0,0812 | 64 |
| opus-opus | 10/10 | 0,0913 | 44 |

Befund: (1) Kein Verbundvorteil in den Kosten zwischen diesen zwei Stufen: Was eine Stufe kostet, hängt nicht davon ab, wer die andere füllt (Unterschiede 0,0001 bis 0,0006 USD). Jede Stufe ist ein eigener Aufruf von `claude --print`; ihr Cache kommt aus dem Vorspann und den parallelen Läufen derselben Stufe, nicht aus der Stufe davor. Die Kosten des Flows sind hier die Summe der Stufen. (2) Vom Summenpreis weicht der Flowpreis durch Fehlschlag und Zeit ab: Beide gescheiterten Läufe waren die Stufe bericht mit Haiku; das Geld für reparatur davor war mit verloren. (3) Der Zeitwert entscheidet: bis etwa 3,9 USD je Stunde Warten gewinnt haiku-haiku, zwischen 3,9 und 8,9 die gemischte Belegung haiku-opus, darüber opus-opus. Die gemischte Belegung findet keine Rangfolge je Los, dort ist Haiku in beiden Losen am billigsten. Grenzen: n=10 je Belegung (9/10 verträgt sich mit etwa 55 bis 100 %), Dauer bei zehn parallelen Läufen, Cache-Schreiben mit angenommenem Faktor 1,25 (0,029 von 0,070 USD bei reparatur mit Opus), Cache zwischen parallelen Läufen geteilt. Nicht gebaut: Paketgebote aus diesen Preisen in der Auktion, Zuverlässigkeit des ganzen Flows als Nebenbedingung des Käufers.

Zeitwert (Überlegung 2026-12-03, vom Nutzer als Richtung begrüßt, nichts entschieden, nichts gebaut): Der Zeitwert ist keine Eigenschaft des Flows, sondern des Auftrags; er hängt davon ab, wer oder was wartet. Wartet ein Mensch, liegt er beim Stundensatz und damit weit über dem Band aus Versuch 2: Es gewinnt die schnellste Belegung, die zuverlässig genug ist. Wartet niemand, ist Zeit bis zu einer Frist nichts wert: Die Frist ist eine Bedingung, kein Preis, und es gewinnt die billigste Belegung, die sie hält. Wartet eine Maschine oder ein nächster Schritt, ist der Zeitwert deren laufende Kosten und messbar; nur dort zählt die Zahl. Folge für das Konzept: Zeit steht wie die Zuverlässigkeit auf der Seite des Käufers. Der Bieter liefert drei gemessene Größen (Kosten, Dauer, Erfolgsquote), der Auftrag nennt die Bewertung (Frist oder Satz je Stunde, Mindestquote). Für die Dauer zählt nicht der Mittelwert, sondern wie oft eine Frist gehalten wird; dafür reichen zehn Läufe nicht. Zeit lässt sich auch über parallele Versuche kaufen, das wäre eine weitere Belegung.

Versuch 3: der Zeitwert folgt aus dem Zuschlag (2026-12-03, Nutzer: „Sollte das nicht aus dem Gebot und der Winner Determination folgen“). Der Käufer nennt eine Frist, die Zuteilung sucht die billigste Belegung, die sie hält; was eine engere Frist kostet, ist der Zeitwert. Dafür nimmt die Zuteilung in `schneist/auction` Nebenbedingungen des Käufers (`winner.solve(..., side=…)`, unabhängig geprüft durch `side_issues`; Test mit Gegenprobe, 107 Tests grün). Keine neuen Läufe: Die 40 Läufe aus Versuch 2 sind je Stufe und Bieter zusammengefasst (je 20 Versuche) zu Geboten (mittlere Kosten eines Versuchs) und gemessenen Eigenschaften (Sekunden, Erfolgsquote); `agents/frist.py`, `agents/round3/`, README „Trial 3“. Sekunden addieren sich über die Stufen, Erfolgsquoten multiplizieren sich (ihre Logarithmen addieren sich).

| Frist für einen Versuch | Zuschlag (reparatur-bericht) | Kosten, USD | Sekunden | Erfolg |
|---|---|---|---|---|
| ab 69 s | haiku-haiku | 0,0085 | 68,5 | 0,90 |
| 56 bis 68 s | haiku-opus | 0,0271 | 55,4 | 1,00 |
| 47 bis 55 s | opus-haiku | 0,0730 | 46,8 | 0,90 |
| 34 bis 46 s | opus-opus | 0,0916 | 33,7 | 1,00 |
| unter 34 s | nicht erfüllbar | | | |

Befund: (1) Der Zeitwert wird am Zuschlag abgelesen und ist nicht eine Zahl: unter 69 s kostet die engere Frist 5,1 USD je Stunde, der nächste Schritt 19,3, mit Mindestquote 0,95 der Schritt von haiku-opus zu opus-opus 10,7. (2) Die Zuteilung kauft Zeit dort, wo sie am billigsten ist: Opus statt Haiku spart in bericht 13,1 s für 0,0186 USD (5,1 USD/h), in reparatur 21,7 s für 0,0645 USD (10,7 USD/h); darum entsteht die gemischte Belegung. (3) Eine Mindestquote allein entscheidet schon: bei 0,95 scheidet Haiku für bericht aus (18/20). Der Auftrag ist eine Frist und eine Mindestquote; ein Gewicht zwischen Geld, Zeit und Zuverlässigkeit muss niemand nennen. Grenzen: Die Frist bindet die mittlere Dauer eines Versuchs, nicht die Zeit bis zum abgenommenen Ergebnis und nicht den Anteil der Läufe, die sie halten; Sekunden sind die Laufzeiten der Stufen ohne Planung und Start, daher niedriger als in Versuch 2; 18/20 und 20/20 sind kleine Stichproben; bei ganzen Stufen sind die Schritte Schwellen, keine exakten Dualpreise; parallele Stufen (nur die längste zählt) drückt das Modell nicht aus. Nicht geändert: Gebotssprache, CLI und Rundenflow der Auktion; in ase nichts.

Versuch 4: mehrere Aufträge um knappe Kapazität (2026-12-03, Nutzer: „Ja 2 und dann Richtung 3“; keine neuen Läufe, `agents/auftraege.py`, `agents/round4/` in `schneist/auction`). Drei Läufe desselben Flows in einer Auktion, je mit eigener Frist und dem, was ihr Verfehlen den Käufer kostet (angenommenes Szenario: a 40 s / 0,50 USD, b 60 s / 0,05, c 60 s / 0,02); Opus darf höchstens N Stufen gewinnen. Mit 0 Stufen sind alle zu spät (Summe 0,5956 USD), mit 1 ist b pünktlich (0,5642), mit 2 a statt b (0,1787), mit 3 a und b (0,1472), mit 4 alle (0,1458). Befund: (1) Die Zuteilung gibt die knappe Kapazität dem Auftrag, dessen Frist am meisten wert ist, und nimmt sie einem anderen dafür weg. (2) Der Wert einer Einheit wird am Zuschlag abgelesen und fällt nicht: 0,0314, dann 0,3855, dann 0,0314, dann 0,0014. Auftrag a braucht zwei Einheiten zusammen oder keine. Das ist die Komplementarität, nach der die Frage nach Verbundvorteilen suchte; sie liegt hier auf der Seite der Nachfrage, in der Struktur des Flows, nicht in den Kosten der Bieter. Mit solchen Sprüngen gibt es keinen einzelnen Preis je Einheit, der den Markt räumt; die Zuteilung muss gerechnet werden. Grenzen: Die Kosten des Verzugs nennt der Käufer, hier angenommen; das ist die eine Zahl, die von außen kommt. Bezahlt wird weiter das Gebot, nicht der Wert der Einheit. Kapazität zählt Stufen, nicht Sekunden oder parallele Aufrufe.

Versuch 5: Frist und Mindestquote in der Gebotssprache (2026-12-03, auction 17e32f3). Die Ausschreibung nennt optional `requirements` (Summe oder Produkt einer Eigenschaft über Lose, mit Schranke), ein Gebot nennt je Los genau die verlangten `attributes` (Millisekunden, Erfolgsquote in Millionsteln; die Sprache hat keine Gleitkommazahlen). `validate` verlangt sie, `solve` vergibt nur, was die Anforderungen hält, `check-award` prüft das in exakter Arithmetik, `report` und `explain` nennen sie. Auktionen ohne Anforderungen sind unverändert, auch im Hash (114 Tests grün, Gegenproben rot wie verlangt). Eine Runde mit Frist 60 s und Mindestquote 0,95 lief durch den unveränderten Rundenflow (kein Agentenschritt, ase 38b949f): Zuschlag reparatur an Haiku, bericht an Opus; daraus die Stufenfolge `agents/folge/zuschlag-frist.folge.json`, deren Stufen die in Versuch 2 gemessene Belegung haiku-opus sind (10 von 10 abgenommen). Damit ist der Weg einmal ganz gegangen: messen, Gebote mit Eigenschaften, Ausschreibung mit Frist und Quote, Zuschlag, Stufenfolge, ohne Änderung an der Engine. Grenzen: Eigenschaften im Gebot sind Behauptungen; hier stammen sie aus der Messung des Auktionators, die Sprache sagt und prüft das nicht. Kapazität eines Bieters und „zu spät gegen Kosten“ (Versuch 4) sind weiter Zeilen aus Code, nicht Sprache. Oberfläche und Übersetzungsflow der Auktion kennen die Eigenschaften nicht.

Versuch 6: Kapazität und Verzug in der Gebotssprache (2026-12-03, Nutzer: „2 ja“; auction a002423). Ein Gebot kann eine `capacity` nennen (höchstens N Einheiten über mehrere Lose zusammen), eine Anforderung ein `missCost` (der Käufer nimmt einen Zuschlag, der sie verfehlt, und rechnet diesen Betrag). Der Zuschlag nennt unter `missed`, was er verfehlt; `check-award` rechnet das exakt nach und lehnt einen Zuschlag über der Kapazität ab (117 Tests grün, Gegenproben rot wie verlangt). Die Runde aus Versuch 4 ganz in der Sprache gibt für jede Kapazität dieselben Zuschläge und Summen; mit drei Opus-Stufen lief sie durch `close`, `solve`, `check-award`, `report` der Kommandozeile (`agents/round6/`), nicht durch den Rundenflow.

Spieltheorie (Betrachtung 2026-12-03, Nutzer: „Bieter haftet, aber dann muss das Spieltheorie betrachten“; nichts entschieden, nichts gebaut). Bisher rechnet die Auktion, als sagten alle die Wahrheit. Sobald der Bieter seine Eigenschaften selbst nennt und dafür haftet, ist das ein Spiel. Wer kann worüber lügen, und was hält ihn davon ab:

1. Wer überhaupt strategisch ist. Ein Anbieter mit Listenpreis (Haiku und Opus über dieselbe API) bietet nicht je Runde; seine Preise sind gegeben, seine Eigenschaften misst der Auktionator, und Haiku und Opus gehören demselben Anbieter, konkurrieren also nicht. Dort ist die Auktion eine Optimierung, kein Spiel, und Haftung ist nicht durchsetzbar. Strategisch sind Bieter mit eigenem Budget (Teams, Agenten mit Konto, verschiedene Anbieter) und, bei mehreren Aufträgen, die Käufer selbst.
2. Eigenschaften schönen. Ohne Haftung ist es immer besser, die kürzeste Dauer und die höchste Quote zu nennen: Das kostet nichts und gewinnt Lose. Haftung muss am Ergebnis hängen, das der Auktionator beobachtet, nicht an der Behauptung. Dafür ist ase gut gestellt: Dauer und Abnahme stehen im Record-Log, die Abnahme ist eine Prüfung, die vor dem Lauf mit dem Hash freigegeben wurde, der Käufer kann sie nachträglich nicht verschieben. Drei Regeln stehen zur Wahl. (a) Bezahlt wird nur das abgenommene Ergebnis. Das bestraft Fehlschläge, macht aber die genannte Quote nicht wahr: Wer die Mindestquote sonst verfehlt, nennt trotzdem 1. (b) Der Bieter trägt den Schaden: verfehlt seine Stufe die zugesagte Dauer oder die Abnahme, zahlt er, was das den Käufer kostet (`missCost`, dazu die verlorenen Zahlungen an die Stufen davor). Dann preist er sein Risiko selbst ein, die Mindestquote wird überflüssig, und seine Zusage zur Dauer wird ein Quantil: Je höher die Strafe, desto vorsichtiger die Zusage. Das löst nebenbei die offene Frage „mittlere Dauer oder Anteil gehaltener Läufe“. Grenzen: Der Schaden kann größer sein als das, was der Bieter zahlen kann (wartet ein Mensch, ist er das Vielfache des Preises), also braucht es eine Kaution und damit eine Haftungsgrenze; und der Schaden einer Stufe hängt von den anderen Stufen ab, die der Bieter nicht steuert. (c) Zugelassen wird das Schlechtere aus Behauptung und Messung, sobald es eine Geschichte gibt (untere Schranke der gemessenen Quote, obere der Dauer). Schönen bringt dann nichts mehr, neue Bieter ohne Geschichte brauchen (b) mit Kaution. (c) passt zum bisherigen Grundsatz „Gebot aus Messung, nie aus Selbstauskunft“ und macht ihn zum Grenzfall.
3. Preise. Bei pay-as-bid nennt niemand seine Kosten, sondern das, was der Wettbewerb hergibt. Versuch 4 zeigt, wie viel das sein kann: Die zweite Opus-Einheit war 0,3855 USD wert, das Gebot lag bei 0,07. Wer als Einziger schnell ist, kann bis an diesen Wert heran bieten. Wahrheitsgemäß wird das Bieten erst, wenn die Zahlung nicht vom eigenen Gebot abhängt (Vickrey-Clarke-Groves: der Gewinner erhält, was er den anderen erspart); dann zahlt der Käufer genau diese Knappheitsrente. Bekannte Schwächen von VCG gelten auch hier: hohe Zahlungen bei Komplementarität, Absprachen, ein Bieter unter mehreren Namen.
4. Kapazität. Zu viel zusagen wird durch (b) teuer. Zu wenig zusagen (zurückhalten) lohnt, wenn der Preis auf Knappheit reagiert; bei pay-as-bid mit festen Geboten nicht, bei jeder Regel, die Knappheit vergütet, schon.
5. Die Käufer. In Versuch 4 nennt jeder Auftrag seine Verzugskosten, und niemand zahlt sie. Konkurrieren Aufträge verschiedener Agenten, lohnt es, sie zu übertreiben: Nennt Auftrag c 0,06 statt 0,02 USD, bekommt er bei drei Einheiten die Stufe von b; b kommt zu spät, der wahre Schaden steigt von 0,02 auf 0,05, die Summe von 0,1472 auf 0,1772 USD. Wahr wird die Angabe nur, wenn der Auftrag für die knappe Einheit zahlt, mindestens den Schaden dessen, den er verdrängt. Dort wird der Schattenpreis aus Versuch 4 zur Zahlung, und zwar zwischen den Aufträgen. Koordination zwischen Agenten verlangt also Budgets auf der Seite der Aufträge; ohne sie sind Verzugskosten Gerede. Wegen der Komplementarität (Auftrag a braucht zwei Einheiten) gibt es dafür keine Preise je Einheit, nur Zahlungen je Paket.

Vorschlag zur Reihenfolge, falls weitergebaut wird: zuerst (c), weil es ohne Geld auskommt und die Messung ohnehin da ist; dann die Zahlung der Aufträge für verdrängte Aufträge an den Zahlen aus Versuch 6 durchrechnen (Rechnung, keine Läufe); Haftung mit Kaution (b) erst, wenn es Bieter mit eigenem Budget gibt. Offen und Sache des Nutzers: ob Bieter und Aufträge überhaupt verschiedene Eigentümer haben sollen; davon hängt ab, ob das Spiel existiert.

Nachtrag 2026-12-04 (Nutzer: „verschiedene Eigentümer“). Bieter und Aufträge gehören verschiedenen Eigentümern; das Spiel existiert also, auf beiden Seiten. Die Zahlung der Aufträge für verdrängte Aufträge ist an Versuch 6 gerechnet (`agents/verdraengung.py`, `agents/round6/verdraengung.txt` in schneist/auction auf dem Stand a47cb60; seit Versuch 7 `agents/round6/zahlungen.json`; Rechnung, keine Läufe, die Auktion erhebt nichts davon): Verdrängung eines Auftrags = Kosten der anderen Aufträge (Gebote plus Verzug) mit ihm, minus ohne ihn. Bei drei Opus-Einheiten zahlten a und b je 0,0014 USD je Lauf zusätzlich zu ihren Geboten, c nichts; bei zwei Einheiten a 0,0329 (a nimmt beide, b und c kommen zu spät); bei null und bei vier Einheiten niemand. Das Beispiel aus Punkt 5: Nennt c 0,06 statt 0,02, bekommt c die Opus-Stufe von b und zahlt dafür 0,0314; c kostet der Lauf dann 0,0585 statt 0,0285 USD, das Übertreiben lohnt nicht mehr. Die Zahlungen sind klein, solange Kapazität reicht, und springen an der Stelle, an der ein Auftrag mit Komplementarität die anderen verdrängt. Offen: wer die Zahlung erhält (der Verdrängte, der Auktionator), und die Regel (c) für die Eigenschaften; beides nicht entschieden.

Nachtrag 2026-12-05, Versuch 7 (Nutzer 04.12.: Regel (c) bauen; die Zahlung geht an den Verdrängten). Beides in schneist/auction, Commit 8327efe; in der Engine nichts geändert.

- Regel (c) ist gebaut: `solve AUCTION ROUND OUT MEASURED`. Je Bieter, Los und Eigenschaft zählt für die Anforderungen der schlechtere Wert aus Behauptung und Messung (bei `sum` der größere, bei `product` die kleinere Quote); ohne Messung gilt die Behauptung. Gebot, Hash und Zahlung bleiben unverändert, die Messwerte stehen im Zuschlag, `check-award` rechnet auf denselben Werten. Probe an Runde 5: Messung gleich Gebot ergibt den Zuschlag von Runde 5 (haiku-opus, 27,1085 USD je 1000 Läufe); der Bericht von Opus mit 30 s gemessen statt 8,3 s behauptet ergibt opus-opus zu 91,5858 USD. Grenzen: Wo nichts gemessen ist, lohnt Schönen weiter; eine schlechtere Messung kostet den Bieter Lose, kein Geld (keine Haftung im Sinn von (b)); dass die Messung stimmt, belegt der Zuschlag nicht, das hängt am Record-Log.
- Zahlung an den Verdrängten, gerechnet an Runde 6 mit drei Opus-Einheiten (`agents/verdraengung.py`, `agents/round6/zahlungen.json`): a zahlt c 0,0014 USD je Lauf, b zahlt c 0,0014. Die Seite des Zahlers trägt: Wer Verzugskosten übertreibt, um eine Einheit zu bekommen, zahlt für den Verdrängten. Die Seite des Empfängers trägt nicht. Erstens wird c doppelt entschädigt: Es fehlt eine Einheit, aber a und b verdrängen c je für sich; c erhält 0,0028 und steht mit 0,0257 besser da als rechtzeitig bedient (0,0271). Zweitens hängt die Entschädigung an der eigenen Angabe: Nennt c 0,05 statt 0,02, bleibt der Zuschlag gleich, c erhält 0,0628, Gewinn 0,06 je Lauf. Geht dieselbe Zahlung an den Auktionator, hat kein Auftrag einen Grund zu übertreiben, das Geld verlässt aber die Aufträge. Das ist der bekannte Gegensatz zwischen wahrheitsgemäßen und ausgeglichenen Zahlungen (bei VCG nicht beides zugleich). Offen und Sache des Nutzers: Empfänger doch der Auktionator; oder Entschädigung nach einem Wert, den der Verdrängte nicht selbst nennt (etwa gemessene Verzugskosten); oder die Verzerrung hinnehmen.
- Entschieden (Nutzer 2026-12-05): Die Zahlung geht an den Auktionator. Neu gerechnet (auction 4df7f54): a und b zahlen je 0,0014 USD je Lauf, c nichts und trägt 0,0285. c gewinnt durch Übertreiben nichts mehr: bei Angaben bis 0,08 statt 0,02 nie weniger als 0,0285; ab 0,051 wird c rechtzeitig bedient, zahlt 0,0314 und trägt 0,0585. Preis der Regel: 0,0028 USD je Lauf verlassen die Aufträge. Grenzen: ein Auftrag allein geprüft, keine Absprachen; die Aufträge sind angenommen; nichts wird erhoben.

Nachtrag 2026-12-05, Versuch 8 (Nutzer: gemessene Aufträge, erst verschiedene Aufgaben, dann Verzugskosten aus einem Folgeschritt). Drei verschiedene Aufgaben statt dreimal derselbe Flow: `gruss` (Versuch 2, 40 Läufe auf ase 38b949f), `lager` (fünf Quellen, zwei Fehler) und `mahnung` (drei Quellen, drei Fehler, zwei davon in der Logik), 80 neue Läufe auf ase 1091d29; Daten und Tabelle in schneist/auction `agents/README.md`, Commit 38be52a. Gemessen: Auf `mahnung` gelingt Haiku die Reparatur in 9 von 20 Versuchen; der Flowpreis bleibt trotzdem unter einem Drittel von Opus (0,0442 gegen 0,1421 USD), verloren geht Zeit (369 s bis zum abgenommenen Ergebnis gegen 80 s). Eine Runde über drei Aufträge, je einer je Aufgabe; Frist, Verzugskosten und Mindestquote nach einer Regel für alle gleich gesetzt (Frist in der Mitte zwischen nur Haiku und nur Opus, 0,10 USD, 0,9), sodass sich die Aufträge nur im Gemessenen unterscheiden. Ergebnis nach Opus-Einheiten: ohne Einheit kein Zuschlag (mahnung erreicht die Quote nur mit Opus in der Reparatur); die erste Einheit geht an mahnung, die zweite an gruss (Wert 0,0355), die dritte an lager (0,0215), weitere sind nichts wert. Die Reihenfolge nennt niemand, sie folgt aus den gemessenen Geboten: Die Frist zu halten kostet bei gruss 0,0645 und bei lager 0,0784 USD je Lauf. Die Komplementarität aus Versuch 4 tritt hier nicht auf, weil jeder Auftrag nur eine Opus-Einheit braucht; der Wert einer Einheit fällt mit jeder weiteren. Verdrängungszahlung an den Auktionator bei zwei Einheiten: a und c zahlen je 0,0215 für b; b gewinnt durch Übertreiben nichts. Grenzen: zehn Läufe je Belegung; Frist, Verzugskosten und Mindestquote sind weiter gesetzt, nun nach einer Regel; gruss wurde zwei Tage früher auf einem anderen ase-Commit gemessen.

Nachtrag 2026-12-05, Versuch 9 (zweiter Weg: Verzugskosten aus einem Folgeschritt). Die Sprache bekommt `overCost {per, amount}` an einer Summen-Anforderung: jeder angefangene Schritt über der Schranke kostet `amount`. Ein Auftrag nennt `lateCostPerSecond`; Frist 0, weil der Nachfolger von Anfang an wartet. Der Satz ist nicht gesetzt, sondern n mal der Preis einer nach Zeit bezahlten Maschine (c7a.4xlarge Spot, 0,47 USD/h, aus ducktest `cfd_v110_infra/RUNBOOK.md`, Stand 28.10.). Ergebnis (`agents/round9/warten.json` in auction 43703ea): bei 1 bis 10 Maschinen bleibt alles bei haiku außer der Reparatur von `mahnung` (Mindestquote); ab 15 Bericht von `gruss` mit opus, ab 20 Reparatur von `lager` und Bericht von `mahnung`, ab 25 Reparatur von `gruss`, ab 30 alles opus. Damit folgt der Zeitwert aus Gebot und Zuschlag und aus einer Rechnung, nicht aus einer Angabe; Agenten, die nach Tokens bezahlt werden, haben für sich keinen. Grenzen: Stufen nur an zehn Stellen, Preis fünf Wochen alt, keine Maschine hat wirklich gewartet.

Nachtrag 2026-12-05, Versuch 10 (eine Runde ausgeführt). Bis hier war jeder Zuschlag aus Messungen gerechnet und nichts lief seinetwegen. Jetzt läuft jeder Auftrag der Runde aus Versuch 8 mit der zugeschlagenen Belegung, viermal, und `agents/abrechnung.py` stellt Gebot und Lauf nebeneinander (`agents/round10/` in auction 3bef39a). Der Zuschlag trägt: `mahnung` 4/4 abgenommen und pünktlich, `lager` wie zugeschlagen verspätet, `gruss` 3/4. Zwei Befunde für das Konzept. Erstens: Wer seine mittleren Kosten bietet, trägt die Streuung (opus bekam 0,8425 und kostete 0,8679 USD). Zweitens: Die Regel „gezählt wird das Schlechtere aus Behauptung und Messung“ (Versuch 7) ist bei kleinen Stichproben unruhig; ein gescheiterter Lauf von vier senkt die gezählte Quote von 0,90 auf 0,75 und kippt den Zuschlag für `gruss`. Zur Wahl standen Mindestzahl, Zusammenlegen mit den Läufen hinter dem Gebot und eine untere Vertrauensgrenze; Nutzer 2026-12-05: zusammenlegen. Gezählt wird das Schlechtere aus Behauptung und der zusammengelegten Messung. An Versuch 10 ändert das die Frist (hält wieder), nicht die Quote (21 von 24 gegen eine Mindestquote von 0,9, auf der das Gebot genau lag). Ein Gebot auf der Schwelle des Käufers ist also brüchig, gleich mit welcher Stichprobenregel. Offen bleibt auch, was der Käufer bekommt, wenn ein bezahlter Lauf nicht abgenommen wird.

Nachtrag 2026-12-05, Versuch 11 (wer einen nicht abgenommenen Lauf trägt; Nutzer: „ja und ja“ zum Vorschlag). Vier Regeln standen zur Wahl: (A) bezahlt wird nur der abgenommene Auftrag, dann verliert ein Bieter Geld für den Fehler eines anderen; (B) bezahlt wird je abgenommener Stufe; (C) der Bieter der gescheiterten Stufe wiederholt auf eigene Kosten; (D) er haftet für den Verzugsschaden, was ein billiger Bieter ohne Kaution nicht tragen kann. Gewählt: B und C, und der Folgeschaden bleibt beim Käufer, der ihn als erwarteten Schaden in den Zuschlag rechnet (Verzugskosten mal Wahrscheinlichkeit einer Wiederholung) statt einer harten Mindestquote. Der Bieter bietet damit Kosten je Versuch durch Quote; die Quote zu schönen lohnt nicht, er zahlt seine Fehlschläge selbst. Gerechnet an Versuch 8 (`agents/abnahme.py`, `agents/round11/`): Die Schwelle, an der Versuch 10 kippte, entfällt. Dafür fällt weg, was die Mindestquote nebenbei verhinderte: `mahnung` geht an haiku, das 9 von 20 Mal repariert, weil Verspätung pauschal kostet, gleich wie lang. Zur Wahl standen Verzug nach Zeit (`overCost`, Versuch 9) und eine Höchstzahl an Wiederholungen; Nutzer 2026-12-05: Zeit. Jede Sekunde über der Frist kostet, und die erwarteten Sekunden zählen jede Wiederholung mit. Mit den wartenden Maschinen aus Versuch 9 gerechnet, behält haiku `mahnung` nur, solange Zeit billig ist (1 und 2 Maschinen), ab 5 geht es an opus; niemand setzt eine Mindestquote oder eine Höchstzahl. Seit Versuch 12 (auction 3b08c2f) steht die Regel in Gebotssprache und Löser: `repeat` an einer Summen-Anforderung zählt die Dauer bis zur Abnahme (Wert durch Quote), der Bieter bietet seinen Preis bis zur Abnahme. Der Löser trifft die Belegungen der Rechnung für jede Zahl wartender Maschinen. Die Zeile bleibt linear, hält aber nur den Mittelwert: Bei einer Frist über null unterschätzt sie den erwarteten Verzug. Die Abrechnung (`abrechnung.py`) zahlt noch je Lauf, nicht je abgenommener Stufe; unter der neuen Regel ist noch nichts gelaufen. Mit Versuch 13 (auction fba88a3) ist das nachgeholt: zwei Runden (1 und 10 wartende Maschinen) liefen je dreimal bis zur Abnahme und wurden je abgenommener Stufe abgerechnet. Alle 18 Aufträge wurden abgenommen, der Käufer zahlte genau den Zuschlag, die Nachzählung hält. Mit einem gescheiterten Versuch von 37 ist die Regel ausgeführt, nicht gemessen; der Bieter, der den Mittelwert bietet, trägt Glück und Pech der Stichprobe. Versuch 14 rechnet dazu zwei andere Zahlungsregeln an denselben Läufen: Die Zahlung nach Ersparnis des Käufers (Vickrey) nimmt dem Bieter das Verlustrisiko, kostet den Käufer bei nur zwei Bietern aber das 2,5- bis 5,6-Fache; ein Aufschlag auf die eigenen Preise verschiebt bei opus schon mit 10 % eine Stufe. Die Frage bleibt offen, bis es mehr als zwei Bieter mit eigenen Interessen gibt. Versuch 15 (auction a16e322) misst sonnet als dritten Bieter: so teuer wie opus, aber langsamer, also ohne Zuschlag bei reichlich opus. Trotzdem wirkt es: Es übernimmt Stufen, wo opus knapp ist, und es senkt als Verlierer die Zahlung nach Ersparnis an opus auf weniger als ein Drittel. Ein Bieter, der nie gewinnt, macht den Preis der anderen; mit eigenen Interessen bietet weiterhin keiner. Versuch 16 (auction a905208) rechnet das nach: Bieten die Bieter für sich und werden zum Gebot bezahlt, zahlt der Käufer bei reichlicher Kapazität dasselbe wie nach Ersparnis, bei gleicher Belegung. Die Zahlungsregel entscheidet also nicht den Preis, sondern nur, ob Bieter ihre Kosten nennen können; die niedrigen Zahlungen der Versuche 1 bis 13 waren der Preis von Bietern, die Kosten verlangen. Was den Preis senkt, ist ein Nachbar: haiku ohne Konkurrenz verlangt das 3- bis 11-Fache. Versuch 17 (auction dc2b2e2) stellt den heutigen Zustand daneben, Listenpreis und Reihenfolge der Ankunft: Die Auktion ist in der Summe nie schlechter und nur bei knapper Kapazität besser (im Mittel 11 %, höchstens 26 % bei heutigen Preisen); steigen die Preise auf das Fünffache, verschwindet der Vorteil, weil kaum ein Auftrag die knappe Kapazität noch will. In der Summe gewinnen die Aufträge, einzeln nicht jeder. Versuch 18 (auction 7b8af02) nimmt die Zeit hinein: Ein knapper Bieter ist später wieder frei, und die zweite Stufe eines Flows wird erst gebraucht, wenn die erste fertig ist. Damit ist Zeit selbst Kapazität (ein opus füllt 2,8 Stufen statt einer), spät kaufen schlägt früh buchen, und der Auktion bleibt die Reihenfolge am knappen Bieter (bis 14 % bei heutigen Preisen).
