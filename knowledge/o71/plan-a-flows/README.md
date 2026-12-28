# Der Plan für Artikel A als Flows von ase

Stand 28.12.2026. Der Plan ([plan-folgeartikel.md](../plan-folgeartikel.md), Abschnitt 3) steht hier als Flows: ein Flow je Schritt, der Arbeit ist. `ase plan` prüft und erklärt jeden ohne Modell. **Gelaufen ist keiner, und nichts ist freigegeben.** Die Flows legen fest, was in welcher Reihenfolge geschieht, wo ein Agent entscheidet und wo der Nutzer gefragt wird; die Skripte, die sie aufrufen, sind bis auf das Skript des Plans und die Abnahme der Entscheidungen noch zu schreiben ([skripte.md](skripte.md)).

Alle Dateien hier außer `bauen.py`, `pruefen.sh`, `tor-probe.sh` und diesem README erzeugt `bauen.py`. Wer einen Flow ändern will, ändert `bauen.py` und lässt `pruefen.sh --schreiben` laufen.

## Übersicht

| Flow | Schritt des Plans | Klon | Wer startet | Fragen an den Nutzer | Agentenschritte | Skripte | Schritte im schlechtesten Fall |
|---|---|---|---|---|---|---|---|
| `a0-freigabe` | Abschnitt 4 | ase | Artikel-A-Sitzung; der Nutzer antwortet | 9 | 1 | 2 | 27 |
| `a2-rechnungen` | S2 | auction | Artikel-A-Sitzung | 1 | 0 | 4 | 12 |
| `a3-seite` | S3 | ase | Review-Sitzung, dann Nutzer | 1 | 1 | 1 | 29 |
| `a4-bau` | S4 | auction | Artikel-A-Sitzung | 0 | 4 | 7 | 571 |
| `a5-lesen` | S5 | auction | Review-Sitzung | 0 | 2 | 1 | 52 |
| `a6-acht` | S6 | auction | Artikel-A-Sitzung | 2 | 0 | 6 | 36 |
| `a6-teil-h` | S6 | auction, auf Harrysole | Sitzung auf Harrysole | 2 | 0 | 8 | 68 |
| `a6-stufe-g` | S6 | auction, auf Harrysole | Sitzung auf Harrysole | 1 | 0 | 7 | 80 |
| `a7-auswertung` | S7 | auction | Artikel-A-Sitzung, dann Review-Sitzung | 0 | 1 | 5 | 47 |
| `a8-text` | S8 | ase | Artikel-A-Sitzung | 0 | 5 | 3 | 220 |
| `a8-leser` | S8 | ase | ein Agentenschritt ohne Vorwissen | 0 | 1 | 1 | 20 |
| `a8-abschluss` | S8 | ase | Artikel-A-Sitzung, Nutzer | 1 | 1 | 3 | 39 |

12 Flows und 2 Folgen; 17 Fragen an den Nutzer, 16 Agentenschritte, 36 Skripte, davon 2 vorhanden und 34 noch zu schreiben. 5 Aufrufe kosten Geld, Limit oder Rechenzeit; vor jedem steht eine eigene Frage.

Die Spalte „Schritte im schlechtesten Fall“ rechnet `ase plan`; sie zählt jede Wiederholung und jeden Durchlauf einer Abnahme mit.

## Reihenfolge

```
a0-freigabe (ase)            die offenen Entscheidungen, dann artikel-a-plan.json
  ├─ a3-seite (ase)          die Seite; der Nutzer liest sie
  └─ a2-rechnungen (auction) K1 bis K3, ohne Modell
       a4-bau                Texte, Vorhersagen, Fragen, Lauf, Auswertung; Abnahmen, Gegenproben, Ersatzmodell, Tests
       a5-lesen              der Bau gegen den Plan
         ├─ a6-acht          Probe und Serie der acht (kostet Geld)
         └─ a6-teil-h weg=…  auf Harrysole, je Weg: claude, gemini, lokal (kostet Limit oder Rechenzeit)
              a6-stufe-g     nur, wenn die Regel aus Entscheidung E7 es verlangt
       a7-auswertung         Tabellen, Vorhersagen, Aussagen, Nachzählen
a8-text → a8-leser → a8-abschluss (ase)   der Text, der Leser ohne Vorwissen, Prüfungen, PDF
```

Die Reihenfolge halten Marken fest. Im Klon von auction schreibt jeder Flow am Ende eine Datei unter `agents/firma/stand/`, und der nächste bricht am Anfang ab, wenn sie fehlt. Im Klon von ase sind es die Dateien `knowledge/o71/artikel-a-*`. `auction.folge.json` und `text.folge.json` reihen die Stufen eines Klons für einen Aufruf auf; die Flows laufen auch einzeln.

## Wie die Regeln des Plans in den Flows stehen

- **Geld nur nach einem Ja.** Vor jedem Aufruf, der Geld, Limit oder Rechenzeit kostet, nennt ein Schritt den Betrag (`betrag.py`), dann fragt der Flow. Weiter geht es nur bei einer Antwort mit „ja“ ohne „nein“ oder „nicht“. Die Aufrufe sind in der Konfiguration als `costs` oder `irreversible` markiert; `ase plan` prüft selbst, dass auf jedem Weg eine Frage davor steht (Zeile `--no-ask` im Explain). Erst die Probe, dann die Serie, je mit eigener Frage.
- **Alles vor dem ersten Aufruf.** `a6-*` verlangt die Marke von `a5-lesen`, und `bereit.sh` prüft, dass Tests, Gegenproben und der Lauf mit dem Ersatzmodell für genau diesen Commit gelten und die Vorhersagen in einem Commit stehen.
- **Ein Unterschied je Vergleich.** Die Abnahme des Baus (`zellen-pruefen.sh`) prüft es für jeden Vergleich aus `plan.json`. Abnahmen liegen unter `agents/firma-abnahme/`, wohin kein Agentenschritt schreiben darf; `ase plan` lehnt einen Agentenschritt ab, der seine eigene Abnahme ändern könnte.
- **Kein Arm nach den Ergebnissen.** Zellen, Vergleiche und wer zählt kommen nur aus `plan.json`, der Fassung des Plans, die `a0-freigabe` nach dem Ja des Nutzers schreibt.
- **Der Text entsteht aus Aussagen.** `a7-auswertung` schreibt Aussagen mit Block und lässt sie abnehmen; `a8-text` schreibt Abschnitt für Abschnitt, jeder mit der Abnahme `umfang.sh`.
- **Der Leser ohne Vorwissen** ist ein eigener Flow (`a8-leser`). In einem Flow mit dem Schreiben sähe der Agentenschritt die Ergebnisse der Schritte davor; im Explain von `a8-leser` liegt vor ihm kein Schritt mit einem Ergebnis.

## Prüfen

```
knowledge/o71/plan-a-flows/pruefen.sh        # bauen.py --pruefen, dann ase plan für jeden Flow und jede Folge
knowledge/o71/plan-a-flows/tor-probe.sh      # die Tore von a6-acht mit Ersatzskripten: kein Modell, kein Netz, kein Geld
```

`pruefen.sh` vergleicht den Explain jedes Flows mit `explain/<flow>.txt`. Dort steht in Klartext, was ein Flow tut; das ist die Fassung zum Lesen.

Geprüft am 28.12.2026:

- Jeder Flow und beide Folgen bestehen DryRun (`pruefen.sh`).
- `tor-probe.sh` lässt `a6-acht` mit Ersatzskripten wirklich laufen (`ase run`): ohne die Marke von `a5-lesen` läuft nichts; bei „nein“ startet die Probe nicht; bei „ja, aber nicht heute“ startet die Serie nicht; ein zweiter Start fragt nicht noch einmal nach der Probe; ein dritter endet sofort.
- Gegenproben mit `tools/gegenprobe.sh`: Gilt im Flow ein „nein“ als Ja, wird `tor-probe.sh` rot mit „tor-probe: Fall b“; wird die Marke von `a5-lesen` nicht verlangt, mit „tor-probe: Fall a“. Beide zurückgenommen.

Nicht geprüft:

- Kein Flow ist mit einem Modell gelaufen. Vor der ersten Probe läuft jeder Flow mit Agentenschritt einmal mit `tools/ersatzmodell.py` durch, mit einer richtigen Antwort bis zum Ende und mit einer falschen, die er aufhält (L#105).
- Die Budgets der Agentenschritte (höchstens 60 Schritte für den Bau der Fragen und für den Bau der Auswertung) und die Zeitgrenzen in den Konfigurationen sind gesetzt, nicht gemessen.
- Die Tore der anderen Flows sind aus denselben Bausteinen gebaut wie die von `a6-acht`, aber nur dort gelaufen.

## Einen Flow starten

Die Flows bleiben in diesem Ordner; das Arbeitsverzeichnis ist der Klon, in dem sie arbeiten.

```
bin/ase plan --flow knowledge/o71/plan-a-flows/a2-rechnungen.flow.json \
  --envelope knowledge/o71/plan-a-flows/a2-rechnungen.envelope.json \
  --config knowledge/o71/plan-a-flows/config-rechnen.json \
  --workspace <klon von auction> --out <plan.json>
bin/ase run --plan <plan.json> --workspace <klon von auction> --config knowledge/o71/plan-a-flows/config-rechnen.json \
  --approve <hash aus ase plan> --record <aufzeichnung.jsonl> --no-ask
```

Endet ein Lauf an einer Frage (Exit 2), setzt derselbe Aufruf mit `--envelope <hülle> --answer "<antwort>"` ihn fort; kein Schritt davor läuft noch einmal. `a6-teil-h` und `a6-stufe-g` nehmen den Weg als Wert: `weg=claude`, `weg=gemini` oder `weg=lokal`.

## Grenzen

- **Ohne die Sandbox von ase bei Probe und Serie.** `ase` gibt Code aus dem Arbeitsverzeichnis kein Netz (`runner/src/main/scala/ase/runner/RunnerConfig.scala`, Prüfung „führt Workspace-Code aus und bekommt darum kein Netz“), und Hintergrundprozesse enden mit dem Schritt. Die Skripte von `a6-*` rufen Modelle auf und starten abgelöste Läufe. `config-netz.json` und `config-abo.json` schalten die Sandbox deshalb ab; der Explain sagt es in der ersten Zeile. Die anderen Flows laufen in der Sandbox. Netz für ein einzelnes benanntes Skript wäre eine Änderung an der Engine mit neuem `D#` und Messung; Aufwand nicht geprüft.
- **Der Lauf von ase wartet mit.** `a6-*` wartet in einer Schleife auf die abgelöste Serie (`warten.sh`). Stirbt der Prozess oder der Container, setzt ein neuer Start des Flows auf: Die Probe wird nicht wiederholt (Marke), nach der Serie fragt er noch einmal, und `lauf.py` setzt Teilergebnisse fort.
- **Die Hülle jedes Flows ist das ganze Arbeitsverzeichnis.** `ase` verlangt das, sobald ein Flow ein Skript ohne Pfadargument aufruft. Eng sind die Hüllen der Agentenschritte: je eine Datei oder ein Ordner.
- **Die Antwort auf eine Entscheidung schreibt ein Agentenschritt auf** (`a0-freigabe`), weil ein Flow keine Variablen hat. Er darf nur die eine Datei anlegen, ein Skript nimmt sie ab, und der Nutzer bestätigt sie danach mit einer eigenen Frage.

## Nicht als Flow

- **S1, Literatur:** gemacht. `a8-text` prüft am Anfang, ob die Arbeiten, die vor dem Text ganz zu lesen sind, gelesen sind und die Suche wiederholt ist.
- **S9, Vorabdruck:** macht der Nutzer.
- **Vorauswahl neuer Modelle** (Entscheidung E9): Die Modellliste ist da (Plan 3.16), und der Vorschlag ist, bei den acht zu bleiben. Entscheidet der Nutzer anders, kommt dafür ein Flow dazu.
- **Artikel B und C:** im Plan nur Skizzen.
