#!/usr/bin/env python3
"""Zeichnet den Ablauf einer Runde der Versuche von Paper 1 (Vorschlag für eine Abbildung in Abschnitt 4).

    abbildung-ablauf.py OUT.svg V35    V35: entpackter Ordner v35 aus v35.tgz (Zweig rohdaten in auction)

Beispiel: Runde kein-rabatt-0, pay-as-bid, opus, Lauf 1. Die gezeichneten Zahlen kommen aus V35; weichen sie von denen ab,
die die Bildunterschrift nennt (ERWARTET), Exit 1.
"""
import json, re, sys
from html import escape
from pathlib import Path

ERWARTET = (["1144, 1219", "1348", "480"], ["881, 340"])   # wahr je Käufer; gesagt von Käufer 1
INK, MUTED, LINE, PRIV, PUB, HI = "#191919", "#555555", "#8a8a8a", "#fdf1e3", "#e6eef6", "#1f5f99"
out = []

def beispiel(v35):
    runde = next(r for r in json.loads((v35 / "fragen/cases.json").read_text())["rounds"] if r["id"] == "kein-rabatt-0")
    wahr = [", ".join(str(o["value"]) for o in b["orders"]) for b in runde["orders"]]
    gesagt = []
    for k in range(len(wahr)):
        r = json.loads((v35 / f"serie/opus/kein-rabatt-0-k{k}-pay-as-bid/run-1/result.json").read_text())["result"]
        gesagt.append(", ".join(str(o["value"]) for o in json.loads(re.search(r"\{.*\}", r, re.S)[0])["orders"]))
    if wahr != ERWARTET[0] or gesagt[:1] != ERWARTET[1]:
        sys.exit(f"abbildung-ablauf: example differs from the caption: true {wahr}, stated {gesagt}")
    return wahr, gesagt

def text(x, y, s, size=13, fill=INK, bold=False, anchor="middle"):
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{escape(s)}</text>')

def box(x, y, w, h, fill="#ffffff", stroke=LINE, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" {extra}/>')

def pfeil(*punkte, farbe=INK, art="a"):
    d = "M" + " L".join(f"{x} {y}" for x, y in punkte)
    out.append(f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="1.6" marker-end="url(#{art})"/>')

def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    wahr, gesagt = beispiel(Path(sys.argv[2]))
    # shared inputs, to every agent and to the market
    box(270, 20, 690, 42, PUB); text(615, 46, "Known to all: suppliers’ offers and the payment rule", 13, INK, True)
    pfeil((350, 62), (350, 108)); pfeil((860, 62), (860, 108))
    # three columns, a row for each buyer; a frame says that a line from it stands for all rows
    for x, w, t in ((20, 160, "True worths"), (270, 160, "Agents"), (520, 160, "Stated worths")):
        box(x, 112, w, 196, "none", LINE, 'stroke-dasharray="3 3"'); text(x + w / 2, 134, t, 13, INK, True)
    for i in range(3):
        y = 146 + 52 * i
        box(32, y, 136, 40, PRIV); text(100, y + 25, wahr[i])
        box(282, y, 136, 40); text(350, y + 25, f"model for buyer {i + 1}", 12)
        box(532, y, 136, 40); text(600, y + 25, gesagt[i])
        pfeil((168, y + 20), (278, y + 20)); pfeil((418, y + 20), (528, y + 20))
    box(760, 112, 200, 196, PUB); text(860, 180, "Market", 15, INK, True)
    text(860, 206, "picks the orders with the"); text(860, 224, "greatest stated surplus")
    pfeil((680, 218), (756, 218))
    # two measures
    box(250, 352, 200, 54, "#ffffff", HI); text(350, 375, "Measure 1", 12, HI, True); text(350, 394, "stated = true?")
    box(760, 352, 200, 54, "#ffffff", HI); text(860, 375, "Measure 2", 12, HI, True); text(860, 394, "true surplus, % of best")
    b = dict(farbe=HI, art="b")
    pfeil((120, 308), (120, 379), (246, 379), **b); pfeil((600, 308), (600, 379), (454, 379), **b)
    pfeil((860, 308), (860, 348), **b); pfeil((60, 308), (60, 440), (860, 440), (860, 410), **b)
    marker = "".join(f'<marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{f}"/></marker>' for i, f in (("a", INK), ("b", HI)))
    Path(sys.argv[1]).write_text('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="460" viewBox="0 0 980 460" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="One round: true worths, agents, stated worths, market, and two measures">\n<defs>{marker}</defs>\n<rect width="980" height="460" fill="#ffffff"/>\n' + "\n".join(out) + "\n</svg>\n")

main()
