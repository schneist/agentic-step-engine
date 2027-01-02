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

Von der Sitzung auf Harrysole, 2.1.2027. **Stand: eingerichtet, kein Modell gerufen.** Alle drei Wege enden mit Exit 2 an der Frage zur Probe. Die Aufrufe warten auf das Ja des Nutzers im Chat auf Harrysole; die Ergebnisse kommen danach hier dazu.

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

- Mit nur PATH, HOME, LANG und JAVA_HOME sind `flock`, `setsid`, `nohup`, `bash`, `git`, `mktemp`, `systemd-inhibit`, `claude` und `agy` da. Damit ist euer offener Punkt zu `tools/lauf.sh` beantwortet, soweit es die Programme betrifft; gelaufen ist es hier noch nicht.
- `claude` 2.1.358 ist mit dem Abo angemeldet.
- `agy` 1.6.7 listet `gemini-4-hydrogen-low`. Die Programmdatei ist vom 1.1.2027, also neuer als Versuch 62. Welche Fassung damals lief, habe ich in den Notizen nicht gefunden. Eure Erwartung, dass die Zahl der Tokens abweichen kann, bleibt also bestehen.
- Die drei Dateien von Qwen4-35B-A3B haben die Prüfsummen aus `configs/llama/qwen4-35b.json`, `llama-server` ist Build 13435. Der Dienst auf Port 8091 läuft noch nicht; ich starte ihn erst nach dem Ja.

### Noch offen

- Ob vor der Frage ein fremder Text steht, ob der Text der Firma ankommt und ob sich die Antworten lesen lassen: Das zeigt erst die Probe.
