#!/usr/bin/env python3
"""Den erzeugten Teil eines Anhangs ersetzen, Kopf und Prüfvermerk behalten (L#55).

    tools/anhang-einsetzen.py <anhang.md> <erzeugt.md> [--stand <alt> <neu>]

Ein Anhang in knowledge/o71/ besteht aus einem deutschen Kopf, dem erzeugten englischen Teil (ab der ersten Zeile,
die mit „## Appendix“ beginnt) und dem Prüfvermerk (ab der letzten Zeile „## Prüfvermerk“, davor eine Zeile „---“).
Das Werkzeug ersetzt nur den erzeugten Teil durch <erzeugt.md>, das mit „## Appendix“ beginnen muss. Mit --stand
wird im Kopf <alt> (der Commit, mit dem zuletzt erzeugt wurde) genau einmal durch <neu> ersetzt. Anlass: Am 11.12.
schrieb `anhang_c.py` direkt in die Datei, Kopf und Prüfvermerk waren weg; es fiel am Diff vor dem Commit auf.
Exit 0: ersetzt; 1: die Datei hat nicht den erwarteten Aufbau oder <alt> steht nicht genau einmal im Kopf (nichts
geschrieben); 2: falscher Aufruf.
"""
import sys
from pathlib import Path

MARKE, VERMERK = "## Appendix", "\n---\n\n## Prüfvermerk"


def main(argv):
    args, stand = list(argv), None
    if "--stand" in args:
        i = args.index("--stand")
        if len(args) < i + 3:
            print(__doc__, file=sys.stderr)
            return 2
        stand = (args[i + 1], args[i + 2])
        del args[i:i + 3]
    if len(args) != 2 or not all(Path(a).is_file() for a in args):
        print(__doc__, file=sys.stderr)
        return 2
    alt, neu = Path(args[0]).read_text(), Path(args[1]).read_text()
    anfang = alt.find("\n" + MARKE)
    ende = alt.rfind(VERMERK)
    if anfang < 0 or ende < anfang or not neu.startswith(MARKE) or VERMERK in neu:
        print("anhang-einsetzen: Kopf, erzeugter Teil („## Appendix“) oder Prüfvermerk fehlt, oder der erzeugte Teil beginnt nicht mit „## Appendix“; nichts geschrieben", file=sys.stderr)
        return 1
    kopf = alt[:anfang + 1]
    if stand:
        if kopf.count(stand[0]) != 1:
            print(f"anhang-einsetzen: „{stand[0]}“ steht {kopf.count(stand[0])}-mal im Kopf, nicht genau einmal; nichts geschrieben", file=sys.stderr)
            return 1
        kopf = kopf.replace(stand[0], stand[1])
    Path(args[0]).write_text(kopf + neu.rstrip("\n") + "\n" + alt[ende:])
    print(f"anhang-einsetzen: {args[0]}: erzeugter Teil ersetzt ({len(neu.splitlines())} Zeilen), Kopf {len(kopf.splitlines())} Zeilen und Prüfvermerk behalten")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
