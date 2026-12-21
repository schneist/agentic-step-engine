#!/usr/bin/env python3
"""Fuehrt einen Befehl aus (Argumente als Liste, keine Shell) und druckt seine Ausgabe (stdout und stderr zusammen)
gekuerzt nach den Regeln von ase: Marshal.Excerpt mit maxBytes 16384, Kopf 40, Schwanz 20 Zeilen
(core/src/main/scala/ase/core/Marshal.scala, Vorgaben core/.../Ports.scala:36-38). Exit wie der Befehl.
    kurz.py <programm> [arg ...]
"""
import subprocess, sys

MAX, KOPF, SCHWANZ = 16 * 1024, 40, 20
CAP = max(80, MAX // max(1, KOPF + SCHWANZ))


def auszug(text):
    if len(text.encode("utf-8")) <= MAX:
        return text
    # wie Excerpt: bis maxBytes voll, danach nur Zeilen zaehlen; im Ergebnis Kopf und Schwanz
    zeilen = text.split("\n")
    if zeilen and zeilen[-1] == "":
        zeilen = zeilen[:-1]
    lang = any(len(z) > CAP for z in zeilen)
    cap = lambda z: z[:CAP] + " …" if len(z) > CAP else z
    kopf, schwanz = [cap(z) for z in zeilen[:KOPF]], [cap(z) for z in zeilen[KOPF:]][-SCHWANZ:]
    weg = len(zeilen) - len(kopf) - len(schwanz)
    note = f"… gekürzt: {weg} von {len(zeilen)} Zeilen ausgelassen" + (", lange Zeilen abgeschnitten" if lang else "") \
        + "; suche gezielter (grep) oder lies einen engeren Pfad …"
    return "\n".join(kopf + [note] + schwanz)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("kurz.py <programm> [arg ...]")
    p = subprocess.run(sys.argv[1:], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(auszug(p.stdout.decode("utf-8", "replace")))
    print(f"(Exit {p.returncode})")
    sys.exit(p.returncode)
