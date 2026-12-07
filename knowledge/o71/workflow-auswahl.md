---
type: research-note
title: "Auswahl der Workflows und Aufgaben für das Papier"
status: draft
updated: 2026-12-06
topic: O#71
---

# Auswahl der Workflows und Aufgaben für das Papier

Recherche vom 2026-12-06 durch zwei Hilfsagenten der Sitzung (Nutzer: „Recherche zu den möglichen Workflows, so dass die Auswahl im Papier hält“). Stand der Prüfung: Bei arXiv-Arbeiten wurden meist nur Zusammenfassung oder die ersten 100 000 Zeichen gelesen, die Seiten fasste ein Hilfsmodell zusammen. Jede Zahl hier ist vor dem Zitieren am Volltext zu prüfen. Gesperrt waren unter anderem bair.berkeley.edu, aider.chat, metr.org, swebench.com, openai.com, huggingface.co; was nur von dort käme, fehlt oder ist als ungeprüft genannt.

## Der Einwand

Ein starkes Modell mit eigener Agentenschleife braucht keinen Schnitt in Stufen (eigener Befund: Versuch 20, Probe 21 in [Harness gegen Modell](harness-gegen-modell.md)).

- Dagegen spricht die Literatur für eng gekoppelte Arbeit in einem Kontext: mini-SWE-agent (rund 100 Zeilen, über 74 % auf SWE-bench Verified); Kim u. a. 2025 (arXiv 2512.08296: bis −70,0 % durch Koordination auf sequenzieller Planung); Cemri u. a. 2025 (arXiv 2503.13657); Chen u. a. 2024 (arXiv 2403.02419); Kapoor u. a. 2024 (arXiv 2407.01502).
- Dafür bei Parallelität, Kontextgrenze und leichter Prüfung: Kim u. a. 2025 (bis +80,8 % auf zerlegbaren Aufgaben); Anthropic 2025, Multi-Agent Research (großes Modell führt, kleinere parallel: 90,2 % über dem Einzelagenten, interne Auswertung, etwa 15-facher Tokenverbrauch); Anthropic 2026, Advisor strategy (kleines Modell mit großem Berater: +2,7 Punkte auf SWE-bench Multilingual bei 11,9 % weniger Kosten); Davis u. a. 2024 (arXiv 2407.16831: getrenntes Prüfen hilft, wo Prüfen leichter ist als Erzeugen).

## Workflow-Klassen, die das Papier abdecken sollte

| Klasse | Warum | Stütze | Stand bei uns |
|---|---|---|---|
| Kette mit Prüfstufe | entspricht der Zahlung bei Abnahme | Anthropic 2024 (Building effective agents), Davis u. a. 2024 | gemessen (Versuche 2 bis 15) |
| Kaskade oder Berater: klein führt aus, groß nur bei Bedarf | bildet die knappe Kapazität des großen Modells ab | FrugalGPT (2305.05176), RouteLLM (2406.18665), AutoMix (2310.12963), Advisor 2026 | fehlt |
| Verteiler mit parallelen Arbeitern | einzige Klasse mit belegtem Mehrwert gegenüber einem starken Einzelagenten | Anthropic 2025, Kim u. a. 2025 | fehlt |
| Langläufer über die Kontextgrenze | Stufen entstehen technisch | Anthropic 2025 (Context engineering), METR 2025 (2503.14499) | fehlt |
| Verschiebbare gegen sofortige Stufen | trägt „Zeit ist Kapazität“; Batch-Rabatt 50 % als beobachtbarer Preis | Batch-Dokumentation der Claude-API | gerechnet (Versuch 18) |
| Gegenprobe: eng gekoppelte Einzelaufgabe | hier soll die Auktion nichts bringen | Kim u. a. 2025, mini-SWE-agent | gemessen (Versuch 20) |

Strukturtaxonomie: Yue u. a. 2026 (arXiv 2603.22386) trennt statische von je Lauf gebildeten Graphen und verlangt, Ausführungskosten mitzuberichten. Ohne geöffnete Quelle: menschliche Freigabe als Stufe, Funktionstrennung, Datengrenzen.

## Aufgabenquellen

| Quelle | Aufgabe und Abnahme | veröffentlichter Abstand klein zu groß | Risiko |
|---|---|---|---|
| Terminal-Bench 2.0 (arXiv 2601.11868) | 89 Terminal-Aufgaben, je Docker-Abbild, Referenzlösung, Tests; Schwierigkeit und Expertenzeit je Aufgabe | Opus 4.5 57,8 %, Sonnet 4.5 42,8 %, Haiku 4.5 28,3 % (Terminus 2) | Docker je Aufgabe, einige Aufgaben brauchen Netz, Stufen selbst zu schneiden, Lizenz ungeprüft |
| Aider Polyglot | 225 Übungsaufgaben, Unit-Tests, zweiter Versuch | gpt-4.1 52,4 %, mini 32,4 %, nano 8,9 % | öffentlich, wohl in Trainingsdaten; Zahlen bis 10/2025 aus Aiders Harness |
| SWE-bench Verified / Lite | GitHub-Issues, Tests des Repos; vier Zeitklassen | 80,6 % gegen 75,3 % auf 93 Lite-Aufgaben (aus MarketBench) | kaum Abstand, 120 GB Abbilder |

Nicht geeignet: METR-Aufgaben (überwiegend nicht öffentlich), GAIA (braucht Web), MLE-bench (teuer), tau-bench (simulierter Nutzer).

Empfehlung der Recherche: Hauptversuch auf einer nach Schwierigkeit geschichteten, vorab festgelegten Stichprobe aus Terminal-Bench 2.0; Aider Polyglot als billige Schicht; die eigenen Aufgaben als Anschauung und Gegenprobe. Nicht entschieden; ob Docker in der Umgebung läuft, ist ungeprüft.

## Wie andere ihre Auswahl begründen

- FrugalGPT, RouteLLM, AutoMix, Test-Time Compute Games: verbreitete Frage-Antwort-Datensätze, kaum Begründung, keine mehrstufigen Workflows.
- SALE (arXiv 2602.02751, 2026): Auktion unter Qwen3 von 4B bis 32B, Aufgaben geschichtet nach gemessener Menschenzeit (753 Aufgaben, fünf Klassen); das kleinste Modell erreicht auf den leichtesten etwa 87 bis 92 % des größten, auf den schwersten etwa 17 bis 25 %. Beste Vorlage für die Begründung.
- MarketBench (arXiv 2604.23897, 2026): 93 SWE-bench-Lite-Aufgaben, sechs Modelle, Auktion aus Selbstauskünften; Teilmenge nicht begründet.

Siehe [Verwandte Arbeiten](literatur.md), [Grenzen](grenzen.md).

## Daten von außen, ohne eigene Läufe (geprüft 2026-12-06)

METR veröffentlicht die Läufe hinter seinen Zeit-Horizont-Berichten: `reports/time-horizon-1-1/data/raw/runs.jsonl` in `github.com/METR/eval-analysis-public`, geladen und gezählt: 24 008 Läufe, 228 Aufgaben (HCAST 15 176 Läufe, SWAA 8 287, RE-Bench 545), 21 Bezeichner (20 Modelle und Menschen), je Lauf Beginn, Ende, Token, Erfolg, Zeit eines Menschen. Kosten stehen nicht darin (alle 0); sie lassen sich aus den Token nur grob schätzen. Eine Lizenzdatei fand die Recherche nicht (ungeprüft).

| Modell (Bezeichner dort) | Läufe | Dauer Median / 90 % in s | Streuung über alle Läufe | Streuung in einer Aufgabe (Median) | abgenommen |
|---|---|---|---|---|---|
| Claude Opus 4.6 | 1391 | 815 / 8934 | 2,03 | 0,40 | 83,7 % |
| Claude Opus 4.5 | 1044 | 657 / 10800 | 1,57 | 0,28 | 82,7 % |
| Claude 3.7 Sonnet | 1043 | 703 / 14386 | 1,70 | 0,12 | 70,1 % |
| Gemini 3 Pro | 1044 | 8370 / 32204 | 1,09 | 0,16 | 81,3 % |

Streuung ist die Standardabweichung durch den Mittelwert. Vorsicht: Die Dauer ist die Zeit von Beginn bis Ende des Laufs und kann Warten in METRs Anlage enthalten (GPT-5.2: Median 62 939 s); als Bediendauer taugt sie erst nach Prüfung. Die Größenordnung stützt den Bereich von Versuch 27: Wer die Aufgabe kennt, sieht Streuungen von 0,1 bis 0,5; wer sie nicht kennt, 1 bis 2.

Prüfung der Dauer (2026-12-06, Nutzer: mit vorhandenen Daten beginnen): **Die Dauer in den METR-Läufen ist keine Bediendauer.** Probe an den SWAA-Aufgaben, die aus einer einzigen kurzen Antwort bestehen (Menschenzeit im Median 0,08 Minuten, keine Werkzeugzeit):

| Modell (Bezeichner dort) | SWAA-Läufe | Tokens Median | Dauer 10 % / Median / 90 % in s |
|---|---|---|---|
| Claude Opus 4.6 | 396 | 296 | 6 / 13 / 20 |
| Claude 3.7 Sonnet | 396 | 464 | 131 / 153 / 164 |
| GPT-4o | 396 | 247 | 1146 / 1155 / 1166 |

Eine Antwort von 247 Tokens braucht keine 1155 Sekunden, und die Spanne von 1146 bis 1166 ist zu eng für Rechenzeit: In der Dauer steckt ein fester Anteil der Anlage (Aufbau, Stapel), der je Modell und Serie verschieden ist. Dazu starten fast alle Läufe in derselben Minute wie ein anderer (etwa 954 von 956 HCAST-Läufen von Opus 4.6), laufen also nebeneinander. Die Zählung `tokens_count` ist zwischen den Gerüsten nicht vergleichbar (GPT-4 0314: Median 747 807 je Lauf gegen 4 639 bei GPT-4 1106).

Was die Daten hergeben: Abnahme je Aufgabe und Modell (18 Modelle mit vergleichbarem Gerüst, 228 Aufgaben), Tokens je Lauf als Maß der Arbeit, Menschenzeit als Größe der Aufgabe. Was sie nicht hergeben: Bediendauer, Kosten in Geld (`generation_cost` ist überall 0), Stufen eines Workflows, Skaleneffekte aus Cache und Batching.

Die Konkurrenz (Elmachtoub u. a., arXiv 2610.33334, §7) hat dasselbe Problem und nimmt an, dass die Bediendauer proportional zu den Token-Kosten ist; sie nutzt 2 260 veröffentlichte Läufe von DeepSWE v1.1 (113 Aufgaben, ein Modell in fünf Denkstufen, je vier Versuche, mit Erfolg, Tokens und Kosten je Lauf). Die Datei liegt unter `deepswe.datacurve.ai`; der Host ist aus der Cloud-Umgebung gesperrt (403 vom Proxy, 2026-12-06), nicht geladen.

Terminal-Bench 2.0 (Recherche, nicht selbst geprüft): 89 Aufgaben, Apache-2.0, läuft mit Harbor und Docker auf einer Linux-Maschine, je Aufgabe 1 bis 4 Kerne und 2 bis 8 GB, Zeitgrenzen meist 900 bis 3600 s, üblich 5 Versuche je Aufgabe. Kostenangaben der Autoren sind uneinheitlich.
