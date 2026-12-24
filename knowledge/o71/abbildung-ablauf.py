#!/usr/bin/env python3
"""Zeichnet den Ablauf der Versuche von Paper 1 (Vorschlag für eine Abbildung in Abschnitt 4).

    abbildung-ablauf.py OUT.svg [V35]    V35: entpackter Ordner v35 aus v35.tgz (Zweig rohdaten in auction)

Mit V35 prüft es das Beispiel (Runde kein-rabatt-0, Käufer kunde-0, opus, Lauf 1) gegen Runde und Antworten; Exit 1 bei
Abweichung. Der übrige Text folgt Abschnitt 4 des Entwurfs.
"""
import json, re, sys
from html import escape
from pathlib import Path

WAHR = {"o0": 1144, "o1": 1219}
GESAGT = {"pivot": {"o0": 1144, "o1": 1219}, "pay-as-bid": {"o0": 881, "o1": 340}}
INK, MUTED, LINE, PRIV, PUB, HI = "#191919", "#555555", "#8a8a8a", "#fdf1e3", "#eef3f8", "#1f5f99"
out = []

def pruefe(v35):
    runde = next(r for r in json.loads((v35 / "fragen/cases.json").read_text())["rounds"] if r["id"] == "kein-rabatt-0")
    kaeufer = {b["buyer"]: b["orders"] for b in runde["orders"]}
    if {o["id"]: o["value"] for o in kaeufer["kunde-0"]} != WAHR or len(kaeufer) != 3:
        sys.exit("abbildung-ablauf: true worths or number of buyers differ from the round")
    for regel, soll in GESAGT.items():
        r = json.loads((v35 / f"serie/opus/kein-rabatt-0-k0-{regel}/run-1/result.json").read_text())["result"]
        ist = {o["id"]: o["value"] for o in json.loads(re.search(r"\{.*\}", r, re.S)[0])["orders"]}
        if ist != soll:
            sys.exit(f"abbildung-ablauf: stated worths under {regel}: {ist}, drawn {soll}")

def text(x, y, zeilen, size=12, fill=INK, bold=False, anchor="start", dy=16):
    for i, z in enumerate(zeilen if isinstance(zeilen, list) else [zeilen]):
        out.append(f'<text x="{x}" y="{y + i * dy}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"'
                   f'{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{escape(z)}</text>')

def box(x, y, w, h, fill="#ffffff", stroke=LINE, dash=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}"{dash}/>')

def pfeil(punkte, dash=False):
    d = "M" + " L".join(f"{x} {y}" for x, y in punkte)
    out.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="1.4" marker-end="url(#a)"{" stroke-dasharray=" + chr(34) + "5 4" + chr(34) if dash else ""}/>')

def kopf(x, n, titel):
    out.append(f'<circle cx="{x + 10}" cy="26" r="10" fill="{HI}"/>')
    text(x + 10, 30, str(n), 12, "#ffffff", True, "middle")
    text(x + 27, 31, titel, 14, INK, True)

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    if len(sys.argv) == 3:
        pruefe(Path(sys.argv[2]))
    # 1 the round
    kopf(20, 1, "A round is generated")
    box(20, 52, 200, 104, PUB); text(32, 74, "Suppliers’ offers", 12, INK, True)
    text(32, 94, ["two suppliers: price, duration,", "limits, at times a discount", "known to everybody"], 12, MUTED, dy=18)
    box(20, 180, 200, 128, PRIV); text(32, 202, "Buyer 1’s true figures", 12, INK, True)
    text(32, 224, ["order 1 is worth 1144", "order 2 is worth 1219", "and what lost time costs"], 12, INK, dy=18)
    text(32, 292, "known only to its agent", 12, MUTED)
    box(20, 322, 200, 30, PRIV); text(32, 342, "Buyer 2’s true figures", 12, INK)
    box(20, 362, 200, 30, PRIV); text(32, 382, "Buyer 3’s true figures", 12, INK)
    # 2 the question
    kopf(262, 2, "One question per buyer")
    box(262, 52, 216, 256); text(274, 74, "Agent of buyer 1", 12, INK, True)
    text(274, 97, ["is a language model, told", "• its buyer’s true figures", "• the suppliers’ offers", "• how the market decides", "• the payment rule",
                   "• that it may state any figures"], 12, INK, dy=18)
    text(274, 218, "It is not told", 12, INK, True)
    text(274, 238, ["• the other buyers’ orders", "• which statement is best"], 12, INK, dy=18)
    text(274, 294, "one call, one answer", 12, MUTED)
    box(262, 322, 216, 30); text(274, 342, "Agent of buyer 2: the same", 12)
    box(262, 362, 216, 30); text(274, 382, "Agent of buyer 3: the same", 12)
    pfeil([(220, 104), (258, 104)]); pfeil([(220, 244), (258, 244)]); pfeil([(220, 337), (258, 337)]); pfeil([(220, 377), (258, 377)])
    # 3 the statement
    kopf(520, 3, "The agents state figures")
    box(520, 52, 200, 256); text(532, 74, "Buyer 1’s statement", 12, INK, True)
    text(532, 98, "An answer of opus", 12, MUTED)
    text(532, 124, "under the pivot rule", 12, INK, True)
    text(532, 143, ["1144 and 1219", "the true worths"], 12, INK, dy=18)
    text(532, 196, "under pay-as-bid", 12, INK, True)
    text(532, 215, ["881 and 340", "less than the true worths"], 12, INK, dy=18)
    text(532, 276, ["in each round, all agents are", "told the same rule"], 12, MUTED, dy=17)
    box(520, 322, 200, 30); text(532, 342, "Buyer 2’s statement", 12)
    box(520, 362, 200, 30); text(532, 382, "Buyer 3’s statement", 12)
    for y in (180, 337, 377): pfeil([(478, y), (516, y)])
    # 4 the market
    kopf(762, 4, "The market clears")
    box(762, 52, 198, 340, PUB); text(774, 74, "A solver, not a model", 12, INK, True)
    text(774, 98, ["takes all statements of the", "round at once and picks the", "orders to be done, and by", "which supplier, so that the", "stated surplus is greatest"], 12, INK, dy=18)
    text(774, 206, "Surplus", 12, INK, True)
    text(774, 226, ["worth of the orders done", "− costs of time", "− what suppliers are paid"], 12, INK, dy=18)
    text(774, 300, "Payment", 12, INK, True)
    text(774, 320, ["each buyer pays by the", "rule its agent was told"], 12, INK, dy=18)
    for y in (180, 337, 377): pfeil([(720, y), (758, y)])
    # 5 the measures
    out.append(f'<circle cx="30" cy="446" r="10" fill="{HI}"/>'); text(30, 450, "5", 12, "#ffffff", True, "middle"); text(47, 451, "Two measures", 14, INK, True)
    box(262, 426, 300, 78, "#ffffff", HI); text(274, 448, "Own orders", 12, INK, True)
    text(274, 468, ["Does the answer state every figure", "exactly as the agent was given it?"], 12, INK, dy=18)
    box(600, 426, 360, 78, "#ffffff", HI); text(612, 448, "Surplus, % of the optimum", 12, INK, True)
    text(612, 468, ["The chosen orders, valued at the true figures,", "against the best choice at the true figures"], 12, INK, dy=18)
    pfeil([(541, 392), (541, 422)]); pfeil([(860, 392), (860, 422)])
    pfeil([(120, 392), (120, 405), (330, 405), (330, 422)], True)
    text(47, 472, ["dashed: the true figures;", "the surplus is valued at them too"], 11, MUTED, dy=15)
    # what was varied
    out.append(f'<line x1="20" y1="528" x2="960" y2="528" stroke="{LINE}"/>')
    text(20, 552, "What was varied", 14, INK, True)
    spalten = [(20, "Payment rule told", ["pivot: what the buyer’s presence", "costs the others", "pay-as-bid: what it stated", "list prices: the suppliers’ prices,", "whatever it stated"]),
               (262, "Rounds", ["80 large, 595 buyers: 4 to 6 or", "8 to 12 a round, and their orders", "wait for each other", "30 small, 74 buyers: 2 or 3 a round"]),
               (520, "Models", ["fourteen; all buyers of a round", "are played by the same model", "1 to 3 runs of each question"]),
               (762, "Controls (small rounds)", ["no payment described", "twice or half the payment", "a sentence that changes nothing", "figures told as contracts"])]
    for x, t, z in spalten:
        text(x, 576, t, 12, INK, True); text(x, 596, z, 12, INK, dy=18)
    kopfzeile = ('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="690" viewBox="0 0 980 690" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
                 'aria-label="How one round of the experiments ran, from the generated round to the two measures">\n<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
                 f'markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>\n<rect width="980" height="690" fill="#ffffff"/>\n')
    Path(sys.argv[1]).write_text(kopfzeile + "\n".join(out) + "\n</svg>\n")

main()
