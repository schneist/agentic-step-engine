#!/usr/bin/env python3
"""Figure 5: was die Reparaturen aus Abschnitt 6.2 und 6.3 je Modell erreichen, mit Intervallen, und die Zählungen dazu.

    zeichnen.py AUCTION OUT.svg      AUCTION: Klon von auction auf boerse (nur Dateien unter agents/)

Links der Markt: die drei Regeln aus ../geldfluss/runden.jsonl, mittlere Zeitkosten aus mittel.jsonl (rechnen.py). Rechts die
Warteschlange, in der die Agenten handeln: Versuche 70 bis 72, Läufe 1 und 2 wie in Tabelle 6. Anteil am Optimum über alle
Runden-Läufe; Intervall: 95 % aus 2000 Ziehungen der Runden mit Zurücklegen (andere Ziehungen als in Appendix C).
Prüft: Der Pivot-Markt steht so in Tabelle 5, alle vier Arten rechts so in Tabelle 6; Tabelle 5 nennt den Unterschied zu mittleren
Zeitkosten je Runde einmal gezählt, und so gerechnet kommt er hier heraus; kleinster und größter Anteil mit mittleren
Zeitkosten stehen so im Text. Sonst Abbruch.
"""
import gzip, json, random, re, sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HIER, A = Path(__file__).resolve().parent, Path(sys.argv[1])
MODELLE = ["nova-pro", "kimi-k2.5", "deepseek-v3.2", "glm-5", "mistral-large-3", "qwen3-235b", "gpt-oss-120b", "gemma3-27b"]
INK, MUTED, BLAU, ORANGE, GRAU = "#191919", "#555555", "#257de0", "#d9601a", "#8a8a8a"
MARKT = [("pivot", "pivot rule", INK, "kreis"), ("pay-as-bid", "pay-as-bid", ORANGE, "raute"), ("list-price", "list prices", GRAU, "quadrat"), ("mittel", "average costs of time", BLAU, "dreieck")]
REIHE = [("C", "choose", BLAU, "ring"), ("S", "state", ORANGE, "raute_leer"), ("R", "choose, with room", BLAU, "kreis"), ("T", "state, with room", ORANGE, "raute")]

runden = json.loads((A / "agents/round40/vergleich.json").read_text())["rounds"]
OPT = {f"{r['config']}-{r['round']}": r["exchange"] for r in runden}; KEYS = sorted(OPT)
je = defaultdict(lambda: defaultdict(list))                              # (Modell, Art) -> Runde -> Überschüsse der Läufe
for z in map(json.loads, (HIER.parent / "geldfluss/runden.jsonl").read_text().splitlines()):
    if z["model"] in MODELLE:
        assert z["optimum"] == OPT[z["round"]], ("optimum", z["round"])
        je[z["model"], z["rule"]][z["round"]].append(z["surplus"])
for z in map(json.loads, (HIER / "mittel.jsonl").read_text().splitlines()):
    je[z["model"], "mittel"][z["round"]].append(z["surplus"])
wahr = defaultdict(dict)
for n in (70, 71, 72):
    for z in json.loads(gzip.decompress((A / f"agents/round{n}/serie.json.gz").read_bytes())):
        if z["run"] in (1, 2):
            je[z["model"], z["arm"]][z["round"]].append(z["surplus"]); wahr[z["round"]][z["run"]] = z["true"]

def anteil(d, auswahl):
    o = sum(OPT[k] * len(d.get(k, ())) for k in auswahl)
    return 100 * sum(sum(d.get(k, ())) for k in auswahl) / o if o else None

def punkt(m, art):
    d, rng = je[m, art], random.Random(f"{m}:{art}"); da = sorted(d)
    zug = sorted(anteil(d, rng.choices(da, k=len(da))) for _ in range(2000))
    return anteil(d, da), zug[50], zug[1949], sum(map(len, d.values())), len(da)

P = {(m, a): punkt(m, a) for m in MODELLE for a, *_ in MARKT + REIHE}
text_entwurf = (HIER.parent / "entwurf-paper1.md").read_text()

def tabelle(n):
    t = text_entwurf[text_entwurf.index(f"**Table {n}.**"):]
    return {z[0]: z[1:] for z in ([c.strip() for c in l.strip("|").split("|")] for l in re.search(r"(^\|.*\n)+", t, re.M)[0].splitlines()[2:])}
t5, t6 = tabelle(5), tabelle(6)
for m in MODELLE:
    assert f"{P[m, 'pivot'][0]:.2f}" == t5[m][0], ("Table 5, market", m, P[m, "pivot"][0], t5[m][0])
    assert [f"{P[m, a][0]:.2f}" for a in "CSRT"] == t6[m][:4], ("Table 6", m, [P[m, a][0] for a in "CSRT"], t6[m][:4])
    x, y = je[m, "pivot"], je[m, "mittel"]
    assert {k: len(v) for k, v in x.items()} == {k: len(v) for k, v in y.items()}, ("the same round-runs", m)
    d = 100 * sum(sum(x[k]) / len(x[k]) - sum(y[k]) / len(y[k]) for k in x) / sum(OPT[k] for k in x)
    assert f"{d:+.2f}" == t5[m][3].split()[0], ("Table 5, averages", m, d, t5[m][3])
mitte = [P[m, "mittel"][0] for m in MODELLE]
assert f"the market reaches {min(mitte):.2f} to {max(mitte):.2f} % of the optimum" in re.sub(r"\s+", " ", text_entwurf), ("range of the averages", min(mitte), max(mitte))
q40 = float(100 * sum(Fraction(r["queue"]["mean"]) for r in runden) / sum(OPT.values()))
q70 = 100 * sum(sum(v.values()) for v in wahr.values()) / sum(OPT[k] * len(v) for k, v in wahr.items())
assert (f"{q40:.2f}", f"{q70:.2f}") == ("96.24", "95.96"), (q40, q70)

print("| model | " + " | ".join(n for _, n, *_ in MARKT + REIHE) + " |\n|" + "---|" * 9)
for m in MODELLE:
    print(f"| {m} | " + " | ".join(f"{P[m, a][0]:.2f} ({P[m, a][1]:.2f} to {P[m, a][2]:.2f})" for a, *_ in MARKT + REIHE) + " |")
for name, arten, q in (("market", MARKT, q40), ("queue", REIHE, q70)):
    namen = {a: n for a, n, *_ in arten}
    best = {m: max(namen, key=lambda a: P[m, a][0]) for m in MODELLE}
    for a in namen:
        print(f"{name}: {namen[a]} is the highest of the four for {sum(b == a for b in best.values())} of 8 ({', '.join(m for m in MODELLE if best[m] == a) or 'none'}); "
              f"at most 5 points below its line of {q:.2f} for {sum(q - P[m, a][0] <= 5 for m in MODELLE)} of 8 ({', '.join(m for m in MODELLE if q - P[m, a][0] <= 5) or 'none'})")
    print(f"{name}: the highest of the four is at most 5 points below its line for {sum(q - P[m, best[m]][0] <= 5 for m in MODELLE)} of 8")

o = []
def text(x, y, s, anker="start", fill=INK, size=17, bold=False):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anker}" fill="{fill}"{" font-weight=" + chr(34) + "bold" + chr(34) if bold else ""}>{s}</text>')
def marke(art, x, y, f):
    raute = f'd="M{x:.1f} {y - 7:.1f}l7 7l-7 7l-7 -7z"'
    o.append({"kreis": f'<circle cx="{x:.1f}" cy="{y}" r="5.5" fill="{f}"/>', "ring": f'<circle cx="{x:.1f}" cy="{y}" r="5" fill="#fff" stroke="{f}" stroke-width="2.5"/>',
              "quadrat": f'<rect x="{x - 5:.1f}" y="{y - 5}" width="10" height="10" fill="{f}"/>', "raute": f'<path {raute} fill="{f}"/>',
              "raute_leer": f'<path {raute} fill="#fff" stroke="{f}" stroke-width="2.5"/>', "dreieck": f'<path d="M{x:.1f} {y - 7}l7 12h-14z" fill="{f}"/>'}[art])
OBEN, ZEILE, VON = 44, 72, min(0, 10 * int(min(p[1] for p in P.values()) // 10))
UNTEN = OBEN + ZEILE * len(MODELLE)
for i, (titel, arten, q) in enumerate((("a  Agents state to a market", MARKT, q40), ("b  Agents act in a queue", REIHE, q70))):
    x0 = 165 + 420 * i; sx = lambda v: x0 + (v - VON) / (100 - VON) * 375
    text(x0, 24, titel, bold=True, size=19)
    for j in range(0, len(MODELLE), 2):
        o.append(f'<rect x="{x0 - (155 if i == 0 else 20)}" y="{OBEN + ZEILE * j}" width="{(155 if i == 0 else 20) + 385}" height="{ZEILE}" fill="#f4f5f6"/>')
    for v in range(-100, 101, 20):
        if v >= VON:
            o.append(f'<path d="M{sx(v):.1f} {OBEN}V{UNTEN}" stroke="#dcdcdc"/>'); text(sx(v), UNTEN + 21, str(v).replace("-", "\u2212"), "middle", MUTED)
    o.append(f'<path d="M{sx(q):.1f} {OBEN}V{UNTEN}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    for j, m in enumerate(MODELLE):
        y0 = OBEN + ZEILE * j
        if i == 0: text(148, y0 + ZEILE / 2 + 6, m, "end")
        for k, (a, _, f, art) in enumerate(arten):
            y = y0 + 12 + 16 * k; mitte_, lo, hi, *_ = P[m, a]
            o.append(f'<path d="M{sx(lo):.1f} {y}H{sx(hi):.1f}" stroke="{f}" stroke-width="2" opacity="0.6"/>'); marke(art, sx(mitte_), y, f)
    text(x0 + 187, UNTEN + 45, "true surplus, % of the optimum", "middle")
    for k, (_, name, f, art) in enumerate(arten):
        x, y = x0 + (0, 150 if i == 0 else 0)[0] + (k % 2) * (150 if i == 0 else 200), UNTEN + 74 + 26 * (k // 2)
        marke(art, x + 8, y - 6, f); text(x + 22, y, name)
o.append(f'<path d="M165 {UNTEN + 122}h38" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>'); text(212, UNTEN + 128, "a queue in which every buyer chooses by its true figures")
H = UNTEN + 142
Path(sys.argv[2]).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{H}" viewBox="0 0 980 {H}" font-family="DejaVu Sans, Arial, sans-serif" role="img" '
    f'aria-label="What each repair reaches, per model, in % of the optimum">\n<rect width="980" height="{H}" fill="#ffffff"/>\n' + "\n".join(o) + "\n</svg>\n")
