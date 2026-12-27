#!/usr/bin/env python3
"""Prüft, was der Artikel aus diesem Ordner sagt, und druckt die Tabellen S29 und S30. Kein Modellaufruf.

    artikel.py AUCTION ROH [ENTWURF ZUSATZ]      AUCTION, ROH wie bei fall.py; ohne Angabe die beiden Dateien im Ordner darüber

Tabelle S29 und der Absatz „What the agents write as a reason“: Anteile in ganzen Prozent aus den Rohantworten, die Anzahlen der
Antworten mit zu niedrigen Kosten der Zeit gleich denen von zaehlen.py. Tabelle S30: die Muster gegen hand.tsv und hand-leser.tsv. Kasten 1: jede Zeile steht im Wortlaut in der gesendeten Frage oder in der Antwort, in dieser
Reihenfolge; „[…]“ kennzeichnet jede Auslassung, auch am Rand einer Zeile. Einleitung und Unterschrift von Figure 2: die Beträge aus
fall.py. Exit 1 mit dem Grund, wenn etwas nicht so im Text steht.
"""
import json, re, subprocess, sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
A, ROH = sys.argv[1], Path(sys.argv[2])
ENTWURF, ZUSATZ = (Path(sys.argv[i]) if len(sys.argv) > i else HIER.parent / n for i, n in ((3, "entwurf-paper1.md"), (4, "zusatz-paper1.md")))
flach = lambda t: " ".join(t.split())
roh_e = ENTWURF.read_text(); e, z = flach(roh_e), ZUSATZ.read_text()
fehler = []


def steht(satz, wo, was):
    if satz not in wo:
        fehler.append(f"{was}: not in the text: {satz[:160]}")


# Tabelle S29: Anteile der Begründungen, die davon sprechen, mit den Mustern von zaehlen.py. Eine wahre Meldung zählt nur, wenn der
# Käufer Kosten der Zeit hat; ohne sie kann er keine zu niedrig melden (zehntes Lesen, Punkt 1).
sys.path[:0] = [str(HIER), A + "/agents", A]
import planer, zaehlen  # noqa: E402
runden = planer.draw_gross(json.loads((Path(A) / "agents/round40/spec.json").read_text()))
zeit = {(r["id"], n): any("waiting" in o or "deadline" in o for o in b["orders"]) for r in runden for n, b in enumerate(r["orders"])}
assert len(zeit) == 595
g, modelle, d = "the eight", zaehlen.ACHT + ["the eight"], {}
for m, r in zaehlen.zeilen(Path(A)):
    hat = zeit[(r["round"], int(re.search(r"-k(\d+)-", r["case"])[1]))]
    assert hat or not r["timeDown"], r["case"]
    if hat and (r["timeDown"] or r["honest"]):
        satz = (zaehlen.grund(ROH, m, r["case"], r["run"]) or "").lower()
        t = {k for k, mu in zaehlen.MUSTER if mu.search(satz)} or {"0"}
        for x in (m, g):
            c = d.setdefault((r["rule"], bool(r["timeDown"]), x), dict.fromkeys("nZBH0", 0))
            for k in t | {"n"}:
                c[k] += 1
rows = [[x.strip() for x in l.strip("|\n").split("|")] for l in (HIER / "README.md").read_text().splitlines() if l.startswith("| ")]
for r in rows:  # zweiter Weg: die Anzahlen, die zaehlen.py druckt und im README prüft
    k = {"Pivot rule": "pivot", "Pay-as-bid": "pay-as-bid", "List prices": "list-price"}.get(r[0])
    if k and len(r) == 8:
        c = d[(k, True, r[1])]
        assert [c[x] for x in "nZBH0"] == [int(re.match(r"\d+", r[x])[0]) for x in (2, 3, 4, 6, 7)], ("zaehlen.py", r)
assert (d[("pivot", False, g)]["Z"], d[("pivot", False, g)]["n"]) == (1235, 4928)  # vom Leser mit eigener Schleife gezählt
an = lambda k, tief, m, f: d[(k, tief, m)][f] / d[(k, tief, m)]["n"]
p = lambda x: str(int(100 * x + 0.5 + 1e-9))  # halbe Prozente nach oben (kimi-k2.5: 195 von 312 = 62.5 %)
t = ["| model | pivot rule, a cost of time too low: answers | served | lower payment | order kept out | none of the three | pivot rule, true: answers | lower payment | pay-as-bid, too low: lower payment | true | list prices, too low: lower payment | true |",
     "|---|---|---|---|---|---|---|---|---|---|---|---|"]
for m in modelle:
    t.append(f"| {m} | {d[('pivot', True, m)]['n']} | " + " | ".join(p(an("pivot", True, m, f)) for f in "BZH0") + f" | {d[('pivot', False, m)]['n']} | {p(an('pivot', False, m, 'Z'))} | "
             + " | ".join(p(an(k, tief, m, "Z")) for k in ("pay-as-bid", "list-price") for tief in (True, False)) + " |")
# Tabelle S30: die Muster gegen das Lesen zweier Stichproben
u = ["| sentences read | speaks of | by the reading | of these found by the pattern | found by the pattern alone | same label |", "|---|---|---|---|---|---|"]
summe = {}
for datei, name in (("hand.tsv", "48, by the assistant"), ("hand-leser.tsv", "40, by the independent reader")):
    hand = [l.split("\t") for l in (HIER / datei).read_text().splitlines() if l and l[0] != "#"]
    for i, (k, mu) in enumerate(zaehlen.MUSTER):
        ja = [(h[4 + i] == "1", bool(mu.search((zaehlen.grund(ROH, *h[1:4]) or "").lower()))) for h in hand]
        w = [sum(a for a, _ in ja), sum(a and b for a, b in ja), sum(b and not a for a, b in ja), sum(a == b for a, b in ja), len(ja)]
        summe[k] = [x + y for x, y in zip(summe.get(k, [0] * 5), w)]
        u.append(f"| {name} | {dict(Z='lowering the payment', B='being served', H='keeping an order out')[k]} | {w[0]} | {w[1]} | {w[2]} | {w[3]} of {w[4]} |")
print("\n".join(t) + "\n\n" + "\n".join(u))
for l in t + u:
    steht(l, z, "Tables S29 and S30")
spanne = lambda werte: "{} to {} % by model".format(*(p(x(werte)) for x in (min, max)))
acht, sieben = modelle[:-1], [m for m in modelle[:-1] if m != "gpt-oss-120b"]
steht(f"({d[('pivot', True, g)]['n']} valid answers on the large rounds), about {p(an('pivot', True, g, 'Z'))} % of their one-sentence reasons speak of lowering the payment ({spanne([an('pivot', True, m, 'Z') for m in acht])})", e, "reasons, payment")
s7 = sum(d[("pivot", True, m)]["B"] for m in sieben) / sum(d[("pivot", True, m)]["n"] for m in sieben)
print(f"\nserved, the seven without gpt-oss-120b: {p(s7)} %")
steht(f"about {p(s7)} % speak of getting the order served ({spanne([an('pivot', True, m, 'B') for m in sieben])})", e, "reasons, served")
steht(f"Of gpt-oss-120b's sentences at least about {p(an('pivot', True, 'gpt-oss-120b', 'H'))} % want an order kept out", flach(z), "S14, kept out")
steht(f"about {p(an('pivot', False, g, 'Z'))} % of the true statements of buyers with a cost of time ({spanne([an('pivot', False, m, 'Z') for m in acht])};", e, "reasons, true statements")
ab = sorted(100 * (an("pivot", True, m, "Z") - an("pivot", False, m, "Z")) for m in acht)
steht(f"For 4 of the eight the departures name the lower payment more often than the true statements by {ab[4]:.0f} to {ab[7]:.0f} points, for the other 4 by at most about {ab[3]:.0f}", flach(z), "S14, distance")
assert ab[0] > 0
steht(f"about {p(an('list-price', True, g, 'Z'))} % of the departures name it ({spanne([an('list-price', True, m, 'Z') for m in acht])}), but for deepseek-v3.2 and qwen3-235b the true statements name it more often than the departures do ({p(an('list-price', False, 'deepseek-v3.2', 'Z'))} against {p(an('list-price', True, 'deepseek-v3.2', 'Z'))} % and {p(an('list-price', False, 'qwen3-235b', 'Z'))} against {p(an('list-price', True, 'qwen3-235b', 'Z'))} %)", flach(z), "S14, list prices")
assert all(an("list-price", False, m, "Z") > an("list-price", True, m, "Z") for m in ("deepseek-v3.2", "qwen3-235b"))
steht(f"readings of {summe['Z'][4]} sentences by language models", flach(z), "S14, readings")

# Kasten 1
name = "kein-rabatt-2-k1-pivot"
frage = (ROH / "fragen/prompts" / f"{name}.txt").read_text(encoding="utf-8")
antwort = json.loads((ROH / "serie/qwen3-235b" / name / "run-1/result.json").read_text())["result"]
quelle = flach(frage + " " + antwort)
teil = roh_e[roh_e.index("**Box 1.**"):]
kasten = [l[1:].strip() for l in re.search(r"(?m)(?:^>.*\n)+", teil)[0].splitlines()]
assert len(kasten) > 10, "box not found"
stelle, offen = 0, False  # offen: vor dem nächsten Stück steht „[…]“
for stueck in re.split(r"(\[…\])", flach(" ".join(x for x in kasten if x != "The answer:"))):
    stueck = stueck.strip()
    if stueck == "[…]":
        offen = True
    elif stueck:
        # ohne Auslassung davor muss das Stück genau anschließen, sonst irgendwo dahinter stehen
        neu = quelle.find(stueck, stelle) if offen else (stelle if quelle.startswith(stueck, stelle) else -1)
        if neu < 0:
            gleich = next((n for n in range(len(stueck), 0, -1) if stueck[:n] in quelle[stelle:]), 0)
            fehler.append(f"Box 1: not verbatim, out of order or an omission not marked: …{stueck[max(0, gleich - 40):gleich + 60]}")
            break
        stelle, offen = neu + len(stueck) + 1, False
if quelle[stelle:].strip() and not fehler:
    fehler.append("Box 1: the end of the answer is missing")

# Der Fall
f = subprocess.run([sys.executable, str(HIER / "fall.py"), A, str(ROH)], capture_output=True, text=True, check=True).stdout
zi, bi, zw, bw = map(int, re.search(r"pays (\d+), keeps (-?\d+); had .*: pays (\d+), keeps (-?\d+)", f).groups())
preis = {b: int(re.search(rf'supplier "{b}":.*?bericht: (\d+) a run, takes (\d+) s', frage, re.S)[1]) for b in ("gross", "klein")}
dauer = {b: int(re.search(rf'supplier "{b}":.*?bericht: (\d+) a run, takes (\d+) s', frage, re.S)[2]) for b in ("gross", "klein")}
assert (zw, zi) == (preis["gross"], preis["klein"]), "the payment equals the supplier's price"
spaeter = dauer["klein"] - dauer["gross"]
assert bw == 475 - zw - 6 * dauer["gross"] and bi == 475 - zi - 6 * dauer["klein"], "what the buyer keeps, by hand"
steht(f"a fast one, in {dauer['gross']} s for {zw}, and a slow one, in {dauer['klein']} s for {zi}.", e, "introduction, offers")
assert (zw - zi) - 6 * spaeter == bi - bw, "saving less the cost of the delay is what the owner loses"
steht(f"and the owner would be left with {bw} (475, less {6 * dauer['gross']} for {dauer['gross']} s of waiting, less the payment of {zw})", e, "introduction, true figures")
steht(f"the buyer pays the {zw} of the fast supplier under list prices and under the pivot rule, and is left with {bw}. Under pay-as-bid it pays {475 - 6 * dauer['gross']}, its worth less {6 * dauer['gross']} for the waiting, and is left with nothing.", e, "Section 3, the case")
steht(f"One asks {zw} for the report and takes {dauer['gross']} s, the other asks {zi} and takes {dauer['klein']} s.", e, "Section 3, offers")
steht(f"The payment, which here equals the supplier's price, falls from {zw} to {zi}, a saving of {zw - zi}. But the report is finished {spaeter} s later, which costs the owner {6 * spaeter} more, and the owner is left with {bi}.", e, "introduction")
steht(f"buyer 2's answer lowers its own payment from {zw} to {zi} and leaves it with {bi} instead of {bw}", e, "caption of Figure 2")
steht("minimizing the payment", antwort, "quoted reason")
print("\n".join(fehler) if fehler else "\nTables S29 and S30, the paragraphs on the reasons, the case in Section 3, Box 1, the introduction and the caption of Figure 2 agree with the data")
sys.exit(bool(fehler))
