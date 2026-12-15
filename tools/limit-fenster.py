#!/usr/bin/env python3
"""Passt eine Serie noch in das 5-Stunden-Limit des Kontos? (L#51)

    tools/limit-fenster.py --neu <USD> [--grenze <USD>] [--stunden <h>] <serienverzeichnis> [...]

Summiert total_cost_usd aller result.json unter den Verzeichnissen, die in den letzten --stunden (Vorgabe 5)
geschrieben wurden, und zählt --neu dazu, den hochgerechneten Betrag der Serie, die starten soll. Die Aufrufe der
Serien zählen auf das Limit des Kontos, auf dem auch die Sitzung selbst läuft. Anlass: Versuch 54 blieb am 11.12.
am Limit hängen, als im Fenster 77.15 USD an Serien lagen (63.70 von Versuch 53, 13.45 von Versuch 54) und dazu
die Sitzung selbst; 2516 Aufrufe wurden abgewiesen, und die Sitzung stand bis zum Ende des Fensters.
Die Vorgabe für --grenze ist 60 USD: darunter ist am 11.12. kein Fenster ausgegangen (58.43 USD im zweiten).
Exit 0: Summe und --neu liegen unter der Grenze; 1: darüber (erst nach dem Fenster starten oder den Nutzer
fragen, mit den Zahlen); 2: falscher Aufruf. Der Betrag ist kein Maß des Limits, nur ein Anhalt: Das Limit zählt
Tokens, nicht USD, und die Sitzung selbst verbraucht mit.
Gezählt werden nur Antworten des Werkzeugs des Anbieters (mit `session_id`); Ergebnisse einer Attrappe aus Proben
ohne Modellaufruf haben keine und werden mit ihrer Zahl genannt, nicht summiert (L#63: 501.16 USD gemeldet, als
das Verzeichnis der Proben von Versuch 58 mit übergeben war; echt waren 0.00 USD).
Bei Exit 1 nennt es auch, was das Warten kostet (L#73): Ein Lauf, der nach dem Fenster startet, findet den Cache
des Laufs davor nicht mehr und kostet wie der erste (Versuch 60: Lauf 3, 4 Stunden 30 Minuten nach Lauf 2, 31.47 USD
wie Lauf 1 mit 31.43; Lauf 2 gleich nach Lauf 1 kostete 20.03).
Serien von ase schreiben kein result.json, sondern eine kosten.tsv (Name, USD, …; evals/9-zwei-fehler/o73/kosten.py);
deren zweite Spalte zählt mit, wenn die Datei im Fenster geschrieben wurde (L#77: 0.00 USD gemeldet, als im Fenster
3.66 USD der Serie o73-serie lagen).
"""
import json
import sys
import time
from pathlib import Path


def main(argv):
    args, neu, grenze, stunden = list(argv), None, 60.0, 5.0
    try:
        for name in ("--neu", "--grenze", "--stunden"):
            if name in args:
                i = args.index(name)
                wert = float(args[i + 1])
                del args[i:i + 2]
                if name == "--neu":
                    neu = wert
                elif name == "--grenze":
                    grenze = wert
                else:
                    stunden = wert
    except (IndexError, ValueError):
        print(__doc__, file=sys.stderr)
        return 2
    if neu is None or neu < 0 or not args or not all(Path(a).is_dir() for a in args):
        print(__doc__, file=sys.stderr)
        return 2
    seit, summe, zahl, attrappe = time.time() - stunden * 3600, 0.0, 0, 0
    for a in args:
        for f in Path(a).rglob("result.json"):
            try:
                if f.stat().st_mtime >= seit:
                    antwort = json.loads(f.read_text())
                    if not antwort.get("session_id"):
                        attrappe += 1
                        continue
                    summe += antwort.get("total_cost_usd") or 0
                    zahl += 1
            except (ValueError, OSError):
                pass
        for f in Path(a).rglob("kosten.tsv"):
            try:
                if f.stat().st_mtime >= seit:
                    for zeile in f.read_text().splitlines():
                        spalten = zeile.split("\t")
                        if len(spalten) > 1:
                            try:
                                summe += float(spalten[1])
                                zahl += 1
                            except ValueError:
                                pass
            except OSError:
                pass
    print(f"limit-fenster: {summe:.2f} USD in {zahl} Antworten der letzten {stunden:g} Stunden, dazu {neu:.2f} USD neu: {summe + neu:.2f} USD, Grenze {grenze:.2f}")
    if attrappe:
        print(f"limit-fenster: {attrappe} Ergebnisse ohne session_id (Attrappe, kein Modellaufruf) nicht gezählt")
    if summe + neu > grenze:
        print("limit-fenster: über der Grenze; erst nach dem Fenster starten oder den Nutzer mit diesen Zahlen fragen", file=sys.stderr)
        print("limit-fenster: ein Lauf, der erst nach dem Fenster startet, schreibt den Cache neu; für ihn gilt der Betrag des ersten Laufs, nicht der eines folgenden. Liegt die Summe damit über dem genannten Betrag, den Nutzer fragen (L#73)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
