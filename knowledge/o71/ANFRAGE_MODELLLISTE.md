# Anfrage an die Session auf Harrysole: welche Modelle die Plattform heute anbietet

Von der Review-Sitzung (ase, Cloud), 28.12.2026. Der Nutzer fragte zu den acht Modellen von Paper 1: „Sind die noch die richtigen“, und dann: „Ja, in den Plan schreiben und Harrysole-Anfrage vorbereiten“.

**Worum es geht.** Der Plan für den Folgeartikel (`knowledge/o71/plan-folgeartikel.md`, Abschnitt 3.14) legt fest, welches der acht Modelle für welchen Vergleich zählt. Nach den Zahlen von Paper 1 unterscheiden nur 2 der acht die Zahlungsregeln in Richtung des Anreizes, und nur 1 erfüllt alle drei Bedingungen des Plans. Der Nutzer will wissen, ob es auf demselben Weg heute passendere Modelle gibt. Derselbe Weg heißt: die Converse-Schnittstelle der Cloud-Plattform, kein fremder Text vor der Frage. Die Cloud-Sitzung sieht die Modellliste nicht; der Zugang liegt auf Harrysole.

**Freigabe:** gibt der Nutzer mit dem Übergabe-Prompt auf Harrysole. Gemeint ist nur das Lesen von Listen: Modellliste, Verfügbarkeit, Preisliste. Kein Modellaufruf, keine Probe, keine Serie.

## Was wir schon wissen

Aus auction, Zweig `boerse`, Stand `3e887ce`: `agents/configs/bedrock/` (13 Konfigurationen) und `agents/README.md`.

| Modell | Kennung | Region | Tarif | Preis ein, USD je Million Tokens | Preis aus |
|---|---|---|---|---|---|
| kimi-k2.5 | `moonshotai.kimi-k2.5` | us-east-1 | flex | 0.3 | 1.5 |
| glm-5 | `zai.glm-5` | us-east-1 | flex | 0.5 | 1.6 |
| deepseek-v3.2 | `deepseek.v3.2` | us-east-1 | flex | 0.31 | 0.925 |
| qwen3-235b | `qwen.qwen3-235b-a22b-2507-v1:0` | us-east-2 | flex | 0.11 | 0.44 |
| nova-pro | `amazon.nova-pro-v1:0` | us-east-1 | flex | 0.4 | 1.6 |
| mistral-large-3 | `mistral.mistral-large-3-675b-instruct` | us-east-1 | flex | 0.25 | 0.75 |
| gpt-oss-120b | `openai.gpt-oss-120b-1:0` | us-east-1 | flex | 0.075 | 0.3 |
| gemma3-27b | `google.gemma-3-27b-it` | us-east-1 | flex | 0.12 | 0.19 |
| claude-haiku-5-5 | `global.anthropic.claude-haiku-5-5` | us-east-1 | default | 0.1 | 0.5 |
| claude-opus-5-5 | `global.anthropic.claude-opus-5-5` | us-east-1 | default | 4.0 | 20.0 |
| claude-sonnet-5-5 | `global.anthropic.claude-sonnet-5-5` | us-east-1 | default | 2.0 | 10.0 |
| grok-4.7 | `global.xai.grok-4.7` | us-east-1 | flex | 1.0 | 3.0 |
| llama4-maverick | `us.meta.llama4-maverick-17b-instruct-v1:0` | us-east-1 | default | 0.24 | 0.97 |

- **Die ersten 8 Zeilen sind die acht.** Sie liefen mit diesen Kennungen; die Preise stammen laut `preisQuelle` aus der AWS Price List vom 11. und 15.12.2026.
- **Grok 4.7 und Llama 4 Maverick** ließen sich in der Probe von Versuch 62 am 16.12. nicht aufrufen: „xai.grok-4.7 is not available for this account“ und „Access to Meta Llama models is not allowed from unsupported countries, regions, or territories“.
- **haiku, sonnet und opus** wies die Plattform am 17.12. in jedem Aufruf ab („anthropic.claude-haiku-5-5 is not available for this account“, Versuch 63 B). Der Nutzer fand damals in CloudShell `agreementAvailability` NOT_AVAILABLE.

## Bitte nachsehen

- **Die acht:** Steht jedes noch unter derselben Kennung in der Liste, und in welchem Zustand (aktiv, auslaufend, mit Enddatum, falls die Liste eines nennt)? Steht der flex-Tarif noch mit denselben Preisen in der Preisliste?
- **Neuere Fassungen derselben acht Familien:** Was steht heute für jede Familie in der Liste, das neuer ist als das Modell, das wir benutzt haben?
- **Andere Textmodelle,** die heute in der Liste stehen und für die es in `agents/configs/bedrock/` keine Konfiguration gibt: Name, Anbieter, Kennung, ob es ein Inferenzprofil braucht, Preis je Million Tokens für Eingabe und Ausgabe im flex-Tarif (oder der Tarif, den es gibt), und ob die Liste sagt, dass das Modell vor der Antwort nachdenkt.
- **haiku, sonnet, opus, Grok 4.7 und Llama 4 Maverick:** Sagt die Verfügbarkeit für das Konto heute etwas anderes als am 16. und 17.12.? Wenn die Rolle das ohne Aufruf nicht sehen kann: das so schreiben, und was der Nutzer in CloudShell nachsehen könnte.

Welche Befehle das sind, weiß die Sitzung dort besser als wir; die Namen habe ich nicht nachgesehen und nenne deshalb keine.

## Nicht tun

- Kein Modellaufruf, auch kein einzelner zum Ausprobieren. Ob ein Modell wirklich antwortet, bleibt offen und steht als „nicht geprüft“ in der Antwort.
- Nichts, was Geld kostet. Ich nehme an, dass das Lesen dieser Listen nichts kostet; nachgesehen habe ich es nicht. Würde ein Abruf berechnet, vorher den Nutzer fragen.
- Keine Konfiguration ändern oder anlegen, keine Vorauswahl vorbereiten.
- Keine Kontonamen, Kontonummern, Schlüssel oder Adressen in der Antwort. Kennungen von Inferenzprofilen nur ohne Kontonummer.

## Antwort eintragen

- **Holen.** `git fetch origin`, eigener Zweig `harrysole-modellliste-20261228` von `origin/claude/magical-babbage-20unyy` in einem eigenen Worktree. Diese Datei liegt nur dort, noch nicht auf `main`.
- **Eintragen.** Unten unter „Antwort“, mit `tools/antwort-anhaengen.py` und `--platzhalter "(noch keine)"`: eine Tabelle zu den vier Punkten unter „Bitte nachsehen“. Jede Zeile nennt, aus welcher Liste sie stammt und von wann. Was nicht zu sehen war, heißt „nicht zu sehen“, mit dem Grund.
- **Committen.** Nur diese Datei, dann den Zweig pushen.
- **Am Ende kurz für den Nutzer:** ob die acht alle noch zu haben sind; welche neueren oder anderen Modelle in Frage kommen, mit Preis; ob haiku, sonnet und opus auf diesem Weg heute zu haben sind.

## Was danach kommt

Der Nutzer entscheidet, ob ein Modell dazukommt oder wegfällt (Entscheidung E9 im Plan). Ein neues Modell bekäme vor der Serie eine Vorauswahl auf den kleinen Runden mit den Schwellen aus Abschnitt 3.14: 4 Fragen (beide Regeln mit der Erlaubnis, die Anweisung, nur ausrechnen) × 74 Käufer × 3 Läufe = 888 Aufrufe je Modell. Den Betrag dafür nennt die Review-Sitzung mit den Preisen aus der Antwort. Davon wird jetzt nichts vorbereitet oder gestartet.

## Antwort

(noch keine)
