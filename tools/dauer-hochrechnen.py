#!/usr/bin/env python3
"""Dauer eines langen Laufs aus einer Stichprobe hochrechnen, je Gruppe (L#45, L#49).

    tools/dauer-hochrechnen.py <gruppe>:<fälle>:<gemessene fälle>:<gemessene sekunden> [...] [--kerne N --laengster S]

Eine Gruppe ist eine Art von Fall, die unterschiedlich lange dauern kann (eine Einstellung, eine Rundengröße).
Rechnet je Gruppe Fälle mal gemessene Sekunden je Fall und nennt die Summe. Exit 1, wenn eine Gruppe mit Fällen
keine Messung hat: Dann sagt die Stichprobe über sie nichts (Anlass: Versuch 53, 16 Minuten genannt, rund 100
gebraucht, weil die Stichprobe keine Runde der langsamsten Einstellung enthielt), oder wenn eine Gruppe mit
mehr als einem Fall nur eine Messung hat (Anlass: Versuch 54, 8 Minuten genannt, 695 s gebraucht; je Einstellung
war eine Runde gemessen, die Runden einer Einstellung haben verschieden viele Käufer; L#54). Mit --kerne über 1
verlangt es --laengster: die Sekunden des längsten einzelnen Falls, aus einem früheren Lauf derselben Fälle (Zeiten
der Ergebnisdateien) oder, wenn es keinen gab, der längste gemessene Fall. Ein Fall läuft auf einem Kern; die Dauer
auf N Kernen ist mindestens die des längsten Falls (Anlass: Raster von Versuch 60, mindestens 321 s auf 4 Kernen
genannt, 1460 s gebraucht; eine Runde lief allein über 20 Minuten, und die Dateizeiten des Rasters von Versuch 53
zeigten sie; L#73). Exit 1 auch ohne --laengster bei mehreren Kernen. Exit 2 bei falschem Aufruf.
"""
import sys


def main(argv):
    kerne, gruppen, laengster = 1, [], None
    args = list(argv)
    if "--laengster" in args:
        i = args.index("--laengster")
        try:
            laengster = float(args[i + 1])
        except (IndexError, ValueError):
            print(__doc__, file=sys.stderr)
            return 2
        del args[i:i + 2]
    if "--kerne" in args:
        i = args.index("--kerne")
        try:
            kerne = int(args[i + 1])
        except (IndexError, ValueError):
            print(__doc__, file=sys.stderr)
            return 2
        del args[i:i + 2]
    for a in args:
        teile = a.split(":")
        try:
            name, faelle, gemessen, sekunden = teile[0], int(teile[1]), int(teile[2]), float(teile[3])
        except (IndexError, ValueError):
            print(__doc__, file=sys.stderr)
            return 2
        if len(teile) != 4 or faelle < 0 or gemessen < 0 or sekunden < 0 or gemessen > faelle:
            print(__doc__, file=sys.stderr)
            return 2
        gruppen.append((name, faelle, gemessen, sekunden))
    if not gruppen or kerne < 1:
        print(__doc__, file=sys.stderr)
        return 2
    ohne = [g[0] for g in gruppen if g[1] > 0 and g[2] == 0]
    if ohne:
        print(f"dauer-hochrechnen: keine Messung für {', '.join(ohne)}; die Stichprobe sagt über diese Gruppen nichts", file=sys.stderr)
        return 1
    einzeln = [g[0] for g in gruppen if g[1] > 1 and g[2] == 1]
    if einzeln:
        print(f"dauer-hochrechnen: nur 1 Messung für {', '.join(einzeln)}; ein Fall sagt nichts über die Spanne in der Gruppe, mindestens 2 messen (L#54)", file=sys.stderr)
        return 1
    if kerne > 1 and laengster is None:
        print("dauer-hochrechnen: --kerne ohne --laengster; die Dauer auf mehreren Kernen ist mindestens die des längsten Falls "
              "(aus einem früheren Lauf derselben Fälle oder der längste gemessene Fall, L#73)", file=sys.stderr)
        return 1
    summe = 0.0
    for name, faelle, gemessen, sekunden in gruppen:
        teil = faelle * sekunden / gemessen if faelle else 0.0
        summe += teil
        print(f"{name}: {faelle} Fälle, gemessen {gemessen} in {sekunden:.0f} s, hochgerechnet {teil:.0f} s")
    if kerne == 1:
        print(f"zusammen {summe:.0f} s auf einem Kern ({summe / 60:.0f} min)")
    else:
        unten = max(summe / kerne, laengster)
        print(f"zusammen {summe:.0f} s auf einem Kern ({summe / 60:.0f} min); auf {kerne} Kernen mindestens {unten:.0f} s ({unten / 60:.0f} min; "
              f"Summe durch Kerne {summe / kerne:.0f} s, längster Fall {laengster:.0f} s)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
