#!/usr/bin/env python3
"""Hat jeder Satz des Plans von Artikel A, der dem Artikel oder dem Zusatzmaterial etwas zusagt, eine Stelle, an der es steht? (L#157)

    tools/artikel-a/zusagen-pruefen.py [--plan <datei>] [--liste <datei>] [<klon von auction>]

Sucht in den Abschnitten 3.2 bis 3.14 von knowledge/o71/plan-folgeartikel.md jeden Satz mit einer Wendung aus WENDUNG („steht im
Zusatzmaterial“, „der Artikel nennt“, „daneben“, „gekennzeichnet“, …) und dazu jeden Punkt von 3.4 (die Maße). Jeder braucht genau eine Zeile in knowledge/o71/artikel-a-zusagen.md:
| <Anfang des Satzes> | <Stelle> |. Eine Stelle ist „Tabelle „<Anfang des Titels>“ …“ (der Bau druckt sie), „Text: <wo im Artikel>“ (a8-text)
oder „nicht: <Grund>“ (der Satz sagt nichts zu). Mit einem Klon von auction steht jeder Titel in agents/firma/tabellen.py.
Nicht geprüft: ob eine Zusage ohne eine dieser Wendungen im Plan steht, und ob die Tabelle zeigt, was der Satz verlangt.
Exit 0: jeder Satz hat seine Stelle. Exit 1: jeder Mangel in einer Zeile. Exit 2: Aufruf.
"""
import re
import sys
from pathlib import Path

O71 = Path(__file__).resolve().parents[2] / "knowledge/o71"
WENDUNG = re.compile(r"Zusatzmaterial|(der|Der) Artikel (nennt|sagt|zählt|zeigt|schreibt)|(sagt|nennt|zählt|zeigt) der Artikel|(steht|stehen) im Artikel|[Dd]aneben|gekennzeichnet")
STELLE = re.compile(r"Tabelle „[^“]{4,}“|Text: \S|nicht: \S")


def saetze(plan):
    out, nr = [], 0
    for zeile in plan.split("\n"):
        if zeile.startswith("## "):
            nr = 0
        elif m := re.match(r"### 3\.(\d+) ", zeile):
            nr = int(m[1])
        elif 2 <= nr <= 14:
            teile = re.split(r"(?<=[.!?“])\s+(?=[A-ZÄÖÜ„*])|(?<=\.\*\*)\s+", zeile)
            out += [s for i, s in enumerate(teile) if WENDUNG.search(s) or nr == 4 and i == 0 and s.startswith("- **")]
    return out


def main(argv):
    namen, klon = {"--plan": O71 / "plan-folgeartikel.md", "--liste": O71 / "artikel-a-zusagen.md"}, None
    while argv:
        a = argv.pop(0)
        if a in namen and argv:
            namen[a] = Path(argv.pop(0))
        elif klon is None and (Path(a) / "agents/firma/tabellen.py").is_file():
            klon = Path(a)
        else:
            print(__doc__.split("\n\n")[1], file=sys.stderr)
            return 2
    ss = saetze(namen["--plan"].read_text())
    liste = [tuple(x.strip() for x in z.strip("|").split(" | ")) for z in namen["--liste"].read_text().splitlines() if z.startswith("| ") and not z.startswith("| Satz")]
    maengel = [f"„{s[:110]}“ hat {n} Zeilen in der Liste" for s in ss if (n := sum(s.startswith(z[0]) for z in liste)) != 1]
    maengel += [f"Zeile „{z[0][:80]}“: {'kein Satz des Plans beginnt so' if len(z) == 2 else 'nicht zwei Spalten'}" for z in liste if len(z) != 2 or not any(s.startswith(z[0]) for s in ss)]
    maengel += [f"Zeile „{z[0][:80]}“: die Stelle ist weder Tabelle noch Text noch „nicht: <Grund>“" for z in liste if len(z) == 2 and not STELLE.match(z[1])]
    titel = sorted({t for z in liste if len(z) == 2 and z[1].startswith("Tabelle ") for t in re.findall(r"„([^“]+)“", z[1])})
    if klon:
        code = (klon / "agents/firma/tabellen.py").read_text()
        maengel += [f"Tabelle „{t}“ steht nicht in agents/firma/tabellen.py von {klon}" for t in titel if f'"{t}' not in code]
    for m in maengel:
        print(f"zusagen-pruefen: {m}")
    print(f"zusagen-pruefen: {len(ss)} Sätze des Plans, {len(liste)} Zeilen, {len(titel)} Tabellen{'' if klon else ' (nicht gegen den Bau geprüft)'}, {len(maengel)} Mängel")
    return 1 if maengel else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
