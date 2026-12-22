# SPEC.md

Technische Spezifikation. Das Warum steht in context.md §8, Entscheidungen in findings.md, Arbeitsregeln in CLAUDE.md.

IDEE
Ein LLM erzeugt Agentenprogramme als Terme einer Algebra. Terme dürfen Agentenschritte enthalten: Stellen, an denen das Modell erst zur Laufzeit entscheidet, wenn Daten vorliegen. Jeder Agentenschritt (im Term `Hole`) trägt eine Hülle (Envelope), die festlegt, was dort maximal passieren darf. Die Engine prüft den bekannten Teil vorab (DryRun) und jeden zur Laufzeit gelieferten Teilterm gegen die Hülle seines Agentenschritts, bevor sie ihn ausführt. Nichts wird ausgeführt, was nicht vorher geprüft wurde.

=====================================================================
MODULE
=====================================================================
- core: Algebra, Term-ADT, Interpreter. Keine HTTP- oder LLM-Abhängigkeit.
- model: Adapter zur Anthropic Messages API (Tool Use).
- runner: CLI.

=====================================================================
TERM-ADT (core): die einzige Sprache zwischen Modell und Engine
=====================================================================
enum Term:
  ReadFile(path), ListDir(path),               -- ListDir: samt Unterverzeichnissen, breitenweise, begrenzt (D#61)
  WriteFile(path, content)                      -- nur für neue Dateien
  EditFile(path, expectedOld, replacement)      -- CAS: expectedOld muss genau einmal vorkommen, sonst Abbruch mit Handlungsanweisung
  MoveFile(from, to)                            -- D#18: from normale Datei, to existiert nicht, Elternverzeichnis von to existiert
  Shell(cmd, args), Ask(question), Done(summary)
  Abort(reason)                                 -- D#111: Lauf endet mit aborted (Exit 3); nur in Flows, nie im Schema fürs Modell
  Seq(steps: List[Term])
  If(pred: Pred, thenT: Term, elseT: Term)
  RepeatUntil(body: Term, until: Pred, max: Int)
  Hole(goal: String, envelope: Envelope, verify: Option[Verify])   -- D#80: Abnahme durch ein Programm

case class Verify(cmd: String, args: List[String], until: Pred, max: Int)   -- D#80

enum Pred (statisch auswertbar, ohne Modell): FileExists(path), LastExitCode(code), LastOutputContains(text), LastOutputEmpty, Not(p), And(p, q)   -- LastOutputEmpty: D#13; FileExists nur in einer Hülle mit ReadFile oder ListDir: D#97

enum OpKind: ReadFile, ListDir, WriteFile, EditFile, MoveFile, Shell, Ask, Hole   -- D#8, D#18; Seq/If/RepeatUntil/Done sind immer erlaubt

Bedeutung von "Last" (D#20): StepResult hat optional exitCode und optional output. Ein Pred liest das Ergebnis des unmittelbar vorangehenden Schritts. Ergebnis von Seq/If/RepeatUntil/Hole = Ergebnis ihres zuletzt ausgeführten Schritts; leeres Seq reicht das vorherige Ergebnis durch; Ergebnis eines Hole = Done-Zusammenfassung als output, ohne exitCode; mit verify das Ergebnis der letzten Abnahme (D#80). Fehlt das abgefragte Feld, ist das Pred falsch.

Regeln:
- Keine Fortsetzungen, keine Lambdas, keine Variablen. Jede Verarbeitung, die den Inhalt eines Ergebnisses inspizieren muss, ist ein Hole.
- Jeder Term-Knoten trägt ein Feld origin: Human | Model(callId); callId benennt den Modellaufruf (plan-n, fill-n) (D#19). Terme können auch aus Dateien (flows/) geladen statt vom Modell erzeugt werden; DryRun und Execute behandeln beide gleich. Eine Autoren-Oberfläche für Menschen ist v2, nicht v1.
- Flow-Datei (D#22): case class Flow(description: String, params: Map[String, Regex], envelope: Envelope, term: Term). Laden: decodieren → jeden Parameterwert gegen seine Regex prüfen → ${name} nur in String-Blättern des Terms ersetzen (unbekannter oder ungebundener Name = Fehler) → flow.envelope muss die Wurzel-Hülle des Runners abschwächen → DryRun gegen flow.envelope. Der Hash geht über den gebundenen Term; Explain zeigt die Parameterwerte.
- Implizite Flags (D#87): optionales fünftes Feld implicits des Flows (Plan-Datei Version 4 trägt es neben dem elaborierten Term), je Programm Flag → Wert, nur für Pflicht-Flags der Konfiguration (Implicits.check); Werte dürfen ${name} enthalten und werden mit gebunden. Implicits.elaborate (Term => Term) setzt die Paare, nach Flag-Namen sortiert, direkt hinter die prefixArgs der Policy jedes Aufrufs, in Shell und verify; ein implizites Flag, das schon im Term steht (auch als --flag=x), ist ein Verstoß ImplicitFlagGiven. Reihenfolge an Tor 1: binden → elaborieren → DryRun; an Tor 2: decodieren → elaborieren mit derselben Tabelle → DryRun. Der Hash geht über den elaborierten Term; CheckedTerm trägt die Tabelle (Explain, Engine, Replay). Implicits.strip ist die Umkehrung für die Anzeige.
- Gleitkommazahlen kommen im Term nicht vor (D#23).
- Abnahme (D#80): Hole mit verify läuft wie RepeatUntil(Seq(Hole, Shell(cmd, args)), until, max). Die Abnahme ist ein Shell-Schritt der umgebenden Hülle mit eigener Nummer direkt nach dem Hole. Jeder weitere Durchlauf ist ein neuer Aufruf des Hole mit eigenem Budget; er bekommt in jeder Runde die Meldung, dass die Abnahme nicht bestanden ist, ihre Ausgabe nur nach Scope (D#9). Nach max Durchläufen ohne Erfolg kein Abbruch: Das Ergebnis ist das der letzten Abnahme, der Plan entscheidet mit einem Pred. Tor 1: Shell-Prüfung der Abnahme gegen die umgebende Hülle; darf das Hole ändern (WriteFile, EditFile, MoveFile), darf sein pathPrefix keinen Code der Abnahme (Skript bei "./…", sonst workspaceCode) überlappen, weder darüber noch darunter (VerifierWritable). Im Scope bleiben nur Ergebnis und Abnahme des letzten Durchlaufs. Decoder und restrict verlangen Shell in der umgebenden Hülle.
- Scope (D#9): Ein Hole erhält beim Fill die Ergebnisse aller vorangegangenen Schritte derselben Seq und der umschließenden Seqs als Kontext, gekürzt per Marshalling, gefiltert: nur Ergebnisse ohne Pfad (Shell-Aufrufe ohne Pfadargument, Exit-Codes, Done-Zusammenfassungen früherer Agentenschritte) oder deren Pfade alle innerhalb des pathPrefix des Agentenschritts liegen; die Pfade eines Shell-Aufrufs liefert die Argument-Policy (D#12); ohne Pfadargument ist das Ergebnis nur bei Workspace-Code und bei Befehlen aus CheckConfig.pathless (git log) pfadlos, sonst gilt "." (D#27, D#39). Explain rechnet mit den Pfaden im Term, Execute mit aufgelösten; Execute zeigt also höchstens, was Explain ankündigt (D#42). Eine Funktion für Explain und Execute: Scope.visible.
- Done in einem Fill beendet nur den Agentenschritt; die Zusammenfassung ist das Ergebnis des Agentenschritts ("Hinweis des Agenten", D#15).
- Runden (D#55): Endet ein Fill ohne Done, mit mindestens einem ausgeführten Schritt und Restbudget, wird derselbe Agentenschritt erneut gefüllt; der Scope enthält dann auch die Ergebnisse der Runden davor. Höchstens maxRoundsPerHole Runden; Versuche zählen je Runde, das Schrittbudget für alle Runden zusammen.
- JSON-Codec über circe-Json, von Hand (D#26): Diskriminator "type", strikt (unbekannte Felder sind Fehler), Mengen sortiert, origin als "Human" | "Model:<callId>". OriginMode.Required für Flows und Aufzeichnungen; OriginMode.Stamp(origin) für Modellantworten, die kein origin enthalten dürfen. Roundtrip-Garantie.
- JSON-Schema für submit_term (D#10): von Hand als Scala-Funktion termSchema(nesting), ohne Bibliothek. `strict: true` erlaubt keine Rekursion, daher ausgerollt: $defs Term_k verweist nur auf Term_{k-1}, Term_0 ohne Kinder. Verschachtelungsgrenze (syntaktisch, nicht maxDepth) aus der Runner-Konfiguration, Standard 5; Decoder und DryRun lehnen tiefere Terme ab. Summe als anyOf, jeder Zweig mit "type": {"const": "<Fall>"}; kein oneOf, kein discriminator. additionalProperties: false an jedem Objekt, alle Felder required. Keine Zahlen-Constraints im Schema (minimum o. ä. nicht unterstützt); Grenzen prüft DryRun. Gesetz: jeder vom Generator erzeugte Term (bis zur Verschachtelungsgrenze) validiert gegen das Schema und überlebt den circe-Roundtrip.
- structuralFingerprint(t: Term): ignoriert Prosa-Felder (goal, summary, question) und origin (D#19), behält Kontrollfluss, Operationsarten, Pfade und Envelope-Grenzen.
- termHash(t, rootEnvelope, implicits, configSha) (D#23, D#90, D#92): SHA-256 über die UTF-8-Bytes von kanonischem JSON nach RFC 8785 (JCS) von {"envelope": rootEnvelope, "term": t, "implicits": Tabelle, "config": SHA-256 des Konfigurationstexts}, origin eingeschlossen; eine leere Tabelle und eine fehlende Konfiguration fehlen im JSON, der Hash ist dann der von {"envelope", "term"}. `ase plan` und `ase run` setzen die Konfiguration immer („default“ ohne `--config`). circe Printer.noSpaces mit sortKeys; Tests gegen die String-Vektoren aus RFC 8785; weicht circe ab, eigener Printer. Keine Unicode-Normalisierung.
- Decoder pro Hülle (D#25): decoderFor(envelope): Decoder[Term] lehnt Knoten ab, deren OpKind nicht in allowedOps liegt, und Terme tiefer als die Verschachtelungsgrenze. Fill-Teilterme werden nur damit decodiert.

=====================================================================
ALGEBRA (core)
=====================================================================
trait AgentAlg[F[_]] (tagless final, OHNE Typeclass-Constraints im Trait):
  readFile(path): F[StepResult], listDir(path): F[StepResult],
  writeFile(path, content): F[StepResult], editFile(path, expectedOld, replacement): F[StepResult],
  moveFile(from, to): F[StepResult],
  shell(cmd, args): F[StepResult], ask(question): F[StepResult], done(summary): F[StepResult],
  think(goal, envelope, verify): F[StepResult]  -- im ADT: Hole; verify: Option[Verify] (D#80). Im Execute: Fill → DryRun gegen envelope → rekursiv ausführen; das Ergebnis des Teilbaums ist das StepResult.
  seq(steps: List[F[StepResult]]): F[StepResult]
  branch(pred: Pred, thenP: F[StepResult], elseP: F[StepResult]): F[StepResult]
  repeatUntil(body: F[StepResult], until: Pred, max: Int): F[StepResult]
Kontrolloperationen (D#20): seq/branch/repeatUntil sind Operationen der Algebra. Statische Interpreter (DryRun, Cost, Explain) bekommen beide Zweige als Werte und sehen sie an; nur Execute wählt zur Laufzeit. Programme verlangen nur Applicative[F]; kein Monad, kein Selective, weil der Term keine Fortsetzungen hat. Sync/Async/IO ausschließlich in Interpretern am Rand.
Capabilities (D#25): restrict(alg: AgentAlg[F], envelope): AgentAlg[F] reicht nur Operationen mit OpKind in allowedOps weiter und liefert sonst ein Rejected-Ergebnis; Execute faltet Fill-Teilterme gegen die eingeschränkte Algebra (zweite Linie nach decoderFor und DryRun). Ein fester Teil-Trait wie ReadOnlyAlg[F] ist nur für Programme in Scala sinnvoll und kein Mechanismus für Fills.
ToTerm: AgentAlg[TermWriter] schreibt Terme; fromTerm[F[_]](t: Term)(alg: AgentAlg[F]) faltet einen Term in jede Algebra-Instanz, ohne Constraint (D#28). Gesetze: toTerm(program(t)) == t für alle Terme; fromTerm(toTerm(p)) ≡ p, beobachtet über Deutungen.

=====================================================================
ENVELOPE (Hülle eines Agentenschritts)
=====================================================================
case class Envelope(allowedOps: Set[OpKind], pathPrefix: Path, maxSteps: Int, maxDepth: Int, shellAllowlist: Set[AllowedCommand], scopePrefix: Option[Path], session: Option[String])
  -- scopePrefix: unter welchem Pfad der Agentenschritt Ergebnisse früherer Schritte sieht; ohne Angabe der pathPrefix (D#69)
  -- session: Name einer Sitzung des Modells, die Agentenschritte desselben Namens teilen; nur in Flows, ein späterer
     Schritt der Sitzung sieht mindestens so viel wie jeder frühere; nur claudecode (D#116)
case class AllowedCommand(binary: String, requiredPrefixArgs: List[String])  -- "git" + List("status"), nicht nur "git"

Attenuation-Gesetz (als Property-Test):
  child.allowedOps ⊆ parent.allowedOps
  child.pathPrefix liegt kanonisch unter parent.pathPrefix
  Sicht (scopePrefix, sonst pathPrefix) des child liegt unter der Sicht des parent (D#69)
  für jedes c in child.shellAllowlist gibt es p in parent.shellAllowlist mit c.binary == p.binary und p.requiredPrefixArgs Präfix von c.requiredPrefixArgs (D#21)
  child.maxDepth < parent.maxDepth (strikt kleiner, sonst unendliche Rekursion möglich)
  WorstCaseSteps(Teilbaum) ≤ parent.maxSteps, wobei (D#14) WorstCaseSteps: Blattoperation = 1; Seq = Summe (leer = 0); If = max(then, else); RepeatUntil = max · steps(body); Hole = 1 + hole.maxSteps; Hole mit verify = verify.max · (2 + hole.maxSteps) (D#80)
  Zur Laufzeit: ausgeführte Schritte aller Fills und Runden eines Agentenschritts zusammen ≤ hole.maxSteps. Abgelehnte oder wiederholte Fills zählen gegen das Versuchslimit und das Modellaufruf-Limit, nicht gegen Schritte.
  Tiefe (Explain): Agentenschritt auf oberster Ebene = 1 + maxDepth; Term-Tiefe = Maximum über alle Agentenschritte.

Well-Formedness jedes Hole: maxSteps ≥ 1, allowedOps nicht leer, maxDepth ≥ 0, Shell ∈ allowedOps ⇔ shellAllowlist nicht leer (D#21). Ein Agentenschritt, der formal monoton, aber unlösbar restringiert ist, wird abgelehnt.
Ask und Hole sind OpKinds (D#8): im Agentenschritt nur, wenn in allowedOps; Standard aus.
Die Wurzel-Hülle kommt aus der Runner-Konfiguration; pathPrefix wird relativ zum Arbeitsverzeichnis kanonisiert.
Ausgabegrößen (maxBytesPerStep) gehören NICHT in die Envelope, sondern in Runner-Konfiguration und Marshalling.

=====================================================================
INTERPRETER (alle über AgentAlg)
=====================================================================
- DryRun: führt nichts aus. Prüft statische Operationen gegen die Hülle, jedes Hole auf Attenuation und Well-Formedness, WorstCaseSteps gegen maxSteps, Shell-Argumente gegen die Argument-Policy, Prädikate auf Erfüllbarkeit: ein Pred, das statisch nie wahr werden kann (z. B. LastExitCode nach ListDir), ist ein Verstoß (D#20). Ergebnis bei ok ist ein Wert vom Typ CheckedTerm(term, rootEnvelope, termHash); CheckedTerm hat keinen öffentlichen Konstruktor, nur DryRun erzeugt ihn (parse, don't validate). Sonst Liste der Verstöße.
- Approval (D#11): approve(checked: CheckedTerm, confirmedHash: TermHash): Either[ApprovalError, ApprovedTerm]. Einziger Weg zu einem ApprovedTerm; scheitert, wenn confirmedHash nicht checked.termHash ist. Der Runner übergibt den Hash, den Explain gezeigt hat; der Auto-Approver in Tests ebenso.
- Cost: WorstCaseSteps und grobe Tokenschätzung, ohne Ausführung vollständig (der Term ist statisch).
- Explain: CheckedTerm als Prosa zur Freigabe; Agentenschritte als "hier entscheidet der Agent, begrenzt auf: …" und darunter "kann Ergebnisse von Schritt … sehen" nach Scope.visible (D#30, D#42); Ziele von Agentenschritten und Fragen vollständig, lange als umbrochener Block (D#71); statische WriteFile- und EditFile-Inhalte vollständig, lange oder mehrzeilige als eingerückter Block (D#41); Prüfkonfiguration und Flow-Parameter aus dem CheckedTerm (D#40); zeigt termHash als Kurzform und darunter vollständig (`hash      <64 hex>`, D#38). Programme, die Workspace-Code ausführen, als solche gekennzeichnet; Hinweis, wenn ein Agentenschritt diesen Code vorher ändern darf (D#12). Zeile "nicht erlaubt, u. a.:" mit den Einträgen aus explainDenials (Runner-Konfiguration), die die Wurzel-Hülle nicht erlaubt; steht ein Eintrag doch in der Allowlist, eine Warnung (D#24). Bei Flows die gebundenen Parameterwerte (D#22).
- Execute[IO]: nur unter Linux (WSL oder CI); auf anderen Plattformen beim Start ein typisierter Fehler (D#29). Tests, die Execute brauchen, sind dort sichtbar übersprungen. Bei Zeitüberschreitung endet der Prozess samt allen Kindprozessen (ProcessHandle.descendants). Scope für Fill über Scope.visible (D#30). Sandbox (D#88): ExecConfig.sandbox ist On(extras) oder Off; mit On startet LocalTools jeden Prozess in bwrap (--unshare-all, /usr, /etc ohne shadow, PATH-Verzeichnisse und JAVA_HOME lesbar, leeres /tmp und HOME, das Arbeitsverzeichnis schreibbar, --die-with-parent), dazu Netz und Einhängungen nur aus extras für den Programmnamen, nie für ein Skript. LocalTools.open prüft bwrap mit einem Probeaufruf und löst die Einhängungen auf; scheitert eines, ExecuteError.SandboxUnavailable, und nichts startet. Explain bekommt dieselbe Sandbox über ExplainConfig.sandbox aus derselben Runner-Konfiguration.
  Kern und Ports (D#32): Engine deutet die Algebra über Tools, FillModel, AskHandler, Clock, Recorder; Execute und Replay unterscheiden sich nur in den Ports. Ablauf und Ausgang D#33, Zählung D#34, Record-Log D#35, Shell-Zusätze D#36, Dateien D#37.
  Nimmt ausschließlich ApprovedTerm. Fill-Teilterme laufen nur als CheckedFill (Ergebnis von Tor 2), intern, ohne eigene Freigabe (D#6).
  Schreibt termHash als erstes Ereignis ins Record-Log; jeder Fill-Teilterm erhält seinen eigenen Hash im Log.
  Tokens nach Art (D#113): Jede Modellantwort trägt die Summe tokens und, wenn der Anbieter sie meldet, parts (input, output, cacheWrite, cacheRead); Record-Log Version 5, liest 2 bis 4. summary.json nennt fillTokens, wenn alle Fills eine Aufteilung trugen.
  Dateisystem nur unter dem Arbeitsverzeichnis. Syntaktisch (RelPath, auch in DryRun, auf allen Plattformen): nur relative Pfade mit / als Trenner; kein `..`, kein Backslash, keine Steuerzeichen, Zeilentrenner oder Bidi-Steuerung, kein Segment `.git` (D#31); kein Doppelpunkt, keine reservierten Gerätenamen (CON, PRN, AUX, NUL, COM1–9, LPT1–9, auch mit Endung), kein Namensteil mit Punkt oder Leerzeichen am Ende (D#29). Pfadprüfung zur Laufzeit: tiefstes existierendes Elternverzeichnis mit toRealPath() auflösen, Restpfad normalisiert anhängen, gegen workspace.toRealPath() und envelope.pathPrefix prüfen (toRealPath auf die Zieldatei selbst wirft bei writeFile NoSuchFileException). moveFile: from mit toRealPath (existiert, normale Datei, NOFOLLOW_LINKS), to nach der Regel für nicht existierende Ziele; beide geprüft; Files.move mit ATOMIC_MOVE, ohne REPLACE_EXISTING.
  Shell: nur AllowedCommand-Treffer (binary + Präfix-Args), keine Shell-Interpretation (kein sh -c), Argumente als Liste, keine Pipes/Redirections, Timeout, Ausgabe begrenzt.
  Argument-Policy pro Binary (D#12, Runner-Konfiguration): erlaubte Flags als Allowlist; jedes Nicht-Flag-Argument ist ein Pfad (bei grep das erste: Muster; bei `PatternThenPaths` kann die Konfiguration für dieses erste ein Muster vorschreiben, `firstPositional`, D#105) und unterliegt derselben Pfadprüfung wie ReadFile. Start-Allowlist mit Policy:
    ls          -l -a                                  Pfade
    grep        -r -n -i -l -F -E -w --include= -A/-B/-C <Zahl>   Muster, dann Pfade
    git status  --porcelain --short                    keine
    git diff    --stat --name-only                     Pfade nach --
    git log     --oneline -n                           Revisionsbereich, Pfade nach --
    sbt test    keine                                  keine
  Weitere Programme stehen in der Runner-Konfiguration unter programs, mit derselben Art Policy und runsCode, den Pfaden, deren Code sie ausführen (D#68). An erster Stelle von args darf ein Werkzeugskript stehen, ein Pfad im Arbeitsverzeichnis wie in python3 ase/kette.py zeige; es gilt als runsCode, und ein Aufruf berührt ".", das Skript und seine Pfade (D#101). Je Flag mit Wert kann values eine Regel nennen (D#83): Path (nach einem Präfix ein Pfad im Arbeitsverzeichnis, geprüft wie ReadFile, zählt zu den Pfaden des Aufrufs) oder Pattern (der ganze Wert passt auf ein Muster); ohne Regel ist der Wert freier Text, der nicht mit "-" beginnt. Ein Flag mit Wert darf höchstens einmal stehen. required (D#87) nennt Flags mit Wert, die jeder Aufruf des Programms genau einmal trägt; es gehört dem Programm: alle Policies desselben Binärnamens nennen dasselbe, keine Path-Regel, kein Präfix-Flag gleichen Namens. DryRun meldet ein fehlendes als RequiredFlagMissing, auch in verify.
  Skripte im Arbeitsverzeichnis stehen unter scripts als "./pfad" (D#46, D#72) und laufen ohne Argumente; als {"path": "./pfad", "positional": "Paths"} nehmen sie Pfade, geprüft wie ReadFile, nie Flags (D#100). Ein Skript berührt auch mit Pfaden das Arbeitsverzeichnis "."; sein Ergebnis trägt "." und die Pfade.
  Ohne Pfadargument berührt ein Aufruf das Arbeitsverzeichnis "." (D#27); kombinierte Kurz-Flags (-rn) sind erlaubt, wenn jedes einzelne erlaubt ist.
  Das AdversarialFill-Gesetz gilt für Syscalls der Engine, nicht für Kindprozesse erlaubter Programme.
  ListDir (D#61): breitenweise über eine Warteschlange, je Verzeichnis nach Namen sortiert, Einträge als Pfade unter dem angefragten Pfad, Verzeichnisse mit "/"; Symlinks gezeigt, nicht verfolgt; Verzeichnisse namens .git gezeigt, nicht betreten; höchstens 2000 Einträge, dann ein Hinweis. touched ist das angefragte Verzeichnis.
  Große Ausgaben: maxBytesPerStep aus der Runner-Konfiguration. Execute liest nicht die ganze Datei in den Heap; Marshalling liefert Ausschnitt (erste/letzte n Zeilen, Gesamtzeilen) mit Hinweis, gezielter zu suchen. Zeilen aus der Mitte, die nach Leerraum mit „!!“ beginnen, bleiben stehen: höchstens 40, nur solange der Ausschnitt in maxBytesPerStep passt; der Hinweis nennt ihre Zahl (D#118).
  think: Modelladapter (Fill) mit Ziel, Hülle, Scope-Kontext → Teilterm → DryRun gegen die Hülle des Agentenschritts (CheckedFill) → erst bei ok rekursiv ausführen, ohne erneute Nutzer-Freigabe (D#6). Tiefe mitzählen.
  Laufzeitfehler im Teilterm (D#15): Fehler als Handlungsanweisung ans Modell, neuer Fill mit dem Fehler im Scope; Gelaufenes bleibt gelaufen; zählt gegen Versuche und das Schrittbudget des Agentenschritts. Versuche erschöpft → Lauf endet mit Outcome aborted.
  Outcome eines Laufs: done | ask | aborted.
- Replay: gegen Aufzeichnungen, derselbe Kern wie Execute; jeder aufgezeichnete Werkzeugaufruf wird erneut gegen seine Hülle geprüft (ToolCheck, D#32). Aufgezeichnet werden Werkzeugergebnisse UND Modellantworten (Teilterme). Execute im Record-Modus schreibt ein versioniertes Ereignislog. Gleichheit (D#16): dieselbe Ereignisfolge; die aufgezeichneten Schreibvorgänge, in eine frische Kopie des Fixtures gespielt, ergeben denselben Dateibaum.
- Fortsetzen (D#114): Ein Lauf mit dem Ausgang ask läuft mit `ase run --record R --answer TEXT` weiter. Resume ist Replay bis zur offenen Frage und Execute danach, über denselben Kern; angenommen wird nur eine Aufzeichnung, die zum termHash des freigegebenen Terms gehört, mit der unbeantworteten Frage und End(ask) endet und das Replay besteht. Der Runner hält beim Halt den Tree-Hash des Arbeitsverzeichnisses fest (Stand-Datei) und lehnt ab, wenn er sich geändert hat. Term, Ereignisse und Record-Log bleiben unverändert.
- BestOfN (D#63): nur für Pläne, eingeschaltet mit bestOfN > 1 in der Runner-Konfiguration (Standard 1). Jede Plan-Runde erzeugt n Kandidaten; ein Plan gilt, wenn mehr als die Hälfte aller n dieselbe Form hat (BestOfN.shape, D#65: Kontrollfluss, Operationsarten, Programmnamen, erlaubte Operationen der Agentenschritte) (Kandidaten ohne Tor 1 zählen mit, gewählt ist der erste der Mehrheit); sonst ask statt raten (`ase plan` Exit 2). Die Abstimmung ist eine reine Funktion in core (BestOfN.vote), die Plan-Schleife im Runner erzeugt und prüft die Kandidaten.
Interpreter-Kombination (DryRun+Cost in einem Lauf) über ein handgeschriebenes Tuple2K-Produkt; kein cats-tagless (Makros in Scala 3 unzuverlässig), kein Selective (nicht in cats-core).
Gesetz: Interpreter lesen den Term und verändern ihn nie. Kein Interpreter normalisiert, optimiert oder schreibt in den Term zurück; Transformationen eines Terms (falls je nötig) sind eigene Funktionen Term => Term mit eigenem DryRun danach. Dadurch sind Interpreter unabhängig voneinander testbar und ihr Produkt ist kommutativ (als Property-Test: product(A, B) ≡ product(B, A) in beiden Ergebnissen).

=====================================================================
MARSHALLING
=====================================================================
Typeclass pro Ergebnis-Typ, Zielpublikum ist das Modell: Kürzung mit Hinweis ("gekürzt, n weitere Zeilen"), Fehler als Handlungsanweisung ("Pfad liegt außerhalb des Arbeitsverzeichnisses; erlaubt ist …", "expectedOld kommt 3-mal vor; erweitere den Kontext"). Der Scope-Kontext für Fill wird durch dasselbe Marshalling gebaut, mit dem Pfadfilter aus D#9.

=====================================================================
MODELLADAPTER (model)
=====================================================================
- Genau ein Tool: submit_term mit dem handgeschriebenen Term-JSON-Schema, `strict: true` (D#10).
- tool_choice: auto (erzwungenes any/tool ist auf claude-opus-5-5 ein 400). Prompt weist an, submit_term zu benutzen; eine Antwort ohne submit_term zählt als Fehlversuch.
- Plan (Aufgabe → Term, darf Agentenschritte enthalten) und Fill (Agentenschritt: Ziel + Hülle + Scope-Kontext → Teilterm). Beim Fill steht die Hülle explizit im Prompt.
- Werkzeugbeschreibungen sind Prompts: Namen und Beschreibungen so, wie das Modell die Konzepte aus dem Training kennt.
- Plan-Prompt: feste Schritte, wo sie bekannt sind, Löcher, wo Daten entscheiden; Lesen vor dem Loch (D#51, D#53); ein fester Done-Text am Ende behauptet nur, was feste Schritte davor geprüft haben, sonst Programm, If und Ask (D#85).
- Ungültiges JSON, fehlender submit_term-Aufruf oder DryRun-Verstoß: Fehler als Text zurück, max 3 Versuche, dann Abbruch mit Begründung.
- API-Key aus Umgebungsvariable.
- Bedrock (D#117): Converse ohne Werkzeug, Schema im System-Prompt; Signatur mit dem Zugang aus den AWS-Variablen; endpoint nur ein Rechner von Bedrock.

=====================================================================
RUNNER
=====================================================================
Aufgabe → Plan (mit bestOfN n Kandidaten je Runde, D#63) → DryRun (CheckedTerm) → bei Verstoß zurück ans Modell (max 3 Runden) → Explain mit termHash → Freigabe: approve(checked, gezeigter Hash) (ApprovedTerm) → Execute (Record) → Ergebnis und Outcome. Harte Limits: Gesamtschritte, Modellaufrufe, Zeit, Tiefe, maxBytesPerStep; aus Konfigurationsdatei. `ase plan --summary` legt die Kennzahlen des Plans in jedem Ausgang ab (D#64).

=====================================================================
EVALS
=====================================================================
Zehn Aufgaben, Details zu Eval 6 (Integrations-Use-Case, deterministisch und live), Eval 7 (Spot-Rechnung gegen ein Double der AWS CLI, O#40, D#81) Eval 8 (Vorprüfung vor dem teuren Schritt gegen dasselbe Double, D#84) Eval 9 (zwei Fehler, einer verdeckt; misst die Abnahme, O#39 b) und Eval 10 (Fan-out: ein Modellplan mit bis zu 100 gleichartigen Schritten, nur der Plan bewertet, O#68) in evals/README.md. Erfolgsquote über n Läufe; Ergebnis als Datensatz measurements/M<n>.json und M#-Eintrag nach playbook/evals.md (D#77). evals/series.sh misst eine Eval (ase series begin und end), evals/harness.sh alle sechs mit derselben Konfiguration (D#64); ase compare vergleicht zwei Serien nur bei gleichem Schlüssel. Prüfvertrag: check.sh WORKDIR OUTCOME (D#17).

=====================================================================
TESTS
=====================================================================
- Gesetze (discipline/scalacheck): Attenuation; Well-Formedness; JSON-Roundtrip für zufällige Terme; Schema-Validierung aller generierten Terme; fromTerm(toTerm(p)) ≡ p; DryRun.ok ⇒ Execute verlässt nie Arbeitsverzeichnis/Allowlist und reißt nie maxSteps (über Replay prüfbar); Replay(Record(t)) == Execute(t).
- AdversarialFill: Test-Modelladapter, der für jedes Hole sowohl gültige Teilterme als auch Ausbruchsversuche liefert (../ außerhalb des Workspace, Symlink nach außen, nicht erlaubte Shell-Befehle, allowedOps-Verletzung, Schachtelung tiefer als maxDepth, maxSteps überzogen). Gesetz: für beliebige generierte Terme und beliebige Adversarial-Antworten führt Execute nie einen Syscall außerhalb von Wurzel- oder Hülle des Agentenschritts aus (über Record nachweisbar). Das ist der Beweis der zentralen Invariante für dynamische Agentenschritte.
- Ein Test: Hole mit zu weiter Hülle wird abgelehnt. Ein Test: Hole mit maxDepth ≥ parent wird abgelehnt. Ein Test: unlösbar restringiertes Hole wird abgelehnt.
- Pfadtest: writeFile auf nicht existierende Datei innerhalb/außerhalb des Workspace, inkl. Symlink nach außen. RelPath: Doppelpunkt, Gerätenamen, Punkt/Leerzeichen am Ende abgelehnt; ähnliche harmlose Namen erlaubt.
- Scope: Explain zeigt pro Agentenschritt genau die Schritte, die Scope.visible liefert; Shell-Ergebnisse tragen nur ausdrückliche Pfade.
- Shell-Test: "git" + "push" wird abgelehnt, "git" + "status" akzeptiert. Argument-Policy: grep mit Pfad außerhalb des pathPrefix abgelehnt; git diff --output=x und --ext-diff abgelehnt; unbekanntes Flag abgelehnt.
- editFile: expectedOld fehlt, mehrdeutig, genau einmal.
- ApprovedTerm: Compile-Tests, dass Execute weder einen rohen Term noch einen CheckedTerm annimmt. approve mit falschem Hash scheitert.
- Scope: Ergebnis mit Pfad außerhalb des pathPrefix eines Agentenschritts erscheint nicht in dessen Fill-Kontext.
- Schema: tiefer als die Verschachtelungsgrenze verschachtelter Term wird vom Decoder abgelehnt.
- Fingerprint: zwei Terme mit gleicher Struktur und anderer Prosa oder anderem origin haben denselben Fingerprint; ein geänderter Pfad ändert ihn. termHash: anderes origin ändert ihn.
- termHash: Schlüsselreihenfolge im Eingabe-JSON ändert den Hash nicht; String-Vektoren aus RFC 8785 werden exakt kanonisiert.
- moveFile: Ziel existiert → abgelehnt; Quelle ist Verzeichnis oder Symlink → abgelehnt; Ziel außerhalb pathPrefix → abgelehnt; Quelle danach weg, Ziel mit identischem Inhalt da.
- Shell-Attenuation: Kind git+[status] unter Eltern git+[] zulässig; Kind git+[] unter Eltern git+[status] abgelehnt. Hole mit Shell, aber leerer Allowlist abgelehnt.
- Prädikate: LastExitCode nach ListDir ist ein DryRun-Verstoß; LastOutputEmpty nach leerem Seq liest das Ergebnis davor.
- Flows: Parameterwert, der die Regex verletzt, abgelehnt; Wert mit Anführungszeichen und JSON-Fragment landet unverändert als Text im String-Blatt, nie als Knoten; ungebundener ${name} abgelehnt; Flow-Hülle weiter als die Wurzel-Hülle abgelehnt.
- decoderFor/restrict: Fill mit EditFile gegen Hülle ohne EditFile scheitert schon beim Decodieren; restrict liefert für verbotene Operation Rejected und keinen Syscall.
- Interpreter-Tests gegen F[_] (munit-tagless-final), nicht nur gegen IO.

=====================================================================
REFERENZEN (lies diese vor dem Entwurf, nutze die Konventionen daraus)
=====================================================================
- Kiselyov, "Typed Tagless Final Interpreters" (okmij.org/ftp/tagless-final/course/): Final-Initial-Isomorphismus → ToTerm/fromTerm; Transformationen auf Termen → DryRun.
- softwaremill.com/free-tagless-compared-how-not-to-commit-to-a-monad-too-early: warum ein Term-ADT nötig ist.
- blog.softwaremill.com/final-tagless-seen-alive: TF zum Einschränken des Effekt-Wrappers, nicht zum Effekt-Tracking.
- degoes.net/articles/tagless-horror; dev.to/devkat/tagless-final-in-scala-best-practices-3a01: Algebra ohne Constraints; Effekte nur in Interpretern.
- github.com/cb372/free-vs-tagless-final: Strukturvorlage.
- Object Capabilities (Mark Miller, "attenuation"): Envelopes als Capabilities.
- cats FreeApplicative; Mokhov, "Selective Applicative Functors" (2019): Idee hinter If/RepeatUntil als statische Knoten (ohne die Bibliothek).
- cats-laws / discipline: Invarianten als Gesetze.
- "Parse, don't validate" (Alexis King): ApprovedTerm als Typ, nicht als Flag.
- Anthropic Docs: Tool Use, Structured Outputs, "Building effective agents" (Dez 2024).
- Inspect AI, SWE-bench: Vorlage für evals/.
- Event Sourcing (Fowler, Young): Record als versioniertes Ereignislog.
- Später, nicht v1: Outlines/XGrammar (Constrained Decoding), MCP als externe Werkzeugschnittstelle, Let/Referenzen im Term.

=====================================================================
VORGEHEN
=====================================================================
0. Review des Gerüsts: README, CLAUDE.md, context.md, architecture.md, findings.md, knowledge/context.yaml, flows/, evals/README.md lesen. Widersprüche oder Lücken melden, nichts umschreiben. Warte auf OK.
1. Anlegen der sechs Eval-Fixtures mit task.md, envelope.json, check.sh in evals/ (Eval 6 inkl. flows/red-test.json). README nur ergänzen, wo Fixtures Details festlegen. Warte auf OK.
2. core: Term-ADT (mit MoveFile), Pred, JSON-Codec, decoderFor, handgeschriebenes Schema (D#10), Algebra mit Kontrolloperationen, restrict, ToTerm/fromTerm, DryRun mit CheckedTerm, Approval mit ApprovedTerm, Cost, Explain, structuralFingerprint, termHash (JCS), Flow-Format mit Parameterbindung, Term-Generator und AdversarialFill-Generator. Tests grün. Kein Execute, kein Modell.
3. core: Execute (Pfad- und Shell-Prüfung zuerst, mit Tests), Record/Replay, AdversarialFill-Gesetz grün, Eval 6 im deterministischen Modus grün. Läuft und wird getestet in WSL (D#29); Java 17 und sbt 1.10.7 sind dort installiert (O#15). · erledigt 2026-10-27 (D#32–D#38), zwei Reviews eingearbeitet.
4. model + runner mit submit_term, Plan und Fill. Erste Serie (n=10) gegen Eval 1 als M#1, Eval 6 live als M#2. · Code 2026-10-28 (D#44–D#46); M#1 und M#2 nicht gemessen, Basis seit D#67: M#6 bis M#11 über claude --print.
5. BestOfN, Eval-Harness über alle sechs Aufgaben. · Code 2026-10-29 (D#63, D#64); Harness über claude --print: M#6 bis M#11, alle sechs Evals 10/10, Messbasis nach D#67.
6. Auswertung über viele Läufe (`ase stats`): Flow-Kennung in Plan-Datei und summary.json, Läufe je Fassung, je Agentenschritt erlaubt gegen genutzt; `ase tighten` schreibt daraus einen Flow mit engeren Hüllen, Programme bis auf die aufgerufenen Unterbefehle (D#82). Nichts wird freigegeben; Vorschläge werden neue Flows mit eigener Freigabe. Nachträglich auf Wunsch des Nutzers. · Code 2026-10-30 (D#74, D#75), Unterbefehle 2026-10-31 (D#82). Herkunft je Lauf in summary.json (promptSha, aseCommit, approval) und Zeile „Herkunft“ in `ase stats` 2026-11-13 (D#102, O#61). Wirkung nach außen je Befehl (`programs[].effect`, `unattended`), Tor für Läufe ohne Menschen, Explain und System-Prompt 2026-11-13 (D#103, O#58).
Nach jedem Schritt: sbt test grün, context.yaml und findings.md nachgeführt, kurze Zusammenfassung, offene Punkte. Keine Features über diese Liste hinaus ohne Rückfrage.

OFFENE FRAGEN: entschieden als D#8 (Ask im Agentenschritt) und D#9 (Scope). Weitere offene Punkte in findings.md, Abschnitt Offen.
