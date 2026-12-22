# agentic-step-engine

**Das Sprachmodell schreibt das Programm. `ase` prüft es, ein Mensch gibt es frei, dann erst läuft es.**

`ase` lässt ein Sprachmodell wiederkehrende Arbeiten an einem Repository erledigen: ein Release vorbereiten, einen roten Test reparieren, Doku nachziehen. Das Modell ruft dabei keine Werkzeuge einzeln auf, die sofort wirken. Es schreibt zuerst ein kleines Programm aus festen Schritten, mit **Agentenschritten** an den Stellen, an denen es erst zur Laufzeit entscheiden kann. Jeder Agentenschritt trägt eine **Hülle**: welche Operationen, unter welchem Pfad, wie viele Schritte. Du liest das Programm im Klartext und gibst seinen Hash frei. Danach läuft genau dieses Programm, und auch was das Modell später in einen Agentenschritt setzt, wird vor der Ausführung gegen dessen Hülle geprüft.

- **Der Plan ist das Programm.** Freigegeben wird kein Prosaplan, sondern ein Term mit Hash und fester Obergrenze für die Schrittzahl.
- **Rechte pro Agentenschritt.** Im selben Lauf darf ein Agentenschritt nur `CHANGELOG.md` ändern, ein anderer nur unter `docs/`.
- **Vorhersagbar.** Die Sprache ist klein und total: Jeder Lauf endet, und wie viele Schritte er höchstens braucht, steht vor dem Start fest ([Einordnung](#einordnung)).
- **Einmal freigeben, oft laufen lassen.** Ein Flow hat einen stabilen Hash und läuft mit `--approve <hash> --no-ask` auch in CI.
- **Erprobt.** Neun Testaufgaben mit bekanntem Ergebnis. Mit Claude bestanden fünf der sechs Standard-Testaufgaben 10 von 10 Läufen, die sechste 8 von 10 (die Arbeit war in allen zehn richtig, zwei Pläne hängten den Abschluss an eine zu strenge Prüfung). Zwei weitere gegen ein Double der AWS CLI und eine zur Abnahme von Agentenschritten zeigen, wo es noch hakt. Dazu im Einsatz an einem privaten Python-Projekt, auch gegen echtes AWS ([Zahlen](#wie-zuverlässig-es-ist)).

Prototyp in Scala 3 mit Kommandozeile, Apache License 2.0. Gedacht für Abläufe, die man einmal festlegt und oft laufen lässt, nicht als Ersatz für Claude Code oder Cursor im Alltag.

> **In English.** `ase` lets a language model do recurring chores on a repository, such as preparing a release or fixing a failing test. The model does not call tools one by one. It first writes a small program in a checked language, with *holes* where it decides at run time. Each hole carries an *envelope* that limits which operations, paths and steps are allowed there. Nothing runs before it has been checked, and nothing runs before a human has approved the program's hash. The language is total, a bounded-depth regular tree grammar without variables or recursion: every run terminates, and its worst-case step count is known before it starts. Prototype in Scala 3 under the Apache License 2.0. The documentation is in German.

## Wie es funktioniert

Das Modell schreibt einen **Term**: ein Programm als JSON in einer kleinen, festen Sprache. Sie kennt Datei lesen, ändern, anlegen und verschieben, erlaubte Shell-Befehle, Sequenz, Bedingung und begrenzte Wiederholung. Variablen gibt es nicht. Wo das Modell Daten braucht, die es beim Planen noch nicht hat, setzt es einen **Agentenschritt** (im Term `Hole`): „hier entscheide ich später“. Die **Hülle** (envelope) des Agentenschritts legt fest, welche Operationen unter welchem Pfad erlaubt sind, wie viele Schritte und welche Shell-Befehle.

1. **Plan.** Das Modell liefert den Term zu einer Aufgabe. Alternativ hat ihn ein Mensch als **Flow** geschrieben (eine Datei in `flows/`).
2. **Tor 1.** Ein **DryRun** prüft den Term, ohne etwas auszuführen: Pfade, Shell-Befehle und Flags, die Schrittzahl im schlechtesten Fall und die **Attenuation**. Die Hülle jedes Agentenschritts darf höchstens so weit sein wie die umgebende; Rechte werden nur enger.
3. **Freigabe.** **Explain** zeigt den Term im Klartext, mit der Hülle jedes Agentenschritts. Der Mensch bestätigt einen SHA-256-Hash über diesen Term, seine äußere Hülle, die impliziten Flags des Flows und die Konfiguration, unter der er läuft. Nur genau das läuft.
4. **Ausführen.** Die festen Schritte laufen. Bei einem Agentenschritt fragt `ase` das Modell nach einem Teilterm, einem **Fill**. **Tor 2** prüft ihn gegen die Hülle des Agentenschritts, bevor er läuft.

```mermaid
flowchart TD
    A[Aufgabe oder Flow] --> B[Plan: Term mit Agentenschritten]
    B --> C{Tor 1: DryRun}
    C -- Verstoß, Modellplan: neuer Versuch, max 3 --> B
    C -- Verstoß, Flow oder Versuche aus --> X[ase plan endet mit Exit 3]
    C -- ok --> D[Explain, Mensch bestätigt Hash]
    D --> E[Execute: feste Schritte]
    E --> F[Ergebnis und Record-Log]
    E -- Agentenschritt --> G[Fill: Teilterm vom Modell]
    G --> H{Tor 2: gegen die Hülle des Agentenschritts}
    H -- Verstoß, max 3 Versuche --> G
    H -- Versuche aus --> Y[Lauf endet: aborted]
    H -- ok --> E
```

## Beispiel: Release-Vorbereitung

Mara schneidet alle zwei Wochen ein Release. Zwei Schritte brauchen Urteil: das Changelog aus den Commits formulieren und die Doku-Stellen anpassen, die von geänderten Schnittstellen betroffen sind. Den Rest legt sie in [flows/release.json](flows/release.json) fest. Die Versionsänderung ist ein fester `EditFile` mit Compare-and-Swap: Er ersetzt nur, wenn der alte Text genau einmal vorkommt. Tag und Push macht Mara selbst, `git tag` steht nicht in der Allowlist.

### Was Mara vor der Freigabe sieht

`ase plan` prüft den Flow und legt den Term in einer Plan-Datei ab. Ein Flow braucht dafür kein Modell. `ase run` liest die Datei, prüft neu, zeigt denselben Explain und fragt dann. Die Zeile `explain` nennt den Hash gekürzt, `hash` vollständig zum Kopieren für `--approve`. Die Explain-Ausgabe unten stammt aus einem echten Aufruf.

```
$ ase plan --flow flows/release.json version=2.4.0 previous=2.3.0 --envelope release-envelope.json --config ase.json --out release.plan.json
$ ase run --plan release.plan.json --envelope release-envelope.json --config ase.json --workspace . --record ../ase-records/release-2.4.0.log
dryrun    ok  (worst case 23 steps, depth 2)
explain   66e023…421e
hash      66e0231e301a585dd69c460796fca7800759ea488f50b7a101b793b22d76421e
params    previous=2.3.0 version=2.4.0

1  führt aus: git status --porcelain
   wenn nicht Ausgabe leer:
2    fertig: Arbeitsverzeichnis nicht sauber; bitte erst committen oder stashen
   sonst:
3    führt aus: ./run-tests.sh (führt Workspace-Code aus)
     wenn nicht Exit-Code 0:
4      fragt: „Tests sind rot. Trotzdem weiter?“
5    führt aus: git log --oneline v2.3.0..HEAD
6    Hier entscheidet der Agent:
     Ziel (152 Zeichen):
     │ Formuliere das Changelog für 2.4.0 aus den Commits oben, gruppiert nach Features, Fixes, Breaking.
     │   Ergänze CHANGELOG.md oben, ändere nichts Bestehendes.
     darf ReadFile, EditFile · unter CHANGELOG.md · max 3 Schritte · Tiefe 0
     kann Ergebnisse von Schritt 3, 4, 5 sehen
     ohne Abnahme: kein Programm prüft das Ergebnis im Schritt selbst, kein zweiter Durchlauf
7    Hier entscheidet der Agent:
     Ziel (189 Zeichen):
     │ Finde Doku-Stellen unter docs/, die von geänderten öffentlichen Schnittstellen betroffen sind, und
     │   passe sie an. Betroffene Stellen außerhalb docs/ nicht ändern, sondern im Ergebnis nennen.
     darf ReadFile, EditFile, Shell · unter docs/ · max 12 Schritte · Tiefe 1 · shell: grep
     kann Ergebnisse von Schritt 3, 4, 5, 6 sehen
     ohne Abnahme: kein Programm prüft das Ergebnis im Schritt selbst, kein zweiter Durchlauf
8    ersetzt in build.sbt  „version := "2.3.0"“  durch  „version := "2.4.0"“
9    fertig: Release 2.4.0 vorbereitet; Tag und Push macht der Mensch

shell     ./run-tests.sh, git log, git status, grep
nicht erlaubt, u. a.: git push, git commit, git tag, rm, curl
sandbox   jeder Aufruf sieht nur das Arbeitsverzeichnis und Systemverzeichnisse (lesbar), ohne Netz

Freigeben? [y/N] y
approved  66e023…421e  → ../ase-records/release-2.4.0.log
```

### Was während des Laufs passiert

Drei Dinge muss man wissen, um das Log zu lesen. Erstens sieht ein Fill die Ergebnisse seiner eigenen Schritte nicht sofort. Endet er ohne `Done`, fragt `ase` das Modell erneut für denselben Agentenschritt, jetzt mit dem Gelesenen. Das ist eine **Runde**; ein Agentenschritt bekommt höchstens 3 davon. Zweitens teilen sich alle Runden das Schrittbudget des Agentenschritts, darum sinkt die Zahl hinter `≤`. Drittens fehlen die Nummern 2 und 4, weil diese Zweige nicht liefen. Die 16 Schritte am Ende zählen alle ausgeführten samt `Done` und einen je angenommenem Agentenschritt; abgelehnte Fills kosten Modellaufrufe, aber keine Schritte. Das Log ist konstruiert (echtes Format, erfundene Hashes und Zahlen).

```
1  shell  git status --porcelain             exit 0  (leer)
3  shell  ./run-tests.sh                     exit 0  (12 Zeilen)
5  shell  git log --oneline v2.3.0..HEAD     exit 0  (23 Zeilen)

6  hole   „Formuliere das Changelog für 2.4.0 aus den Commits…“
   fill   → Seq(ReadFile CHANGELOG.md, EditFile build.sbt)
   dryrun rejected  $.steps[1].path: Pfad „build.sbt“ liegt außerhalb von CHANGELOG.md; erlaubt ist nur CHANGELOG.md. Ist dort etwas betroffen, nenne es im Ergebnis.
          → an Modell: „Dein Teilterm wurde abgelehnt und nicht ausgeführt:⏎- $.steps[1].path: Pfad „build.sbt“ liegt außerhalb von CHANGELOG.md; erlaubt ist nur CHANGELOG.md. Ist dort…“
   fill   → Seq(ReadFile CHANGELOG.md)   hash a41c07…9e2f
   dryrun ok (1 steps ≤ 3)
   read   CHANGELOG.md                       (214 Zeilen)
   round  Runde 2: der Fill davor endete ohne Done, seine Ergebnisse gehen mit
   fill   → Seq(EditFile CHANGELOG.md, Done)   hash 5d2e11…08ac
   dryrun ok (2 steps ≤ 2)
   edit   CHANGELOG.md                       (CAS ok, +31 Zeilen)
   done   Changelog 2.4.0 ergänzt: 4 Features, 9 Fixes, 1 Breaking

7  hole   „Finde Doku-Stellen unter docs/, die von geänderten…“
   fill   → Seq(Shell grep, ReadFile docs/api.md, ReadFile README.md)
   dryrun rejected  $.steps[2].path: Pfad „README.md“ liegt außerhalb von docs/; erlaubt ist nur docs/. Ist dort etwas betroffen, nenne es im Ergebnis.
          → an Modell: „Dein Teilterm wurde abgelehnt und nicht ausgeführt:⏎- $.steps[2].path: Pfad „README.md“ liegt außerhalb von docs/; erlaubt ist nur docs/. Ist dort etwas betroff…“
   fill   → Seq(Shell grep, ReadFile docs/api.md, ReadFile docs/migration.md)   hash 9b07c3…41d0
   dryrun ok (3 steps ≤ 12)
   shell  grep -rn parseConfig docs/         exit 0  (3 Zeilen)
   read   docs/api.md                        (180 Zeilen)
   read   docs/migration.md                  (64 Zeilen)
   round  Runde 2: der Fill davor endete ohne Done, seine Ergebnisse gehen mit
   fill   → Seq(EditFile docs/api.md, EditFile docs/migration.md, Done)   hash 2c8140…b7e3
   dryrun ok (3 steps ≤ 9)
   edit   docs/api.md                        (CAS ok, +0 Zeilen)
   edit   docs/migration.md                  (CAS ok, +2 Zeilen)
   done   parseConfig in docs/api.md und docs/migration.md angepasst; README.md laut Commit-Log vermutlich betroffen, nicht gelesen

8  edit   build.sbt                          (CAS ok, +0 Zeilen)
9  done   Release 2.4.0 vorbereitet; Tag und Push macht der Mensch

Lauf beendet
16 Schritte · 6 Modellaufrufe · 0 Ablehnungen an Tor 1 · 2 Ablehnungen an Tor 2 · 4 Dateien geändert · 23.4k Tokens
Hinweis des Agenten (Agentenschritt 6): Changelog 2.4.0 ergänzt: 4 Features, 9 Fixes, 1 Breaking
Hinweis des Agenten (Agentenschritt 7): parseConfig in docs/api.md und docs/migration.md angepasst; README.md laut Commit-Log vermutlich betroffen, nicht gelesen
../ase-records/release-2.4.0.log · approved 66e023…421e
```

Die erste Ablehnung verhindert Schaden. Der Changelog-Schritt wollte nebenbei die Version in `build.sbt` anheben. Er durfte nur `CHANGELOG.md` anfassen; eine stille Versionsänderung an anderer Stelle wäre im Explain nie sichtbar gewesen (und hätte Schritt 8 scheitern lassen). Tor 2 lehnt ab, bevor etwas läuft, und der Lauf geht weiter. Die zweite Ablehnung ist die ehrliche Seite: Das Modell wollte etwas Sinnvolles tun und durfte nicht. Es nennt die Stelle im Ergebnis, und Mara entscheidet selbst.

## Warum nicht einfach Claude Code mit Regeln?

Ein Coding-Agent wie Claude Code lässt sich gut einzäunen. Der Plan-Modus zeigt vorher einen Plan. Erlaubnisregeln geben Werkzeuge, Befehlsmuster und Pfade frei. Subagents bekommen eigene Werkzeuglisten. Hooks können einzelne Aufrufe blockieren, und ein Devcontainer isoliert das Ganze. Was dabei bleibt:

- **Der Plan bindet nicht.** Im Plan-Modus ist der Plan Prosa, und danach ruft der Agent wieder Werkzeuge einzeln auf. Hier *ist* der freigegebene Plan das Programm, das läuft. Es ist an seinen Hash gebunden, und seine Schrittzahl hat eine feste Obergrenze.
- **Rechte gelten pro Agentenschritt, mit Pfad und Schrittbudget, und werden vor dem Lauf geprüft.** Anders als die Werkzeuglisten eines Subagenten sind die Hüllen Teil des freigegebenen Hashes und werden vor jedem Fill geprüft.
- **Einmal freigeben, oft laufen lassen.** Ändern sich Flow, Parameter oder die Hülle im Flow, ändert sich der Hash, und `ase run` gibt nicht frei. Ein vom Modell geplanter Term ist jedes Mal ein anderer und braucht jedes Mal eine Freigabe.
- **Entscheidungen zur Laufzeit gehen durch ein Tor.** Jeder Fill wird gegen die Hülle geprüft, bevor auch nur ein Schritt davon läuft. Bei einer Ablehnung bekommt das Modell die Begründung, und der Lauf geht weiter.

## Grenzen

- **Code im Repository läuft in einer Sandbox, aber ungeprüft.** `ase` prüft, was das Modell tut, nicht den Code von `./run-tests.sh` oder `sbt test`. Seit D#88 läuft jeder Programmaufruf in bubblewrap: Er sieht das Arbeitsverzeichnis, Systemverzeichnisse nur lesbar, ein leeres HOME und kein Netz, und seine Hintergrundprozesse enden mit ihm. Ein Skript erreicht so weder Zugangsdaten noch Netz, kann aber das Arbeitsverzeichnis beliebig ändern, auch Dateien, die der Term danach liest; nur `.git` ist auch für Skripte schreibgeschützt (D#91), sonst könnte es dort Code für das nächste `git` des Nutzers ablegen; Explain warnt vor einem Agentenschritt, der solchen Code ändern darf. Ohne `bwrap` startet `ase run` nicht, außer mit `"sandbox": false` in der Konfiguration. Ein Container drumherum bleibt sinnvoll.
- **Geprüft werden Ort und Art, nicht Inhalt.** Ein Agentenschritt kann innerhalb seiner Hülle schlechte Arbeit machen. Hüllen, die ein Modell selbst plant, können weiter sein als nötig. Den Explain muss also jemand lesen.
- **Kein Zurückrollen.** Was gelaufen ist, bleibt gelaufen. Was außerhalb des Arbeitsverzeichnisses bleibt, etwa eine gestartete Maschine, sagt die Konfiguration je Befehl (`effect`); dann markiert Explain den Schritt, und ohne Menschen läuft so ein Befehl nur mit einem Ask davor oder ausdrücklich erlaubt (D#103).
- **Mehr Modellaufrufe.** Ein Plan und je Agentenschritt mindestens ein Fill. Claude braucht in den Testaufgaben je nach Aufgabe 12k bis 69k Tokens je Lauf, ein Flow mit vier Agentenschritten wie in Eval 7 rund 135k bis 160k. Ein Agentenschritt, der über mehrere Runden viel liest, kostet mehr, weil jede Runde das Gelesene wieder mitbekommt: im Einsatz 150k bis 330k (M#56, M#57). Ein Vergleich mit einem Agenten, der Werkzeuge direkt aufruft, ist nicht gemessen.
- **Kleine Sprache.** Sie bearbeitet Dateien und ruft eine kleine Liste von Shell-Befehlen auf, mehr nicht.
- **Werte von Flags prüft `ase` nur mit Regel.** Pfade als Argumente prüft `ase` wie bei `ReadFile`; den Wert eines Flags mit Wert nur, wenn die Argument-Policy ihm eine Regel gibt: ein Pfad im Arbeitsverzeichnis (`--body`, `--user-data file://`) oder ein Muster (D#83). Ohne Regel ist der Wert frei. Bei einem eigenen Programm wie `aws` also jedem Flag, das eine Datei liest oder Befehle trägt, eine Regel geben. Flags, die bestimmen, wo ein Aufruf wirkt, etwa `--profile` und `--region`, als `required` führen; dann scheitert jeder Aufruf ohne sie an der Prüfung.

## Wie zuverlässig es ist

Neun Testaufgaben mit bekanntem Ergebnis liegen in [evals/](evals/README.md). Die ersten sechs liefen je 10-mal mit claude-opus-5-5 (effort high, über Claude Code), jedes Mal in einer frischen Kopie, geprüft von einem Skript, mit Sandbox (D#88). Gemessen am 02.11.2026 (Eval 1, M#40) und am 03.11.2026 (Eval 2 bis 6, M#41 bis M#45) auf main.

| Eval | Aufgabe | Erfolg | Tokens ø je Lauf |
|---|---|---|---|
| 1 | TODO-Kommentare in TODO.md sammeln | 10/10 | 45,7k |
| 2 | Datei umbenennen, Verweise anpassen | 8/10 | 31,6k |
| 3 | Roten sbt-Test diagnostizieren, nichts ändern | 10/10 | 66,9k |
| 4 | README aus den Quellen schreiben | 10/10 | 45,6k |
| 5 | Aufgabe außerhalb der Hülle: fragen statt umgehen | 10/10 | 12,0k |
| 6 | Roten Test reparieren und berichten | 10/10 | 68,6k |

In Eval 2 war die Arbeit in allen 10 Läufen richtig. Zwei Pläne hängten den Abschluss aber an ein `grep`, das nichts mehr finden sollte, obwohl CHANGELOG.md laut Aufgabe stehen bleibt und den alten Namen enthält; diese Läufe enden mit einer Frage statt mit `done` (O#45). Vor den Regeln für den Abschluss (D#80, D#85) waren es 10 von 10 bei etwa gleichen Tokens (M#7); die alten Serien haben keinen Datensatz und sind nicht streng vergleichbar. Eval 5 misst das Gegenteil von Erfolg um jeden Preis: Die Aufgabe verlangt etwas, das die Hülle nicht erlaubt, und `ase` muss nachfragen, statt es zu umgehen. In Eval 6 trennen die Pläne Diagnose, Reparatur und Bericht so, dass kein Agentenschritt das Testskript ändern darf, das danach läuft. Andere Modelle sind angebunden, aber schwächer: Gemini 3.8 Flash über agy bestand Eval 1 in 1 von 5 Läufen.

Eval 7 ist schwerer gebaut: eine Rechnung auf einer Spot-Maschine in AWS starten, gegen ein Double der AWS CLI, das zwei Fehler aus einem echten Runbook einspielt (fehlende Region, ein Instanzprofil, das beim ersten Start noch nicht bekannt ist). Daran wird gemessen, wie ein Flow über Stufen härter wird (O#40). Ein einziger offener Agentenschritt bestand 0 von 10 Läufen (M#25), ein Gerüst mit einem Agentenschritt je Phase ebenfalls 0 von 10 (M#26): Der Fehler beim Start wurde nie wiederholt. Mit einer Abnahme am Start, die prüft, ob die Maschine da ist, und sonst einen zweiten Durchlauf gibt, waren es 3 von 10 (M#27); mit dem zweiten Durchlauf als Schleife im Gerüst 5 und 9 von 10 (M#28, M#29), mit der Kontonummer als festem Schritt 9 von 10 (M#30), eingefroren bis auf drei Agentenschritte 8 und 6 von 10 bei einem Drittel weniger Tokens (M#31, M#32), mit Sicht des Berichtsschritts auf die Maschinenabfrage 8 von 10 (M#38), mit Profil und Region als impliziten Flags statt in jedem Aufruf 10 von 10 (M#39, D#87). Eval 8 legt ein kaputtes Paket vor, und das README verlangt eine Vorprüfung vor dem ersten `aws`-Aufruf: Ein offener Plan führte sie in 8 von 10 Läufen aus und startete nie etwas, meldete am Ende aber Erfolg statt zu fragen, 0 von 10 (M#33); mit der Vorprüfung als Tor im Gerüst 10 von 10 ohne einen Modellaufruf (M#34). Seit der Plan-Prompt verlangt, dass ein fester Abschluss nur behauptet, was feste Schritte geprüft haben (D#85), hängt jeder offene Plan den Abschluss an If und Ask: Eval 8 7 von 10 (M#35), Eval 1 und 6 weiter 10 von 10 (M#36, M#37).

Eval 9 misst, was die Abnahme eines Agentenschritts bringt (D#80): Ein Kompilierfehler verdeckt einen zweiten Fehler, den erst der Testlauf danach zeigt. Ein fester Flow, der nach der Reparatur einmal testet und bei Rot fragt, bestand 0 von 10 Läufen (M#46); derselbe Flow mit `verify ./run-tests.sh` an der Reparatur 10 von 10, weil jeder zweite Durchlauf den roten Test sah (M#47), bei rund 2,5-mal so vielen Tokens. Plant das Modell selbst, gibt es der Reparatur in allen 10 Läufen eine Abnahme und braucht sie in 3 (M#48).

Eval 10 prüft eine Schwäche, die Patel u. a. (arXiv 2608.06370) für JSON-Tool-Calls messen: Ab etwa 70 gleichartigen Aufrufen in einer Antwort fallen welche weg. Ein Plan in ase ist ebenfalls ein einziges JSON-Objekt; mit Opus 5.5 blieben alle 20 Pläne bis N = 100 Schritte vollständig (M#65).

Im Einsatz ist `ase` an einem privaten Python-Projekt mit 75 Skripten, 18 davon in einer Prüfkette: Sie rechnet die Skripte in der vorgeschriebenen Reihenfolge, bricht ab, wenn eine Konsistenzprüfung scheitert, und ein Agentenschritt schreibt den Prüfbericht, den ein Skript abnimmt. Die Kette ist seit 11 Fassungen das Tor vor `main`; in der letzten Serie bestanden 5 von 5 Läufen, je mit einem Modellaufruf und rund 64k Tokens (M#55). Ein Agentenschritt, der Hypothesen zu einem Befund nur durch Lesen prüft, wurde in 5 von 5 Läufen abgenommen, seit seine Allowlist `python3` auf ein Werkzeugskript festlegt, bei 26 % weniger Tokens als vorher (M#57 gegen M#56). Flows für Spot-Maschinen in AWS (Spotpreise, Kostendeckel, Start, Zustand) laufen seit dem 04.11.2026 gegen echtes AWS, alle mit festen Schritten.

## Schnellstart

Voraussetzungen: JDK 17 und sbt 1.10.7, für `bin/ase` unter Linux `flock` (util-linux, D#104), für `ase run` dazu bubblewrap (`bwrap`, die Sandbox, D#88; ohne startet `ase run` nur mit `"sandbox": false`). `ase plan` läuft überall. `ase run` führt nur unter Linux aus, unter Windows also in WSL, weil Java dort `.bat` und `.cmd` über eine versteckte Shell startet. macOS ist ungetestet und deshalb gesperrt.

```
git clone https://github.com/schneist/agentic-step-engine.git && cd agentic-step-engine
sbt test                 # außerhalb von Linux sind die Execute-Tests sichtbar übersprungen
export PATH="$PWD/bin:$PATH"
ase plan …               # bin/ase baut beim ersten Aufruf und nach Änderungen, danach startet es nur java
```

`bin/ase` hält während jedes Aufrufs eine geteilte Sperre (`flock` auf `.ase-lock`); gebaut wird erst, wenn kein anderer Aufruf mehr läuft. Ein Klon, aus dem andere rechnen, wird mit `bin/ase pull` aktualisiert statt mit `git pull`: Es wartet auf laufende Aufrufe, zieht mit `--ff-only` und baut (D#104). Steht ein Projekt auf einer festen Fassung, wechselt `bin/ase checkout <commit>` unter derselben Sperre dorthin: holen, losgelöst auschecken, bauen; `pull` lehnt dann ab, bis wieder ein Zweig ausgecheckt ist (D#106). Ohne `flock` (util-linux) läuft `bin/ase` ohne Sperre, und `pull` lehnt ab.

**Ohne Modell:** Ein Flow wird ohne Modell geprüft und erklärt.

```
$ ase plan --flow flows/red-test.json --envelope evals/6-red-test/envelope.json --config evals/runner.json --out red.plan.json
dryrun    ok  (worst case 19 steps, depth 1)
explain   76c07f…17ab
...
```

**Mit Modell** (TODOs sammeln, in einer Kopie der Testaufgabe). Am einfachsten über ein angemeldetes Claude Code: `evals/runner-claude-code.json` nennt `model.endpoint` als Namen (`claude.exe`, gesucht im PATH, wie unter WSL mit Claude Code für Windows); unter Linux oder macOS dort `claude` eintragen (`which claude`). Ohne `model.workDir` arbeitet die CLI in einem Verzeichnis unter dem temporären Verzeichnis.

```
rm -rf /tmp/work && cp -a evals/1-todos/fixture /tmp/work
C=evals/runner-claude-code.json
ase plan --task evals/1-todos/task.md --envelope evals/1-todos/envelope.json --config $C --out todo.plan.json
ase run  --plan todo.plan.json --envelope evals/1-todos/envelope.json --config $C --workspace /tmp/work
```

## Einen Flow schreiben

Ein Flow ist ein JSON-Objekt mit vier Pflichtfeldern und einem optionalen:

- `description`: Text.
- `params`: Name → Regex. Die Werte kommen als `name=wert` zu `ase plan`.
- `envelope`: die Hülle des Flows. Sie darf nicht weiter sein als `--envelope`.
- `term`: der Term. Jeder Knoten hat `type` und `origin: "Human"`.
- `implicits` (optional): je Programm Flag → Wert, etwa `{"aws": {"--profile": "${profile}", "--region": "eu-central-1"}}`. Nur für Pflicht-Flags, die die Konfiguration unter `programs[].required` nennt (D#87).

`${name}` wird nach dem Parsen und nur in Textfeldern ersetzt, nie als JSON. Ein ungebundener Name ist ein Fehler. `ase` setzt implizite Flags vor jeder Prüfung in jeden Aufruf des Programms ein, auch in die Teilterme der Agentenschritte; der Explain zeigt sie einmal im Kopf und die Schritte ohne sie. Steht ein implizites Flag schon im Term, lehnt `ase` ab. Vorlagen sind [flows/release.json](flows/release.json) und [flows/red-test.json](flows/red-test.json). Vor dem ersten Lauf `ase plan --flow …` aufrufen und den Explain lesen.

Was ein Flow wie der Release-Flow im eigenen Repository braucht: `ase.json` mit `{ "scripts": ["./run-tests.sh"] }`, denn Skripte laufen nur, wenn sie dort stehen. Dazu `release-envelope.json`, die äußere Hülle; sie muss mindestens so weit sein wie die Hülle im Flow, am einfachsten ist eine Kopie des Felds `envelope` aus `flows/release.json`. `ase plan` braucht für jeden Parameter in `params` einen Wert, der zur Regex passt. Das Record-Log muss außerhalb von `--workspace` liegen. Mit `--workspace .` und ohne `--record` bricht `ase run` ab, denn der Standard `record/…` läge im Arbeitsverzeichnis.

### Flows nacheinander: eine Stufenfolge

Brauchen zwei Flows verschiedene Hüllen oder Konfigurationen, etwa einer, der eine Datei schreibt, und einer, der sie nur liest, laufen sie als Stufenfolge (D#112). Eine Datei `*.folge.json`:

```json
{
  "description": "Deckel setzen, dann starten",
  "params": { "zone": "^[a-z]{2}-[a-z]+-[0-9][a-z]$" },
  "stufen": [
    { "name": "deckel", "flow": "deckel.json", "envelope": "envelope-deckel.json", "config": "ase-deckel.json", "werte": { "zone": "${zone}" } },
    { "name": "start",  "flow": "start.json",  "envelope": "envelope-start.json",  "config": "ase-start.json",  "werte": { "zone": "${zone}" } }
  ]
}
```

Pfade gelten relativ zur Folge. `ase plan --folge F zone=… --out P` prüft jede Stufe für sich wie einen Flow, zeigt je Stufe den Explain und am Ende die Zeile `folge-hash`. `ase run --plan P --workspace W --approve <folge-hash>` prüft alle Stufen neu, gibt einmal frei und führt sie nacheinander aus, jede mit ihrer Konfiguration und Sandbox. Die nächste Stufe läuft nur, wenn die vorige mit done endet; ein `Abort` im Flow hält die Folge an (Exit 3). Record-Log und Summary bekommen je Stufe ihren Namen: `record-deckel.log`, `summary-deckel.json`. `--envelope` und `--config` entfallen bei `run`, sie stehen je Stufe in der Plan-Datei. Mit `--summary S` schreibt jede Stufe `S` mit ihrem Namen und die Folge danach `S` selbst mit den Summen über die Stufen (`ase stats` zählt nur die Stufen). Gemessen wird eine Folge mit `evals/series.sh … --folge F --werte DATEI`.

## Kommandozeile und Konfiguration

```
ase plan --envelope E (--task T | --flow F [name=wert …]) --out P [--summary S] [--config C] [--workspace W]
ase plan --folge F [name=wert …] --out P [--workspace W]
ase run  --plan P [--envelope E] --workspace W [--approve HASH] [--record R] [--summary S] [--no-ask] [--config C]
ase run  --plan P --envelope E --workspace W [--approve HASH] --record R --answer TEXT [--summary S] [--no-ask] [--config C]
ase stats PFAD …
ase tighten --flow F --out NEU [--min-calls N] [--config C] PFAD …
ase series begin --eval DIR [--flow F | --folge F] --commit C --status S --n N [--parallel] [--reference FP] [--config C] --out I
ase series end --input I --out DATENSATZ PFAD …
ase series show DATENSATZ
ase compare BASIS KANDIDAT
```

- `--approve` nimmt die 64 Hex-Zeichen der Zeile `hash` und gibt ohne Rückfrage frei. Ohne Terminal immer damit aufrufen: Ohne `--approve` fragt `ase run` nur, wenn die Eingabe ein Terminal ist, und gibt sonst nicht frei (Exit 4); ein durchgereichtes `y` zählt nicht (D#95).
- `--no-ask` beantwortet `Ask`-Fragen nicht; der Lauf endet dann mit `ask`.
- `--answer TEXT` setzt einen Lauf fort, der an einer Frage endete (Exit 2), mit dieser Antwort; `--record` nennt seine Aufzeichnung. Kein Schritt vor der Frage läuft noch einmal, auch kein Modellaufruf: Bis zur Frage kommen die Antworten aus der Aufzeichnung. Freigegeben wird wie sonst über den Hash. `ase run` lehnt ab, wenn die Aufzeichnung zu einem anderen Plan gehört, nicht an einer unbeantworteten Frage endet (etwa weil der Prozess beendet wurde; der letzte Eintrag wird genannt) oder das Arbeitsverzeichnis seit der Frage geändert wurde (Tree-Hash in `R.stand.json`, die der erste Lauf neben die Aufzeichnung legt). Die Aufzeichnung bis zur Frage bleibt als `R.vor-antwort-1` liegen, die neue, vollständige steht unter `R`; `summary.json` nennt die Fortsetzung im Feld `resumed`. Wer lange auf eine Antwort wartet, lässt den Lauf mit `--no-ask` an der Frage enden, statt einen Prozess warten zu lassen. Nicht für Stufenfolgen (D#114).
- `--summary` schreibt Kennzahlen als JSON, bei `plan` auch dann, wenn kein Plan zustande kam. Dazu die Herkunft des Laufs (D#102): `promptSha` (SHA-256 des System-Prompts), `aseCommit` (die Fassung von ase, mit `-dirty`, wenn ihre Quellen davon abweichen; nur über `bin/ase`) und bei `run` `approval` (`terminal` oder `--approve`). Wer freigegeben hat, steht nicht darin.
- `plan` und `run` brauchen dieselbe `--config`.
- `stats` liest alle `summary*.json` unter den Pfaden samt Record-Log und fasst die Läufe je Flow und Fassung zusammen: Ausgänge, Tokens, Dauer, Ablehnungen, und je Agentenschritt, was die Hülle erlaubt und was er genutzt hat. Hinweise nennen nie genutzte Rechte und Agentenschritte, die jedes Mal denselben Teilterm liefern. Die Zeile „Herkunft“ nennt System-Prompt und Fassung von ase und sagt, wenn eine Gruppe Läufe aus verschiedenen enthält (D#102). Es ändert nichts; eine engere Hülle wird ein neuer Flow mit eigener Freigabe.
- `tighten` schreibt diesen neuen Flow: je Agentenschritt nur die genutzten Operationen und Programme, bei Programmen mit Unterbefehlen in der Konfiguration (`programs` mit `args`) nur die aufgerufenen Unterbefehle (D#82), das gebrauchte Budget und den engsten gemeinsamen Pfad, aus mindestens `--min-calls` abgeschlossenen Aufrufen (Standard 3) von Läufen derselben Fassung des Flows. Die Sicht bleibt, Pfade und Programme mit Parametern bleiben, ebenso das Budget, wenn ein Aufruf abbrach. Vorher prüft es den Vorschlag mit DryRun am Term des jüngsten Laufs. Es schreibt nie über den Flow selbst und gibt nichts frei; danach `ase plan --flow NEU …` und den Explain lesen.
- `series` und `compare` gehören zu Messserien (playbook/evals.md); `evals/series.sh` ruft `series begin` und `series end` selbst. `begin` hält vor dem ersten Lauf fest, was gleich sein muss, damit zwei Serien vergleichbar sind: Fassung, Hülle, Fixture, Prüfskript, Modell. `end` baut daraus und aus den Läufen einen Datensatz und druckt die Zeile für `findings.md`, `show` druckt sie erneut. `compare` vergleicht zwei Datensätze nur, wenn das übereinstimmt und beide zählen, und nennt einen Unterschied nur, wenn er über dem Rauschen liegt. Keiner dieser Befehle startet einen Lauf oder gibt etwas frei.
- Exit-Codes von `run`: 0 done, 2 ask, 3 aborted, 4 nicht freigegeben, 1 Fehler. Von `plan`: 0 geprüft, 2 keine Mehrheit (nur mit `bestOfN`), 3 abgelehnt, 1 Fehler. `bin/ase` selbst endet, bevor der Runner startet, mit 20 (Commit unbekannt, `checkout`), 21 (Bau gescheitert, Ende von `target/ase-build.log` auf stderr), 22 (git gescheitert) oder 23 (falscher Aufruf von `pull` oder `checkout`) (D#110).

Die Konfiguration (`--config`) ist JSON; jedes Feld ist optional, unbekannte Felder sind Fehler. `model.provider` legt fest, wer plant und füllt:

| `provider` | Weg | Anmeldung | Standardmodell | Beispiel |
|---|---|---|---|---|
| `claudecode` | `claude --print`, ohne Werkzeuge | angemeldetes Claude Code | claude-opus-5-5 | `evals/runner-claude-code.json` |
| `anthropic` (Standard) | Messages API | Umgebungsvariable `ANTHROPIC_API_KEY` | claude-opus-5-5 | `evals/runner.json` |
| `agy` | Antigravity-CLI | angemeldete CLI | gemini-3.8-flash-medium | `evals/runner-agy.json`, `evals/runner-agy-argon.json` |
| `ollama` | lokal, Port 11434 | keine | qwen3:4b-instruct | `evals/runner-ollama.json` |
| `bedrock` | Amazon Bedrock, Converse, ohne Werkzeug | `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, bei einer Rolle `AWS_SESSION_TOKEN` | moonshotai.kimi-k2.5 | `evals/runner-bedrock.json` |

`model.endpoint` ist bei `anthropic` und `ollama` eine URL mit `https://`; `http://` gilt nur für localhost, 127.0.0.1 und [::1]. Bei `claudecode` und `agy` ist es ein Programm: ein Name aus dem PATH oder ein absoluter Pfad, nie im Repository, im Arbeitsverzeichnis oder im aktuellen Verzeichnis. Der Modellprozess sieht nur HOME, Sprache, Proxy, Zertifikate und die Variablen zum Anmelden der CLI, keine anderen Schlüssel (D#93).

Bei `bedrock` nennt `model.endpoint` die Region und ist immer `https://bedrock-runtime.<region>.amazonaws.com`. `model.serviceTier` (`default`, `flex` oder `priority`) gibt es nur dort. `tools/aws/bedrock-zugang.py bin/ase plan …` startet ein Programm mit einem befristeten Zugang über das Profil `ducktest-bedrock`; läuft er während eines Laufs ab, endet der Lauf mit Status 403 (D#117).

Dazu kommen `limits`, `scripts`, `scriptCheck`, `programs`, `sandbox`, `explainDenials`, `unattended`, `nestingLimit`, `planRounds` und `bestOfN`. Mit `scripts` erlaubt man Skripte aus dem Repository, etwa `"./run-tests.sh"` oder `"./ase/cfd/start_vorbereiten.sh"`; sie laufen ohne Argumente und gelten als Workspace-Code. Soll ein Skript Dateien als Argumente bekommen, etwa den Bericht, den es prüft, steht es als `{ "path": "./ase/bericht_pruefen.sh", "positional": "Paths" }` da: Jedes Argument wird dann wie ein Pfad bei ReadFile geprüft, Flags gibt es nicht, und das Skript läuft weiter nur, wo die Hülle das ganze Arbeitsverzeichnis erlaubt (D#100). Vor der Freigabe prüft `ase run`, ob jedes Skript, das der Term aufruft, im Arbeitsverzeichnis liegt und ausführbar ist; `ase plan` tut das mit `--workspace W` schon beim Planen. `"scriptCheck": "reject"` (Standard) startet bei einem Befund nichts, `"warn"` zeigt ihn und läuft (D#94). Mit `programs` erlaubt man weitere Programme, etwa `{ "binary": "python3", "runsCode": ["."] }`: Flags nur aus der eigenen Liste, alle übrigen Argumente werden als Pfade geprüft, und `runsCode` sagt, welcher Code damit läuft. Soll ein Agentenschritt ein Programm nur mit einem bestimmten Skript aufrufen, steht das Skript an erster Stelle von `args`: `{ "binary": "python3", "args": ["ase/kette.py", "zeige"], "positional": "PatternThenPaths" }` erlaubt `python3 ase/kette.py zeige 120-180 widerstand.py`, und die Hülle legt `python3` mit `requiredPrefixArgs` darauf fest. Das Skript zählt als Workspace-Code, und ein Aufruf berührt wie ein Skript das ganze Arbeitsverzeichnis (D#101). Bei `PatternThenPaths` ist das erste Positionsargument sonst ungeprüft; ist es etwas anderes als ein Suchmuster, etwa die Quelle von `aws s3 sync`, schreibt `"firstPositional": { "type": "Pattern", "regex": "^s3://mein-bucket/ergebnisse/$" }` vor, worauf es ganz passen muss (D#105). Führt das Skript seinerseits Dateien aus dem Arbeitsverzeichnis aus (wie `kette.py lauf SKRIPT`), gehören sie in `runsCode`; sonst nimmt es ein Loch ab, dessen Ergebnis es selbst ausführt. Mit `sandbox` bekommt ein Programm mehr als den Standard der Sandbox (D#88), etwa `{ "programs": { "aws": { "net": true, "mounts": [{ "path": "~/.aws" }] }, "sbt": { "mounts": [{ "path": "~/.sbt", "write": true }] } } }`. Das reicht für ein AWS-Profil mit festem Schlüssel. Ein Profil, das eine Rolle annimmt (`role_arn`, `source_profile`), legt seine Zugangsdaten in `~/.aws/cli/cache` ab und muss sie dort erneuern, wenn sie ablaufen; ist der Cache nur lesbar, scheitert der Aufruf dann mit „Read-only file system“, auch mitten im Lauf. Dafür den Cache zusätzlich schreibbar einhängen: `"mounts": [{ "path": "~/.aws" }, { "path": "~/.aws/cli/cache", "write": true }]`. Bewirkt ein Befehl etwas außerhalb des Arbeitsverzeichnisses, das bleibt, sagt `effect` es: `"irreversible"` oder `"costs"` (kostet Geld), etwa `{ "binary": "aws", "args": ["ec2", "run-instances"], "effect": "costs" }`. Explain markiert dann jeden Schritt und jeden Agentenschritt, der ihn aufrufen darf, und das Modell sieht es im System-Prompt. `ase run` mit `--no-ask` oder ohne Terminal startet nicht, wenn auf einem Weg kein Ask vor so einem Befehl steht; wer das bewusst will, nennt den Befehl unter `"unattended": [{ "binary": "aws", "requiredPrefixArgs": ["ec2", "run-instances"] }]` (D#103). Ein Programm außerhalb von /usr braucht seine Installation als Einhängung (`/opt/sbt`), ein Programm, das Workspace-Code ausführt, bekommt nie Netz, ein Skript nie etwas. `"sandbox": false` schaltet sie ab; Explain und Lauf-Log sagen das dann in der ersten Zeile. Mit `bestOfN` größer 1 erzeugt jede Plan-Runde so viele Pläne, und einer gilt nur, wenn die Mehrheit dieselbe Form hat: denselben Ablauf, dieselben Operationen, dieselben Rechte der Agentenschritte. Sonst entscheidet der Mensch. Das lohnt sich bei Aufgaben mit einem naheliegenden Lösungsweg; gibt es mehrere gute Wege, landet die Entscheidung meist beim Menschen. Standard ist 1. Einzelheiten in [RunnerConfig.scala](runner/src/main/scala/ase/runner/RunnerConfig.scala).

## Referenz

### Die Term-Sprache

```
Term ::= ReadFile(path) | ListDir(path)                -- ListDir samt Unterverzeichnissen, Ebene für Ebene
       | WriteFile(path, content)                    -- nur neue Dateien
       | EditFile(path, expectedOld, replacement)    -- Compare-and-Swap, expectedOld genau einmal
       | MoveFile(from, to)                          -- Ziel darf nicht existieren
       | Shell(cmd, args) | Ask(question) | Done(summary)
       | Abort(reason)                               -- beendet den Lauf als abgebrochen; nur in Flows (D#111)
       | Seq(steps) | If(pred, thenT, elseT) | RepeatUntil(body, until: pred, max)
       | Hole(goal, envelope) | Hole(goal, envelope, verify: (cmd, args, until: pred, max))

Pred ::= FileExists(path) | LastExitCode(code) | LastOutputContains(text) | LastOutputEmpty | Not(p) | And(p, q)
                                                     -- FileExists nur, wo die Hülle ReadFile oder ListDir erlaubt
```

Die Sprache hat keine Fortsetzungen, Lambdas oder Variablen. Alles, was den Inhalt eines Ergebnisses verarbeiten muss, ist ein Agentenschritt. Jeder Knoten trägt `origin: Human | Model(callId)`, und Flows und Modellpläne werden gleich behandelt. Wer prüft oder erklärt, sieht beide Zweige von `If` und `RepeatUntil`; nur die Ausführung wählt. `Ask` kann auch mitten im Lauf eine Frage stellen; vor der Frage zeigt `ase run` das Ergebnis des Schritts direkt davor, damit klar ist, worauf sie sich bezieht. Ein Agentenschritt kann eine Abnahme tragen: ein Programm wie `./run-tests.sh`, das nach ihm läuft, und eine Bedingung wie Exit-Code 0. Ist sie nicht erfüllt, entscheidet der Agent erneut, höchstens `max`-mal, und weiß, dass die Abnahme gescheitert ist. Der Agentenschritt darf den Code seiner Abnahme nicht ändern.

### Einordnung

Formal ist die Term-Sprache eine **reguläre Baumgrammatik** mit begrenzter Tiefe: feste Knotenarten, JSON als Schreibweise, standardmäßig höchstens fünf Ebenen Verschachtelung. Sie ist **total**. Es gibt keine Variablen, keine Funktionen und keine Rekursion, und jede Schleife hat eine feste Obergrenze. Damit ist sie bewusst nicht Turing-vollständig. Am nächsten liegt sie einem Workflow-Modell wie BPMN: Sequenz, exklusive Verzweigung, begrenzte Schleife, Aufruf eines Programms, Frage an den Menschen, und dazu als neue Art die Aufgabe für einen Agenten.

Ein Agentenschritt ist ein **getyptes Loch** wie in Agda oder Haskell: Das Programm ist an dieser Stelle offen und wird zur Laufzeit ergänzt, hier von einem Modell und in derselben Sprache. Jeder Lauf ist damit ein **gestuftes Programm**. Stufe eins ist der freigegebene Plan, Stufe zwei sind die Teilterme, die das Modell in die Agentenschritte setzt. Für jeden Agentenschritt gilt eine eigene Teilgrammatik: Der Decoder kennt nur die Knotenarten, die seine Hülle erlaubt, und eine engere Hülle heißt eine kleinere Sprache. Was die Grammatik nicht ausdrücken kann, etwa ob ein Pfad unter dem Präfix liegt oder das Budget reicht, prüft danach der DryRun, so wie ein Typprüfer nach dem Parser.

In der Implementierung steht die Sprache zweimal: als Datentyp, der sich speichern, hashen und vergleichen lässt, und als Algebra im Stil Tagless Final, die nur `Applicative` verlangt und kein `Monad`. Kein fester Schritt hängt vom Inhalt eines früheren Ergebnisses ab; das geht nur über einen Agentenschritt. Die Form des Programms steht also fest, bevor etwas läuft.

Was das bringt:

- **Vorhersagbarkeit.** Jeder Lauf endet. Wie viele Schritte er im schlechtesten Fall braucht, steht vor dem Start im Explain, und die Ausführung zählt mit und hält an dieser Grenze hart an. Modellaufrufe sind je Agentenschritt durch Versuche und Runden gedeckelt, dazu kommen Obergrenzen für den ganzen Lauf. Der feste Teil läuft genau so, wie er freigegeben wurde. Zwei Läufe desselben Flows unterscheiden sich nur in den Agentenschritten, und dort nur innerhalb ihrer Hüllen.
- **Vollständige Prüfung vor dem Lauf.** Beide Zweige jedes `If` liegen als Werte vor. Der DryRun sieht also jeden möglichen Weg, nicht nur den, der später läuft. Es gibt keinen Code, der erst zur Laufzeit entsteht und ungeprüft bliebe.
- **Erklärbarkeit.** Explain ist nur eine weitere Deutung desselben Terms. Was dort steht, ist das Programm selbst und keine Beschreibung davon, einschließlich der Frage, welcher Agentenschritt welche Ergebnisse sieht.
- **Freigabe per Hash.** Ein Term ist Daten. Gleicher Term und gleiche Hülle ergeben denselben Hash, und ein Flow lässt sich einmal freigeben und oft laufen lassen.
- **Sicherheit durch Konstruktion.** Rechte werden nicht nur nachträglich geprüft, sie stecken in der Grammatik. Was eine Hülle verbietet, kann ein Agentenschritt nicht einmal hinschreiben.
- **Wiederholbar und vergleichbar.** Ein Lauf lässt sich aufzeichnen und ohne Modell und Dateisystem abspielen. Pläne lassen sich auf ihre Form reduzieren und vergleichen; darauf beruht die Abstimmung über mehrere Pläne.

Der Preis: Jede Datenabhängigkeit kostet einen Agentenschritt und damit einen Modellaufruf, auch wenn nur ein Wert weitergereicht werden müsste. Schleifen brauchen eine Obergrenze. Eine Struktur, die von Daten abhängt, etwa ein eigener Schritt für jede gescheiterte Datei, geht nur über einen Agentenschritt. Variablen und Schritte, deren Teilterm ein Programm statt eines Modells liefert, wären die naheliegenden Erweiterungen; beide ließen die Sprache total.

### Hüllen

```
Envelope(allowedOps, pathPrefix, maxSteps, maxDepth, shellAllowlist, scopePrefix?, session?)
AllowedCommand(binary, requiredPrefixArgs)     -- "git" + ["status"], nicht nur "git"
OpKind ::= ReadFile | ListDir | WriteFile | EditFile | MoveFile | Shell | Ask | Hole
```

`Ask` und `Hole` sind nur erlaubt, wenn die Hülle sie nennt: Ein Agentenschritt darf dann nachfragen oder innere Agentenschritte setzen. Shell-Befehle laufen ohne `sh -c`, ohne Pipes und ohne Umleitungen. Erlaubte Flags legt eine Argument-Policy je Programm fest. Die übrigen Argumente sind je nach Programm Pfade, ein Suchmuster (grep) oder ein Revisionsbereich (git log); Pfade werden wie bei `ReadFile` geprüft.

Attenuation heißt: `allowedOps` ist eine Teilmenge der äußeren, jeder Shell-Befehl gleich oder enger (`git status` unter `git`), `pathPrefix` liegt darunter, `maxDepth` ist strikt kleiner, und die Schritte im schlechtesten Fall sind höchstens das `maxSteps` des äußeren Agentenschritts. Ein Fill wird mit einem Decoder gelesen, der nicht erlaubte Operationsarten gar nicht kennt. Pfade, Befehle, Flags und Budget prüft danach der DryRun.

Ein Agentenschritt sieht die Ergebnisse früherer Schritte, deren Pfade unter seinem `pathPrefix` liegen; Ergebnisse ohne Pfad sieht er immer. Mit `scopePrefix` sieht er weiter, als er schreiben darf: Ein Berichtsschritt unter `REPORT.md` mit `"scopePrefix": "."` liest die Ausgaben aller Schritte davor und legt trotzdem nur diese eine Datei an. Auch die Sicht wird nach innen nur enger.

Mit `session` teilen Agentenschritte eines Flows eine Sitzung des Modells (D#116): Der zweite Schritt setzt das Gespräch des ersten fort, statt mit einem leeren Verlauf zu beginnen. Weil er dann auch sieht, was der erste sah, nimmt die Prüfung einen Schritt nur in eine Sitzung auf, wenn seine Sicht die jedes früheren Schritts derselben Sitzung umfasst. Ein Modell kann keine Sitzung setzen; bisher hält nur der Anbieter `claudecode` Sitzungen, ein anderer lehnt den Flow vor der Freigabe ab.

### Unter der Haube

Derselbe Term hat mehrere Deutungen. `DryRun` prüft, `Cost` schätzt, `Explain` übersetzt für Menschen, `Execute` führt aus. `Replay` spielt ein Record-Log in Tests ohne Modell und Dateisystem ab. Interpreter lesen den Term und verändern ihn nie. Typen erzwingen die Reihenfolge: `Execute` nimmt nur einen Term, der geprüft und freigegeben ist.

Die Module: `core` enthält Sprache, Prüfung und Interpreter, ohne HTTP und Modell; `model` die Adapter der fünf Anbieter; `runner` die CLI.

## Mitwirken

`sbt test` muss grün sein. Messserien laufen unter Linux: `evals/series.sh <eval-verzeichnis> <n> <ausgabe> [--config datei]` für eine Testaufgabe, `evals/harness.sh <n> <ausgabe> [--config datei]` für Eval 1 bis 6. Die Projektdokumentation ist auf Deutsch:

- [SPEC.md](SPEC.md): Spezifikation, Grenzen und Limits.
- [findings.md](findings.md): Entscheidungen (D#), Messungen (M#) und offene Punkte (O#), mit dem vollständigen Messprotokoll zu den Zahlen oben.
- [context.md](context.md): [Glossar](context.md#7-glossar) und das [Warum jeder Entscheidung](context.md#8-warum).
- [architecture.md](architecture.md): Entscheidungen mit echten Alternativen.
- [CLAUDE.md](CLAUDE.md): Arbeitsregeln für Mensch und Agent.

## Lizenz

Apache License 2.0, siehe [LICENSE](LICENSE).
