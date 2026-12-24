#!/usr/bin/env python3
"""Sucht in Archiven (.tgz, .tar.gz, .tar, .gz, auch ineinander) und Dateien nach dem, was nicht auf einen öffentlichen Zweig gehört (L#120).

  tools/archiv-suche.py <archiv oder datei> …

Gesucht: Schlüssel (AWS, GitHub, Anthropic, OpenAI, Google, private Schlüssel), zwölfstellige Zahlen (Kontonummern; nicht die
Ziffern hinter einem Dezimalpunkt und nicht das Ende einer Sitzungskennung), Mailadressen, Pfade unter /home/ und /Users/ mit einem Namen (nicht /home/user), dazu die Wörter aus
ASE_SUCHWORTE (mit Leerzeichen getrennt; Namen gehören nicht in dieses öffentliche Repository). Gedruckt wird je Treffer die Datei, die Art und die
ersten vier Zeichen, nie das Ganze. Letzte Zeile: „archiv-suche: <n> Treffer in <m> von <k> durchsuchten Dateien“;
Dateien in Archiven zählen einzeln (L#126: „0 Treffer in 0 Dateien“ las sich wie „nichts durchsucht“).
Anlass: v70.tgz ging am 23.12. auf den Zweig `rohdaten`, bevor zwei Treffer der Suche angesehen waren; beide waren harmlos.
Exit 0 ohne Treffer, 1 mit Treffern, 2 bei falschem Aufruf einem Archiv, das sich nicht lesen lässt, oder wenn keine Datei durchsucht wurde
(leeres Archiv).
"""
import gzip
import io
import os
import re
import sys
import tarfile
import zlib
from pathlib import Path

ARTEN = {
    "Schlüssel": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b|\bgh[pousr]_[A-Za-z0-9]{20,}|\bgithub_pat_\w{20,}|\bsk-[A-Za-z0-9_-]{20,}|\bAIza[A-Za-z0-9_-]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY",
    "zwölf Ziffern": rb"(?<![\d.])(?<![0-9a-f]{4}-)\d{12}(?!\d)",
    "Mailadresse": rb"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b",
    "Pfad mit Name": rb"/(?:home|Users)/(?!user\b)[A-Za-z][\w.-]*",
}


def suche(name, daten, arten, gesehen):
    if daten[:2] == b"\x1f\x8b":
        daten = gzip.decompress(daten)
    if daten[257:262] == b"ustar":
        with tarfile.open(fileobj=io.BytesIO(daten)) as t:
            for m in t:
                if m.isfile():
                    yield from suche(f"{name}:{m.name}", t.extractfile(m).read(), arten, gesehen)
                yield from suche_text(f"{name}:{m.name} (Name)", m.name.encode(), arten)
        return
    if daten and not daten.strip(b"\0"):  # nur Nullen: ein tar ohne Einträge
        return
    gesehen.append(name)
    yield from suche_text(name, daten, arten)


def suche_text(name, daten, arten):
    for art, muster in arten.items():
        for h in muster.finditer(daten):
            yield name, art, h.group(0)[:4].decode("utf-8", "replace")


def main(argv):
    if not argv or not all(Path(p).is_file() for p in argv):
        print(__doc__, file=sys.stderr)
        return 2
    arten = {a: re.compile(m) for a, m in ARTEN.items()}
    worte = os.environ.get("ASE_SUCHWORTE", "").split()
    if worte:
        arten["Suchwort"] = re.compile(b"|".join(re.escape(w.encode()) for w in worte), re.I)
    treffer, gesehen = [], []
    for p in argv:
        try:
            treffer += suche(Path(p).name, Path(p).read_bytes(), arten, gesehen)
        except (OSError, EOFError, tarfile.TarError, zlib.error) as e:
            print(f"archiv-suche: {p} lässt sich nicht lesen: {e}", file=sys.stderr)
            return 2
    for name, art, anfang in treffer[:40]:
        print(f"  {name}: {art}, beginnt mit „{anfang}“")
    if len(treffer) > 40:
        print(f"  und {len(treffer) - 40} weitere")
    if not gesehen:
        print("archiv-suche: keine Datei durchsucht (leeres Archiv?)", file=sys.stderr)
        return 2
    print(f"archiv-suche: {len(treffer)} Treffer in {len({t[0] for t in treffer})} von {len(gesehen)} durchsuchten Dateien")
    return 1 if treffer else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
