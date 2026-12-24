#!/usr/bin/env python3
"""Zeichnet die drei Zahlungsregeln an einem gebauten Beispiel: drei Käufer, zwei Plätze, eine Zuteilung, drei Rechnungen.

    abbildung-regeln.py AUCTION OUT.svg     AUCTION: Klon von auction auf boerse, Python mit dessen requirements.txt

Zuteilung und Zahlungen kommen aus dem Löser und den Zahlungen des Artikels (agents/melden_gross.py). Bricht ab, wenn sie nicht
gleich dem sind, was von Hand folgt (ZEILEN), oder wenn eine andere ganze Meldung unter pivot mehr bringt als die wahre.
"""
import copy, os, sys
from pathlib import Path

ZIEL = Path(sys.argv[2]).resolve(); A = Path(sys.argv[1]).resolve(); sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import melden_gross as mg

WERT, PREIS, PLAETZE, KURZ, LANG = {"A": 100, "B": 80, "C": 50}, 10, 2, 60, 90
REGELN = [("list-price", "List prices", "pay the supplier’s price", "Overstating pays off"), ("pay-as-bid", "Pay-as-bid", "pay what you state", "Understating pays off"),
          ("pivot", "Pivot rule", "pay what your place costs others", "Neither pays off")]
ZEILEN = {"list-price": (10, 10, 0, 10, 10), "pay-as-bid": (100, 80, 0, 60, 90), "pivot": (50, 50, 0, 50, 80)}   # von Hand: A, B, C; A bei Meldung 60; C bei Meldung 90
GEBOT = [{"auction": mg.regeln.AUCTION["id"], "bidder": "gross", "exclusive": [], "rules": [],
          "items": {"bericht": {"attributes": {"millis": 1000, "success-ppm": 900000}, "max": PLAETZE, "price": PREIS}}}]
RUNDE = {"bids": GEBOT, "orders": [{"auction": GEBOT[0]["auction"], "buyer": b.lower(), "orders": [{"id": "o0", "value": w, "workflow": "nur-bericht"}]} for b, w in WERT.items()]}

def rechnen(meldung):
    """Meldungen je Käufer -> (erledigt, Überschuss nach den Meldungen, Zahlungen je Regel)."""
    r = copy.deepcopy(RUNDE)
    for o in r["orders"]:
        o["orders"][0]["value"] = meldung[o["buyer"].upper()]
    _, _, orders, award = mg.cleared(r["bids"], r["orders"])
    dran = {x["buyer"].upper() for x in award["orders"] if x["accepted"]}
    return dran, award["surplus"], {k: {b: mg.pivot_payment(r["bids"], orders, award, n) if k == "pivot" else mg.payment(r, n, k, award, orders) for n, b in enumerate(WERT)} for k, *_ in REGELN}

def main():
    dran, summe, zahlt = rechnen(WERT); kurz = rechnen({**WERT, "A": KURZ}); lang = rechnen({**WERT, "C": LANG})
    if dran != {"A", "B"} or kurz[0] != dran or lang[0] != {"A", "C"}:
        sys.exit(f"regeln: other buyers served: {dran}, {kurz[0]}, {lang[0]}")
    for k, *_ in REGELN:
        ist = (*zahlt[k].values(), kurz[2][k]["A"], lang[2][k]["C"])
        if ist != ZEILEN[k]:
            sys.exit(f"regeln: the payments are not those worked out by hand: {k} {ist}, by hand {ZEILEN[k]}")
    gewinn = lambda b, d, z: (WERT[b] if b in d else 0) - z["pivot"][b]
    faelle = 0
    for b in WERT:
        for m in range(1, 151):
            d, _, z = rechnen({**WERT, b: m}); faelle += 1
            if gewinn(b, d, z) > gewinn(b, dran, zahlt):
                sys.exit(f"regeln: under pivot {b} gains by stating {m}")
    print(f"served {sorted(dran)}, surplus {summe}; under pivot none of {faelle} other statements (1 to 150 for each buyer, the others truthful) is better than the truth\n")
    print("| rule | A pays | B pays | C pays | buyers keep | exchange keeps | supplier gets | A pays when it states 60 | C pays when it states 90 |\n|---|---|---|---|---|---|---|---|---|")
    for k, name, *_ in REGELN:
        z = zahlt[k]; ein = sum(z.values()); print(f"| {name} | {z['A']} | {z['B']} | {z['C']} | {180 - ein} | {ein - 20} | 20 | {kurz[2][k]['A']} | {lang[2][k]['C']} |")
    INK, MUTED, BLAU, ORANGE, GRAU, o = "#191919", "#555555", "#257de0", "#e8722c", "#8a8a8a", []
    def text(x, y, s, fill=INK, bold=False, size=17, anker="start"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anker}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    def kasten(x, y, w, h, farbe, op=1, rand=None):
        if h > 0: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{farbe}" fill-opacity="{op}"' + (f' stroke="{rand}" stroke-width="1.5" stroke-dasharray="5 4"' if rand else "") + "/>")
    text(16, 26, "1  The market decides who is served", bold=True, size=20)
    text(16, 52, "Three buyers want one place each and state their true worths. The supplier has two, at 10 each.", MUTED)
    for i, (b, w) in enumerate(WERT.items()):
        y, an = 72 + 32 * i, b in dran
        text(16, y + 17, f"Buyer {b}"); kasten(96, y, 3 * w, 22, "#5b6f86" if an else "#ffffff", 1, None if an else "#5b6f86")
        text(96 + 3 * w + 10, y + 17, f"states {w}: " + ("served" if an else "not served"), bold=an)
    for y, name, n in ((72, f"Wanted: {len(WERT)}", len(WERT)), (118, f"Supply: {PLAETZE}", PLAETZE)):      # Nachfrage über Angebot
        text(668, y + 24, name, bold=True)
        for i in range(len(WERT)):
            x = 790 + 60 * i; da = i < n and i < PLAETZE
            if i < n:
                kasten(x, y, 50, 36, ("#5b6f86" if y == 72 else GRAU) if da else "#ffffff", 1, None if da else "#5b6f86")
            if y == 72: text(x + 25, y + 24, "ABC"[i], "#ffffff" if da else INK, True, anker="middle")
    text(935, 133, "none", MUTED, anker="middle"); text(935, 152, "left", MUTED, anker="middle")
    text(16, 206, "2  The rule decides what the served buyers pay", bold=True, size=20)
    BASIS, F = 462, 1.7
    for i, (k, name, satz, folge) in enumerate(REGELN):
        x0 = 16 + 326 * i; z = zahlt[k]
        text(x0, 238, name, bold=True, size=19); text(x0, 262, satz, MUTED)
        for j, b in enumerate("AB"):
            x = x0 + 118 * j + 18; w, p = WERT[b], z[b]; y = BASIS
            for h, farbe in ((PREIS, GRAU), (p - PREIS, ORANGE), (w - p, BLAU)):
                y = round(y - F * h, 1); kasten(x, y, 64, round(F * h, 1), farbe)
                if h > 10: text(x + 32, round(y + F * h / 2 + 6, 1), str(h), "#ffffff" if farbe == BLAU else INK, True, anker="middle")
            text(x + 32, BASIS + 22, f"{b} pays {p}", bold=True, anker="middle")
        if k == "pivot":
            y = BASIS - F * WERT["C"]; o.append(f'<path d="M{x0} {y} H{x0 + 210}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
            text(x0 + 216, y - 4, "C’s"); text(x0 + 216, y + 16, "worth")
        mehr = {"A": z["A"] - kurz[2][k]["A"], "C": WERT["C"] - lang[2][k]["C"]}     # gegenüber der Wahrheit: A bleibt bedient, C wird es erst
        wort = lambda v: f"gains {v}" if v >= 0 else f"loses {-v}"
        kasten(x0 - 2, 500, 308, 92, "#f1f3f5"); text(x0 + 8, 524, f"A states {KURZ}, pays {kurz[2][k]['A']}: {wort(mehr['A'])}")
        text(x0 + 8, 550, f"C states {LANG}, pays {lang[2][k]['C']}: {wort(mehr['C'])}"); text(x0 + 8, 580, folge, bold=True)
        print(f"{name}: against the truth A {mehr['A']:+d}, C {mehr['C']:+d}; {folge}")
        if (mehr["A"] > 0, mehr["C"] > 0) != {"Overstating": (False, True), "Understating": (True, False), "Neither": (False, False)}[folge.split()[0]]:
            sys.exit(f"regeln: the conclusion does not follow: {name}")
    text(964, 625, "gains, loses: against the truth", MUTED, anker="end")
    for x, farbe, s in ((16, BLAU, "buyer keeps"), (166, ORANGE, "exchange keeps"), (346, GRAU, "supplier gets")):
        kasten(x, 612, 14, 14, farbe); text(x + 22, 625, s)
    ZIEL.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="640" viewBox="0 0 980 640" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        'aria-label="One award, three bills: list prices, pay-as-bid and the pivot rule">\n<rect width="980" height="640" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")

main()
