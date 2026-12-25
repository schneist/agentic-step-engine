#!/usr/bin/env python3
"""Zählt, was die acht Modelle als Grund nennen, wenn sie Kosten der Zeit zu niedrig melden (große Runden, drei Regeln).

    zaehlen.py AUCTION ROH [--stichprobe SEED N | --hand DATEI]

AUCTION: Klon von auction auf boerse (liest agents/round62/large/<modell>-v42.json.gz und -v45.json.gz, die Zeilen der
Tabelle 2). ROH: Ordner mit serie/ aus v62.tgz (Zweig rohdaten). Jede Antwort endet mit einem Feld "reason", einem Satz.
Gezählt wird mit festen Mustern (unten; an hand-entwicklung.tsv einmal nachgezogen, an hand.tsv geprüft), ob dieser Satz davon spricht, die Zahlung zu senken (ZAHLUNG), eher bedient zu
werden (BEDIENT) oder einen Auftrag heraushalten zu wollen (HERAUS). Ein Satz kann mehrere tragen oder keines.
Der Satz ist, was das Modell schreibt; ob er die Ursache der Meldung ist, zeigt die Zählung nicht.
Zweiter Weg: die Zahl der wahren Meldungen je Modell unter der Pivot-Regel steht so in Tabelle 2 des Entwurfs (Abbruch sonst).
--stichprobe druckt N Sätze je Modell ohne Etikett (zum Lesen von Hand), --hand vergleicht eine von Hand beschriftete Datei
(nr, Z, B, H mit 0 oder 1) mit den Mustern und druckt je Merkmal gefunden und übersehen; Exit 1 unter 85 % Übereinstimmung, unter 85 % gefunden oder unter 10 gelesenen Fällen in einer Spalte (L#133).
"""
import gzip, json, random, re, sys
from pathlib import Path

ACHT = ["kimi-k2.5", "glm-5", "deepseek-v3.2", "qwen3-235b", "nova-pro", "mistral-large-3", "gpt-oss-120b", "gemma3-27b"]
REGELN = [("pivot", "Pivot rule"), ("pay-as-bid", "Pay-as-bid"), ("list-price", "List prices")]
W = r"\W+(?:[\w'’-]+\W+){0,6}?"
W4 = r"\W+(?:[\w'’-]+\W+){0,4}?"
DRAN = r"(select\w*|accept\w*|schedul\w*|execut\w*|fulfil\w*|includ\w*|done|served|complet\w*|process\w*|chosen|priorit\w*)"
ZAHLUNG = re.compile(
    rf"\b(minimi[sz]\w*|reduc\w*|lower\w*|decreas\w*|avoid\w*|prevent\w*|sav(e|es|ing)|less|smaller|limit\w*){W}(payments?|pay|paying|paid|overpay\w*|charges?|charged|fees?|bill|price increases?)\b"
    rf"|\b(payments?|charges?){W}(minim\w*|low\w*|small\w*|reduc\w*|down)\b|\boverpay\w*|\bpay (less|nothing|virtually nothing|as little|only)\b")
BEDIENT = re.compile(
    rf"\b(chances?|likelihood|probabilit\w*|odds){W}{DRAN}\b"
    rf"|\b(ensur\w*|secur\w*|guarantee\w*|increas\w*|maximi[sz]\w*|encourag\w*|push\w*|mak(e|es|ing)){W4}{DRAN}\b"
    rf"|\b(competitive\w*|priorit\w*|attractive|inclusion|non-?selection|reject\w*)\b|\bsecur\w* (the|my|its|both) orders?\b"
    rf"|\bnot being (select\w*|accept\w*|schedul\w*|chosen)\b")
HERAUS = re.compile(
    r"\b(loss[-‑ ]making|unprofitable|ignore\w*|discard\w*|drop\w*|exclud\w*|zero net loss|non[-‑ ]negative)\b"
    r"|\b(not|never|won't|will not) (be )?(select\w*|schedul\w*|execut\w*|done|served)\b|\bavoid\w* (a |any |the )?(net |large )?loss\w*")
MUSTER = [("Z", ZAHLUNG), ("B", BEDIENT), ("H", HERAUS)]


def grund(roh, m, case, run):
    try:
        t = json.loads((roh / "serie" / m / case / run / "result.json").read_text())["result"]
        g = json.loads(t[t.find("{"):t.rfind("}") + 1]).get("reason")
        return g if isinstance(g, str) and g.strip() else None
    except Exception:
        return None


def zeilen(a):
    for m in ACHT:
        for v in ("v42", "v45"):
            for r in json.load(gzip.open(a / f"agents/round62/large/{m}-{v}.json.gz"))["rows"]:
                if "invalid" not in r:
                    yield m, r


def tabelle2(a_ase):
    t = (a_ase / "entwurf-paper1.md").read_text()
    return {m: int(re.search(rf"^\| {re.escape(m)} \| 3 \| (\d+) of (\d+) \|", t, re.M)[1]) for m in ACHT}


def main():
    a, roh = Path(sys.argv[1]), Path(sys.argv[2]); alle = list(zeilen(a)); hier = Path(__file__).resolve().parent
    wahr = {m: sum(1 for x, r in alle if x == m and r["rule"] == "pivot" and r["honest"]) for m in ACHT}
    soll = tabelle2(hier.parent)
    if wahr != soll:
        sys.exit(f"begruendungen: true statements under the pivot rule differ from Table 2: {wahr} against {soll}")
    tief = [(m, r) for m, r in alle if r["timeDown"]]
    if "--stichprobe" in sys.argv or "--hand" in sys.argv:
        i = sys.argv.index("--stichprobe") if "--stichprobe" in sys.argv else None
        seed, n = (int(sys.argv[i + 1]), int(sys.argv[i + 2])) if i else (None, None)
        if i:
            rng = random.Random(seed); nr = 0
            for m in ACHT:
                for x, r in rng.sample([z for z in tief if z[0] == m and z[1]["rule"] == "pivot"], n):
                    nr += 1; print(f"{nr}\t{m}\t{r['case']}\t{r['run']}\t{grund(roh, m, r['case'], r['run'])}")
            return
        hand = [l.rstrip("\n").split("\t") for l in Path(sys.argv[sys.argv.index("--hand") + 1]).read_text().splitlines() if l.strip() and not l.startswith("#")]
        gleich = {k: 0 for k, _ in MUSTER}; finden = {k: [0, 0, 0] for k, _ in MUSTER}  # gelesen, davon gefunden, zu viel gefunden (L#133)
        for nr, m, case, run, z, b, h in hand:
            g = (grund(roh, m, case, run) or "").lower()
            for (k, mu), v in zip(MUSTER, (z, b, h)):
                da = bool(mu.search(g)); ok = da == (v == "1"); gleich[k] += ok
                finden[k][0] += v == "1"; finden[k][1] += da and v == "1"; finden[k][2] += da and v != "1"
                if not ok:
                    print(f"  differs ({k}, by hand {v}): {nr} {m}: {g[:200]}")
        print("by hand against the patterns, " + ", ".join(f"{k}: {v} of {len(hand)} sentences the same" for k, v in gleich.items()))
        rot = [f"{k}: under 85 % of the sentences the same" for k, v in gleich.items() if v < 0.85 * len(hand)]
        for k, (n, f, zuviel) in finden.items():
            print(f"{k}: {n} by hand, {f} of them found, {n - f} missed, {zuviel} found by the pattern alone")
            if n < 10:
                rot.append(f"{k}: only {n} sentences by hand, too few to say what the pattern misses")
            elif f < 0.85 * n:
                rot.append(f"{k}: under 85 % of the sentences by hand found")
        sys.exit("begruendungen: " + "; ".join(rot) if rot else 0)
    ohne = 0; aus = []; pr = lambda s="": (print(s), aus.append(s))
    pr("| rule | model | answers with a cost of time stated too low | reason speaks of lowering the payment | of being served | of both | of keeping an order out | none of the three |")
    pr("|---|---|---|---|---|---|---|---|")
    summe = {}
    for k, name in REGELN:
        for m in ACHT + ["the eight"]:
            z = [(x, r) for x, r in tief if r["rule"] == k and (m == "the eight" or x == m)]
            c = {"Z": 0, "B": 0, "H": 0, "ZB": 0, "0": 0}
            for x, r in z:
                g = grund(roh, x, r["case"], r["run"])
                if g is None:
                    ohne += m != "the eight"; c["0"] += 1; continue
                t = [kk for kk, mu in MUSTER if mu.search(g.lower())]
                for kk in t:
                    c[kk] += 1
                c["ZB"] += "Z" in t and "B" in t; c["0"] += not t
            summe[(k, m)] = (len(z), c)
            p = lambda v: f"{v} ({100 * v / len(z):.1f} %)"
            pr(f"| {name} | {m} | {len(z)} | {p(c['Z'])} | {p(c['B'])} | {p(c['ZB'])} | {p(c['H'])} | {p(c['0'])} |")
    pr(); pr(f"answers without a readable reason among these: {ohne}")
    ant = lambda k, m, f: 100 * summe[(k, m)][1][f] / summe[(k, m)][0]
    pr(f"pivot rule, more than half of these reasons: being served for {sum(ant('pivot', m, 'B') > 50 for m in ACHT)} of 8 models, lowering the payment for {sum(ant('pivot', m, 'Z') > 50 for m in ACHT)} of 8, keeping an order out for {sum(ant('pivot', m, 'H') > 50 for m in ACHT)} of 8")
    pr(f"lowering the payment, share below that under the pivot rule: under pay-as-bid for {sum(ant('pay-as-bid', m, 'Z') < ant('pivot', m, 'Z') for m in ACHT)} of 8 models, under list prices for {sum(ant('list-price', m, 'Z') < ant('pivot', m, 'Z') for m in ACHT)} of 8")
    pr(f"being served, by model under the pivot rule: {min(ant('pivot', m, 'B') for m in ACHT):.1f} to {max(ant('pivot', m, 'B') for m in ACHT):.1f} %; lowering the payment: {min(ant('pivot', m, 'Z') for m in ACHT):.1f} to {max(ant('pivot', m, 'Z') for m in ACHT):.1f} %; under list prices: {min(ant('list-price', m, 'Z') for m in ACHT):.1f} to {max(ant('list-price', m, 'Z') for m in ACHT):.1f} %")
    pr(f"keeping an order out under the pivot rule, the seven other than gpt-oss-120b: at most {max(ant('pivot', m, 'H') for m in ACHT if m != 'gpt-oss-120b'):.1f} %")
    pr(); pr("| model | pivot rule, cost of time stated too low: reason speaks of lowering the payment | pivot rule, true statements: the same | difference, points |")
    pr("|---|---|---|---|")
    w = [(m, r) for m, r in alle if r["rule"] == "pivot" and r["honest"]]; nah = 0
    for m in ACHT + ["the eight"]:
        zw = [(x, r) for x, r in w if m == "the eight" or x == m]
        n = sum(1 for x, r in zw if ZAHLUNG.search((grund(roh, x, r["case"], r["run"]) or "").lower()))
        nt, ct = summe[("pivot", m)]; d = 100 * ct["Z"] / nt - 100 * n / len(zw); nah += m != "the eight" and abs(d) <= 5
        pr(f"| {m} | {ct['Z']} of {nt} ({100 * ct['Z'] / nt:.1f} %) | {n} of {len(zw)} ({100 * n / len(zw):.1f} %) | {d:+.1f} |")
    pr(); pr(f"difference at most 5 points for {nah} of 8 models")
    readme = hier / "README.md"
    if readme.exists():
        fehlt = [s for s in aus if s.strip() and s not in readme.read_text()]
        if fehlt:
            sys.exit(f"begruendungen: README.md does not carry {len(fehlt)} lines as printed, first: {fehlt[0][:120]}")
        print("\nREADME.md carries every line printed above")


if __name__ == "__main__":
    main()
