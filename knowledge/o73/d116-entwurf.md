# Entwurf D#116: Agentenschritte in einer Sitzung des Modells (O#73)

**Entschieden als D#116 am 2026-12-14** (Nutzer: „Session name per step, claude CLI first, restart fresh“); was davon abweicht, steht in `findings.md` unter D#116: das Feld liegt in der Hülle des Lochs, nicht am Loch selbst, und Record-Log und Ereignisse bleiben unverändert (kein v6, kein Ereignis für den Neubeginn). Der Text unten ist der Entwurf, wie er vorgelegt wurde.

Stand 2026-12-14, Entwurf zur Durchsicht durch den Nutzer. Damals war nichts davon entschieden; der Prototyp
(`sharedSession`, 13c2553) liegt nur auf dem Arbeitszweig. Grundlage: M#66 in `findings.md`.

## Was M#66 zeigt und was nicht

- Gleicher Erfolg (10/10 in allen sechs Zellen), billiger je abgenommenem Lauf: haiku 22.0 %, sonnet 46.2 %
  (10 von 10 Paaren, p = 0.0020), opus 12.7 %. Nur sonnet ist vom Zufall getrennt.
- Eine Eval, ein Anbieter (claudecode), n = 10. Warum es billiger ist, ist Vermutung (kürzere Antworten oder nur
  Lesen aus dem Cache), nicht getrennt.
- **Befund am Prototyp:** Im Prototyp teilen alle Fills eines Laufs die Sitzung. Der dritte Agentenschritt von Eval 9
  (REPORT.md schreiben, pathPrefix `REPORT.md`) sah damit im Verlauf die Dateiinhalte unter `src/`, die die beiden
  Schritte davor gelesen hatten. Nach D#9 sieht er sie nicht. Der Prototyp hat die Sicht nach D#9 in diesem Schritt
  erweitert. Nachgesehen in der Sitzung eines Laufs der Serie (sonnet, gemeinsam): Der Prompt von Loch 6 nennt selbst
  nur Schritt 1, 3, 4 und 5; im Verlauf davor stehen Schritt 2 (`list src`) und 4.2.1 (`read src/Farewell.scala`).
  Das gemessene Ergebnis enthält diesen Schritt; eine Messung der Form unten steht aus.

## Vorschlag

1. **Wo:** Ein Loch bekommt ein optionales Feld `session` (ein Name). Löcher mit demselben Namen teilen eine Sitzung
   des Modells, in der Reihenfolge, in der sie laufen; Runden, erneute Versuche und Durchläufe nach einer nicht
   bestandenen Abnahme bleiben in der Sitzung. Löcher ohne Namen bleiben, wie sie sind (ein Aufruf ohne Verlauf).
2. **Nur in Flows:** Das Feld darf nur an Löchern mit Herkunft Human stehen. Ein Loch aus einem Modellplan oder einem
   Fill mit `session` lehnt Tor 1 ab. Schema und System-Prompt bleiben unverändert (promptSha, D#86: alle Schlüssel
   der bisherigen Serien bleiben gültig).
3. **Freigabe:** Das Feld ist Teil des Terms, also im termHash (D#11) und im Fingerprint; Explain nennt je Sitzung
   ihre Löcher („Sitzung reparatur: Loch 3, Loch 4“).
4. **Sicht (D#9):** Ein Loch darf einer Sitzung nur beitreten, wenn seine Sicht (`sees`) die Sicht jedes früheren
   Lochs derselben Sitzung umfasst. Sonst lehnt Tor 1 den Flow ab, mit dem Namen der Sitzung und beider Löcher. So
   sieht kein Loch über die Sitzung mehr, als es nach D#9 ohnehin sehen dürfte. In Eval 9 hieße das: Ursache und
   Reparatur teilen eine Sitzung, der Bericht nicht (oder er bekommt ausdrücklich `scopePrefix` `src/`).
5. **Anbieter:** claudecode (über `--session-id` und `--resume`, wie im Prototyp) und anthropic (der Adapter schickt
   den Verlauf als Nachrichten mit). ollama und agy: Ein Flow mit `session` wird vor der Freigabe abgelehnt, nicht
   still ohne Sitzung ausgeführt.
6. **Record-Log und Replay:** Version 6: Ein Fill trägt den Namen seiner Sitzung. Replay liest die Antworten aus dem
   Log und ruft kein Modell; es ändert sich nichts. Fortsetzen nach einer Frage (D#114): Nach der Antwort beginnt
   jede Sitzung neu, weil die Sitzung des Anbieters nicht mehr da sein muss; das Log sagt es mit einem eigenen
   Ereignis.
7. **Nicht dabei:** keine Sitzung über die Stufen einer Folge (das wäre ein Datenfluss zwischen Stufen, gegen D#112);
   keine Sitzung für den Plan-Aufruf; keine Konfiguration, die alle Fills eines Laufs zusammenlegt (der Prototyp wird
   nicht übernommen).

## Andere Wege

- **Schalter in der Konfiguration** (der Prototyp): wäre über configSha schon im Hash (D#92), legt aber alle Fills
  zusammen und verletzt mit Punkt 4 die meisten Flows mit einem Berichtsschritt. Verworfen.
- **Nur gemeinsamer Anfang des Prompts im Cache** (Form c in O#73): der System-Prompt liegt heute schon im Cache des
  Anbieters; ohne Verlauf ist darüber hinaus wenig zu holen. Nicht gemessen.
- **Verlauf gefiltert nach Sicht:** bei claudecode nicht machbar (die CLI hält den Verlauf), bei anthropic machbar,
  aber zwei Regeln für eine Sache. Verworfen zugunsten von Punkt 4.

## Kosten der Umkehr

Gering, solange nur Flows das Feld tragen: Entfernen hieße, das Feld aus den Flows zu nehmen; Modellpläne und
System-Prompt bleiben unberührt.

## Was danach zu messen ist

Die Algebra ändert sich (D#13), also ein M# nach dem Bau: Eval 9 mit Abnahme, Ursache und Reparatur in einer Sitzung,
Bericht ohne, gegen den Arm heute, haiku, sonnet, opus je 10 Läufe wie M#66. Kosten aus M#66 hochgerechnet etwa
3.66 USD; der Betrag wird vor dem Start genannt.

## Offene Fragen an den Nutzer

1. Feld am Loch (Vorschlag) oder doch Schalter in der Konfiguration?
2. anthropic gleich mitbauen oder zuerst nur claudecode?
3. Fortsetzen nach einer Frage: Sitzung neu beginnen (Vorschlag) oder Fortsetzen für Flows mit Sitzung ablehnen?
