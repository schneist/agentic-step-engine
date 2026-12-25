#!/usr/bin/env python3
"""Steht in einer Probe vor der Frage gleich viel Text wie in einer früheren Serie? (L#82, L#125)

  tools/vorspann-probe.py [--grenze N] [--abzug MODELL=TOKENS,…] <probe> <vergleich>

Vergleicht die Eingabe-Tokens (neu, in den Cache geschrieben, aus dem Cache gelesen) jeder result.json unter <probe> mit der
Datei am selben Ort unter <vergleich> (…/<modell>/<fall>/run-<i>/result.json), also dieselbe Frage auf einem früheren Weg.
--abzug zieht vom Vergleich ab, was dort nachweislich mehr vor der Frage stand (gemessene Differenz je Modell).
--grenze: ab so vielen Tokens Abweichung, nach oben oder unten, ist der Vorspann ein anderer (Vorgabe 100).
Es zählt Tokens und liest keinen Text: Zwei verschiedene Texte gleicher Länge unterscheidet es nicht.
Anlass: Am 24.12. standen trotz leerem Systemtext rund 640 Tokens der Cloud-Umgebung vor jeder Frage (Commit-, Proxy- und
Dateihinweise); die Probe endete mit Exit 0, gefunden hat es nur ein zusätzlich gerechneter Vergleich.
Exit 0: jede Abweichung unter der Grenze; 1: mindestens eine darüber; 2: falscher Aufruf, keine Ergebnisse, ein Ergebnis
ohne Gegenstück oder eine Datei ohne Tokens (dann ist nichts gezeigt).
"""
import argparse
import json
import sys
from pathlib import Path


def tokens(datei):
    u = json.loads(datei.read_text())["usage"]
    n = sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
    if n <= 0:
        raise ValueError("keine Eingabe-Tokens")
    return n


def abzuege(text):
    return {m: int(z) for m, z in (teil.split("=") for teil in text.split(",") if teil)}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--grenze", type=int, default=100)
    p.add_argument("--abzug", type=abzuege, default={})
    p.add_argument("probe", type=Path)
    p.add_argument("vergleich", type=Path)
    a = p.parse_args()
    dateien = sorted(a.probe.rglob("result.json"))
    if not dateien:
        print(f"vorspann-probe: keine result.json unter {a.probe}", file=sys.stderr)
        return 2
    anders = []
    abweichungen = []
    for f in dateien:
        ort = f.relative_to(a.probe)
        gegen = a.vergleich / ort
        modell = ort.parts[-4] if len(ort.parts) >= 4 else ""
        if a.abzug and modell not in a.abzug:
            print(f"vorspann-probe: {ort}: kein Abzug für das Modell „{modell}“", file=sys.stderr)
            return 2
        if not gegen.is_file():
            print(f"vorspann-probe: {ort}: kein Gegenstück unter {a.vergleich}", file=sys.stderr)
            return 2
        try:
            hier, soll = tokens(f), tokens(gegen) - a.abzug.get(modell, 0)
        except (ValueError, KeyError, TypeError, OSError) as e:
            print(f"vorspann-probe: {ort}: Tokens nicht lesbar: {e}", file=sys.stderr)
            return 2
        abweichungen.append(hier - soll)
        if abs(hier - soll) >= a.grenze:
            anders.append(f"  {ort}: {hier} Tokens, erwartet {soll} ({hier - soll:+d})")
    print(*anders, sep="\n", end="\n" if anders else "")
    print(f"vorspann-probe: {len(anders)} von {len(dateien)} Aufrufen mit anderem Vorspann (Abweichung {min(abweichungen):+d} "
          f"bis {max(abweichungen):+d} Tokens, Grenze {a.grenze})")
    return 1 if anders else 0


if __name__ == "__main__":
    sys.exit(main())
