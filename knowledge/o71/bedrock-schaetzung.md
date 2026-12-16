---
type: plan
title: "Kostenschätzung: weitere Versuche für Paper 1 mit Modellen in AWS Bedrock"
status: draft
updated: 2026-12-16
topic: O#71
---

# Kostenschätzung Bedrock (16. Dezember)

Nutzer: „i think now is the time to invst in more runs. estimate what it would cost to run the most suitable
experiments with models in aws bedrock“. Nur Schätzung, nichts gestartet.

**Warum Bedrock.** Es beantwortet drei offene Punkte der Gutachten: andere Anbieter in den Kontrollen und unter freien
Preisen (bisher ein Anbieter), Aufrufe über eine API mit fester Modellkennung und ohne fremden Systemtext (bisher über
das Kommandozeilenwerkzeug, Systemtext nicht unser), und die Trennprobe „durchrechnen gegen umskalieren“. Gemini (das
Modell des zweiten Anbieters) ist nicht in Bedrock; Gemma 4 ist ein offenes Modell desselben Anbieters.

**Versuche je Modell.**
- E1, Tabelle 1: drei Regeln (Pivot, pay-as-bid, freie Preise) auf den 80 großen Runden, ein Lauf: 1785 Aufrufe.
- E2, Kontrollen und Trennprobe auf den 30 kleinen Runden, drei Läufe: die fünf Arme von Versuch 61 und zwei neue,
  Pivot plus fester Betrag je erledigtem Auftrag (beste Meldung: Wert minus Betrag, eine Verschiebung statt einer
  Skalierung) und Pivot minus fester Betrag (Wert plus Betrag): 7 × 74 × 3 = 1554 Aufrufe. Die beste Meldung der neuen
  Arme ist eine Ableitung der Sitzung und wird vor jedem Aufruf am Löser geprüft.

**Annahmen.** Preise us-east-1, Standard, auf Abruf (AWS Price List, veröffentlicht 11. und 15.12.2026); die globalen
Preise liegen etwa 10 % darunter, Stapelverarbeitung bei vielen offenen Modellen 50 %. Eingabe 1000 Tokens je Aufruf
(die Fragen haben 2100 bis 2600 Zeichen, gemessen). Ausgabe für die Claude-Modelle aus den Läufen der Versuche 42, 45
und 61 (E1: Mittel der drei Regeln; E2 geschätzt), obere Schranke 1.5-fach; für die anderen 1000 bis 3000 Tokens je
Aufruf (denkende Modelle können darüber liegen). Die Probe vor einer Serie ersetzt diese Annahmen durch gemessene.

**Ergebnis** (`bedrock-schaetzung.py`, Gegenprobe von Hand: Opus E1 = 1785 × (1000 × 4.4 + 654.33 × 22) / 10⁶ = 33.55):

```
model                    E1 calls E2 calls  USD low  USD high
Claude Haiku 5.5             1785     1554     3.47      5.20
Claude Sonnet 5.5            1785     1554    33.42     50.12
Claude Opus 5.5              1785     1554    60.87     91.31
OpenAI GPT-6 Sol             1785     1554    44.07    117.53
OpenAI GPT-6 Luna            1785     1554     2.20      5.88
Amazon Nova Pro              1785     1554    13.36     34.73
Amazon Nova 2.0 Lite         1785     1554    10.28     28.65
Meta Llama 4 Maverick        1785     1554     4.04     10.52
DeepSeek v3.2                1785     1554     8.25     20.60
Qwen3 235B A22B              1785     1554     3.67      9.55
Mistral Large 3              1785     1554     6.68     16.70
OpenAI gpt-oss-120b          1785     1554     2.50      6.51
Google Gemma 3 27B           1785     1554     2.04      4.57
total (13 models)           23205    20202   194.86    401.87
hand check opus E1: 33.55
B: 38052 calls, 141.29 to 321.52 USD
C: 20202 calls, 89.38 to 185.07 USD
```

Varianten: A alle 13 Modelle mit E1 und E2; B ohne E1 für die drei Claude-Modelle (Tabelle 1 liegt für sie vor); C nur
E2 für alle 13.

**Vor einem Start nötig.** Der IAM-Nutzer `ducktest-ase` darf Bedrock nicht (geprüft am 16.12.:
`bedrock:ListFoundationModels` abgelehnt in eu-central-1 und us-east-1). Nötig: Rechte für `bedrock:InvokeModel` (und
Stapelverarbeitung, falls gewünscht), Freischaltung der Modelle im Konto, Wahl der Region (eu-central-1 hat womöglich
nicht alle Modelle). Ein Aufrufer für die Bedrock-API in auction (`agents/`), mit Kostenwächter und Probe je Arm und
Modell. Die Aufrufe zählen nicht auf das Limit des Kontos, auf dem die Sitzung läuft.

## Nachtrag: Rechte wirken, Modellkennungen (16.12.)

Nutzer hat S-bedrock ausgeführt („>>> BLOCK S-bedrock OK“). `tools/aws/bedrock-pruefen.sh us-east-1`: fünfmal ok
(Schlüssel gehört zu ducktest-ase; Rolle angenommen; 101 Modelle mit Textausgabe in us-east-1; Rolle darf S3 nicht
auflisten; ducktest-ase ohne Rolle kein Bedrock). Kennungen aus `bedrock list-foundation-models` (Rolle, ohne Kosten):

| Modell | Kennung | Aufruf |
|---|---|---|
| Claude Haiku / Sonnet / Opus 5.5 | `anthropic.claude-haiku-5-5`, `-sonnet-5-5`, `-opus-5-5` | Inferenzprofil `us.` oder `global.` |
| GPT-6 Sol / Luna | `openai.gpt-6-sol`, `openai.gpt-6-luna` | Inferenzprofil |
| Nova Pro / Nova 2 Lite | `amazon.nova-pro-v1:0`, `amazon.nova-2-lite-v1:0` | auf Abruf / Profil |
| Llama 4 Maverick | `meta.llama4-maverick-17b-instruct-v1:0` | Profil |
| DeepSeek V3.2 | `deepseek.v3.2` | auf Abruf |
| Qwen3 235B A22B 2507 | `qwen.qwen3-235b-a22b-2507-v1:0` | auf Abruf, nicht in us-east-1 (us-east-2, us-west-2, eu-central-1) |
| Mistral Large 3 | `mistral.mistral-large-3-675b-instruct` | auf Abruf |
| gpt-oss-120b | `openai.gpt-oss-120b-1:0` | auf Abruf |
| Gemma 3 27B | `google.gemma-3-27b-it` | auf Abruf |

Nova 2 Pro und Gemma 4 stehen in der Preisliste, aber in keiner geprüften Region (us-east-1, us-east-2, us-west-2,
eu-central-1) in der Modellliste; ersetzt durch Nova Pro und Gemma 3 27B, Schätzung oben neu gerechnet. In
eu-central-1 gibt es die drei Claude-Modelle, GPT-6 Sol und Luna und Qwen3 235B; die übrigen dort nicht geprüft.
