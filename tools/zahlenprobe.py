#!/usr/bin/env python3
"""Jede Zahl eines Texts steht in einer Ausgabe oder Quelle (L#24, L#39).

  tools/zahlenprobe.py [--von MARKE] [--bis MARKE] [--erlaubt Z,Z,…] <text> <quelle> [<quelle> …]

Sucht jede Zahl des Texts (Ziffern; Dezimalpunkt oder -komma; Tausender mit schmalem oder gewöhnlichem Leerzeichen)
in den Quellen: Dateien, oder Verzeichnisse (darin alle .json, .md, .txt, rekursiv). --von und --bis grenzen den
geprüften Teil des Texts auf den Abschnitt zwischen zwei Zeichenketten ein. --erlaubt nennt Zahlen, die im Text
gerechnet sind (Summen, Differenzen); sie werden ausgegeben, damit die Rechnung daneben stehen kann.
arXiv-Nummern und Jahreszahlen in Literaturangaben [… 1971 …] zählen nicht.

Eine Zahl gilt als gefunden, wenn sie in einer Quelle als ganze Zahl steht (1108 nicht in 11085 oder 0.1108);
mit Nachkommastellen darf die Quelle weitere Stellen haben (91.63 in 91.6333), gerundete Werte also sonst --erlaubt.
Die Probe findet Ziffern, keine Zahlwörter: Zählungen im Text deshalb als Ziffern schreiben („4 der 12“).
Sie sagt nicht, dass die Zahl an der richtigen Stelle steht, nur dass es sie in den Quellen gibt. Sie ist so stark
wie die Quellen schmal sind: Gegen eine Rohdatei von 1 MB blieb eine verfälschte Zahl (1108 statt 1107) unbemerkt,
gegen README und Ergebnistabellen wurde sie rot. Eine falsche Zählung kleiner Zahlen (4 statt 5) fängt sie nie;
dafür bleibt der Leser, der das Skript selbst laufen lässt.

Exit 0, wenn jede Zahl gefunden oder erlaubt ist; 1 mit der Liste der übrigen; 2 bei falschem Aufruf.
"""
import re
import sys
from pathlib import Path

GROSS = 200_000  # Bytes; darüber warnt die Probe, weil eine Rohdatei fast jede Zahl enthält (Gegenprobe zu L#39)
LEER = "    "


def norm(s):
    for z in LEER:
        s = s.replace(z, "")
    return s


def lies(quellen):
    teile = []
    for q in quellen:
        p = Path(q)
        if p.is_dir():
            dateien = sorted(f for f in p.rglob("*") if f.suffix in (".json", ".md", ".txt") and f.is_file())
        elif p.is_file():
            dateien = [p]
        else:
            raise SystemExit("zahlenprobe: Quelle fehlt: %s" % q)
        for f in dateien:
            if f.stat().st_size > GROSS:
                print("zahlenprobe: große Quelle (%d kB), darin steht fast jede Zahl; besser die Tabelle oder die "
                      "Zusammenfassung daraus nennen: %s" % (f.stat().st_size // 1000, f), file=sys.stderr)
            teile.append(f.read_text(errors="replace"))
    roh = "\n".join(teile)
    # Tausender zusammenziehen (schmale Leerzeichen immer, gewöhnliche nur in der Gestalt 12 345); das Original bleibt
    eng = re.sub(r"(?<=\d)[\u202f\u00a0\u2009](?=\d{3}(?!\d))", "", roh)
    eng = re.sub(r"(?<![\d.,])\d{1,3}(?: \d{3})+(?!\d)", lambda m: m.group(0).replace(" ", ""), eng)
    return roh + "\n" + eng


def steht_in(zahl, quelle):
    """Die Zahl als ganze Zahl der Quelle, nicht als Teil einer längeren: 1108 steht nicht in 11085 und nicht in
    0.1108. Eine Zahl mit Nachkommastellen darf in der Quelle weitere Stellen haben (91.63 in 91.6333)."""
    k = norm(zahl)
    if re.search(r"[.,]", k):
        ganz, bruch = re.split(r"[.,]", k, maxsplit=1)
        muster = r"(?<![\d.,])%s[.,]%s\d*(?![.,]?\d)" % (re.escape(ganz), re.escape(bruch))
    else:
        muster = r"(?<![\d.,])%s(?!\d)(?![.,]\d)" % re.escape(k)
    return re.search(muster, quelle) is not None


def zahlen(text):
    text = re.sub(r"arXiv\s+\d{4}\.\d{4,5}", "", text)
    text = re.sub(r"\[[^\[\]]*\b(?:19|20)\d{2}[a-z]?\b[^\[\]]*\]", "", text)
    muster = r"(?<![\w.,])\d{1,3}(?:[    ]\d{3})+(?:[.,]\d+)?(?!\w)|(?<![\w.,])\d+(?:[.,]\d+)?(?!\w)"
    return sorted(set(re.findall(muster, text)), key=lambda z: (len(z), z))


def main(argv):
    args, von, bis, erlaubt = [], None, None, set()
    i = 1
    while i < len(argv):
        a = argv[i]
        if a in ("--von", "--bis", "--erlaubt") and i + 1 < len(argv):
            if a == "--von":
                von = argv[i + 1]
            elif a == "--bis":
                bis = argv[i + 1]
            else:
                erlaubt = {norm(z) for z in argv[i + 1].split(",") if z}
            i += 2
        else:
            args.append(a)
            i += 1
    if len(args) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    text = Path(args[0]).read_text()
    for marke, vorn in ((von, True), (bis, False)):
        if marke is not None:
            if marke not in text:
                print("zahlenprobe: Marke nicht im Text: %s" % marke, file=sys.stderr)
                return 2
            text = text.split(marke, 1)[1] if vorn else text.split(marke, 1)[0]
    quelle = lies(args[1:])
    alle = zahlen(text)
    fehlt, gerechnet = [], []
    for z in alle:
        k = norm(z)
        if steht_in(z, quelle):
            continue
        (gerechnet if k in erlaubt else fehlt).append(z)
    print("%d Zahlen; als gerechnet erlaubt: %s; nicht in den Quellen: %s"
          % (len(alle), ", ".join(gerechnet) or "keine", ", ".join(fehlt) or "keine"))
    return 1 if fehlt else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
