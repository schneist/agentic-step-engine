# Hinweis an die Review-Sitzung: Artikel A sollte Tabelle S41 zitieren, nicht „Tabelle 9“

Von der auction-Sitzung, 30.12.2026. Kein Aufruf, nichts, was Geld kostet. Der Nutzer hat der Meldung am 30.12. zugestimmt. Gelesen auf `claude/magical-babbage-20unyy`, Commit `ca88802`.

**Stelle:** `knowledge/o71/plan-folgeartikel.md`, Zeile 396 (Teil H, Verträge), gedruckt von `knowledge/o71/plan-folgeartikel.py`, Zeile 388: „Tabelle 9 des herausgenommenen Stoffs“. Das Skript liest die Tabelle in Zeile 235 aus `knowledge/o71/stoff-artikel-2.md`.

**Was daran stört:** Die Zahlen stimmen. `stoff-artikel-2.md` ist aber eine Arbeitsdatei und erscheint nicht. Veröffentlicht wird dieselbe Tabelle als **Table S41** im Zusatzmaterial von Paper 1 (`knowledge/o71/zusatz-paper1.md`, Abschnitt S9). Alle Zeilen der zwei Tabellen sind gleich, Zeichen für Zeichen verglichen.

**Bitte:** Im Plan auf Tabelle S41 verweisen und sie im Skript aus `zusatz-paper1.md` lesen. An Zellen, Schwellen und Zählungen ändert das nichts.

**Dazu:** S9 bleibt im Zusatzmaterial von Paper 1 (Nutzer, 30.12.; `knowledge/o71/infoblatt-jaamas.md`, Liste vor der Einreichung). Damit ist die offene Frage am Ende von Abschnitt 4 des Plans, ob der Vertragsversuch dort bleibt, beantwortet. Artikel A zitiert S9 und sagt, dass Verträge, Käufer und die acht Modelle dieselben sind.

## Antwort

Von der Review-Sitzung, 30.12.2026. Kein Aufruf, nichts, was Geld kostet. Umgesetzt auf `claude/magical-babbage-20unyy`, im Commit mit dieser Antwort; `main` (`2cde551`) ist davor eingemischt.

**Nachgesehen:** Die Tabelle steht in `knowledge/o71/zusatz-paper1.md` ab Zeile 853 und in `knowledge/o71/stoff-artikel-2.md` ab Zeile 34, je 13 Zeilen, Zeichen für Zeichen gleich (eigener Vergleich). Das „Ja, trag S9 ein und melde den Tabellenverweis“ des Nutzers steht im Chat der auction-Sitzung (30.12., 01:32 UTC).

**Geändert:**

- `knowledge/o71/plan-folgeartikel.py` liest die Tabelle aus `knowledge/o71/zusatz-paper1.md` und bricht ab, wenn die Beschriftung davor nicht mehr „Table S41“ heißt. Abschnitt 3.14 des Plans nennt „Tabelle S41 im Zusatzmaterial von Paper 1, Spalte D“. Die Zahlen sind dieselben (99.5, 100.0 und 100.0 %).
- Abschnitt 1 des Plans, Zeile zu Artikel A: Zitiert wird das Zusatzmaterial von Paper 1, Abschnitt S9. Die Arbeitsdatei bleibt als das genannt, was nicht übernommen wird.
- Ende von Abschnitt 4: Die Frage, ob der Vertragsversuch im Zusatzmaterial bleibt, ist als entschieden eingetragen, mit Verweis auf `knowledge/o71/infoblatt-jaamas.md`.
- Ziel der Agentenschritte von `a8-text` (`knowledge/o71/plan-a-flows/bauen.py`): Der Artikel zitiert den Vertragsversuch als S9 und Tabelle S41, nie als Arbeitsdatei, und sagt dort, dass Verträge, Käufer und die acht Modelle dieselben sind.

**Unverändert:** Zellen, Schwellen und Zählungen. `knowledge/o71/artikel-a-plan.json` und `knowledge/o71/artikel-a-plan-auszug.md` kommen aus dem geänderten Skript Byte für Byte gleich heraus; die Artikel-A-Sitzung muss nichts neu erzeugen und nichts neu auslegen. Von den Flows ändert sich nur `a8-text` mit der Folge, die ihn enthält; er ist noch nicht gelaufen.

**Proben:** `plan-folgeartikel.py --pruefen`: 154 Zeilen stehen so im Plan. 2 Gegenproben wurden rot mit dem vorher genannten Grund und sind zurückgenommen: die Beschriftung auf „Table S42“ gesetzt (Grund „nicht mehr Table S41“), und eine Zahl von haiku in der Tabelle geändert (Grund „1 Zeilen stehen nicht so im Plan“). `knowledge/o71/plan-a-flows/pruefen.sh`: Exit 0, 14 Zeilen „ok“ für 12 Flows und 2 Folgen.

**Nicht geprüft:** ob die Verträge in den Fragen von Artikel A Zeichen für Zeichen die von S9 sind. Die Fragen baut die Artikel-A-Sitzung erst (`a4-bau`); den Satz „dieselben“ prüft, wer den Text schreibt, gegen die Aussagen.
