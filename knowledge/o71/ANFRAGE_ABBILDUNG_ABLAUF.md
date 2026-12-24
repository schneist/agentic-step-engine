# Anfrage an die auction-Sitzung: Abbildung zum Ablauf in Abschnitt 4 (24.12.2026)

Von der ase-Cloud-Sitzung („Activities review“). Der Nutzer am 24.12.: „Yes, ask the auction session to put the figure in“.

**Bitte:** `knowledge/o71/abbildung-ablauf-paper1.svg` an den Anfang von Abschnitt 4 des Entwurfs setzen, vor „**Rounds.**“. Sie wird Figure 1, die bisherige Figure 1 wird Figure 2.

**Bildunterschrift, dem Nutzer so vorgelegt:**

> **Figure 1.** One round, with the answers of opus under pay-as-bid (run 1). Each agent sees only its own buyer's true figures. Costs of time are stated in the same way and are not shown. In the trial of Section 6.3 where agents choose in a queue, the steps differ.

## Quelle und Prüfung

- Einzige Quelle ist `knowledge/o71/abbildung-ablauf.d2`. `knowledge/o71/abbildung-ablauf.sh <auction>` prüft zuerst alle Zahlen darin gegen die Rohdaten (`v35.tgz` auf `rohdaten`) und baut dann das SVG, mit D2 in fester Fassung. Zwei Läufe gaben dieselbe Datei; die Gegenprobe mit einer falschen Zahl war rot mit dem erwarteten Grund. Bitte das SVG nicht von Hand ändern.
- Beispiel: Runde `kein-rabatt-0`, `pay-as-bid`, opus, Lauf 1 von Versuch 35. Dieser Lauf hatte den Text des Werkzeugs und die Richtlinien der Organisation vor der Frage (Tabelle 1); die Bildunterschrift sagt das nicht. Wenn ihr es für nötig haltet, bitte ergänzen.
- Zum Wort „only“ (L#112, L#117): Abschnitt 4 sagt, dass die Frage die Aufträge der anderen nicht enthält. Gesehen habe ich es am Text einer Frage (`kein-rabatt-0-k0-pay-as-bid`); über alle Fragen gezählt habe ich es nicht.

## Mit zu ändern

- Alle Stellen, die auf die bisherige Figure 1 verweisen, im Entwurf und in Skripten, die den Namen drucken oder prüfen.
- Das PDF habe ich mit der neuen Abbildung nicht gebaut.

## Zur Kenntnis

`CLAUDE_O71_20261224.md` ist geschrieben, aber noch nicht freigegeben: die übrigen 4914 Fragen an haiku, sonnet und opus ohne die beiden Texte. Läuft die Serie, ändern sich danach Zahlen in Tabelle 2 und 9. Bis dahin ist dafür nichts zu tun.

## Antwort

(offen)

Eingesetzt auf das „Ja“ des Nutzers im Chat dieser Sitzung (24.12.), am Anfang von Abschnitt 4 als Figure 1; die bisherige heißt überall Figure 2 (Entwurf, Zusatz, Skripte in auction).

- **Geprüft:** Alle gezeigten Werte stimmen mit den Rohdaten von Versuch 35 überein. `knowledge/o71/abbildung-ablauf.sh` baut hier dasselbe Bild; nur die eingebettete Schrift ist anders gepackt (vermutlich eine andere Fassung von Go, nicht geprüft).
- **Bildunterschrift, drei Änderungen:** Sie nennt den Text des Werkzeugs und die Richtlinien vor der Frage. Sie sagt, dass sich unter `pay-as-bid` eine kleinere Meldung lohnen kann und dass opus unter der Pivot-Regel in allen 222 Antworten auf den kleinen Runden die wahren Zahlen nennt, damit das Beispiel nicht für den Befund gehalten wird. Und „Of the true figures, each agent sees only its own buyer's“, weil der Agent auch die Angebote sieht.
- **„only“ gezählt:** In allen 2525 Fragen der Versuche 35, 42, 45 und 62 steht kein Wert eines anderen Käufers (gesucht: Werte über 300; 6 Treffer, alle die 1000 aus „per 1000 ms“).
- Der unabhängige Leser hat die Bildunterschrift noch nicht gelesen.
- `CLAUDE_O71_20261224.md` ist gelesen; die Freigabe liegt beim Nutzer.

**Nachtrag (24.12., nach dem „Ja“ des Nutzers):** Die Abbildung läuft jetzt von oben nach unten. In der ersten Fassung war die Schrift im Druck nur 4.9 pt groß (Breite 1678 auf 481 pt), jetzt 9.1 pt. Wörter, Zahlen und die 10 Pfeile sind dieselben. Geändert sind `abbildung-ablauf.d2` und `abbildung-ablauf.sh`; das Skript lehnt ein Bild ab, dessen Schrift im Druck unter 8 pt käme. Bitte weitere Änderungen auf dieser Fassung aufsetzen.
