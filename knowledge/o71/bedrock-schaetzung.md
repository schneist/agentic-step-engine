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

cheapest tier per model:
Claude Haiku 5.5         global           3.15      4.73
Claude Sonnet 5.5        global          30.38     45.57
Claude Opus 5.5          global          55.34     83.01
OpenAI GPT-6 Sol         global          40.07    106.85
OpenAI GPT-6 Luna        global           2.00      5.34
Amazon Nova Pro          flex             6.68     17.36
Amazon Nova 2.0 Lite     flex global      4.67     13.02
Meta Llama 4 Maverick    standard         4.04     10.52
DeepSeek v3.2            flex             4.12     10.30
Qwen3 235B A22B          flex             1.84      4.77
Mistral Large 3          flex             3.34      8.35
OpenAI gpt-oss-120b      flex             1.25      3.26
Google Gemma 3 27B       flex             1.04      2.30
package A: 157.92 to 315.38 USD
package B: 109.22 to 242.33 USD
package C: 72.31 to 145.00 USD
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

## Nachtrag: günstigster Weg je Modell (16.12.)

Nutzer: „do a check if we are selecting most cost effective way to use these models (batch eg)“. Preise je Stufe aus der
AWS Price List (Standard, Batch, Flex, Priority; regional und global); Parameter der API aus der aws-CLI der Sitzung
(botocore 1.43.62: `Converse` hat `serviceTier` mit `priority`, `default`, `flex`, `reserved`; `bedrock` hat
`CreateModelInvocationJob`).

- **Claude 5.5 und GPT-6 Sol/Luna:** kein Batch- und kein Flex-Preis in der Preisliste; das globale Inferenzprofil
  (`global.`) kostet 10 % weniger als das regionale (Opus 4.0/20.0 statt 4.4/22.0 USD je Million). Diese fünf machen den
  größten Teil der Kosten aus.
- **Offene Modelle:** Flex und Batch je halber Preis (etwa DeepSeek V3.2 0.31/0.925 statt 0.62/1.85). Flex ist ein Feld
  im Aufruf; Batch braucht einen S3-Eimer, eine Dienstrolle mit PassRole und Aufträge, die bis zu 24 Stunden laufen. Bei
  gleichem Preis also Flex. Llama 4 Maverick hat Batch, aber kein Flex; Batch spart dort 2 bis 5 USD, den Aufwand nicht
  wert.
- **Zwischenspeicher für Eingaben:** lohnt nicht; die Fragen haben etwa 700 Tokens und unterscheiden sich ab der zweiten
  Zeile (die Aufträge des Käufers stehen vor der Regel), und die Eingabe ist bei den teuren Modellen der kleinere Teil.
- **Nicht gespart:** Ausgabelänge und Denkaufwand bleiben bei der Vorgabe der Anbieter; sie zu kürzen änderte, was
  gemessen wird. `maxTokens` wird als Schutz gegen ausufernde Antworten gesetzt (8000; haiku hatte unter pay-as-bid
  ein 90. Perzentil von 5945) und berichtet.
- **Global heißt:** Anfragen können in jeder Region der Welt bearbeitet werden. Die Runden sind gezogene Zahlen ohne
  Personenbezug; wer die Daten in der EU halten will, nimmt `eu-central-1` mit regionalen Preisen und weniger Modellen.

Ergebnis mit der günstigsten Stufe (oben, „cheapest tier“): A 157.92 bis 315.38, B 109.22 bis 242.33, C 72.31 bis 145.00
USD, gegen 194.86 bis 401.87, 141.29 bis 321.52 und 89.38 bis 185.07 mit Standardpreisen. Ob Flex für jedes Modell
angenommen wird und ob die Rolle es darf, zeigt erst die Probe.

## Nachtrag: nur, was es anderswo nicht gibt (16.12.)

Nutzer: „i do not see the big advantage of running them again in bedrock instead of here. also on harrysole we have
the possibility to run gemini models in a subscription. so in bedrock i would expect to run the models that add value
and are not available elsewhere“. Damit drei Wege:

| Weg | Modelle | Kosten |
|---|---|---|
| hier, Kommandozeilenwerkzeug | Claude Haiku, Sonnet, Opus 5.5 | im Abonnement; zählt auf das 5-Stunden-Limit (`tools/limit-fenster.py`) |
| Harrysole, Abonnement | Gemini über `agy` (Versuch 44); OpenAI über `codex` vorbereitet, ungeprüft (`OPENAI_O71_20261210.md` ohne Antwort) | im Abonnement |
| Bedrock | nur Anbieter, die es auf beiden anderen Wegen nicht gibt | unten |

Bedrock-Auswahl (eine Familie je Anbieter; offene Gewichte, wo es sie gibt, weil die Gutachten offene Modelle
nannten; ein starkes und ein kleines Ende): xAI Grok 4.7, Moonshot Kimi K2.5, Z.AI GLM 5, DeepSeek V3.2, Qwen3 235B,
Amazon Nova Pro, Mistral Large 3, Meta Llama 4 Maverick, OpenAI gpt-oss-120b, Google Gemma 3 27B. GPT-6 Sol und Luna
nur, wenn der Weg über Codex auf Harrysole nicht geht. `bedrock-nur.py`, günstigste gelistete Stufe:

```
xAI Grok 4.7             standard  closed    29.38    73.46
Moonshot Kimi K2.5       standard  open      12.02    32.05
Z.AI GLM 5               standard  open      14.02    35.39
DeepSeek V3.2            flex      open       4.12    10.30
Qwen3 235B A22B 2507     flex      open       1.84     4.77
Amazon Nova Pro          flex      closed     6.68    17.36
Mistral Large 3          flex      open       3.34     8.35
Meta Llama 4 Maverick    standard  open       4.04    10.52
OpenAI gpt-oss-120b      flex      open       1.25     3.26
Google Gemma 3 27B       flex      open       1.04     2.30
10 models, E1+E2: 33390 calls, 77.73 to 197.77 USD; E2 only: 15540 calls, 36.18 to 92.04 USD
```
