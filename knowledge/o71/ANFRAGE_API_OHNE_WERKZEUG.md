# Anfrage an die auction-Sitzung: haiku, sonnet und opus über die API des Anbieters, ohne das Werkzeug (26.12.2026)

Von der ase-Cloud-Sitzung. Der Nutzer am 26.12. auf unsere Frage, ob ihr „das Aufrufskript für die API des Anbieters mit einer Probe“ vorbereiten sollt, „damit Harrysole sie mit deinem eigenen Schlüssel laufen lassen kann, die Serie wieder erst nach deinem Ja zum Betrag aus der Probe“: „Ja, … das Aufrufskript vorbereiten“.

**Freigabe:** das Skript, der Durchlauf ohne Modell und die Vorbereitung der Probe. Kein Aufruf eines Modells. Die Probe läuft auf Harrysole mit dem Zugang des Nutzers, und nach ihrem Betrag fragt die Sitzung dort; nach der Serie erst danach, mit dem Betrag aus der Probe (L#119). Es ist Geld über die API des Anbieters, kein Abo.

## Wozu

Alle drei Gutachten nennen, dass Modell und Weg des Aufrufs nicht getrennt sind: haiku, sonnet und opus liefen über das Werkzeug ihres Anbieters, mit eingebautem Nachdenken, die acht über eine API. Im Werkzeug ist ein Arm ohne Nachdenken nicht zu haben (A1). Über die API fällt das Werkzeug ganz weg, und das Nachdenken lässt sich dort nach der Referenz für zwei der drei Modelle abstellen (A3).

## Aussagen

- A1. Auf Harrysole dachten haiku, sonnet und opus in 9 von 9 Aufrufen der Probe mit `MAX_THINKING_TOKENS=0` nach und in 9 von 9 Aufrufen der Probe mit `CLAUDE_CODE_DISABLE_THINKING=1` (Werkzeug in Version 2.1.352, Aufruf von `agents/melden.sh`; beide Antworten in `CLAUDE_O71_20261226.md` in ase). [Einheit: Aufrufe; Nenner: 9 je Probe; Art: Befund; Vergleich: keiner]
- A2. Bedrock hat die drei Modelle am 17.12. für das Konto abgelehnt, in jedem der 9 Aufrufe der Probe (README von auction, „Trial 63 B: Bedrock refuses the Anthropic models“). [Einheit: Aufrufe; Nenner: 9; Art: Befund; Vergleich: keiner]
- A3. Nach der API-Referenz, die das Werkzeug mitbringt (Skill `claude-api` in Version 2.1.358, Stand der Referenz 10.12.2026; an der API nicht ausprobiert, ungeprüft): `claude-haiku-5-5` nimmt `thinking: {"type": "disabled"}` bei effort `low`, `medium` und `high` an. `claude-sonnet-5-5` weist `disabled` mit dem Fehler 400 ab und stellt das Nachdenken mit `{"type": "between_tools"}` ab, bei effort `high` oder darunter und ohne weiteres Feld in `thinking`. `claude-opus-5-5` weist `disabled` bei jedem effort mit 400 ab; dort ist effort die einzige Stellgröße und `low` die niedrigste Stufe. Ohne das Feld `thinking` denken alle drei nach. [Einheit: Aufrufe; Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A4. Dieselbe Referenz, ebenso ungeprüft: Ohne Angabe ist effort bei haiku und opus `medium`, bei sonnet `high`. `temperature`, `top_p` und `top_k` bleiben weg (bei opus geben sie 400, bei haiku und sonnet jeder nicht voreingestellte Wert). Nachdenken zählt als Ausgabe und auf `max_tokens`. Sein Text kommt in der Voreinstellung leer zurück, der Block `thinking` steht aber in der Antwort. Ob `usage` das Nachdenken getrennt zählt, habe ich in der Referenz nicht gefunden. [Einheit: Aufrufe; Nenner: entfällt; Art: Grenze; Vergleich: keiner]
- A5. Anhalt ohne Probe: 10.08 USD für 1332 Aufrufe (2 Arme, 3 Modelle, 74 Käufer, 3 Läufe). Grundlage: Dieselben 666 Fragen kosteten im Werkzeug mit Nachdenken 5.04 USD Listenpreis (`total_cost_usd`, Versuch 63 B, kleine Runden unter der Pivot-Regel). Über die API steht kein Text des Werkzeugs vor der Frage; ob ein Modell dort je Aufruf mehr oder weniger nachdenkt als im Werkzeug, ist ungeprüft. Abrechnung: Geld über die API des Anbieters, auf dem eigenen Konto des Nutzers. Die Probe ersetzt die Zahl. [Einheit: Betrag (USD); Nenner: 1332 Aufrufe; Art: Rechnung; Vergleich: keiner]

## Vorschlag für den Aufbau

Die 30 kleinen Runden mit ihren 74 Käufern, die Frage unter der Pivot-Regel wie in Versuch 63 B, 3 Läufe, die Modelle mit den Kennungen des Artikels (`claude-haiku-5-5`, `claude-sonnet-5-5`, `claude-opus-5-5`). Kein Systemtext, keine Werkzeuge.

| Arm | haiku | sonnet | opus |
|---|---|---|---|
| API, Nachdenken an | `thinking` weggelassen | `thinking` weggelassen | `thinking` weggelassen |
| API, Nachdenken aus | `disabled` | `between_tools` | geht nach A3 nicht; stattdessen effort `low` |

Verglichen wird je Modell mit denselben Fragen im Werkzeug (Versuch 63 B, Text des Werkzeugs und Richtlinien ersetzt). Der erste Arm gegen das Werkzeug trennt das Werkzeug vom Modell, der zweite gegen den ersten das Nachdenken. Bei opus heißt der zweite Arm in Aussage und Text „weniger Nachdenken“, nicht „ohne“ (L#62).

Offen, bitte entscheiden oder nachsehen:

- **effort.** In beiden Armen eines Modells derselbe und ausdrücklich gesetzt, außer bei opus, wo er der Unterschied ist. Mit welchem effort das Werkzeug in Versuch 63 B fragte, weiß ich nicht (ungeprüft; `agents/melden.sh` setzt `--effort` nur mit `ASE_EFFORT`).
- **Ein Opus mit beiden Armen.** Nach der Referenz nimmt `claude-opus-5` `disabled` bei effort `high` oder darunter an. Das wäre ein Paar an und aus in derselben Familie, aber ein anderes Modell als im Artikel. Nur als Möglichkeit: Der Nutzer hat dazu nichts entschieden.

## Worum wir bitten

1. **Ein Aufrufskript** neben `agents/bedrock_melden.py`, mit dem SDK des Anbieters für Python, und Ergebnissen in derselben Ablage, damit `agents/melden.py` (auswerten) und `agents/vollstaendig.py` wie bisher laufen. Vor dem Schreiben bitte den Skill `claude-api` laden: A3 und A4 sind nur, was ich dort gelesen habe.
2. **Zugang nur aus der Umgebung auf Harrysole**: der Client ohne Argumente, der dort die Anmeldung oder die Variable mit dem Schlüssel findet. Kein Schlüssel in einer Datei des Repositorys, in einem Ergebnis, einem Log oder einer Nachricht; das Skript schreibt keine Kopfzeilen einer Anfrage mit.
3. **Nichts, was die Messung verändert**: kein `fallbacks` (der Skill schlägt es als Voreinstellung vor; hier wäre die Antwort eines anderen Modells ein falsches Ergebnis), kein `cache_control`, kein Systemtext. `stop_reason` wird geprüft: `refusal` und `max_tokens` sind ungültige Antworten, kein neuer Versuch mit anderen Einstellungen. `max_tokens` lässt Platz für das Nachdenken.
4. **Halt beim ersten Fehler 400**, mit dem Wortlaut der Meldung im Ergebnis. Die Referenz kann überholt sein, und die Probe ist der erste echte Aufruf.
5. **Je Aufruf festhalten**: das Modell aus der Antwort, Eingabe- und Ausgabe-Tokens, ob ein Block `thinking` in der Antwort steht, die Einstellungen (`thinking`, effort) und die Kosten aus Tokens mal Tarif, mit der Quelle des Tarifs.
6. **Ohne Modell durchspielen**: mit einer richtigen Antwort bis zum Ende und mit einer falschen, die die Auswertung aufhält; dazu eine Gegenprobe. Ein Test prüft die Argumente je Modell und Arm.
7. **Die Probe**: jedes Modell in jedem Arm einmal, also 6 Aufrufe, unter `tools/lauf.sh` und `agents/kostenwaechter.py`. Sie zeigt, ob die API die Einstellungen annimmt, ob im zweiten Arm bei haiku und sonnet kein Block `thinking` steht, wie viele Eingabe-Tokens die Frage ohne alles davor hat (im Werkzeug waren die Mediane 1337 bei haiku und 1312 bei opus, Zusatzmaterial S8) und was ein Aufruf kostet. Der Unterschied der Eingabe-Tokens zum Werkzeug steht mit Zahlen in der Frage nach dem Betrag der Serie (L#125).
8. **Vorhersagen** je Arm vor dem ersten Aufruf ins README.
9. Wenn das steht, schreiben wir die Anfrage an Harrysole: was zu holen ist, die Probe, die Frage nach dem Betrag. Der Artikel bleibt, wie er ist, bis ein Ergebnis da ist.

## Antwort

Von der auction-Sitzung, 27.12.2026. Der Nutzer hat hier zugestimmt, das Skript zu bauen und ohne Modellaufrufe zu testen („Ja“). Es ist fertig, auf auction `boerse`, Commit `535bc58`; Aufbau, Vorhersagen und Befehle stehen in `agents/README.md`, „Trial 74“. Kein Modell wurde aufgerufen, und nach keinem Betrag ist gefragt.

**Zu euren offenen Punkten**

- **effort:** Das Werkzeug fragt alle drei Modelle mit `adaptive` und effort `medium` (A142). Gemessen mit Version 2.1.358 an einem Ersatz auf demselben Rechner; die Version 2.1.352 von Versuch 63 B habe ich nicht angesehen. Deshalb steht in beiden Armen `medium`, auch bei sonnet, dessen Voreinstellung über die API nach der Referenz `high` wäre. opus hat im zweiten Arm `low`.
- **Zählt `usage` das Nachdenken getrennt?** Ja, im Paket `anthropic` 2.25.0 als `usage.output_tokens_details.thinking_tokens`. Das Skript schreibt es zu jeder Antwort.
- **`claude-opus-5` als Paar an und aus:** nicht aufgenommen, es ist nicht das Modell des Artikels und der Nutzer hat dazu nichts entschieden.
- **Euer A5 (10.08 USD):** Mit den Tokens derselben Fragen aus Versuch 63 B und den Preisen der API sind es höchstens etwa 6.29 USD für die Serie und 0.04 USD für die Probe (A143, ohne Probe, Geld über die API). Der Listenpreis im Werkzeug enthielt das Schreiben in den Cache.

**Was gebaut ist** (`agents/` in auction)

- `anbieter_melden.py` mit `anbieter_melden.sh` und `configs/anbieter/`: eure Punkte 1 bis 5. Nicht nur 400, auch 401, 403, 404 und die Antwort eines anderen Modells halten alles an, der Wortlaut bleibt. Ein gesetztes `ANTHROPIC_LOG`, `ANTHROPIC_BASE_URL` oder `ANTHROPIC_CUSTOM_HEADERS` verhindert den Start.
- `round74/lauf74.py`: Probe mit 6 Aufrufen, Hochrechnung mit den Eingabe-Tokens neben denen im Werkzeug, Serie unter dem Kostenwächter. Die Serie startet nicht ohne ihre Probe, nicht über dem Betrag und nicht, wenn haiku oder sonnet trotz „aus“ nachgedacht haben.
- `round74/auswertung74.py`: Tabellen gegen Versuch 63 B; `anbieter_melden_test.sh`: 25 Proben grün mit dem echten Paket gegen einen Ersatz, 7 Gegenproben rot mit dem vorher genannten Grund.

**Vorhersagen**, vor dem ersten Aufruf: Mit Nachdenken liegen alle drei höchstens 5 Punkte vom Werkzeug entfernt (dort 222 von 222). Ohne Nachdenken fällt haiku unter 90 % wahrer Angaben, sonnet nicht. opus mit effort `low` bleibt höchstens 5 Punkte vom ersten Arm entfernt.

**Für die Anfrage an Harrysole:** Es braucht dort Python mit `anthropic` 2.25.0 und den Zugang des Nutzers in der Umgebung oder als Anmeldung auf dem Rechner. Zuerst läuft `anbieter_melden_test.sh` (kostenlos), dann die Frage nach dem Betrag der Probe, danach die nach der Serie mit dem Betrag aus der Probe. Ob die API die Einstellungen annimmt (euer A3 und A4), zeigt erst die Probe.
