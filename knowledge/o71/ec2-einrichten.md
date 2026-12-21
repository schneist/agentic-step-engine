---
type: runbook
title: "EC2 mit GPU für die lokalen Modelle von Paper 1 einrichten (Ersatz für Harrysole)"
status: draft
updated: 2026-12-21
topic: O#71
---

# EC2 mit GPU einrichten (21. Dezember)

Nutzer 21.12.: „Harrysole läuft nicht mehr, wie viel würden die ausstehenden Experimente auf AWS kosten“, „Ja, bereite
die EC2-Richtlinie vor“, „benutze wie in ducktest die billigste Region“. Muster: [bedrock-einrichten.md](bedrock-einrichten.md)
(Block in der CloudShell als Administrator, Rolle nur für ducktest-ase, Wirkung mit dem Schlüssel prüfen).

## Was auf EC2 laufen soll

Nur, was ein Modell mit offenen Gewichten lokal braucht; Claude ist auf Bedrock für das Konto nicht freigeschaltet
(17.12.), Gemini gibt es auf AWS nicht, und Qwen4-35B-A3B steht nicht in der Preisliste von Bedrock (AmazonBedrock,
us-east-1, Stand 11.12.; dort nur Qwen3).

| Lauf | Aufrufe | obere Grenze beim Tempo von Harrysole (nur CPU), g6.xlarge On-Demand us-east-1 0.8048 USD/h |
|---|---|---|
| Qwen4-35B-A3B, große Runden, pay-as-bid und Listenpreis (Tabelle 4, „–“) | 1190 | 26.62 h, 21.42 USD |
| gemma3-27b lokal, große Runden, pivot (trennt den Weg auf den großen Runden, A41) | 595 | 45.68 h, 36.77 USD |

Preise aus der AWS-Preisliste (`pricing.us-east-1.amazonaws.com`, AmazonEC2 us-east-1, EffectiveDate 2026-12-01,
Linux, ohne vorinstallierte Software, On-Demand): g6.xlarge 0.8048, g6.2xlarge 0.9776, g5.xlarge 1.006, g6e.xlarge
1.861 USD je Stunde. Spot-Preise stehen dort nicht; `ec2-pruefen.sh` liest sie, sobald die Rolle besteht. Auf einer GPU
dürfte jeder Aufruf viel schneller sein (Vermutung, nicht gemessen); die Probe misst es (L#20).

## Einrichten (einmal, Administrator)

1. AWS CloudShell als Administrator, `tools/aws/S-ec2.sh` hochladen und ausführen:
   `bash S-ec2.sh [REGIONEN] [BUDGET_USD] [E-MAIL]` (Vorgabe für REGIONEN: eu-central-1, eu-west-1, eu-north-1,
   us-east-1, us-east-2, us-west-2). Erwartet: die Sids, je Region Sicherheitsgruppe `auction-llm` und die Kontingente
   für G-Instanzen, fünf Zeilen Simulation wie erwartet, `>>> BLOCK S-ec2 OK`. Weicht die Simulation ab, endet der Block
   mit `NICHT OK` und Exit 1.
2. **Kontingente:** Bei 0 (häufig bei neuen Konten) in Service Quotas, EC2, für die Regionen mit dem billigsten Spot-Preis
   „All G and VT Spot Instance Requests“ auf mindestens 4 vCPU anheben lassen (g6.xlarge und g6e.xlarge haben je 4).
3. **Wirkung prüfen** in der Sitzung: `tools/aws/ec2-pruefen.sh` (keine Kosten; Starten nur mit `--dry-run`). Erwartet:
   Schlüssel, Rolle, Spot-Preise je Zone billigste zuerst mit Kontingent, Image, Sicherheitsgruppe, Trockenlauf erlaubt
   für Spot g6.xlarge mit Tag, abgelehnt für p5.48xlarge und ohne Tag, ducktest-ase ohne Rolle kein EC2.

Geprüft am 21.12. nur mit einem Ersatz der aws-CLI (Ablauf, gültiges JSON aller Richtlinien, Sortierung der Spot-Preise;
Gegenproben: eine abweichende Simulation endet mit `NICHT OK`, ein erlaubter p5-Trockenlauf mit `FEHLER` und Exit 1).
**Gegen AWS am 21.12.** (Nutzer: `>>> BLOCK S-ec2 OK`): `ec2-pruefen.sh` acht Zeilen `ok`, Exit 0. Die erste Fassung
meldete „ducktest-ase darf EC2 ohne Rolle“: Die Gegenprobe las Instanzen, und das darf ducktest-ase schon aus ducktest
(Block S-ase, `ec2:DescribeInstances`); jetzt prüft sie, dass ducktest-ase ohne Rolle nicht starten darf. Spot zu der
Zeit am billigsten: g6.xlarge eu-north-1b 0.3501, g6e.xlarge eu-north-1a 0.9306 USD je Stunde (Sicherheitsgruppe dort
vorhanden). **Kontingent für G-Instanzen in allen sechs Regionen 0** (Spot und On-Demand): vor dem ersten Start in der
gewählten Region auf mindestens 4 vCPU anheben lassen. Obere Grenze der Tabelle oben mit 0.3501 statt 0.8048: 9.32 und
15.99, zusammen 25.31 USD.

## Region (Abweichung von ducktest)

ducktest bleibt in eu-central-1, weil dort Bucket, Rolle, Kontingent und Startvorlage liegen, und nimmt beim Start die
billigste Zone (`cfd_49er_v2_uebergabe.md`, Punkt 6; `ase/cfd/spotpreise.json`). Hier gilt die Rolle in mehreren
Regionen, und `ec2-pruefen.sh` sortiert alle Zonen dieser Regionen nach Spot-Preis. Was das kostet: das Kontingent muss
in der gewählten Region stehen; Ergebnisse gehen nach `s3://ducktest-cfd-<konto>/auction-ec2/aus/` (eu-central-1),
wenige Kilobyte, Transfer vernachlässigbar.

## CPU statt GPU, und ducktest (21. Dezember)

Nutzer: „können wir auch eine Maschine aus der Familie sinnvoll nehmen“ (Standard-Familie, Kontingent schon da), „ja
bitte erweitern, ducktest wird aber konkurrieren um Kapazität“. Die Rolle darf jetzt auch c7a.4xlarge (16 vCPU,
32 GiB), m7a.4xlarge (16, 64 GiB) und c7a.8xlarge (32, 64 GiB) starten. CPU ist der Weg von Harrysole (llama.cpp nur auf
dem Prozessor); der Unterschied GPU gegen CPU entfällt. Kontingent Standard-Spot am 21.12.: 96 vCPU in allen sechs
Regionen. Spot gerade: c7a.4xlarge eu-north-1b 0.1348, m7a.4xlarge eu-north-1c 0.1566, c7a.8xlarge eu-north-1c 0.2707
USD je Stunde; beide Läufe beim Tempo von Harrysole 9.75, 11.32 und 19.57 USD (Vermutung zum Tempo; die Probe misst es).

**Rücksicht auf ducktest:** Das Kontingent der Standard-Familie gilt je Region für das ganze Konto, und ducktest startet
Spot-Maschinen derselben Familie in der billigsten Zone (am 21.12. ein c7a.4xlarge in eu-north-1, `ducktest-49er6`).
Regeln für auction:
1. Frei für auction ist je Region Kontingent − belegt (ducktest und auction) − 16 vCPU Reserve für ducktest (bis 21.12. 32; Nutzer: „Reserve auf 16 senken“, nachdem ducktest
   meldete, dass es mit v150 und v151 32 vCPU belegt und 64 für die andere Sitzung frei sieht);
   `ec2-pruefen.sh` druckt es. Gestartet wird nur, was darin Platz hat.
2. Wo ducktest läuft, nimmt auction einen anderen Typ (m7a statt c7a), damit nicht beide um denselben Spot-Pool
   konkurrieren; ein Einzug trifft dann nicht beide zugleich.
3. auction beendet nur Rechner mit `Projekt=auction` (die Rolle kann nichts anderes).
4. Vor jedem Start `ec2-pruefen.sh` neu; die Belegung kann sich ändern.

Block mit CPU-Typen vom Nutzer ausgeführt (21.12., `>>> BLOCK S-ec2 OK`); `ec2-pruefen.sh` jetzt mit Trockenlauf Spot
m7a.4xlarge: neun Zeilen `ok`.

**Für das Startskript, aus dem Bericht von Harrysole** (`LLAMA_O71_20261217.md`): Rechner AMD Ryzen 5 PRO 2400G, 29 GiB
RAM; llama.cpp Release `b13435` von GitHub (`llama-b13435-bin-ubuntu-vulkan-x64.tar.gz`, sha256 gegen GitHub geprüft),
nur CPU (`-dev none`), 4 Threads, Build `b13435-0c93da0d7` in jeder Antwort; die Qwen4-Datei ist 30.63 GiB groß
(größer als der RAM dort). Darum m7a.4xlarge (64 GiB): das Modell liegt ganz im RAM. Gleiches Programm, gleiche
Einstellungen (`configs/llama/*.json`, 4 Threads); für Tempo mehrere Server auf einer Maschine, die sich die Datei
über mmap teilen. Prozessor (Zen 4 statt Zen 1) bleibt ein Unterschied.

## Werkzeuge für einen Lauf (21. Dezember)

- `tools/aws/ec2-maschine.sh`: Startskript der Maschine (Höchstzeit, Eingabe aus `ein/<name>/eingabe.tgz`, `start.sh`,
  alle 5 Minuten und am Ende nach `aus/<name>/`, `fertig.txt` mit dem Exit, dann Abschalten = Beenden).
- `tools/aws/ec2-lauf.sh start|stand|holen|beenden`: Start nur mit `ASE_KOSTEN`, Sperre gegen eine zweite Maschine
  desselben Namens, Platz im Kontingent nach Abzug von ducktest und 16 vCPU Reserve; Spot, Image Amazon Deep Learning
  Base Ubuntu 24.04 (SSM-Parameter), Platte 120 GB gp3, Tags `Projekt`, `Lauf`, `Name`.
- auction `agents/ec2/eingabe-llama.sh` und `agents/ec2/auftrag-llama.sh`: die Eingabe für ein Modell mit llama.cpp wie
  auf Harrysole und der Auftrag auf der Maschine (auction `4a10920`).
- Tests ohne AWS: `tools/aws/ec2-test.sh` (13 ok; Gegenprobe mit abgeschalteter Prüfung des Kontingents rot) und auction
  `agents/ec2/auftrag_test.sh` (7 ok; Gegenprobe rot). Gegen AWS noch nicht gestartet.

## Betrieb (je Lauf, später)

Die Maschine hat keinen Zugang von außen (kein SSH, kein SSM): Ihr Startskript holt Code und Fragen aus
`auction-ec2/ein/`, lädt die Gewichte, startet llama.cpp, fragt, legt die `result.json` nach `auction-ec2/aus/` und
beendet sich selbst (Abschaltung mit Beenden, fester Höchstzeit). Die Sitzung startet und beendet nur Rechner mit Tag
`Projekt=auction`. Vor jeder Serie: Probe mit wenigen Aufrufen, Hochrechnung, Betrag, Arme, Läufe und Vergleich beim
Nutzer (L#20, L#64), `ASE_KOSTEN`.

## Offen

- **Gewichte:** gemma3-27b verlangt bei Hugging Face eine Anmeldung (Harrysole, `LLAMA_O71_20261217.md`); dafür braucht
  die Maschine ein Token, das nicht in git und nicht im Chat steht. Qwen4-35B-A3B: Quelle wie auf Harrysole.
- **Ob Qwen4-35B-A3B (Q4_K_M) mit Kontext 8192 in 24 GB passt**; sonst g6e.xlarge.
- **Neuer Unterschied:** GPU statt CPU ist ein weiterer Unterschied des Wegs (Rechenreihenfolge, Build). Für Qwen4 unter
  pay-as-bid und Listenpreis wäre der Vergleich mit seinem pivot auf Harrysole ungleich; sauberer ist pivot auf der GPU
  einmal mitzufragen (weitere 595 Aufrufe).
- Das Startskript der Maschine selbst (nach dem Block, mit Probe).
