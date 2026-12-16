---
type: runbook
title: "Bedrock für die Versuche zu Paper 1 einrichten und betreiben (nach den AWS-Regeln von ducktest)"
status: draft
updated: 2026-12-16
topic: O#71
---

# Bedrock einrichten und betreiben (16. Dezember)

Nutzer: „give me a script to run to provide the necessary rights to ducktest ase and copy the best practices how to run
planned on aws from there“. Übernommen aus ducktest (`origin/main`, V174): `ase/README.md` (Blöcke S-ase und S-start),
`ase/cloud/README.md` (Zugänge, AWS), `ase/cloud/AWS_TAGS_PLAN.md`, `cfd_monitor/kostenbremse/main.py` und
`ANFRAGE_LEHREN_CLOUD.md`. Kosten: [bedrock-schaetzung.md](bedrock-schaetzung.md).

## Einrichten (einmal, Nutzer)

1. **AWS CloudShell als Administrator**, nicht in der Cloud-Sitzung (ducktest: Admin-Zugang „nur für Blöcke wie S-ase
   und S-start; nie in der Cloud ablegen“). Die Datei `tools/aws/S-bedrock.sh` hochladen (CloudShell: Actions, Upload
   file) und ausführen:

   ```
   bash S-bedrock.sh us-east-1 60 <e-mail>
   ```

   Region `us-east-1` hat die meisten Modelle; `eu-central-1`, wenn die Daten in der EU bleiben sollen (dann fehlen
   womöglich Modelle; die Liste am Ende des Blocks zeigt es). Budget und E-Mail sind freiwillig.
   Erwartet: die ARN der Rolle (oder „gab es schon“), `Lesen Aufrufen`, `bedrock:InvokeModel allowed`, die drei anderen
   Aktionen `implicitDeny`, die Liste der Modelle, `>>> BLOCK S-bedrock OK`. Der Block darf ein zweites Mal laufen; er
   legt keinen Schlüssel an.
2. **Modelle freischalten**, einmal als Administrator: In der Bedrock-Konsole unter Model access die Angaben zum
   Anwendungsfall für Anthropic; Modelle anderer Anbieter werden beim ersten Aufruf über den AWS Marketplace abonniert
   (kostet nichts außer den Aufrufen). Welche Modelle es sind: [bedrock-schaetzung.md](bedrock-schaetzung.md).
3. **Wirkung prüfen** in der Cloud-Sitzung, mit dem Schlüssel selbst: `tools/aws/bedrock-pruefen.sh us-east-1` (keine
   Kosten). Erwartet fünf Zeilen `ok`: Schlüssel gehört zu ducktest-ase, Rolle angenommen, Modelle lesen, Rolle darf S3
   nicht auflisten, ducktest-ase ohne Rolle kein Bedrock. Dann, nach dem „ja“ des Nutzers, ein Aufruf mit höchstens 5
   Tokens: `tools/aws/bedrock-pruefen.sh us-east-1 --aufruf <modell-id>`. Stand 16.12., vor dem Block: Schlüssel ok,
   Rolle abgelehnt (AccessDenied auf sts:AssumeRole), wie erwartet.

## Regeln aus ducktest, übertragen

| Regel in ducktest | Quelle | Für Bedrock |
|---|---|---|
| Rechte nur über Blöcke in der CloudShell als Administrator; einzeilig oder als Datei, darf zweimal laufen; druckt die Sids zur Kontrolle | `ase/README.md`, S-ase, S-start | `S-bedrock.sh`, druckt `Lesen Aufrufen` |
| Was Geld kostet, liegt hinter einer Rolle, die nur `ducktest-ase` annehmen darf; der Benutzer selbst bleibt klein | S-start (`ducktest-ase-start`, EC2 starten) | Rolle `ducktest-ase-bedrock`, Profil `ducktest-bedrock`; ducktest-ase allein darf kein Bedrock (Gegenprobe in `bedrock-pruefen.sh`) |
| Kleinste Rechte, mit dem, was ausdrücklich nicht erlaubt ist | S-start: „Nicht: beenden, anhalten, Deckel schreiben …“ | nur Lesen und Aufrufen; nicht: Anpassen, Bereitstellen, Stapelaufträge, Protokollierung, S3, EC2 |
| Ein Block im Repository ist nicht ausgeführt, bis eine Probe mit dem Schlüssel es zeigt | `ANFRAGE_LEHREN_CLOUD.md` (14.11.: S-ase stand da, war nicht angewendet) | Simulation im Block, dann `bedrock-pruefen.sh` in der Sitzung |
| Schlüssel nur als Variable der Umgebung (`DUCKTEST_ASE_KEY_ID`, `DUCKTEST_ASE_SECRET`), nie im Chat, nie im Repository; Profile beim Start der Sitzung geschrieben, Modus 600 | `ase/cloud/README.md`, Zugänge und AWS | `bedrock-pruefen.sh` schreibt `~/.aws/credentials` und das Profil |
| Erste Linie ist eine harte Kappe vor jedem Start, die der Lauf selbst prüft; zweite Linie ein Budget mit Nachricht, das Stunden nachläuft („ein Netz gegen das Vergessen, keine Sekundensicherung“); die Bremse löscht nichts | Deckel (`ase/cfd/deckel.json`), `kostenbremse/main.py` | erste Linie: Kostenwächter der Serie (rechnet jeden Aufruf aus den gemeldeten Tokens und der Preisliste, hält beim genannten Betrag an); zweite: Budget `auction-bedrock` mit Mail bei 50, 90, 100 % |
| Vor dem Start fragt der Ablauf den Nutzer; „start-ok“ nur nach seiner Zustimmung im Chat | `fluss.sh`, `freigabe` (ducktest L#20) | Betrag, Arme, Läufe und Vergleich vor jeder Serie beim Nutzer (ase L#20, L#29, L#64); `ASE_KOSTEN` im Laufskript |
| Jeder Teilschritt mit Rückgabewert im Log; scheitert einer, endet das Skript nicht mit 0 | `fluss.sh` | Aufrufer und Serie über `tools/lauf.sh`, Fehler als `fehler.json`, `vollstaendig.py` vor der Auswertung |
| Alles, was entsteht, trägt Tags (Projekt, Lauf, Start, Commit), damit Aufräumen und Kosten zuzuordnen sind | `AWS_TAGS_PLAN.md` | Rolle trägt `Projekt=auction`; die Aufrufe selbst sind keine Ressourcen. Zuordnung über das Budget; feiner über Anwendungs-Inferenzprofile mit Tags, wenn nötig |
| Laufdaten nach S3 sichern | `laeufe_sichern.sh` (`laeufe/cloud/`) | Rohantworten wie bisher in git (`rohdaten`), auf Wunsch zusätzlich unter `laeufe/` |

## Betreiben (je Serie)

1. Profil prüfen: `tools/aws/bedrock-pruefen.sh <region>` (fünfmal ok).
2. Preise der gewählten Modelle aus der AWS Price List neu holen (`bedrock-schaetzung.py`), Probe je Arm und Modell
   (L#65), Kosten der Serie aus der Probe hochrechnen und dem Nutzer nennen (L#20), mit Armen, Läufen und Vergleich
   (L#64).
3. Serie mit `tools/lauf.sh`, unter dem Kostenwächter, `ASE_KOSTEN` gesetzt; Leitstand `laeufe/ase-<name>`.
4. Danach `vollstaendig.py`, Auswertung, Rohdaten nach `rohdaten`, Kosten aus den Antworten (nicht aus dem Budget).
5. Im Cost Explorer am Tag danach nachsehen, unter welchem Dienst AWS die Aufrufe abrechnet, und das Budget anpassen.

## Offen

- Der Aufrufer für die Bedrock-API in auction (`agents/`): gleiche Fragen wie `melden.sh`, Antwort und Token-Zählung
  wie bisher in `result.json`, Temperatur und Modellkennung fest und im Ergebnis vermerkt.
- Ob `eu-central-1` alle gewählten Modelle anbietet.
- Die Aufrufkontingente je Modell (Anfragen und Tokens je Minute) für ein neues Konto; sie bestimmen die Dauer.
