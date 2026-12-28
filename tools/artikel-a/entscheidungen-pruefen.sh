#!/usr/bin/env bash
# Abnahme der Datei mit den Entscheidungen zu Artikel A (Flow a0-freigabe; Plan, Abschnitt 4). Geschrieben von der
# Review-Sitzung; die Sitzung, die den Flow startet, ändert sie nicht.
#   tools/artikel-a/entscheidungen-pruefen.sh [datei [plan]]
# Ohne Argumente: knowledge/o71/artikel-a-entscheidungen.md gegen knowledge/o71/plan-folgeartikel.md.
# Jede Entscheidung des Plans („- **E<n>, …“ in Abschnitt 4) steht genau einmal da, als Zeile
#   E<n>: <Antwort im Wortlaut> | folgt dem Vorschlag: ja      (oder nein, oder unklar)
# Eine im Plan schon entschiedene („entschieden am“) steht als „E<n>: entschieden | folgt dem Vorschlag: ja“.
# Außer Leerzeilen steht nichts anderes in der Datei. Eine Antwort, die nur „ja“ sagt, folgt dem Vorschlag; eine mit „nein“
# oder „nicht“ folgt ihm nicht als „ja“ (dann nein oder unklar). Ob die Antwort der Wortlaut des Nutzers ist, kann das
# Skript nicht sehen: Das bestätigt der Nutzer im Flow mit der Frage danach.
# Exit 0: abgenommen. Exit 1: Mängel, je eine Zeile. Exit 2: falscher Aufruf, oder Datei oder Plan nicht lesbar.
set -euo pipefail
[ $# -le 2 ] || { echo "Aufruf: $0 [datei [plan]]" >&2; exit 2; }
exec python3 -c '
import re, sys
from pathlib import Path
datei, plan = Path(sys.argv[1]), Path(sys.argv[2])
try:
    teil = plan.read_text().split("## 4 Entscheidungen des Nutzers")[1].split("\n## ")[0]
    zeilen = [z.strip() for z in datei.read_text().split("\n") if z.strip()]
except (OSError, IndexError) as e:
    print(f"entscheidungen-pruefen: {datei} oder Abschnitt 4 von {plan} nicht lesbar ({type(e).__name__})", file=sys.stderr); sys.exit(2)
soll = {}
for z in teil.splitlines():
    m = re.match(r"- \*\*(E\d+)[,:]", z)
    if m: soll[m.group(1)] = "entschieden am" in z
if not soll:
    print(f"entscheidungen-pruefen: Abschnitt 4 von {plan} nennt keine Entscheidung", file=sys.stderr); sys.exit(2)
ZEILE = re.compile(r"^(E\d+): (.*\S) \| folgt dem Vorschlag: (ja|nein|unklar)$")
maengel, da = [], {}
for z in zeilen:
    m = ZEILE.match(z)
    if not m:
        maengel.append(f"Zeile ohne die Form „E<Nummer>: <Antwort> | folgt dem Vorschlag: ja, nein oder unklar“: {z[:80]}"); continue
    nr, antwort, folgt = m.groups()
    if nr not in soll:
        maengel.append(f"{nr} steht nicht in Abschnitt 4 des Plans"); continue
    if nr in da:
        maengel.append(f"{nr} steht mehr als einmal da"); continue
    da[nr] = (antwort, folgt)
    if soll[nr]:
        if (antwort, folgt) != ("entschieden", "ja"):
            maengel.append(f"{nr} ist im Plan schon entschieden; die Zeile heißt „{nr}: entschieden | folgt dem Vorschlag: ja“")
        continue
    if antwort == "entschieden":
        maengel.append(f"{nr} ist im Plan offen; „entschieden“ ist keine Antwort des Nutzers")
    kern = antwort.strip(" .!„“\"").lower()
    if kern == "ja" and folgt != "ja":
        maengel.append(f"{nr}: Die Antwort ist „ja“, also folgt sie dem Vorschlag: ja")
    if folgt == "ja" and re.search(r"\b(nein|nicht)\b", antwort, re.I):
        maengel.append(f"{nr}: Die Antwort enthält „nein“ oder „nicht“; sie folgt dem Vorschlag dann nicht als „ja“, sondern nein oder unklar")
for nr in soll:
    if nr not in da and not any(x.startswith(nr + " ") for x in maengel):
        maengel.append(f"{nr} fehlt")
for x in maengel: print("entscheidungen-pruefen: " + x)
if not maengel: print(f"entscheidungen-pruefen: {len(da)} Entscheidungen, jede einmal, 0 Mängel")
sys.exit(1 if maengel else 0)
' "${1:-knowledge/o71/artikel-a-entscheidungen.md}" "${2:-knowledge/o71/plan-folgeartikel.md}"
