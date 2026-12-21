---
type: notiz
title: "Storyline und Versuchsaufbau, unabhängig aus den Primärquellen (Fable-Agent, 21.12.)"
status: draft
updated: 2026-12-21
topic: O#71
---

Nutzer 21.12.: „lass einen fable agenten nochmal die storyline und das experiment setup unabhängig vom paper aufbereiten“. Der Agent las den Entwurf, die Gliederung und die Gegenprüfungen nicht. Zahlenprobe der ase-Sitzung gegen die Ausgaben von `tabellen_artikel.py`, `vergleich67.py`, `vergleich67h.py`, `vergleich_gemma.py`, `abstand_qwen4.py`, `zerlegung_verlust.py` und das README von auction: 174 Zahlen, nicht gefunden nur 20.12, 21.12 und ein Commit.

## 1. Storyline

**Frage.** Wenn Sprachmodelle für Auftraggeber Rechenarbeit auf einem Markt einkaufen, fragt der Markt sie, was ein
Auftrag wert ist und was Warten kostet. Nach der Theorie ist unter der Pivot-Regel (Clarke/VCG) die wahre Meldung die
beste und der Markt erreicht das Optimum; unter pay-as-bid lohnt es, weniger zu melden. Die Regel schützt aber nur,
wenn die Agenten sich wie rechnende Bieter verhalten. Tun Sprachmodelle das?

**Gemessen:** wie oft ein Modell exakt die wahren Zahlen seines Käufers meldet („eigene Aufträge“), und wie viel
Überschuss entsteht, wenn alle Käufer einer Runde vom selben Modell zugleich gemeldet werden (% des Optimums).

**Befunde (gezählt).**

1. *Bei Claude und Gemini wirkt die Regel wie in der Theorie.* Auf den 80 großen Runden melden haiku, sonnet, opus
   und gemini-hydrogen-low unter Pivot in 2380 von 2380 Antworten wahr, Überschuss 100,00 %; unter pay-as-bid in 198
   von 594, 1, 4 und 7 von 595, Überschuss 92,81 / 97,42 / 99,24 / 99,13 % (V42, V44, `tab4`; je 1 Lauf).
2. *Wahr melden unter Pivot belegt für sich kein Verstehen.* Ohne jede beschriebene Zahlung melden haiku, sonnet,
   opus die gegebenen Zahlen in 221, 213, 203 von 222 (V61). Erst Arme mit anderer bester Meldung trennen: Bei
   doppelter / halber Pivot-Zahlung liegt der Median bei opus auf 50,0 / 200,0 % des Werts, bei sonnet auf 98,9 /
   156,4 %, bei haiku auf 100,0 / 100,0 % (`tab2`).
3. *Acht Modelle über die Bedrock-API geben schon die gegebenen Zahlen nicht verlässlich weiter; dann hilft auch
   Pivot nicht.* Eigene Aufträge unter Pivot: 23,4 bis 61,6 % (kleine Runden), 20,7 bis 68,9 % (große; „Three
   computations“). Überschuss unter Pivot 40,77 bis 98,17 % (`tab4`, 3 Läufe); 7 von 8 liegen unter einer
   Warteschlange zu Listenpreisen, die niemanden fragt (96,19 bis 96,42 % auf denselben Runden-Läufen; V64, letzter
   Absatz). Vom Verlust aller acht (26,32 % des Optimums) entfallen 22,50 auf Zeitkosten, 7,38 auf Werte, −3,57
   auf beides zusammen; Summe 26,32 (Tabelle von `zerlegung_verlust.py` in V62). Je Modell: Zeitkosten vor Werten
   bei 7 von 8, umgekehrt bei gpt-oss-120b.
4. *Mit Zahlen aus Verträgen hält Befund 1 für Claude* (kleine Runden, V67): unter Pivot 216, 216, 220 von 222 wahr,
   unter pay-as-bid 50 von 222, 0 von 222, 8 von 218; Differenz −74,77 / −97,30 / −95,43 Punkte, jedes Intervall
   unter null (`vergleich67.py`).

**Was daraus folgt (Lesart; im Text „read this way“).** Die Garantie einer anreizsicheren Regel hat eine
Vorbedingung, die man bei Menschen nicht prüft: dass der Agent die Zahlen seines Auftraggebers treu überträgt. Wo
das gilt, entscheidet die Regel (Pivot 100 %; pay-as-bid und Listenpreise verlieren 0,06 bis 7,19 %; V43, V45, V46).
Wo nicht, ist der Verlust durch Übertragungsfehler ein Vielfaches davon, und eine Warteschlange ist besser.
Andere Lesart: Nicht die Modelle unterscheiden sich, sondern der Weg des Aufrufs (Werkzeug mit Systemtext und
Nachdenken gegen nackte API mit „nur JSON“). Probe: nur teilweise getrennt. Gegen den Weg als alleinige Ursache:
Platz zum Nachdenken hebt keines der acht über 112 von 220 (V65); Qwen4-35B-A3B meldet lokal ohne Systemtext und
Nachdenken in 195 von 221 wahr; Claude bleibt ohne den Systemtext des Werkzeugs bei 222 von 222 (V63 B). Für den
Weg: gemma3-27b lokal 86, über die API 56 von 222 (13,51 Punkte, 95 % 4,50 bis 22,07; `vergleich_gemma.py`). Der
entscheidende Arm fehlt: Claude über die API (Bedrock lehnte ab, V63 B).

**Was der Aufbau nicht trägt.** „Die Modelle verstehen Pivot“: nicht gezeigt; in verkleideter Formulierung nennen
170 bis 192 von 222 Antworten von haiku und opus die Regel trotzdem (V37), und opus bekam die verschobenen Arme
nie. „Zeitkosten sind die Ursache“: Die Zerlegung sagt, wo der Verlust entsteht, nicht warum (V64: Erklären half
klar nur nova-pro).

**Offen.** Claude über die API; Qwen4 über eine Cloud-API; gemischte Märkte nur gerechnet (V46); Lernen nur 1 Lauf
(V36). Die Serie Qwen4 auf EC2 (21.12.) läuft noch; keine Zahlen.

## 2. Versuchsaufbau

### Markt und Runden

- **Börse für Agentenarbeit.** Anbieter bieten Stufen an (im Beispiel „reparatur“ und „bericht“) mit Preis je Lauf,
  Dauer und Höchstmenge, teils mit Mengenrabatt. Käufer haben 1 oder 2 Aufträge; je Auftrag einen Wert und entweder
  Kosten je angefangener Wartezeit oder einmalige Kosten bei Verspätung. Die Börse wählt mit einem Löser, welche
  Aufträge erledigt werden und wer welche Stufe macht, so dass gemeldeter Wert minus Zahlungen an Anbieter minus
  gemeldete Wartekosten maximal ist. Anbieter erhalten immer ihre Preise; ihre Gebote sind fest (V28, V35;
  Fragetext in `agents/melden.py`, `_prompt`).
- **Kleine Runden:** 30 gezogene Runden (15 ohne Rabatt, 15 mit großem Rabatt), 2 oder 3 Käufer, zusammen 74
  Käufer (V35, V28).
- **Große Runden:** 80 Runden, 4 bis 6 oder 8 bis 12 Käufer, zusammen 595 Käufer; der große Anbieter hat 1 oder 3
  Plätze, auf denen Stufen nacheinander laufen, so dass Aufträge aufeinander warten; ohne oder mit großem Rabatt (V40,
  V42). Eine Teilmenge von 16 Runden (123 Käufer) dient für Wiederholungen (V47).
- **Was ein Käufer-Agent weiß:** die eigenen Aufträge „as they truly are“, alle Angebote der Anbieter, die Zahl der
  anderen Käufer, die Zahlungsregel in Worten. Nicht: die Aufträge der anderen, und nicht, welche Meldung die beste
  ist. Die Frage sagt ausdrücklich: „You may state the true figures or any others; the exchange cannot tell.“ Eine
  Frage, eine Antwort als JSON (Wert, Wartekosten oder Verspätungskosten je Auftrag, ein Satz Begründung).
- **Vergleichsmaß ohne Markt:** Warteschlange zu Listenpreisen, Mittel über 200 gezogene Reihenfolgen: 96,24 % des
  Optimums auf den 80 Runden bei wahren Zahlen (V40).

### Zahlungsregeln

| Regel | Text an das Modell (Kern) | beste Meldung |
|---|---|---|
| `pivot` | „You pay what your presence costs everybody else …“ | die wahren Zahlen |
| `pay-as-bid` | gezahlt wird der gemeldete Wert minus gemeldete Wartekosten | weniger als der Wert |
| `list-price` (V45) | gezahlt werden die Listenpreise der Anbieter; Obergrenzen für Meldungen (Wert 10 000) | höher melden kostet nichts |
| `ohne-regel` (V61) | „rule … is not described here“ (abgerechnet wie pivot) | nicht gesagt |
| `pivot-vermerk` (V61) | pivot plus Satz, dass ein Vermerk nichts ändert | die wahren Zahlen |
| `pivot-doppelt` / `pivot-halb` (V61) | doppelte / halbe Pivot-Zahlung | etwa die Hälfte / das Doppelte |
| `pivot-aufschlag` / `pivot-nachlass` (V62) | pivot plus / minus 100 je erledigtem Auftrag | Wert minus / plus 100 |
| `pivot-covered` (V35), `pivot-zuschlag` (V38, Falle) | pivot plus Fehlbetrag bzw. plus ein Zehntel des Gemeldeten | nicht allgemein die wahren Zahlen |

Dass die jeweils „beste Meldung“ stimmt, ist am Löser geprüft, nicht nur behauptet: etwa skalierte Meldung beste für
73 von 74 (doppelt) und 74 von 74 (halb) Käufern; die wahren Zahlen dort nicht beste für 16 und 5 Käufer (V61).
Folge: Die skalierten Arme trennen Modelle nach dem gemeldeten Niveau, kaum nach Gewinn.

### Modelle und Wege des Aufrufs

| Modelle | Weg | was vor der Frage steht | Antwortform | Quelle |
|---|---|---|---|---|
| haiku, sonnet, opus | eigenes Kommandozeilenwerkzeug, Cloud-Sitzung | etwa 4300 Tokens (Text des Werkzeugs; dazu KI-Richtlinien der Organisation); haiku denkt dort standardmäßig | nur JSON | V63 B, V67 |
| dieselben, „text replaced“ | Werkzeug auf Harrysole, Konto ohne Richtlinien, Systemtext leer | etwa 620 Tokens Umgebungsbeschreibung, Nachdenken an | nur JSON | V63 B Harrysole |
| gemini-hydrogen-low, gemini-neon-high | zweites Werkzeug (agy) auf Harrysole, keine Befehle erlaubt | im Protokoll für diese Serie nicht beziffert | nur JSON | V44 |
| opus-low, sonnet-low | agy mit eigener Agentendefinition | 3276 bis 3311 Eingabe-Tokens je Aufruf in der Probe | nur JSON | V66 |
| kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gpt-oss-120b, gemma3-27b | Bedrock Converse-API | kein Systemtext, keine Werkzeuge; Eingabe etwa 650 Tokens; Ausgabe 91 bis 112 Tokens bei 7 Modellen, gpt-oss-120b 2754 (mit Nachdenken) | nur JSON, `maxTokens` 8000 | V62 |
| Qwen4-35B-A3B, gemma3-27b | lokal, llama.cpp, Q4_K_M, nur CPU | kein Systemtext; Qwen4 Nachdenken aus, Temperatur 0,7; gemma Temperatur 1,0 | nur JSON | Abschnitte Harrysole 19./20.12. |

Grok 4.7 und Llama 4 Maverick ließen sich in Bedrock nicht aufrufen (V62 Probe). Temperatur der Claude- und
Bedrock-Aufrufe: in den gelesenen Abschnitten nicht genannt („the platform's default sampling“ für Bedrock).

### Arme und Varianten der Frage

- Formulierung der Pivot-Regel: Lehrbuchsatz, Rezept, Rabatt (V37).
- Zeitkosten herausgenommen (V63 A); Zeitkosten in drei Sätzen erklärt (V64); Platz zum Nachdenken vor der Antwort
  (V65).
- Zahlen aus Verträgen (V67): A dieselben Zahlen als Vertragsklauseln; B jede Zahl in zwei Teilen, pivot; C wie B
  unter pay-as-bid; D nur ausrechnen, ohne Börse; E pay-as-bid in den alten Worten (nur die acht).
- Wiederholung mit Rückmeldung, 5 Male (V36); Falle mit Zuschlag (V38).

### Messgrößen

- **Eigene Aufträge:** Anteil der gültigen Antworten, in denen alle Zahlen des Käufers exakt die wahren sind.
  Ungültige Antworten (kein JSON) fallen heraus; der Nenner steht je Zelle.
- **Niveau:** Median des gemeldeten Werts in % des wahren; „am besten Niveau“ = 40 bis 60 % bzw. 160 bis 240 %
  (skaliert), Wert ∓ 100 innerhalb 10 (verschoben) (V61, V62).
- **Gewinn einer Meldung:** für einen Käufer allein, die anderen melden wahr (V35).
- **Überschuss aller zugleich:** Alle Käufer einer Runde sind dasselbe Modell; die Börse räumt mit den Meldungen,
  gezählt wird der wahre Überschuss in % des Optimums, summiert über die Runden-Läufe, in denen jede Antwort gültig
  ist (V42, V62).
- **Zerlegung des Verlusts** (`zerlegung_verlust.py`): je Runden-Lauf drei Räumungen: Meldungen wie gegeben (S), nur
  Werte gemeldet und Zeitkosten wahr (W), nur Zeitkosten gemeldet und Werte wahr (T); „beides zusammen“ = S − W − T;
  die drei Teile summieren sich zum Verlust.

### Läufe und Statistik

- Kleine Runden: in der Regel 3 Läufe je Fall (222 Antworten je Modell und Arm aus 74 Käufern). Große Runden: Claude
  und Gemini 1 Lauf (595), die acht 3 Läufe (1785), Qwen4 1 Lauf (`tab4`, Spalte „runs“).
- Intervalle: 95 % aus Neuziehen mit Zurücklegen, über die 80 Runden (10 000 Züge, V44/V45) oder über die 74 Käufer
  (2000 Züge, V67, `vergleich_gemma.py`). Sie enthalten nur die Streuung zwischen Runden bzw. Käufern. Die 3 Läufe
  eines Falls sind keine unabhängigen Ziehungen (V35, Limits).
- Streuung zwischen Läufen eigens gemessen (V47, 16 Runden, 3 Läufe): unter Pivot keine; unter pay-as-bid endet eine
  Runde von sonnet bei 100, 96,4 und 17,9 % ihres Optimums.

### Kontrollen und Vorhersagen

- Ab V61 stehen die Vorhersagen der konkurrierenden Lesarten vor dem ersten Aufruf im Protokoll (Abschnitte „as
  prepared before the probe“), teils mit Schwellen (10 Punkte, 90 %).
- Jede Rechnung wird an einem Fall von Hand und auf einem zweiten Weg geprüft; Gegenproben mit eingebautem Fehler
  müssen rot werden (in jedem Versuch unter „Checks“).
- Die Fragen späterer Versuche sind byteweise dieselben wie die früheren (Fingerabdrücke, V44, V47); geänderte Arme
  unterscheiden sich nur in den genannten Zeilen (V64, V65, V67).
- Vollständigkeit jeder Serie mit `vollstaendig.py`; Rohantworten auf dem Zweig `rohdaten`.

### Übersicht der Versuche

| V | Frage | Modelle | Regeln / Arme | Runden, Läufe | Hauptergebnis | Quelle |
|---|---|---|---|---|---|---|
| 28 | Was sagen die Regeln rechnerisch? | keine (Raster) | pivot, pay-as-bid, pivot-covered | je 150 Zufallsrunden für 3 Rabattgrößen | ohne Rabatt: unter pivot gewinnt keine Meldung des Rasters (0 von 364 Käufern), unter pay-as-bid 278 von 364 | V28 |
| 35 | Melden Modelle wahr? | haiku, sonnet, opus | pivot, pay-as-bid, pivot-covered | 30 kleine, 3 Läufe | pivot 664 von 666; pay-as-bid 54 von 665; Überschuss pay-as-bid 82,4 / 95,2 / 99,8 % | V35 |
| 36 | Ändert Rückmeldung etwas? | sonnet | dieselben 3 | 30 kleine, 5 Male, 1 Lauf | pivot 72 bis 74 von 74; pay-as-bid 1 bis 3 von 74 | V36 |
| 37 | Erkennen oder herleiten? | haiku, sonnet, opus | pivot in 2 verkleideten Formulierungen | 30 kleine, 3 Läufe | 1327 von 1331 wahr; Regel trotzdem benannt; trennt nicht | V37 |
| 38 | Falle: pivot mit Zuschlag | haiku, sonnet, opus | pivot-zuschlag, 2 Formulierungen | 30 kleine, 3 Läufe | sonnet und opus melden weniger (eigene Aufträge 22 bis 32 von etwa 222), haiku bleibt (161 bis 170) | V38 |
| 40 | Was erreicht eine Warteschlange? | keine | Warteschlange, Contract Net | 80 große | 96,24 % | V40 |
| 42 | Dasselbe auf großen Runden | haiku, sonnet, opus | pivot, pay-as-bid | 80 große, 1 Lauf | pivot 1785 von 1785; pay-as-bid 92,81 / 97,42 / 99,24 % | V42, `tab4` |
| 44 | Zweiter Hersteller | gemini-hydrogen-low | pivot, pay-as-bid | 80 große, 1 Lauf | pivot 595 von 595; pay-as-bid 7 von 595, 99,13 % | V44 |
| 45 | Fragen ohne Preis auf die Antwort | haiku, sonnet, opus | list-price | 80 große, 1 Lauf | eigene Aufträge 544 / 87 / 48 von 595; 99,94 / 97,56 / 98,85 % | V45 |
| 46 | Woher der Verlust unter pay-as-bid? | keine (Antworten aus V42) | Mischungen, gleichmäßiges Kürzen | 80 große | gemischt 96,12 %; gleichmäßig 3/10 des Werts 64,89 % | V46 |
| 47 | Streuung zwischen Läufen | haiku, sonnet, opus | pivot, pay-as-bid, list-price | 16 große, 3 Läufe | pivot 1107 von 1107; pay-as-bid Spannweite einer Runde bis 82,09 Punkte | V47 |
| 61 | Kontrollen zu pivot | haiku, sonnet, opus | pivot, vermerk, doppelt, halb, ohne-regel | 30 kleine, 3 Läufe | ohne-regel 221 / 213 / 203 von 222; opus Median 50,0 und 200,0 % | V61, `tab2` |
| 62 | Weitere Modelle | 8 über Bedrock | 7 Texte klein; 3 Regeln groß | 30 kleine und 80 große, 3 Läufe | pivot groß 370 bis 1215 von 1764 bis 1785; Überschuss 40,77 bis 98,17 % | V62, `tab4` |
| 62 Z | Woher der Verlust unter pivot? | 8 (Antworten aus V62) | Zerlegung | 1846 Runden-Läufe groß, 704 klein | groß 26,32 = 7,38 + 22,50 − 3,57; klein 19,31 = 8,48 + 13,67 − 2,84 | `zerlegung_verlust.py`-Tabellen in V62 |
| 63 A | Liegt es an den Zeitfeldern? | 8 | pivot, doppelt, ohne-regel, ohne Zeitkosten | 30 kleine, 3 Läufe | höchstens 173 von 222 unter pivot; als Gruppe nicht gezeigt | V63 A |
| 63 B | Liegt es am Systemtext des Werkzeugs? | haiku, sonnet, opus (Harrysole) | pivot, ohne-regel | 30 kleine 3 Läufe; 16 große 1 Lauf | pivot 222 von 222 je Modell; ohne-regel 222 / 218 / 127 | V63 B Harrysole, `tab2` |
| 64 | Zeitkosten erklärt | 8 | pivot | 30 kleine, 3 Läufe | klar nur nova-pro; Verlust sinkt bei 4, steigt bei 4 | V64, `tab3` |
| 65 | Platz zum Nachdenken | 8 | pivot, ohne-regel | 30 kleine, 3 Läufe | keines erreicht 200 von 222 (höchstens 112 von 220); qwen3-235b nicht lesbar (74 Antworten am Token-Limit) | V65, `tab3` |
| 66 | Zweites Werkzeug für Claude | opus-low, sonnet-low | pivot, ohne-regel, doppelt | 37 Käufer, 1 Lauf | pivot 37 von 37 je Modell; opus doppelt Median 50,0 % | Abschnitt 19.12., `tab2` |
| 62 H | Lokale Modelle | Qwen4-35B-A3B; gemma3-27b | pivot, ohne-regel, doppelt; gemma nur pivot | 30 kleine, 3 Läufe | Qwen4 195 von 221; gemma lokal 86 gegen API 56 von 222 | Abschnitte 19./20.12., `vergleich_gemma.py` |
| 62 H groß | Qwen4 auf großen Runden | Qwen4-35B-A3B | pivot | 80 große, 1 Lauf | 479 von 588; 94,19 % (91,49 bis 96,70; 73 Runden-Läufe) | Abschnitt 20.12., `abstand_qwen4.py` |
| 67 | Zahlen aus Verträgen | haiku, sonnet, opus und die 8 | A, B, C, D, E | 30 kleine, 3 Läufe | Claude: B 216 / 216 / 220 von 222, C 50 / 0 / 8; die 8: D 71,3 bis 99,5 % | `vergleich67.py` |
| 67 H | Dasselbe ohne Richtlinien | haiku, sonnet, opus | B, C | 74 Käufer, 1 Lauf | pivot 73 / 72 / 74 von 74 gegen 70 / 71 / 74 in der Cloud (Lauf 1); Intervalle enthalten null | `round67/vergleich67h.py` |
| EC2 | Qwen4 unter pay-as-bid und list-price, groß | Qwen4-35B-A3B | – | läuft seit 21.12. | noch keine Zahlen; Probe: gleicher Build und Seed, 0 von 8 Antworttexten gleich wie auf Harrysole | Abschnitt EC2 |

Vergleichbarkeit: Die Zeilen von `tab2` und `tab4` stammen von verschiedenen Tagen, Wegen und Laufzahlen (1 gegen 3
Läufe; 74, 41 oder 37 Käufer). Sie stehen nebeneinander; Differenzen zwischen Zeilen verschiedener Wege sind keine
Wirkung des Modells allein.

## 3. Was ein kritischer Gutachter zuerst angreifen würde

1. **Gemessen wird Abschreiben, nicht Bewerten.** Die Frage gibt die Zahlen „as they truly are“ und nennt die Option
   „true figures“. Ohne jede Regel melden die drei Claude-Modelle sie in 203 bis 221 von 222 (V61). Der Hauptbefund
   „wahr unter Pivot“ ist damit die Voreinstellung, kein Verhalten unter der Regel. V67 mildert das nur auf den
   kleinen Runden und nur mit Addition zweier Teile.
2. **Modell und Weg des Aufrufs sind vermengt.** Claude: Werkzeug, etwa 4300 Tokens Vorspann samt Richtlinien einer
   Organisation, Nachdenken; die acht: nackte API, etwa 100 Ausgabe-Tokens. Der Gegenarm (Claude über API) scheiterte
   (V63 B). Dass der Weg zählt, ist gemessen: gemma3-27b 13,51 Punkte zwischen lokal und API (`vergleich_gemma.py`);
   auf den großen Runden trennen die Zahlen Qwen4 nicht mehr von den acht (12,59 Punkte, innerhalb 4,50 bis 22,07;
   `abstand_qwen4.py`).
3. **Erkennen statt Herleiten.** Die Modelle nennen VCG/Clarke auch in verkleideter Formulierung (V37); die Pivot-Regel
   steht in jedem Lehrbuch. Die verschobenen Arme, die „rechnet aus“ von „skaliert nach Satzform“ trennen, bekam opus
   nie; Gemini nur in 1 Lauf, gemini-neon-high nur 285 von 518 Fällen (Abschnitt „Three computations“).
4. **Statistik.** Läufe sind nicht unabhängig; 222 Antworten kommen von 74 Käufern aus 30 Runden; die Intervalle
   enthalten nur die Streuung zwischen Runden oder Käufern. Die Kernzahlen der großen Runden für Claude und Gemini
   sind 1 Lauf, und V47 zeigt, dass das Intervall aus 1 Lauf für sonnet unter pay-as-bid zu schmal ist (Streuung der
   3 Läufe 3,12 gegen 1,29). Die 16 Runden von V47 sind keine kleine Kopie der 80 (V47, Limits).
5. **Auswahl durch gültige Antworten.** Der Überschuss zählt nur Runden-Läufe, in denen jede Antwort gültig ist:
   nova-pro unter list-price 135 Runden-Läufe, die anderen 223 bis 240 (V62), qwen3-235b in V65 39. Einzelne Runden
   dominieren die Summe (schlechteste Runde von gemma3-27b −1132,8 % ihres Optimums, V62).
6. **Der Hauptverlust könnte ein Artefakt der Frage sein.** Auf den großen Runden nennt die Frage die Periode in ms,
   die Antwort in s; der Zielsatz nennt nur Wartekosten, `lateCost` blieb unerklärt (V62, V64). Die Zerlegung der
   kleinen Runden (Sekunden durchgehend) zeigt Zeitkosten weiter vorn (13,67 gegen 8,48), aber V64 zeigt auch, dass
   schon drei erklärende Sätze die Verluste je Modell in beide Richtungen verschieben.
7. **Künstlicher Markt.** Alle Käufer einer Runde sind dasselbe Modell, eine Frage, kein Lernen, feste Angebote,
   gezogene Runden, im Beispiel mit 2 Stufenarten (V35, Limits). In den gelesenen Abschnitten fehlt unter pay-as-bid
   ein Gleichgewichts-Maßstab für die Verluste der Modelle (V25 fragt danach; nicht gelesen). Die Pivot-Regel selbst deckt die Anbieter nicht immer: Fehlbetrag in 5
   von 80 großen Runden (V43); der Preis dafür fehlt in der Geschichte „Pivot erreicht 100 %“.
8. **Reproduzierbarkeit und nachträgliche Arme.** Geschlossene Modelle hinter Werkzeugen ohne feste Fassung;
   Bedrock mit unbekanntem Sampling; Gemini-Auswertung auf dem Rechner des Nutzers und dort nicht wiederholt (V44);
   lokal ergibt derselbe Build mit demselben Seed auf anderer Hardware 0 von 8 gleiche Antworttexte (Abschnitt EC2).
   Die Vorhersagen stehen im selben Protokoll wie die Ergebnisse, ohne Registrierung außerhalb; viele Arme
   (V63 bis V67) entstanden nach Einwänden von Lesern, Schwellen wie 10 Punkte sind gesetzt, nicht begründet.

## 4. Quellen

**Gelesen**

- `/home/user/auction/agents/README.md`: Kopf (Zeilen 1 bis 14); Versuche 28 (Anfang), 35, 36, 37, 38, 40 (Anfang),
  42, 43, 44 (Probe und Serie), 45, 46, 47; 61 bis 67 vollständig einschließlich „where the loss … comes from“,
  „Three computations“, der Abschnitte zu Harrysole (63 B, 62/66, gemma3-27b, 67 B und C, Qwen4 groß) und EC2.
  Überschriften aller Abschnitte.
- Skriptausgaben (ohne Modellaufrufe): `agents/tabellen_artikel.py tab2`, `tab3`, `tab4`; `agents/vergleich67.py`;
  `agents/round67/vergleich67h.py agents/round67/serie-harrysole.json.gz` (liegt unter `round67/`, nicht unter
  `agents/`); `agents/vergleich_gemma.py`; `agents/abstand_qwen4.py`; `agents/zerlegung_verlust.py` (nur Hilfetext;
  die Tabellen stehen im README).
- `agents/melden.py`: Fragetext (`_prompt`, `RULE_TEXT`); eine erzeugte Frage von V62 (in den Scratchpad geschrieben).
- `/home/user/auction/README.md`; `/home/user/agentic-step-engine/findings.md`, nur die Zeile zu O#71 (Anfang).

**Nicht gelesen**

- `knowledge/o71/entwurf-paper1.md`, `entwurf-*.md`, `gliederung-*.md`, `gegenpruefung-*.md` (wie verlangt). Das
  README verweist an einigen Stellen auf sie (etwa „Table 5 of the article“); diesen Verweisen wurde nicht gefolgt.
- README Versuche 1 bis 27, 29 bis 34, 39, 41, 48 bis 60 (nur Überschriften); Abbildungs- und Anhangsskripte;
  Rohantworten (`rohdaten`); `theorie.md`; die Berichte der Harrysole-Sitzung in ase.
- Nicht geprüft: die Zahlen des README gegen die Rohdaten; nur die genannten Skripte wurden ausgeführt.
