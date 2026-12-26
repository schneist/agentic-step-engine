#!/usr/bin/env python3
"""Jede Zahl aus Zusammenfassung und Einleitung steht auch in den Ergebnissen (L#139).

    tools/anfang-zahlen.py <entwurf.md>

Anlass: 20.7 und 68.9 % standen in Zusammenfassung und Einleitung, aber nirgends in Abschnitt 6. Alle anderen Zahlenproben
vergleichen mit Daten oder einer früheren Fassung; gefunden haben es Leser ohne Vorwissen.
Geprüft werden Zahlen mit Nachkommastelle und ganze Zahlen vor „%“, von „## Abstract“ bis vor den zweiten nummerierten
Abschnitt („## 2 …“), ohne Literaturangaben in eckigen Klammern. Gesucht wird im Abschnitt, dessen Überschrift „Results“
heißt, Tabellen eingeschlossen. Ob die Stelle dort dasselbe sagt, prüft das Werkzeug nicht.
Exit 0: alle gefunden, oder der Entwurf hat keinen Abschnitt „Results“ (wird gesagt). Exit 1: nennt die fehlenden. Exit 2: Aufruf.
"""
import re
import sys
from pathlib import Path


def main(argv):
    if len(argv) != 1 or not Path(argv[0]).is_file():
        print(__doc__, file=sys.stderr)
        return 2
    text = Path(argv[0]).read_text()
    teile = {m[1].strip(): m[0] for m in re.finditer(r"(?ms)^## (.+?)$.*?(?=^## |\Z)", text)}
    ergebnis = [t for k, t in teile.items() if re.fullmatch(r"(?:\d+ )?Results.*", k)]
    if not ergebnis:
        print("anfang-zahlen: kein Abschnitt „Results“, nichts zu vergleichen")
        return 0
    kopf = "\n".join(t for k, t in teile.items() if k == "Abstract" or re.match(r"1 ", k))
    kopf = re.sub(r"\[[^\]]*\]", " ", kopf)
    zahlen = sorted(set(re.findall(r"(?<![\w.])\d+\.\d+(?!\d|\.\d)|(?<![\w.])\d+(?= ?%)", kopf)), key=float)
    fehlt = [z for z in zahlen if not re.search(r"(?<![\d.])" + re.escape(z) + r"(?!\d|\.\d)", "\n".join(ergebnis))]
    print(f"anfang-zahlen: {len(zahlen)} Zahlen in Zusammenfassung und Einleitung, {len(fehlt)} nicht in den Ergebnissen" + (": " + ", ".join(fehlt) if fehlt else ""))
    return 1 if fehlt else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
