#!/usr/bin/env python3
"""Passt eine Serie noch in das 5-Stunden-Limit des Kontos? (L#51)

    tools/limit-fenster.py --neu <USD> [--grenze <USD>] [--stunden <h>] <serienverzeichnis> [...]

Summiert total_cost_usd aller Ergebnisse unter den Verzeichnissen, die in den letzten --stunden (Vorgabe 5)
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
Eine Regel für alle Formen (L#103: 39.67 USD gemeldet statt 19.83, weil Scratchpad und Repository dieselbe kosten.tsv
trugen; Proben mit --output-format stream-json fehlten ganz): Ergebnis ist jedes Objekt mit `total_cost_usd` und dem Typ
`result` (oder ohne Typ), als ganze Datei *.json oder als Zeile in *.jsonl. Jedes zählt einmal, erkannt an `uuid`, sonst
an `session_id` und Betrag; mehrere Ergebnisse einer Sitzung in einem Strom sind fortlaufende Summen, das größte zählt.
Eine Zeile einer kosten.tsv zählt einmal je Name und Betrag, und gar nicht, wenn das Ergebnis dieses Laufs (Name im Pfad,
gleicher Betrag) schon gezählt ist. Die Zeit eines Ergebnisses ist sein `written_at`, sonst die der Datei. Eine kosten.tsv
hat nur die Zeit der Datei: Aus einem frischen Klon zählt sie als neu, deshalb das Verzeichnis der Serie übergeben.
In Klone, die unter dem Verzeichnis liegen, steigt es nicht hinein (16050 JSON-Dateien im Replay, 2 Minuten).
"""
import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path


def dateien(wurzeln):
    """Jede *.json, *.jsonl und kosten.tsv einmal, auch wenn sich die Verzeichnisse überdecken."""
    gesehen = set()
    for w in wurzeln:
        for ordner, unter, namen in os.walk(w):
            # ein Klon unter dem Verzeichnis ist der Gegenstand eines Laufs: nur seine oberste Ebene, nicht seine Dateien
            unter[:] = [] if ordner != str(w) and ".git" in unter + namen else [u for u in unter if u != ".git"]
            for n in namen:
                if n.endswith((".json", ".jsonl")) or n == "kosten.tsv":
                    p = os.path.realpath(os.path.join(ordner, n))
                    if p not in gesehen:
                        gesehen.add(p)
                        yield Path(p)


def ergebnisse(pfad):
    """Die Ergebnisse einer Datei: ein Objekt (*.json) oder eines je Zeile (*.jsonl, stream-json)."""
    text = pfad.read_text(errors="replace")
    if '"total_cost_usd"' not in text:
        return []
    objekte = []
    for teil in (text.splitlines() if pfad.suffix == ".jsonl" else [text]):
        if '"total_cost_usd"' in teil:
            try:
                objekte.append(json.loads(teil))
            except ValueError:
                pass
    return [o for o in objekte if isinstance(o, dict) and "total_cost_usd" in o and o.get("type", "result") == "result"]


def zeit(o, pfad):
    try:
        return datetime.fromisoformat(o["written_at"].replace("Z", "+00:00")).timestamp()
    except (KeyError, ValueError, AttributeError):
        return pfad.stat().st_mtime


def zaehle(wurzeln, seit):
    """(Summe in USD, Zahl der Antworten, Zahl der Ergebnisse ohne session_id)"""
    antworten, zeilen, attrappe = {}, {}, 0
    for f in dateien(wurzeln):
        try:
            if f.stat().st_mtime < seit:
                continue
            if f.name == "kosten.tsv":
                for zeile in f.read_text().splitlines():
                    spalten = zeile.split("\t")
                    try:
                        zeilen[(spalten[0], float(spalten[1]))] = spalten[1].strip()
                    except (IndexError, ValueError):
                        pass
                continue
            je_sitzung = {}
            for o in ergebnisse(f):
                if zeit(o, f) < seit:
                    continue
                if not o.get("session_id"):
                    attrappe += 1
                    continue
                alt = je_sitzung.get(o["session_id"])
                if alt is None or (o["total_cost_usd"] or 0) >= (alt["total_cost_usd"] or 0):
                    je_sitzung[o["session_id"]] = o
            for sitzung, o in je_sitzung.items():
                usd = o["total_cost_usd"] or 0
                antworten.setdefault(o.get("uuid") or (sitzung, usd), (usd, set()))[1].add(str(f))
        except OSError:
            pass
    for (name, usd), roh in zeilen.items():
        nach = len(roh.partition(".")[2])
        if not any(name in p and round(u, nach) == round(usd, nach) for u, pfade in antworten.values() for p in pfade):
            antworten[("kosten.tsv", name, usd)] = (usd, set())
    return sum(u for u, _ in antworten.values()), len(antworten), attrappe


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
    summe, zahl, attrappe = zaehle(args, time.time() - stunden * 3600)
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
