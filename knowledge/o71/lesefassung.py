#!/usr/bin/env python3
"""Lesefassung eines Entwurfs: nach jedem Absatz seine Botschaft und der Grund, warum er im Text steht.

    lesefassung.py absaetze ENTWURF            druckt jeden Absatz mit Kennung (P-xxxxxx, aus dem Wortlaut)
    lesefassung.py bauen ENTWURF NOTIZEN ZIEL.md  setzt die Notizen ein

NOTIZEN: je Absatz eine Zeile „P-xxxxxx | Botschaft | Grund“, wahlweise „ | Frage an den Leser“; Zeilen mit # zählen nicht.
Ein Absatz ist ein Block zwischen Leerzeilen von „## Abstract“ bis „## Declarations“; ein Listenpunkt, ein Satz (Proposition)
und eine Tabelle oder Abbildung mit ihrer Unterschrift zählen je einmal, Überschriften (auch fett gesetzte Zeilen) nicht.
Exit 1, wenn ein Absatz keine Notiz hat oder eine Notiz keinen Absatz (der Text wurde seither geändert).
"""
import hashlib, re, sys
from pathlib import Path

def bloecke(text):
    """(Kennung oder None, Text) der Reihe nach; None: Überschrift, Trennlinie, leer oder außerhalb des Bereichs."""
    out, drin = [], False
    for b in re.split(r"\n[ \t]*\n", text):
        if b.startswith("## "):
            drin = b.startswith("## Abstract") or (drin and not b.startswith("## Declarations"))
        teile = [b]
        if drin and re.match(r"(- |\d+\. )", b):
            teile = re.split(r"\n(?=- |\d+\. )", b)
        for t in teile:
            s = t.strip()
            if not drin or not s or s.startswith("#") and "\n" not in s or set(s) <= set("-") or re.fullmatch(r"\*\*[^*]+\*\*", s):
                out.append([None, t])
            else:
                out.append(["P-" + hashlib.sha256(" ".join(s.split()).encode()).hexdigest()[:6], t])
    # a caption belongs to the table or picture next to it
    for i in range(len(out) - 1):
        a, b = out[i][1].strip(), out[i + 1][1].strip()
        if out[i][0] and out[i + 1][0] and (a.startswith("**Table") and b.startswith("|") or a.startswith("![")):
            out[i][0] = None
    return out

def main(argv):
    if len(argv) == 2 and argv[0] == "absaetze":
        for k, t in bloecke(Path(argv[1]).read_text()):
            print(f"[{k or '-'}] {t.strip()}\n")
        return 0
    if len(argv) != 4 or argv[0] != "bauen":
        print(__doc__, file=sys.stderr); return 2
    notiz = {}
    for z in Path(argv[2]).read_text().splitlines():
        if z.strip() and not z.startswith("#"):
            k, *rest = [x.strip() for x in z.split(" | ")]
            if len(rest) not in (2, 3) or k in notiz:
                print(f"lesefassung: Zeile nicht lesbar oder doppelt: {z}", file=sys.stderr); return 1
            notiz[k] = rest
    bl = bloecke(Path(argv[1]).read_text()); da = {k for k, _ in bl if k}
    fehlt, zuviel = [k for k, _ in bl if k and k not in notiz], [k for k in notiz if k not in da]
    if fehlt or zuviel:
        print(f"lesefassung: ohne Notiz: {fehlt}; Notiz ohne Absatz: {zuviel}", file=sys.stderr); return 1
    out, n = [], 0
    for k, t in bl:
        out.append(t)
        if k:
            n += 1; m, w, *f = notiz[k]
            out.append(f'<div class="notiz">\n<b>{n} · Message:</b> {m}<br><b>Why it is here:</b> {w}' + (f"<br><b>Question for you:</b> {f[0]}" if f else "") + "\n</div>")
    Path(argv[3]).write_text("\n\n".join(out) + "\n"); print(n, "paragraphs with a note"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
