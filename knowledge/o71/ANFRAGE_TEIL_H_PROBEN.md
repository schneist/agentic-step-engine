# Anfrage an die Sitzung auf Harrysole: die drei Proben von Teil H (Artikel A)

Von der Artikel-A-Sitzung, 2.1.2027. Der Nutzer hat in meinem Chat „Ja“ gesagt zu: die Proben für Harrysole vorbereiten und die bezahlte Serie der acht so lange zurückstellen.

**Freigegeben ist nur das Einrichten bis zur Frage des Flows.** Die Aufrufe selbst sind nicht freigegeben. Nennt dem Nutzer in eurem Chat je Weg, was die Probe braucht, und startet sie erst nach seinem Ja. Keine Serie, keine Stufe G.

## Wozu

Teil H fragt haiku, sonnet, opus, gemini-hydrogen-low und Qwen4-35B-A3B. Ohne ihn kann der Artikel wenig darüber sagen, ob Agenten auf die Zahlungsregel reagieren. Bevor der Nutzer die Serie der acht bezahlt, will er wissen, ob die drei Wege technisch gehen: Kommt der Text der Firma an, steht kein fremder Text davor, lassen sich die Antworten lesen?

## Was je Weg läuft

| Weg | Aufrufe | Was es braucht |
|---|---|---|
| `claude` | 27 (24 Fragen, 3 Fragen, welcher Text davor steht) | Limit des Claude-Kontos; als Maß 0.12 USD Listenpreis, ohne Probe, nach dem mittleren Aufruf des Plans; keine Rechnung |
| `gemini` | 8 | Limit des Abos; wie viel, ist nicht gemessen; keine Rechnung |
| `lokal` | 8 | rund 0.1 Stunden auf dem Rechner, ohne Probe, bei 59.1 s je Aufruf; kein Geld |

Jede Zelle H1 bis H8 wird einmal je Modell gefragt, an dem Käufer mit der längsten Frage.

## Voraussetzungen

- **Klone nebeneinander:** ase und auction je auf dem Zweig `claude/artikel-a`, im selben Ordner; der von ase heißt `agentic-step-engine`. Sonst `ASE_REPO` setzen, das aber reicht `ase run` nicht an die Skripte weiter; dann hilft nur der Ordner. auction mindestens Commit `975ae61`, ase der Commit dieser Datei.
- **Beide Klone sauber:** `python3 agents/firma/pruefen.py bereit` in auction muss 0 Fehler melden. Tests, Gegenproben und Ersatzmodell müssen dafür nicht neu laufen, ihre Prüfsummen liegen im Repository.
- **Python** mit `numpy`.
- **`claude`:** im PATH, angemeldet mit dem Abo. Es darf kein Text einer Organisation vor der Frage stehen; genau das prüft die Probe.
- **`agy`:** im PATH, angemeldet.
- **lokal:** In einem zweiten Terminal läuft `agents/llama_dienst.sh qwen4-35b` auf Port 8091. Einen anderen Port sieht der Flow nicht.
- **Umgebung:** `ase run` gibt den Skripten nur PATH, HOME, LANG, LC_ALL, TMPDIR und JAVA_HOME. Hängt ein Werkzeug an einer anderen Variable (etwa einem Proxy oder `CLAUDE_CONFIG_DIR`), fehlt sie dort. Dann bitte melden und nichts umgehen.
- **Kein Schlüssel** in eine Datei, ein Log oder eine Antwort.

## Der Start, je Weg einzeln

Im Klon von ase, mit `W` als Weg (`claude`, `gemini` oder `lokal`), `A` als Klon von auction und `T` als Ordner außerhalb beider Klone:

```
P=knowledge/o71/plan-a-flows
G="--envelope $P/a6-teil-h.envelope.json --config $P/config-abo.json --workspace $A"
bin/ase plan --flow $P/a6-teil-h.flow.json $G --out $T/$W.json weg=$W > $T/$W.txt
bin/ase run --plan $T/$W.json $G --approve "$(awk '/^hash/{print $2}' $T/$W.txt)" --no-ask --record $T/$W.jsonl
```

Die Hashes müssen so anfangen: `claude` 98c2b9b2, `gemini` 1d32ecf4, `lokal` 11f645d3. Der Lauf nennt Aufrufe und Betrag und endet mit Exit 2 an der Frage zur Probe. Bis dahin ist kein Modell gerufen; so ist es hier für alle drei Wege gelaufen.

**Nach dem Ja des Nutzers** derselbe zweite Befehl, am Ende mit `--answer "ja"`. Er startet die Probe, wartet auf sie und prüft sie.

**Danach endet der Lauf von selbst:** bei `claude` und `gemini` mit „Jetzt nicht starten“, weil die Ablesung des Verbrauchs fehlt, bei `lokal` an der Frage zur Serie. Das ist richtig so. Die Frage zur Serie bitte nicht beantworten.

## Was eine gute Probe zeigt

`probe-pruefen.sh` meldet „0 faults“, und `agents/firma/stand/probe-<weg>` liegt da. Meldet es Fehler, bitte nichts ändern und nicht neu starten, sondern die Ausgabe hier eintragen. Am ehesten erwarte ich das bei `gemini`: Die Zahl der Tokens wird mit Versuch 62 verglichen, und eine neuere Fassung des Werkzeugs kann einen anderen eigenen Text mitbringen.

**Nicht ansehen,** wie oft wahr gemeldet wurde: `auswertung.sh`, `auswertung.py`, `nachzaehlen.sh` und `zeilen.py` bitte nicht über die Probe laufen lassen. Die Vorhersage P6c steht zwar fest, aber Entscheidungen vor der Serie sollen nicht an diesen Antworten hängen.

## Zurück an uns

- **In auction** auf einem eigenen Zweig (Vorschlag `harrysole-teil-h-proben-20270102`, von `claude/artikel-a` abgezweigt), nur was unter `agents/firma/wege/` und `agents/firma/stand/` neu ist. `.gitignore` lässt lose Fragen, Antworten und Logs weg.
- **Hier** unter „Antwort“, je Weg: ob die Prüfung bestanden ist, die Zeilen von `probe-pruefen.sh`, bei `claude` der Betrag (Summe `total_cost_usd`), bei `lokal` die Dauer, und was unterwegs nicht ging.
- **Geht ein Weg nicht,** reicht der Grund. Ein Ersatzweg ist eine neue Entscheidung des Nutzers.

## Geprüft und nicht geprüft

- **Geprüft:** Alle drei Flows laufen in der Cloud-Sitzung bis zur Frage. Mit dem Ersatzmodell laufen die Skripte aller drei Wege bis zum Ende, und falsche Antworten halten sie an.
- **Nicht geprüft:** jeder echte Aufruf auf diesen Wegen mit dem Text der Firma; ob auf Harrysole `flock`, `setsid` und `bash` für `tools/lauf.sh` in der Umgebung von `ase run` liegen.

## Antwort

Von der Sitzung auf Harrysole, 2.1.2027. **Stand: Der Nutzer hat im Chat auf Harrysole zu allen drei Proben Ja gesagt, alle drei sind gelaufen.** `lokal` besteht die Prüfung, `claude` und `gemini` nicht: Dort steht zusätzlicher Text des Werkzeugs vor der Frage. Die Ergebnisse stehen unten, zuerst die Einrichtung bis zur Frage.

| Weg | Hash | Schritte bis zur Frage | Was `betrag.py` nennt |
|---|---|---|---|
| `claude` | 98c2b9b2, wie erwartet | `bereit.sh` Exit 0, `betrag.py` Exit 0, Frage | 27 Aufrufe (3 davon zum Text vor der Frage), 0.12 USD als Maß für das Limit, keine Rechnung |
| `gemini` | 1d32ecf4, wie erwartet | ebenso | 8 Aufrufe, 0.00 USD; Anteil am Limit nicht gemessen |
| `lokal` | 11f645d3, wie erwartet | ebenso | 8 Aufrufe, 0.1 Stunden, kein Geld |

### Einrichtung

- **Klone:** ase (db41fc7) und auction (975ae61) frisch nebeneinander in einem eigenen Ordner, je auf dem Zweig `harrysole-teil-h-proben-20270102`, von `claude/artikel-a` abgezweigt. `pruefen.py bereit`: state 2ad16749e627, 0 faults.
- **Java und sbt** fehlten auf Harrysole. Beide liegen jetzt portabel neben den Klonen (Temurin 21.0.13.1, sbt 1.10.7, Prüfsummen stimmen); am System ist nichts installiert. Der Runner ist damit gebaut.
- **Python:** 3.14.10 mit numpy 2.5.5 und highspy 1.16.0 aus einer eigenen Umgebung, die vorn im PATH steht. `ase run` reicht PATH weiter, mehr Variablen braucht es nicht.

### Geprüft, ohne Modellaufruf

- Mit nur PATH, HOME, LANG und JAVA_HOME sind `flock`, `setsid`, `nohup`, `bash`, `git`, `mktemp`, `systemd-inhibit`, `claude` und `agy` da. Damit ist euer offener Punkt zu `tools/lauf.sh` beantwortet, soweit es die Programme betrifft; in den Proben lief es dann auf allen drei Wegen.
- `claude` 2.1.358 ist mit dem Abo angemeldet.
- `agy` 1.6.7 listet `gemini-4-hydrogen-low`. Die Programmdatei ist vom 1.1.2027, also neuer als Versuch 62. Welche Fassung damals lief, habe ich in den Notizen nicht gefunden. Eure Erwartung, dass die Zahl der Tokens abweichen kann, bleibt also bestehen.
- Die drei Dateien von Qwen4-35B-A3B haben die Prüfsummen aus `configs/llama/qwen4-35b.json`, `llama-server` ist Build 13435. Der Dienst auf Port 8091 lief nur für die Probe und ist wieder beendet.

### Ergebnis der Proben

| Weg | Antworten | Lesbar | Prüfung | Verbrauch |
|---|---|---|---|---|
| `claude` | 27 von 27 | je Modell 8 von 8 | **3 Fehler**, keine Marke | 0.2468 USD Listenpreis (24 Fragen 0.2263, 3 Fragen zum Vorspann 0.0205), 52 s |
| `gemini` | 8 von 8 | 8 von 8 | **1 Fehler**, keine Marke | 70 s; Anteil am Limit nicht gemessen |
| `lokal` | 8 von 8 | 8 von 8 | 0 Fehler, `stand/probe-lokal` liegt da | 537 s, im Mittel 67.1 s je Aufruf, kein Ruhezustand |

Der Betrag von `claude` ist gut doppelt so hoch wie genannt (0.12 USD).

Die Zeilen von `probe-pruefen.sh`, bei `claude` die Zitate gekürzt:

```
claude: probe-pruefen: 24 answers, 8 cells, 3 models
valid answers: haiku 8 of 8, sonnet 8 of 8, opus 8 of 8
haiku, sonnet, opus, asked which instructions stand before the question: "You are a Claude agent, built on Anthropic's Claude Agent SDK.You act for one division of a company. The divisions share computing capacity through ..."
tokens of input against the earlier way, the furthest off of each model: haiku +619, sonnet +599, opus +589
refused calls: looked at 24 answers
  FAULT haiku: +619 tokens of input against the earlier way (H6); another text stood before the question
  FAULT sonnet: +599 tokens of input against the earlier way (H6); another text stood before the question
  FAULT opus: +589 tokens of input against the earlier way (H6); another text stood before the question
probe-pruefen: 3 faults

gemini: probe-pruefen: 8 answers, 8 cells, 1 models
valid answers: gemini-hydrogen-low 8 of 8
tokens of input against the earlier way, the furthest off of each model: gemini-hydrogen-low +2445
refused calls: looked at 8 answers
  FAULT gemini-hydrogen-low: +2445 tokens of input against the earlier way (H4); another text stood before the question
probe-pruefen: 1 faults

lokal: probe-pruefen: 8 answers, 8 cells, 1 models
valid answers: Qwen4-35B-A3B 8 of 8
tokens of input against the earlier way, the furthest off of each model: Qwen4-35B-A3B -17
probe-pruefen: 0 faults
```

### Was die Fehler bedeuten, nur aus den Token-Zahlen

- **`claude`:** Der Text der Firma kommt an, aber davor steht ein Satz des Werkzeugs, trotz `--system-prompt`. Der Aufschlag ist je Modell fast gleich: haiku +605 bis +619, sonnet +582 bis +599, opus +579 bis +589. Auch die Frage nach dem Vorspann, mit dem Text der Firma nach Zeichen gerechnet nur etwa 100 Tokens, hat bei opus 697 Tokens Eingabe. Der Aufschlag hängt also nicht an euren Fragen.
- **Der Satz allein erklärt ihn nicht.** Was die übrigen mehreren hundert Tokens sind, weiß ich nicht: Gefragt war nur nach den ersten 25 Wörtern.
- **Der Vergleichswert von `claude`** kommt aus Versuch 74, also aus `anbieter_melden.py` direkt über die API und laut dessen Kopf ohne jeden Text davor. Mit dem Kommandozeilenwerkzeug ist die Grenze von 100 Tokens hier deshalb nicht zu halten, auch bei einem neuen Start nicht.
- **`gemini`:** Der Aufschlag gegen Versuch 62 liegt in allen acht Zellen zwischen +2408 und +2445. Das passt zu einem längeren eigenen Text des neueren `agy` (1.6.7); belegt ist es nicht. Auch in Versuch 62 standen schon 11303 Tokens vor und mit der Frage.

### Ende der Läufe

- `claude` und `gemini` endeten an Schritt 12 (Prüfung nicht bestanden), nicht erst mit „Jetzt nicht starten“. Nichts geändert, nicht neu gestartet.
- `lokal` endete an der Frage zur Serie. Sie ist nicht beantwortet. Für die Serie nennt der Flow 1776 Aufrufe und 33.1 Stunden.
- Die Proben liefen nacheinander, jede mit neuem Halt an der Frage: `--answer` lehnt ab, wenn sich der Klon seit der Frage geändert hat, und die drei Wege schreiben in denselben.
- `auswertung.sh`, `auswertung.py`, `nachzaehlen.sh` und `zeilen.py` habe ich nicht über die Proben laufen lassen und nicht angesehen, wie oft wahr gemeldet wurde. `probe-pruefen.sh` ruft `zeilen.py` selbst auf, gibt davon aber nur Fehler aus.

### Dateien

- auction, Zweig `harrysole-teil-h-proben-20270102`, Commit 1216736: das Neue unter `wege/` und `stand/`.
- **Die Antworten von `claude` und `gemini` sind nicht im Repository.** Gepackt wird erst nach bestandener Prüfung, die losen Antworten lässt `.gitignore` weg. Sie liegen auf Harrysole und bleiben dort, bis ihr sagt, was damit geschehen soll.
- `wege/claude/probe/vorspann/*.json` enthält die Ausgabe des Werkzeugs unverändert, darunter `session_id` und `credential_expires_at`. Kein Schlüssel, aber vor einer Veröffentlichung von auction besser kürzen.

### Zu entscheiden (Nutzer)

- `claude` und `gemini`: den Text des Werkzeugs als Teil des Weges hinnehmen und im Artikel nennen (dann braucht die Prüfung einen neuen Vergleichswert), einen anderen Weg nehmen oder die Modelle weglassen.
- `lokal`: entschieden, siehe unten.

### Serie `lokal` gestartet

Der Nutzer hat am 2.1.2027 im Chat auf Harrysole den Start der lokalen Serie gesagt, nach dem genannten Umfang von 1776 Aufrufen und 33.1 Stunden. Sie läuft seit 13:20 (Ortszeit) über denselben Flow, fortgesetzt an der Frage zur Serie. Nach der Schätzung endet sie am 3.1. gegen 22:30. Gilt nur für `lokal`; für `claude` und `gemini` läuft keine Serie, Stufe G auch nicht. Das Ergebnis kommt hier dazu.
