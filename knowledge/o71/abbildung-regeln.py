#!/usr/bin/env python3
"""Zeichnet die drei Zahlungsregeln an einem gebauten Beispiel: drei Käufer, Kapazität für zwei Läufe, eine Zuteilung, drei Rechnungen.

    abbildung-regeln.py AUCTION OUT.svg     AUCTION: Klon von auction auf boerse, Python mit dessen requirements.txt

Zuteilung und Zahlungen kommen aus dem Löser und den Zahlungen des Artikels (agents/melden_gross.py). Bricht ab, wenn sie nicht
gleich dem sind, was von Hand folgt (ZEILEN), oder wenn eine andere ganze Meldung unter pivot mehr bringt als die wahre.
"""
import copy, os, sys
from pathlib import Path

ZIEL = Path(sys.argv[2]).resolve(); A = Path(sys.argv[1]).resolve(); sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import melden_gross as mg

WERT, PREIS, PLAETZE, KURZ, LANG = {"A": 100, "B": 80, "C": 50}, 20, 2, 60, 90
REGELN = [("list-price", "List prices", "pay the supplier’s price", "Overstating can pay off"), ("pay-as-bid", "Pay-as-bid", "pay what you state", "Understating can pay off"),
          ("pivot", "Pivot rule", "pay what your run costs others", "Neither ever pays off")]
ZEILEN = {"list-price": (20, 20, 0, 20, 20), "pay-as-bid": (100, 80, 0, 60, 90), "pivot": (50, 50, 0, 50, 80)}   # von Hand: A, B, C; A bei Meldung 60; C bei Meldung 90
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
    print(f"served {sorted(dran)}, surplus {summe}; under pivot none of {faelle} statements (1 to 150 for each buyer, the others truthful) is better than the truth\n")
    print("| rule | A pays | B pays | C pays | buyers keep | coordinator keeps | supplier gets | A pays when it states 60 | C pays when it states 90 |\n|---|---|---|---|---|---|---|---|---|")
    for k, name, *_ in REGELN:
        z = zahlt[k]; ein = sum(z.values()); print(f"| {name} | {z['A']} | {z['B']} | {z['C']} | {180 - ein} | {ein - 2 * PREIS} | {2 * PREIS} | {kurz[2][k]['A']} | {lang[2][k]['C']} |")
    INK, MUTED, BLAU, ORANGE, GRAU, o = "#191919", "#555555", "#257de0", "#e8722c", "#8a8a8a", []
    def text(x, y, s, fill=INK, bold=False, size=17, anker="start", hof=False):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anker}"{f' stroke="{ORANGE}" stroke-width="7" paint-order="stroke"' if hof else ""}{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    def streifen(x, y, w, h):                                # Orange und Grau haben im Graudruck dieselbe Helligkeit
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#s)"/>')
    def kasten(x, y, w, h, farbe, op=1, rand=None):
        if h > 0: o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{farbe}" fill-opacity="{op}"' + (f' stroke="{rand}" stroke-width="1.5" stroke-dasharray="5 4"' if rand else "") + "/>")
    text(16, 26, "1  The situation: three runs wanted, capacity for two", bold=True, size=20)
    text(16, 52, f"Each buyer wants one run. The supplier asks {PREIS} for a run.", MUTED)
    for i, (b, w) in enumerate(WERT.items()):                # oben nur Wert und Kapazität, keine Meldung
        y = 72 + 32 * i
        text(16, y + 17, f"Buyer {b}"); kasten(96, y, 3 * w, 22, "#5b6f86"); text(96 + 3 * w + 10, y + 17, f"worth {w}")
    for y, name, n, farbe in ((72, f"Wanted: {len(WERT)}", len(WERT), "#5b6f86"), (118, f"Capacity: {PLAETZE}", PLAETZE, GRAU)):
        text(652, y + 24, name)
        for i in range(n):
            kasten(790 + 60 * i, y, 50, 36, farbe)
            if n == len(WERT): text(815 + 60 * i, y + 24, "ABC"[i], "#ffffff", True, anker="middle")
    text(16, 206, "2  What the buyers state, and what the rule makes them pay", bold=True, size=20)
    text(16, 232, "All state their true worth: A and B are served, C is not. Only the bill depends on the rule.", MUTED)
    BASIS, F = 496, 1.7
    text(16, 572, "If one buyer alone states another worth (when C states 90, it is served instead of B):", MUTED)
    for i, (k, name, satz, folge) in enumerate(REGELN):
        x0 = 16 + 326 * i; z = zahlt[k]
        text(x0, 272, name, bold=True, size=19); text(x0, 296, satz, MUTED)
        for j, b in enumerate(WERT):
            x = x0 + 14 + 96 * j; w, p = WERT[b], z[b]; y = BASIS
            if b in dran:
                for h, farbe in ((PREIS, GRAU), (p - PREIS, ORANGE), (w - p, BLAU)):
                    y = round(y - F * h, 1); kasten(x, y, 66, round(F * h, 1), farbe)
                    if farbe == ORANGE and h > 0: streifen(x, y, 66, round(F * h, 1))
                    if h > 10: text(x + 33, round(y + F * h / 2 + 6, 1), str(h), "#ffffff" if farbe == BLAU else INK, True, anker="middle", hof=farbe == ORANGE)
            else:
                kasten(x, y - F * w, 66, F * w, "#ffffff", 1, "#5b6f86")
                text(x + 33, y - F * w / 2, "not", MUTED, anker="middle"); text(x + 33, y - F * w / 2 + 19, "served", MUTED, anker="middle")
            text(x + 33, BASIS + 22, b, bold=True, anker="middle"); text(x + 33, BASIS + 43, f"pays {p}", bold=True, anker="middle")
        if k == "pivot":                                     # die Rechnung von A und B reicht bis zum Wert von C
            y = BASIS - F * WERT["C"]; o.append(f'<path d="M{x0} {y} H{x0 + 206}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
            text(x0 + 239, y - 10, "C’s worth", anker="middle")
        mehr = {"A": z["A"] - kurz[2][k]["A"], "C": WERT["C"] - lang[2][k]["C"]}     # gegenüber der Wahrheit: A bleibt bedient, C wird es erst
        wort = lambda v: f"gains {v}" if v >= 0 else f"loses {-v}"
        kasten(x0 - 2, 584, 308, 92, "#f1f3f5"); text(x0 + 8, 608, f"A states {KURZ}, pays {kurz[2][k]['A']}: {wort(mehr['A'])}")
        text(x0 + 8, 634, f"C states {LANG}, pays {lang[2][k]['C']}: {wort(mehr['C'])}"); text(x0 + 8, 664, folge, bold=True)
        print(f"{name}: against the truth A {mehr['A']:+d}, C {mehr['C']:+d}; {folge}")
        if (mehr["A"] > 0, mehr["C"] > 0) != {"Overstating": (False, True), "Understating": (True, False), "Neither": (False, False)}[folge.split()[0]]:
            sys.exit(f"regeln: the conclusion does not follow: {name}")
    text(964, 709, "gains, loses: against the truth", MUTED, anker="end")
    for x, farbe, s in ((16, BLAU, "buyer keeps"), (166, ORANGE, "coordinator keeps"), (380, GRAU, "supplier gets")):
        kasten(x, 696, 14, 14, farbe); text(x + 22, 709, s)
        if farbe == ORANGE: streifen(x, 696, 14, 14)
    ZIEL.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="980" height="724" viewBox="0 0 980 724" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        'aria-label="One award, three bills: list prices, pay-as-bid and the pivot rule">\n<rect width="980" height="724" fill="#ffffff"/>\n<defs><pattern id="s" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="2.5" height="8" fill="#ffffff" fill-opacity="0.75"/></pattern></defs>\n' + "\n".join(o) + "\n</svg>\n")

main()
