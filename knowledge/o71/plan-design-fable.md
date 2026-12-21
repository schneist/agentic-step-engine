---
type: plan
title: "Plan: Modell und Weg des Aufrufs trennen (Fable-Agent, 21.12.)"
status: vorschlag
updated: 2026-12-21
topic: O#71
---

Nutzer 21.12.: „frag ihn nach einem Plan, die Hauptschwäche mit neuem Design zu beheben“. Vom Fable-Agenten der unabhängigen Fassung ([storyline-unabhaengig-fable.md](storyline-unabhaengig-fable.md)), ohne Modellaufruf. Zahlenprobe der ase-Sitzung: Zahlen, die nicht in README oder Skriptausgaben stehen, sind Hochrechnungen des Agenten (teils als „gerechnet“ markiert, die Kostenzahlen 64,86 bis 72,62 und 19,22 USD nicht); vor einer Serie werden sie aus einer Probe neu gerechnet (L#20). Nicht freigegeben.

# Plan: Modell und Weg des Aufrufs trennen (Vorschlag „V68“)

Stand 21.12.2026. Nur aus `/home/user/auction/agents/README.md` („V<n>“), `agents/configs/bedrock/*.json` (Preise)
und `agents/llama_melden.py`; nichts geändert, kein Aufruf. „gerechnet“ = mit python aus den genannten Zahlen.
Kosten sind Schätzungen mit genannten Annahmen, keine Messung; vor einer Serie ersetzt die Probe sie (L#20).

## 1. Faktoren

| Faktor | bisher Claude | bisher die acht | kreuzbar? |
|---|---|---|---|
| M Modell | haiku, sonnet, opus | 8 über Bedrock | – |
| S Text vor der Frage | Werkzeugtext, etwa 4300 Tokens; mit `--system-prompt` bleiben etwa 2000 (V63 B) | keiner | acht und lokal: frei setzbar. Claude: nur nach unten bis etwa 2000 |
| G Richtlinien der Organisation | immer da (Cloud-Konto) | nie | bei Claude ohne anderes Konto nicht entfernbar; Schranke aus V67 H (jedes Intervall enthält null, 1 Lauf) |
| T Nachdenken | eingebaut (V65, Vorbereitung) | 7 von 8 ohne; gpt-oss-120b mit (V62 Probe) | Claude: `--effort` (V66); ob ganz abschaltbar: offen. Bedrock: Denkparameter je Modell stehen nicht im README: offen. Für alle gleich möglich: geschriebenes Nachdenken mit `ANSWER:` (V65). Lokal Qwen4: an/aus (bisher aus) |
| F Antwortform | nur JSON | nur JSON | frei (V65) |
| H Hülle / Hardware / Quantisierung / Sampling | Werkzeug | Bedrock, Standard-Sampling unbekannt | nur lokal kontrolliert (EC2); gemma3-27b auf zwei Wegen (13,51 Punkte, V62 Harrysole) |

Folge: Ein voll gekreuztes Design gibt es nur für offene Modelle. Für Claude geht ohne neuen Zugang nur
Annäherung von beiden Seiten; die eine Zelle, die sauber trennt, ist Claude über eine nackte API.

## 2. Design

Kleine Runden (74 Käufer), Texte `pivot` und `ohne-regel` (148 Fälle), 3 Läufe; alle Zellen am selben Tag,
Reihenfolge gemischt, Modell- und Werkzeugfassung notiert. Systemtext S+ = ein eigener, neutraler Agententext ohne
Modellnamen (der Werkzeugtext beginnt „You are a Claude agent …“ und taugt nicht für fremde Modelle), sha256
festgehalten; dieselbe Datei für Bedrock (`system`), llama.cpp und Claude (`--system-prompt`).

| Zelle | S | T / F | acht (Bedrock) | Qwen4, gemma3 (EC2) | Claude (CLI) | Claude (API, falls Zugang) |
|---|---|---|---|---|---|---|
| a0 | – | – / JSON | neu, als Anker zum Tag (V62) | neu | nicht erreichbar | **Z1** |
| a1 | S+ | – / JSON | neu | neu | c4: S+, `--effort low`, JSON (**Z2**) | neu |
| a2 | – | geschrieben / ANSWER | V65 wiederholen | neu (Qwen4 auch eingebaut) | nicht erreichbar | neu |
| a3 | S+ | geschrieben / ANSWER | **Z3** | neu | c3: S+, Standard-Nachdenken, ANSWER | neu |
| c1 | Werkzeugtext | eingebaut / JSON | – | – | 1 Lauf als Anker zum Tag (V61) | – |

Große Runden: die 16 Runden aus V47 (123 Käufer), nur `pivot`, Zellen a0, a1 und a3 (acht; Qwen4 a0 und a3) sowie c4 und c1
(Claude); die acht 3 Läufe, Claude 1 Lauf, bei Budget 3.

Reihenfolge bei knappem Budget:

1. **Z1, Claude nackt über API** (Anthropic direkt; braucht Zugang und Entscheidung des Nutzers). Entscheidet am
   meisten für am wenigsten Geld.
2. **Z2 und Z3 ohne neuen Zugang:** Claude so nackt wie möglich (c4), die acht so „werkzeugartig“ wie möglich (a3).
3. **Qwen4 auf EC2, 2×2 (S × T)** und gemma3-27b a0/a1: Größe der Wirkung von S und T bei festem Modell und fester
   Hardware; gemma3 a1 auch über Bedrock (Hülle bei gleichem Text).
4. Große Stichprobe; dann a1, a2 für die acht (trennen S von T).

Nicht im Plan: Gemini (agy läuft nicht verlässlich); Richtlinien wörtlich an fremde Modelle senden (interner Text;
wenn gewünscht, Entscheidung des Nutzers, sonst bleibt G als benannte Restgröße).

## 3. Vorhersagen (vor dem ersten Aufruf festzuschreiben)

Maß: Anteil eigener Aufträge unter `pivot` an den gültigen Antworten; Schwellen wie V65 (90 %) und V67 (10 Punkte).

- **Lesart „Weg“:** Claude fällt in Z1 (oder c4) unter 90 %; mindestens 5 der 8 steigen von a0 nach a3 um mehr als
  20 Punkte, mindestens 1 erreicht 90 %. Qwen4: S oder T verschiebt um mehr als 10 Punkte.
- **Lesart „Modell“:** Claude bleibt in jeder Zelle bei mindestens 90 %; keines der 8 erreicht in irgendeiner Zelle
  90 %; die Rangfolge der 8 bleibt über die Zellen (Spearman gegen a0 mindestens 0,8; in „Three computations“ 0,95
  zwischen kleinen und großen Runden).
- **Gemischt:** je Modell gelesen, mit Zählung „k von 8“ (L#66).
- Markt: Überschuss aller zugleich auf den 16 großen Runden gegen die Warteschlange (V40) je Zelle; „Weg“ sagt:
  die acht kommen in a3 über die Warteschlange, „Modell“: nicht.
- Was ein Ergebnis nicht zeigt: Ohne Z1 bleibt bei „Claude ≥ 90 % in c4“ offen, ob G oder die restlichen etwa 2000
  Tokens tragen. Geschriebenes und eingebautes Nachdenken sind nicht dasselbe (V65, letzter Punkt); T ist nur bei
  Qwen4 sauber gekreuzt. `ohne-regel` läuft mit, weil wahr melden unter `pivot` allein nichts trennt (V61).

## 4. Statistik

- **Einheit der Wiederholung:** die Runde (30), darin Käufer (74), darin Läufe. Läufe sind wiederholte Messungen,
  keine Fälle (V35, Limits). Intervalle: 95 % aus Neuziehen ganzer Runden mit allen Käufern und Läufen (2000 Züge);
  Zellvergleiche gepaart über dieselben Käufer.
- **Läufe:** 3, und die Streuung zwischen Läufen neben der zwischen Runden berichtet (wie V47).
- **Mindestgröße:** Mit 74 Käufern hatten gepaarte Differenzen Halbbreiten von etwa 8,79 (gemma lokal gegen API) bis
  10,66 Punkte (kimi, V67 A gegen gegeben; beide gerechnet): 20 Punkte sind erkennbar, 10 nicht. Für die
  Hauptzellen (Z1 bis Z3, a0) deshalb 30 weitere kleine Runden mit demselben Generator und vorher festgelegtem Seed
  (rund 148 Käufer; Halbbreite dann etwa 7,54, gerechnet als 10,66 durch Wurzel 2, eine Näherung).
- **Primär:** je Modell genau 2 Kontraste (a3 gegen a0; Claude Z1 oder c4 gegen c1). Alles andere heißt explorativ.
- **Ungültige Antworten** sind ein eigenes Ergebnis je Zelle; der Überschuss zusätzlich mit allen Runden-Läufen,
  ungültige Meldung als „Auftrag nicht gestellt“, damit die Auswahl (V65: qwen3-235b 39 Runden-Läufe) sichtbar wird.
- Vor jeder Zelle misst eine Probe die Tokens vor der Frage (L#82), mit einem Fall, der in der Serie fehlt (L#65).

## 5. Kosten und Dauer (gerechnet; Annahmen in Klammern)

| Teil | Aufrufe | USD | Grundlage |
|---|---|---|---|
| Z1 Claude über API, klein, 3 Läufe | 1332 | etwa 6,39 | V63 B: 8,16 USD für 1701 Aufrufe über Bedrock geschätzt; direkter Preis ungeprüft |
| Z2 Claude c4, klein, 3 Läufe | 1332 | 13,40 bis 19,22 | 0,01006 (V61) bis 0,01443 (V67-Probe) je Aufruf; Listenpreis, zählt auf das 5-Stunden-Limit |
| Anker c1, 1 Lauf | 444 | 4,47 bis 6,41 | wie oben |
| Claude groß, c4 und c1, 1 Lauf | 738 | 10,98 | V42: 53,12 USD für 3570 Aufrufe |
| acht, a0 bis a3, klein, 3 Läufe | 14 208 | etwa 22,02 | Preise der Configs; Eingabe 650 bzw. 4950 Tokens (S+ so lang wie der Werkzeugtext: obere Annahme), Ausgabe 100 bzw. Median aus V65 |
| acht groß, a0, a1, a3 (3 Läufe) | 8856 | etwa 13,99 | Eingabe 1000 Tokens angenommen, nicht gemessen |
| Qwen4 EC2, 2 Zellen ohne Nachdenken | 888 | unter 1 | 42,8 s je Aufruf, 2 Server, 0,1566 USD je Stunde: 5,3 h; mit Nachdenken unbekannt, erst am Teilstück messen (L#45). gemma3 brauchte auf Harrysole 276,5 s je Aufruf |

Ohne neuen Zugang (Z2, Anker, Claude groß, die acht klein und groß): 64,86 bis 72,62 USD, also über dem bisherigen
Rahmen von rund 40 USD; mit nur Z2, Anker und Z3 samt a0 für die acht darunter (aus der Probe neu zu rechnen). Mit
API-Zugang kann Z1 die Zellen Z2 und Anker teils ersetzen.  Dauer: Bedrock-Serien liefen in Minuten bis etwa 3 Stunden (V62, V65: 10 330 s);
Claude-Serien bis etwa 70 Minuten je Teil (V61: 4098 s).

## 6. Vorregistrierung

- Eine Datei `agents/round68/vorab.md` in auction (Zweig `boerse`): Zellen, Modelle, Fälle, Seeds, Läufe, Abbruch-
  und Ausschlussregeln, die 2 primären Kontraste, Schwellen, die Vorhersagen aus Abschnitt 3, und sha256 der
  Fragen (sortiert, wie in V67 H), des Systemtexts S+ und des Auswerteskripts.
- Das Auswerteskript steht vorher im Repository und läuft an erfundenen Antworten, mit Gegenprobe (L#10).
- Commit und Push vor dem ersten Aufruf, auch vor der Probe; ein Tag `vorab-v68` auf diesem Commit. Jede
  Ergebnisdatei und der README-Abschnitt nennen den Commit; die Serie startet nur, wenn `HEAD` ihn enthält.
- Abweichungen danach stehen in einem eigenen Abschnitt „Abweichungen“ mit Datum, nie durch Ändern von `vorab.md`.
- Zeitstempel außerhalb des eigenen Repositorys (etwa OSF oder AsPredicted): Entscheidung des Nutzers; ohne ihn
  bleibt der Einwand „selbes Protokoll“ bestehen, der Push-Zeitpunkt auf GitHub ist die schwächere Form.
