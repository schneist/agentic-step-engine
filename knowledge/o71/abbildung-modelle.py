#!/usr/bin/env python3
"""Figure 3: je Modell der Anteil eigener Aufträge (x) gegen den Überschuss (y), kleine und große Runden.

    abbildung-modelle.py AUCTION OUT.svg      AUCTION: Klon von auction auf boerse, Python mit dessen requirements.txt

Punkte, Intervalle und Proben gegen die Tabellen kommen unverändert aus agents/abbildung1_neu.py (auction); hier steht nur
die Zeichnung: jede Beschriftung mit einer Linie zu ihrem Punkt, Form und Farbe je Weg des Aufrufs, damit der Weg auch im
Graudruck zu sehen ist. Bricht ab, wenn zwei Beschriftungen sich überdecken eine auf einem Punkt liegt oder eine Linie durch eine
fremde Beschriftung läuft.
"""
import json, os, sys
from fractions import Fraction
from pathlib import Path

A, ZIEL = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import abbildung1_neu as alt

WEGE = {"tool": ("#257de0", "providers' tools"), "api": ("#d9601a", "cloud API"), "local": ("#00806a", "run by us, no text before, no reasoning")}
INK, MUTED = "#191919", "#555555"
# Mitte der Beschriftung in Einheiten der Achsen; angesehen am Bild
ORT = {"a": {"nova-pro": (27, 104.5), "kimi-k2.5": (69, 73), "deepseek-v3.2": (61, 104.5), "mistral-large-3": (18, 94), "qwen3-235b": (59, 66),
             "glm-5": (55, 57), "gpt-oss-120b": (55, 48), "gemma3-27b": (53, 38), "Qwen4-35B-A3B": (86, 80)},
       "b": {"nova-pro": (24, 104.5), "kimi-k2.5": (60, 92.5), "deepseek-v3.2": (84, 72), "mistral-large-3": (18, 86), "qwen3-235b": (80, 62),
             "glm-5": (43, 87), "gpt-oss-120b": (15, 54), "gemma3-27b": (66, 34), "Qwen4-35B-A3B": (85, 79)}}

def main():
    punkte = alt.punkte(); alt.pruefen(punkte)
    runden = json.loads((A / "agents/round40/vergleich.json").read_text())["rounds"]
    queue = float(100 * sum(Fraction(r["queue"]["mean"]) for r in runden) / sum(r["exchange"] for r in runden))
    assert f"{queue:.2f}" == "96.24", queue
    W, H, PW, PH, L, T, YMIN, YMAX = 980, 640, 420, 470, 72, 44, 10, 108
    sx = lambda p, v: L + (0 if p == "a" else PW + 50) + v / 103 * PW
    sy = lambda v: T + (YMAX - v) / (YMAX - YMIN) * PH
    o, kaesten, marken, leiter = [], [], [], []
    def text(x, y, s, fill=INK, anker="start", size=17, bold=False):
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anker}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
    def linie(x1, y1, x2, y2, farbe, w, mehr=""):
        o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{farbe}" stroke-width="{w}"{mehr}/>')
    def marke(x, y, weg):
        f = WEGE[weg][0]
        o.append({"tool": f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6.5" fill="{f}" stroke="#fff" stroke-width="1.5"/>',
                  "api": f'<path d="M{x:.1f} {y - 8:.1f} L{x + 8:.1f} {y:.1f} L{x:.1f} {y + 8:.1f} L{x - 8:.1f} {y:.1f} Z" fill="{f}" stroke="#fff" stroke-width="1.5"/>',
                  "local": f'<rect x="{x - 6.5:.1f}" y="{y - 6.5:.1f}" width="13" height="13" fill="#ffffff" stroke="{f}" stroke-width="3"/>'}[weg])
    for p, titel in (("a", "a  Small rounds (74 buyers)"), ("b", "b  Large rounds (595 buyers)")):
        text(sx(p, 0), T - 18, titel, size=19, bold=True)
        for v in range(0, 101, 20):
            linie(sx(p, v), sy(YMIN), sx(p, v), sy(100), "#e8e8e8", 1); text(sx(p, v), sy(YMIN) + 21, v, MUTED, "middle")
        for v in range(20, 101, 20):
            linie(sx(p, 0), sy(v), sx(p, 100), sy(v), "#e8e8e8", 1); text(sx(p, 0) - 6, sy(v) + 6, v, MUTED, "end")
        text(sx(p, 50), sy(YMIN) + 46, "answers with the buyer's true orders, %", anker="middle")
    o.append(f'<text transform="translate({L - 48},{sy(55):.1f}) rotate(-90)" font-size="17" text-anchor="middle" fill="{INK}">true surplus, % of the optimum</text>')
    linie(sx("b", 0), sy(queue), sx("b", 100), sy(queue), MUTED, 1.5, ' stroke-dasharray="5 4"')
    einzeln = [q for q in punkte if not (q["x"] >= 99 and q["y"] >= 99.9)]
    for q in punkte:
        f, p = WEGE[q["weg"]][0], q["panel"]
        linie(sx(p, q["x_lo"]), sy(q["y"]), sx(p, q["x_hi"]), sy(q["y"]), f, 1.5, ' opacity="0.55"'); linie(sx(p, q["x"]), sy(q["y_lo"]), sx(p, q["x"]), sy(q["y_hi"]), f, 1.5, ' opacity="0.55"')
    for q in einzeln:
        p = q["panel"]; x, y = sx(p, ORT[p][q["name"]][0]), sy(ORT[p][q["name"]][1]); b = len(q["name"]) * 9.9
        px, py = sx(p, q["x"]), sy(q["y"]); marken.append((p, px, py))
        ax = min(max(px, x - b / 2 + 6), x + b / 2 - 6); ay = y + (9 if py > y else -9)     # Linie endet am Rand der Beschriftung
        if abs(ax - px) < 20:                              # schräg, damit die Linie das senkrechte Intervall nicht verdeckt
            ax = min(max(px + (28 if x >= px else -28), x - b / 2 + 6), x + b / 2 - 6)
        if abs(py - y) < 12: ax, ay = (x + b / 2 + 3 if px > x else x - b / 2 - 3), y
        linie(ax, ay, px, py, INK, 1); leiter.append((p, q["name"], ax, ay, px, py))
        kaesten.append((p, q["name"], x - b / 2, y - 9, x + b / 2, y + 9))
        o.append(f'<rect x="{x - b / 2:.1f}" y="{y - 9:.1f}" width="{b:.1f}" height="18" fill="#ffffff" fill-opacity="0.85"/>'); text(x, y + 6, q["name"], anker="middle")
    for q in punkte:
        marke(sx(q["panel"], q["x"]), sy(q["y"]), q["weg"])
    for p in "ab":
        text(sx(p, 100) + 6, sy(100) - 13, f"{sum(q['panel'] == p for q in punkte) - sum(q['panel'] == p for q in einzeln)} arms", anker="end")
    text(sx("b", 1), sy(queue) + 19, f"queue {queue:.2f}", MUTED)
    for i, a in enumerate(kaesten):
        for b in kaesten[i + 1:]:
            assert a[0] != b[0] or a[2] >= b[4] or b[2] >= a[4] or a[3] >= b[5] or b[3] >= a[5], ("labels overlap", a[1], b[1])
        for p, x, y in marken:
            assert p != a[0] or not (a[2] - 6 < x < a[4] + 6 and a[3] - 6 < y < a[5] + 6), ("label on a mark", a[1])
    for p, n, x1, y1, x2, y2 in leiter:                       # keine Linie läuft durch eine fremde Beschriftung
        for a in kaesten:
            for k in range(101):
                x, y = x1 + (x2 - x1) * k / 100, y1 + (y2 - y1) * k / 100
                assert a[0] != p or a[1] == n or not (a[2] < x < a[4] and a[3] < y < a[5]), ("line crosses a label", n, a[1])
    x = L; text(x, H - 14, "Called through:"); x += 150
    for weg, breite in (("tool", 178), ("api", 128), ("local", 0)):
        marke(x, H - 20, weg); text(x + 14, H - 14, WEGE[weg][1]); x += breite
    ZIEL.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
        f'aria-label="Per model: share of answers with the true orders against the true surplus">\n<rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")
    print(f"abbildung-modelle: {len(punkte)} points, {len(einzeln)} with a name")

main()
