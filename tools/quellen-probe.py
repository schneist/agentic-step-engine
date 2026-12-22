#!/usr/bin/env python3
"""Jede Literaturangabe eines Texts trägt ihren Stand (L#38).

  tools/quellen-probe.py <text.md> [--belege <belege.md>]

Angaben stehen in eckigen Klammern, mehrere durch Semikolon getrennt: [Clarke 1971 (META); Groves 1973 (ABS)].
Steht der Name vor der Klammer, reicht das Jahr darin: Li [2017 (ABS)]; R. Zhou et al. [2017 (ABS)].
Marken: FT Volltext ganz oder in Teilen gelesen, ABS nur Zusammenfassung, META nur bibliografische Daten, SNIP nur
ein Suchauszug, SEK Inhalt aus zweiter Hand, MEM aus dem Gedächtnis. Eine Angabe braucht ihre Marke an mindestens
einer Stelle des Texts, auch eine arXiv-Angabe. Wer gelesen hat (Sitzung, Helfer, Nutzer), steht im Kopf des Texts
oder in der Literaturdatei; die Marke nennt nur, wie tief.

--belege (L#114): Zu jeder Angabe mit ABS steht in <belege.md> eine Überschrift „## <Angabe>“, wie das Werkzeug sie druckt,
und darunter in Zeilen mit „> “ der Satz der Zusammenfassung, der den Satz im Text trägt (mindestens 6 Wörter). Ob er
ihn trägt, entscheidet, wer liest; das Werkzeug prüft nur, dass beides nebeneinander gestellt wurde. Ein Beleg ohne
Angabe im Text wird genannt, macht aber nicht rot.

Exit 0, wenn jede Angabe eine Marke außer MEM hat und kein TODO in einer Angabe steht, mit --belege auch jede ABS-Angabe ihren Beleg; sonst 1 mit der Liste.
Exit 2 bei falschem Aufruf.
"""
import re
import sys
from pathlib import Path

MARKEN = ("FT", "ABS", "META", "SNIP", "SEK", "MEM")


NAME = r"(?:[A-Z]\. )*[A-Z][\w’'-]+"
DAVOR = re.compile(r"((?:%s, )*%s(?: and |, and )%s|%s et al\.|%s)\s*$" % ((NAME,) * 5))


def belege(text):
    """Überschrift → Wörter des zitierten Satzes darunter."""
    out = {}
    for teil in re.split(r"(?m)^## ", text)[1:]:
        kopf, _, rest = teil.partition("\n")
        out[kopf.strip()] = " ".join(z[2:] for z in rest.splitlines() if z.startswith("> ")).split()
    return out


def angaben(text):
    """Liefert (schlüssel, marke oder '', ist_arxiv, ist_todo) je Angabe, in der Reihenfolge des Texts."""
    out = []
    for treffer in re.finditer(r"\[([^\[\]]*)\]", text):
        gruppe = treffer.group(1)
        if not re.search(r"\b(?:19|20)\d{2}[a-z]?\b|arXiv", gruppe):
            continue
        davor = DAVOR.search(re.sub(r"\s+", " ", text[max(0, treffer.start() - 200):treffer.start()]))
        for nr, teil in enumerate(gruppe.split(";")):
            teil = teil.strip()
            if nr == 0 and davor and re.match(r"(?:19|20)\d{2}[a-z]?\b", teil):
                teil = davor.group(1) + " " + teil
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
    belegdatei = None
    if len(argv) == 4 and argv[2] == "--belege":
        belegdatei, argv = argv[3], argv[:2]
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
    ohne_beleg = []
    if belegdatei:
        da = belege(Path(belegdatei).read_text())
        abs_keys = [k for k, _ in reihenfolge if "ABS" in stand[k]]
        ohne_beleg = [k for k in abs_keys if len(da.get(k, [])) < 6]
        uebrig = [k for k in da if k not in abs_keys]
        print("Belege: %d von %d Angaben mit ABS" % (len(abs_keys) - len(ohne_beleg), len(abs_keys))
              + ("; ohne Angabe im Text: " + "; ".join(uebrig) if uebrig else ""))
    rot = False
    for titel, keys in (("ohne Marke", ohne), ("aus dem Gedächtnis (MEM)", mem),
                        ("mit zwei verschiedenen Marken", doppelt), ("mit TODO", todo),
                        ("ABS ohne Satz der Zusammenfassung in den Belegen", ohne_beleg)):
        if keys:
            rot = True
            print("quellen-probe: %s: %s" % (titel, "; ".join(keys)), file=sys.stderr)
    return 1 if rot else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
