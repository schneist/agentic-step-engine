package ase.core

/** Ort im Term, etwa `$.steps[2].thenT`. */
opaque type Location = String

object Location:
  val root: Location = "$"

  extension (l: Location)
    def /(field: String): Location = s"$l.$field"
    def at(field: String, i: Int): Location = s"$l.$field[$i]"
    def show: String = l

/** Verstoß gegen Hülle oder Regeln. `message` richtet sich an das Modell: was falsch ist und was erlaubt ist. */
enum Violation:
  case OpNotAllowed(loc: Location, op: OpKind, allowed: Set[OpKind])
  /** FileExists in einer Hülle ohne ReadFile und ohne ListDir (D#97). */
  case ExistsNotAllowed(loc: Location, path: String, allowed: Set[OpKind])
  case InvalidPath(loc: Location, path: String, reason: String)
  case PathOutsidePrefix(loc: Location, path: String, prefix: String)
  case ShellNotAllowed(loc: Location, cmd: String, args: List[String], allowlist: Set[AllowedCommand])
  case NoArgPolicy(loc: Location, cmd: String, args: List[String])
  case ShellArgRejected(loc: Location, cmd: String, arg: String, reason: String)
  case WiderOps(loc: Location, extra: Set[OpKind])
  case WiderPrefix(loc: Location, child: String, parent: String)
  case WiderScope(loc: Location, child: String, parent: String)
  case WiderShell(loc: Location, command: AllowedCommand)
  case WiderSteps(loc: Location, child: Int, parent: Int)
  case DepthNotSmaller(loc: Location, child: Int, parent: Int, strict: Boolean)
  case IllFormed(loc: Location, reason: String)
  case StepBudgetExceeded(loc: Location, worstCase: Long, maxSteps: Int)
  case NestingTooDeep(loc: Location, nesting: Int, limit: Int)
  case PredicateNeverTrue(loc: Location, pred: Pred)
  case InvalidRepeat(loc: Location, max: Int)
  /** Ein Fill, der im schlechtesten Fall keinen Schritt ausführt (D#56). */
  case EmptyFill(loc: Location)
  /** Abnahme mit max < 1 (D#80). */
  case InvalidVerify(loc: Location, max: Int)
  /** Das Loch darf Code ändern, den seine Abnahme ausführt (D#80). */
  case VerifierWritable(loc: Location, code: String, prefix: String)
  /** Ein Aufruf ohne ein Pflicht-Flag seines Programms (D#87). */
  case RequiredFlagMissing(loc: Location, cmd: String, flag: String)
  /** Ein implizites Flag steht schon im Term; die Engine setzt es selbst (D#87). */
  case ImplicitFlagGiven(loc: Location, cmd: String, flag: String)
  /** Abort kommt nur aus Flows, nie vom Modell (D#111). */
  case AbortFromModel(loc: Location)
  /** Sitzung an einem Loch aus dem Modell (D#116): nur Flows legen Sitzungen fest. */
  case SessionFromModel(loc: Location, name: String)
  /** Ein Loch tritt einer Sitzung bei, sieht aber weniger als ein früheres Loch derselben Sitzung (D#116, D#9). */
  case SessionWidensSight(loc: Location, name: String, sees: String, earlier: Location, earlierSees: String)

  def loc: Location

  def message: String = this match
    case OpNotAllowed(_, OpKind.Hole, allowed) =>
      s"Hole ist hier nicht erlaubt; erlaubt sind: ${Violation.ops(allowed)}. ${Violation.holeHint}"
    case OpNotAllowed(_, op, allowed) =>
      s"$op ist hier nicht erlaubt; erlaubt sind: ${Violation.ops(allowed)}."
    case ExistsNotAllowed(_, path, allowed) =>
      s"FileExists($path) braucht ReadFile oder ListDir in der Hülle; erlaubt sind: ${Violation.ops(allowed)}."
    case InvalidPath(_, path, reason) =>
      s"Pfad „$path“ ist ungültig: $reason."
    case PathOutsidePrefix(_, path, prefix) =>
      s"Pfad „$path“ liegt außerhalb von $prefix; erlaubt ist nur $prefix. Ist dort etwas betroffen, nenne es im Ergebnis."
    case ShellNotAllowed(_, cmd, args, allowlist) =>
      val allowed = if allowlist.isEmpty then "keine" else allowlist.toList.map(_.show).sorted.mkString(", ")
      s"Befehl „${(cmd :: args).mkString(" ")}“ ist nicht erlaubt; erlaubt sind: $allowed."
    case NoArgPolicy(_, cmd, args) =>
      s"Für „${(cmd :: args).mkString(" ")}“ gibt es keine Argument-Policy; der Befehl lässt sich nicht prüfen."
    case ShellArgRejected(_, cmd, arg, reason) =>
      s"Argument „$arg“ für $cmd abgelehnt: $reason."
    case WiderOps(_, extra) =>
      s"Die Hülle erlaubt mehr als die umgebende: ${Violation.ops(extra)}. Nimm das heraus."
    case WiderPrefix(_, child, parent) =>
      s"pathPrefix $child liegt nicht unter $parent."
    case WiderScope(_, child, parent) =>
      s"scopePrefix $child liegt nicht unter $parent, unter dem die umgebende Hülle sieht."
    case WiderShell(_, command) =>
      s"Befehl „${command.show}“ ist weiter als alles, was die umgebende Hülle erlaubt."
    case WiderSteps(_, child, parent) =>
      s"maxSteps $child ist größer als die umgebenden $parent."
    case DepthNotSmaller(_, child, parent, strict) =>
      if strict then s"maxDepth $child muss kleiner sein als $parent."
      else s"maxDepth $child darf höchstens $parent sein."
    case IllFormed(_, reason) =>
      s"Loch ist unlösbar beschränkt: $reason."
    case AbortFromModel(_) =>
      "Abort ist hier nicht erlaubt. Beende mit Done und nenne in der Zusammenfassung, was fehlt."
    case SessionFromModel(_, name) =>
      s"session „$name“ ist hier nicht erlaubt: Sitzungen legt nur ein Flow fest. Lass das Feld weg."
    case SessionWidensSight(_, name, sees, earlier, earlierSees) =>
      s"Sitzung „$name“: dieses Loch sieht unter $sees, das frühere Loch ${earlier.show} unter $earlierSees; über den Verlauf sähe es mehr, als es darf. Nimm es aus der Sitzung oder gib ihm einen scopePrefix, der $earlierSees umfasst."
    case StepBudgetExceeded(_, worstCase, maxSteps) =>
      s"Im schlechtesten Fall $worstCase Schritte, erlaubt sind $maxSteps. Verkleinere Wiederholungen oder Loch-Budgets."
    case NestingTooDeep(_, nesting, limit) =>
      s"Verschachtelung $nesting, erlaubt sind $limit. Flache die Struktur ab."
    case PredicateNeverTrue(_, pred) =>
      s"Bedingung „${Pred.show(pred)}“ kann hier nie wahr werden: der Schritt davor liefert kein passendes Ergebnis."
    case InvalidRepeat(_, max) =>
      s"RepeatUntil braucht max ≥ 1, nicht $max."
    case EmptyFill(_) =>
      "Der Teilterm tut nichts. Liefere Schritte, oder beende mit Done und nenne darin den Grund."
    case InvalidVerify(_, max) =>
      s"verify braucht max ≥ 1, nicht $max."
    case VerifierWritable(_, code, prefix) =>
      s"Das Loch darf unter $prefix ändern und damit $code, das seine Abnahme ausführt; so könnte es die Abnahme " +
        s"selbst bestehen lassen. Gib dem Loch einen engeren pathPrefix, unter dem $code nicht liegt."
    case RequiredFlagMissing(_, cmd, flag) =>
      s"Jeder Aufruf von $cmd trägt $flag genau einmal; hier fehlt es."
    case ImplicitFlagGiven(_, cmd, flag) =>
      s"$flag setzt die Engine in jeden Aufruf von $cmd selbst (implizit); lass es weg."

  def render: String = s"${loc.show}: $message"

object Violation:
  /** Ein verbotenes Loch heißt meist: Der Term wollte verarbeiten, was er selbst erst liest (O#24, D#51, D#53, D#55). */
  val holeHint: String =
    "Ein Term sieht die Ergebnisse seiner eigenen Schritte nicht. Im Teilterm eines Lochs: lies, was du brauchst, " +
      "und beende ihn ohne Done; die nächste Runde sieht die Ergebnisse. Im Plan: lies vor dem Loch, das verarbeitet. " +
      "Schreibe nichts blind."

  private def ops(s: Set[OpKind]): String =
    if s.isEmpty then "nichts" else s.toList.sortBy(_.ordinal).mkString(", ")
