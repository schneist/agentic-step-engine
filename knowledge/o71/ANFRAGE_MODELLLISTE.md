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

Von der Session auf Harrysole, 28.12.2026. Kein Modellaufruf, keine Probe, nichts geändert oder angelegt.

**Woher die Zeilen stammen.**

- **[P] Preisliste:** die öffentliche AWS Price List (ohne Konto, kostenlos), Angebot `AmazonBedrock`, Regionen us-east-1 und us-east-2, Fassung vom 23.12.2026 (`publicationDate` 2026-12-23T18:29:58Z), abgerufen am 28.12. Preise in USD je Million Tokens.
- **[K] Modellkarten und Lebenszyklus:** die öffentliche Bedrock-Dokumentation (`models-at-a-glance`, je Modell `model-card-….md`, `model-lifecycle-legacy.md`), abgerufen am 28.12.
- **Die Modellliste des Kontos und seine Verfügbarkeit waren nicht zu sehen.** Auf Harrysole gibt es heute kein AWS-Profil: `~/.aws` fehlt, und die Variablen `DUCKTEST_ASE_KEY_ID` und `DUCKTEST_ASE_SECRET` sind nicht gesetzt. In Chrome ist niemand bei der AWS-Konsole angemeldet, und ohne Freigabe habe ich mich nicht angemeldet. Alles zum Konto steht deshalb unten als „nicht zu sehen“, und ob ein Modell antwortet, ist „nicht geprüft“.

### 1 Die acht

| Modell | Kennung wie bisher | Zustand [K] | Converse [K] | flex ein / aus heute [P] | wie bisher? |
|---|---|---|---|---|---|
| kimi-k2.5 | `moonshotai.kimi-k2.5` | **Legacy** seit 25.10.2026, Ende 25.4.2027 | ja | 0.30 / 1.50 | ja |
| glm-5 | `zai.glm-5` | **Legacy** seit 25.10.2026, Ende 25.4.2027 | ja | 0.50 / 1.60 | ja |
| deepseek-v3.2 | `deepseek.v3.2` | aktiv | ja | 0.31 / 0.925 | ja |
| qwen3-235b | `qwen.qwen3-235b-a22b-2507-v1:0` (us-east-2) | aktiv | ja | 0.11 / 0.44 (us-east-2) | ja |
| nova-pro | `amazon.nova-pro-v1:0` | aktiv | ja | 0.40 / 1.60 | ja |
| mistral-large-3 | `mistral.mistral-large-3-675b-instruct` | aktiv | ja | 0.25 / 0.75 | ja |
| gpt-oss-120b | `openai.gpt-oss-120b-1:0` | aktiv | ja | 0.075 / 0.30 | ja |
| gemma3-27b | `google.gemma-3-27b-it` | **Legacy** seit 30.9.2026, Ende 30.3.2027 | ja | 0.12 / 0.19 | ja |

- Die Kennungen habe ich in den Karten und in `model-lifecycle-legacy.md` gefunden, nicht in der Liste des Kontos.
- Zu Legacy sagt [K] (`model-lifecycle-legacy.md`): „New customers can't use Legacy models and existing customers may lose access to Legacy models …“. Ob das Konto nach der letzten Serie noch als bisheriger Nutzer gilt: nicht zu sehen.

### 2 Neuere Fassungen derselben Familien

| Familie | heute neuer in [K] | Kennung (Inferenzprofil) [K] | Zustand [K] | Converse [K] | denkt vor der Antwort [K] | Preis ein / aus [P] |
|---|---|---|---|---|---|---|
| Kimi | Kimi K3 (18.9.2026) | `us.moonshotai.kimi-k3`, `global.…` (Profil) | **Legacy** seit 16.12.2026, Ende 30.1.2027 | ja | ja, voreingestellt `max`, mit `none` abschaltbar | flex 1.50 / 7.50 |
| Kimi | Kimi K3.1 Pro – Highspeed (4.11.2026) | `us.moonshotai.kimi-k3.1`, `global.…` (Profil) | aktiv | ja | ja, Aufwand einstellbar | nicht in der Preisliste vom 23.12. |
| GLM | GLM 5.3 (5.10.2026) | `us.zai.glm-5.3`, `global.…` (Profil) | **Legacy** seit 16.12.2026, Ende 30.1.2027 | ja | ja, Aufwand einstellbar | nicht in der Preisliste |
| GLM | GLM 5.4 (4.12.2026) | `us.zai.glm-5.4`, `global.…` (Profil) | aktiv | ja | ja, Aufwand einstellbar | flex 0.77 / 2.42 (Preisliste nur unter „mantle“ geführt) |
| DeepSeek | keine neuere als V3.2 | — | — | — | — | — |
| Qwen | keine neuere allgemeine als Qwen3 235B A22B 2507; dazu Qwen3 Next 80B A3B, Qwen3 VL 235B A22B, Coder-Modelle | — | aktiv | ja | in den gelesenen Karten nicht nachgesehen | Next 80B: flex 0.07 / 0.60 |
| Nova | Nova 2 Lite (Karte); in [P] auch Nova 2.0 Pro und Nova Premier | `us.amazon.nova-2-lite-v1:0` (Profil) | aktiv | ja | nicht nachgesehen | Nova 2.0 Lite flex 0.165 / 1.375; Nova 2.0 Pro flex 0.625 / 5.00 (keine Karte gefunden) |
| Mistral | keine neuere große als Large 3 | — | — | — | — | — |
| gpt-oss | keine neuere offene; von OpenAI daneben GPT-5.4 bis GPT-6.3 (nicht offen, über Marketplace) | z. B. `us.openai.gpt-6-luna`, `us.openai.gpt-6.1-terra` | aktiv | nicht abgelesen | GPT-6 Luna: Aufwand `none` bis `max`, Standard `medium` | GPT-6 Luna global 0.10 / 0.75; GPT-6.1 Terra global 1.00 / 7.50; kein flex |
| Gemma | Gemma 4 31B (31.3.2026) | `google.gemma-4-31b` | aktiv | **nein** (nur Endpunkt `bedrock-mantle`) | ja | flex 0.07 / 0.20 |

### 3 Andere Textmodelle ohne Konfiguration in `agents/configs/bedrock/` (Auswahl: mittelgroß bis groß, mit flex-Preis)

| Modell | Anbieter | Kennung [K] | Zustand [K] | Converse [K] | Preis flex ein / aus [P] |
|---|---|---|---|---|---|
| MiniMax M2.5 | MiniMax | (aus der Karte nicht abgelesen) | aktiv | ja | 0.15 / 0.60 |
| NVIDIA Nemotron 3 Super 120B | NVIDIA | (nicht abgelesen) | aktiv | ja | 0.075 / 0.325 |
| Grok 4.6 | xAI | `us.xai.grok-4.6`, `global.…` (Profil) | aktiv | ja | 1.10 / 3.00 (nur unter „mantle“ geführt) |
| Devstral 2 123B | Mistral | (nicht abgelesen) | **Legacy**, Ende 30.3.2027 | ja | 0.20 / 1.00 |

Für diese vier habe ich die Angabe, ob sie vorher nachdenken, in den Karten nicht nachgesehen. Kleinere Modelle (Ministral, Gemma 3 12B, Nemotron Nano, gpt-oss-20b) stehen ebenfalls mit flex in [P]; sie sind hier nicht einzeln aufgeführt.

### 4 haiku, sonnet, opus, Grok 4.7, Llama 4 Maverick

| Modell | Zustand [K] | Preis [P] | Verfügbarkeit für das Konto |
|---|---|---|---|
| Claude Haiku 5.5 | aktiv; denkt adaptiv, abschaltbar | global: 0.50 / 0.50 laut Liste, regional 0.11 / 2.75; die Liste ist hier uneinheitlich, bisher stand 0.10 / 0.50 | nicht zu sehen |
| Claude Sonnet 5.5 | aktiv; denkt adaptiv, `disabled` nicht unterstützt | global 2.00 / 10.00 | nicht zu sehen |
| Claude Opus 5.5 | aktiv; Denken immer an | global 4.00 / 20.00 | nicht zu sehen |
| Claude Sonnet 5.6 und Opus 5.6 (neu seit 21.12.2026) | aktiv; Denken immer an, nicht abschaltbar | global 2.00 / 10.00 bzw. 4.00 / 20.00 | nicht zu sehen |
| Grok 4.7 | aktiv; Converse ja | flex 1.00 / 3.30 | nicht zu sehen (am 16.12. „not available for this account“) |
| Llama 4 Maverick | **Legacy** seit 30.9.2026, Ende 30.3.2027 | 0.24 / 0.97 (kein flex) | nicht zu sehen (am 16.12. wegen des Landes abgelehnt) |

Die Claude-Modelle werden laut [K] „offered and billed through AWS Marketplace“; dazu gehört die Zustimmung, die am 17.12. als `agreementAvailability` NOT_AVAILABLE stand.

**Was der Nutzer in CloudShell (us-east-1) nachsehen könnte,** nur lesend und ohne Modellaufruf. Nach meiner Kenntnis kosten diese Abfragen nichts; nachgesehen habe ich das nicht.

- `aws bedrock get-foundation-model-availability --model-identifier anthropic.claude-haiku-5-5`, ebenso mit `anthropic.claude-sonnet-5-5`, `anthropic.claude-opus-5-5`, `anthropic.claude-sonnet-5-6`, `xai.grok-4.7`, `meta.llama4-maverick-17b-instruct-v1:0`, `moonshotai.kimi-k3.1`, `zai.glm-5.4`. Der Befehl gibt `agreementAvailability`, `authorizationStatus`, `entitlementAvailability` und `regionAvailability` aus.
- `aws bedrock list-foundation-models --by-output-modality TEXT --query 'modelSummaries[].[modelId,modelLifecycle.status]' --output text` zeigt die Liste mit dem Zustand je Modell.
- `aws bedrock list-inference-profiles --type-equals SYSTEM_DEFINED --query 'inferenceProfileSummaries[].inferenceProfileId' --output text` zeigt die Inferenzprofile.

Bei der Ausgabe die Kontonummer weglassen.

**Was das für den Plan heißt, ohne Wertung:** Drei der acht (kimi-k2.5, glm-5, gemma3-27b) stehen auf Legacy und enden zwischen dem 30.3. und dem 25.4.2027. Wer eine Serie nach diesen Daten plant, braucht Ersatz. Die neueren Kimi- und GLM-Modelle denken vor der Antwort, voreingestellt; bei Kimi K3 lässt sich das mit `none` abschalten. Das ändert, was „dasselbe Modell“ im Vergleich heißt.
