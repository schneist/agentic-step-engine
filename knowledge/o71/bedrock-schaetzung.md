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
Amazon Nova 2.0 Pro          1785     1554    41.32    114.78
Amazon Nova 2.0 Lite         1785     1554    10.28     28.65
Meta Llama 4 Maverick        1785     1554     4.04     10.52
DeepSeek v3.2                1785     1554     8.25     20.60
Qwen3 235B A22B              1785     1554     3.67      9.55
Mistral Large 3              1785     1554     6.68     16.70
OpenAI gpt-oss-120b          1785     1554     2.50      6.51
Google Gemma 4 31B           1785     1554     1.80      4.47
total (13 models)           23205    20202   222.59    481.82
hand check opus E1: 33.55
B: 38052 calls, 169.02 to 401.47 USD
C: 20202 calls, 102.28 to 222.28 USD
```

Varianten: A alle 13 Modelle mit E1 und E2; B ohne E1 für die drei Claude-Modelle (Tabelle 1 liegt für sie vor); C nur
E2 für alle 13.

**Vor einem Start nötig.** Der IAM-Nutzer `ducktest-ase` darf Bedrock nicht (geprüft am 16.12.:
`bedrock:ListFoundationModels` abgelehnt in eu-central-1 und us-east-1). Nötig: Rechte für `bedrock:InvokeModel` (und
Stapelverarbeitung, falls gewünscht), Freischaltung der Modelle im Konto, Wahl der Region (eu-central-1 hat womöglich
nicht alle Modelle). Ein Aufrufer für die Bedrock-API in auction (`agents/`), mit Kostenwächter und Probe je Arm und
Modell. Die Aufrufe zählen nicht auf das Limit des Kontos, auf dem die Sitzung läuft.
