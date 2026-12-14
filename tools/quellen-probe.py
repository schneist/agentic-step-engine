#!/usr/bin/env python3
"""Jede Literaturangabe eines Texts trägt ihren Stand (L#38).

  tools/quellen-probe.py <text.md>

Angaben stehen in eckigen Klammern, mehrere durch Semikolon getrennt: [Clarke 1971 (META); Groves 1973 (ABS)].
Marken: FT Volltext ganz oder in Teilen gelesen, ABS nur Zusammenfassung, META nur bibliografische Daten, SNIP nur
ein Suchauszug, SEK Inhalt aus zweiter Hand, MEM aus dem Gedächtnis. Eine Angabe braucht ihre Marke an mindestens
einer Stelle des Texts, auch eine arXiv-Angabe. Wer gelesen hat (Sitzung, Helfer, Nutzer), steht im Kopf des Texts
oder in der Literaturdatei; die Marke nennt nur, wie tief.

Exit 0, wenn jede Angabe eine Marke außer MEM hat und kein TODO in einer Angabe steht; sonst 1 mit der Liste.
Exit 2 bei falschem Aufruf.
"""
import re
import sys
from pathlib import Path

MARKEN = ("FT", "ABS", "META", "SNIP", "SEK", "MEM")


def angaben(text):
    """Liefert (schlüssel, marke oder '', ist_arxiv, ist_todo) je Angabe, in der Reihenfolge des Texts."""
    out = []
    for gruppe in re.findall(r"\[([^\[\]]*)\]", text):
        if not re.search(r"\b(?:19|20)\d{2}[a-z]?\b|arXiv", gruppe):
            continue
        for teil in gruppe.split(";"):
            teil = teil.strip()
            arxiv = re.search(r"arXiv\s+(\d{4}\.\d{4,5})", teil)
            jahr = re.search(r"^(.*?)[\s,(]+((?:19|20)\d{2}[a-z]?)\b", teil)
            marke = re.search(r"\((%s)\)" % "|".join(MARKEN), teil)
            todo = "TODO" in teil
            if arxiv:
                out.append(("arXiv " + arxiv.group(1), marke.group(1) if marke else "", True, todo))
            elif jahr and re.search(r"[A-Z]", jahr.group(1)):
                name = re.sub(r"[*_]|TODO", "", jahr.group(1)).strip(" ,(")
                out.append((name + " " + jahr.group(2), marke.group(1) if marke else "", False, todo))
    return out


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    gefunden = angaben(Path(argv[1]).read_text())
    stand, todo = {}, []
    reihenfolge = []
    for key, marke, arxiv, ist_todo in gefunden:
        if key not in stand:
            stand[key] = set()
            reihenfolge.append((key, arxiv))
        if marke:
            stand[key].add(marke)
        if ist_todo and key not in todo:
            todo.append(key)
    ohne = [k for k, _ in reihenfolge if not stand[k]]
    mem = [k for k, _ in reihenfolge if "MEM" in stand[k]]
    doppelt = [k for k, _ in reihenfolge if len(stand[k]) > 1]
    print("%d Angaben, davon %d arXiv" % (len(reihenfolge), sum(1 for _, arxiv in reihenfolge if arxiv)))
    for marke in MARKEN:
        keys = [k for k, _ in reihenfolge if marke in stand[k]]
        if keys:
            print("  %-4s %s" % (marke, "; ".join(keys)))
    rot = False
    for titel, keys in (("ohne Marke", ohne), ("aus dem Gedächtnis (MEM)", mem),
                        ("mit zwei verschiedenen Marken", doppelt), ("mit TODO", todo)):
        if keys:
            rot = True
            print("quellen-probe: %s: %s" % (titel, "; ".join(keys)), file=sys.stderr)
    return 1 if rot else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
