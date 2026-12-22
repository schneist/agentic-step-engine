#!/usr/bin/env python3
"""Tokens und Kosten je Arm, aufgeteilt nach Art (Mittel über die Läufe der Serie).

    bin/zerlegung.py --aus-laeufen <laeufe-dir> > tokens.tsv   # einmal, aus den Rohdaten im Scratchpad
    bin/zerlegung.py tokens.tsv > zerlegung.txt
    bin/zerlegung.py tokens.tsv extra/tokens.tsv > extra/zerlegung.txt   # mit den Zusatzarmen K und T

A: Tokens des Fills im Record-Log (`reply.parts`), Kosten nach Tarif. B: `usage` und `total_cost_usd` aus dem
Ergebnis von `claude --print`. Tarif Opus 5.5 USD/MTok: Eingabe 4, Ausgabe 20, Cache lesen 0.20; Cache schreiben
steht nicht in der Tarif-Tabelle, gerechnet mit 5 und mit 8.
"""
import glob, json, os, statistics as st, sys

ARTEN = ["input", "cacheWrite", "cacheRead", "output"]


def aus_laeufen(d):
    print("lauf\tarm\t" + "\t".join(ARTEN) + "\trunden\tusd_gemessen")
    for f in sorted(glob.glob(os.path.join(d, "*-A-*.erg.record.log"))):
        for l in open(f, encoding="utf-8"):
            if '"type": "Fill"' in l or '"type":"Fill"' in l:
                p = json.loads(l)["reply"]["parts"]
                print(os.path.basename(f).split(".")[0] + "\tA\t" + "\t".join(str(p.get(k, 0)) for k in ARTEN) + "\t1\t-")
                break
    for f in sorted(glob.glob(os.path.join(d, "*-[BKT]-*.erg.result.json"))):
        r = json.load(open(f)); u = r["usage"]; name = os.path.basename(f).split(".")[0]
        w = [u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0)]
        print(name + "\t" + name.split("-")[1] + "\t" + "\t".join(map(str, w)) + f"\t{r['num_turns']}\t{r['total_cost_usd']}")


def zerlegen(tsv, *weitere):
    zeilen = [l.rstrip("\n").split("\t") for l in open(tsv, encoding="utf-8")][1:]
    extra = [z for t in weitere for z in [l.rstrip("\n").split("\t") for l in open(t, encoding="utf-8")][1:]]
    arm = {a: [dict(zip(ARTEN, map(int, z[2:6])), runden=int(z[6]), usd=z[7]) for z in zeilen if z[1] == a] for a in ("A", "B")}
    A, B = arm["A"], arm["B"]
    m = {a: {k: st.mean(r[k] for r in arm[a]) for k in ARTEN} for a in arm}
    for a in ("A", "B"):
        print(f"Arm {a}: {len(arm[a])} Laeufe; Mittel Tokens " + ", ".join(f"{k} {m[a][k]:.0f}" for k in ARTEN))
    print(f"B Runden Mittel {st.mean(r['runden'] for r in B):.1f} (min {min(r['runden'] for r in B)}, max {max(r['runden'] for r in B)})")
    b_usd = st.mean(float(r["usd"]) for r in B)
    print(f"B USD Mittel gemessen {b_usd:.3f}")
    for k in ("cacheWrite", "cacheRead", "output"):
        print(f"Tokens {k} B/A {m['B'][k] / m['A'][k]:.2f}")
    print(f"B Kontext je Runde (cacheRead+cacheWrite)/Runden-Mittel: {(m['B']['cacheRead'] + m['B']['cacheWrite']) / st.mean(r['runden'] for r in B):.0f} Tokens")
    for cw in (5.0, 8.0):
        preis = dict(input=4, cacheWrite=cw, cacheRead=0.2, output=20)
        t = {a: {k: m[a][k] * preis[k] / 1e6 for k in ARTEN} for a in arm}
        sa, sb = sum(t["A"].values()), sum(t["B"].values())
        print(f"Tarif Cache schreiben {cw:g}: A {sa:.3f} USD, B {sb:.3f} USD, Verhaeltnis B/A {sb / sa:.2f}")
        for a in ("A", "B"):
            print(f"  Anteile {a}: " + ", ".join(f"{k} {v:.3f}" for k, v in t[a].items()) + f" (Summe {sum(t[a].values()):.3f})")
        d = {k: t["B"][k] - t["A"][k] for k in ARTEN}
        print(f"  Mehr in B: " + ", ".join(f"{k} {v:.3f}" for k, v in d.items()) + f" (Summe {sum(d.values()):.3f})")
    # Gegenprobe: Tarif 8 auf B muss die gemessenen Kosten treffen
    b8 = st.mean(sum(r[k] * dict(input=4, cacheWrite=8, cacheRead=0.2, output=20)[k] for k in ARTEN) / 1e6 for r in B)
    print(f"Probe: B nach Tarif 8 {b8:.3f} USD gegen gemessen {b_usd:.3f} USD")
    if abs(b8 - b_usd) > 0.005:
        sys.exit("Tarif trifft die gemessenen Kosten von B nicht")
    preis = dict(input=4, cacheWrite=8, cacheRead=0.2, output=20)
    a8 = sum(m["A"][k] * preis[k] for k in ARTEN) / 1e6
    for a in [x for x in ("K", "T") if any(z[1] == x for z in extra)]:
        rows = [dict(zip(ARTEN, map(int, z[2:6])), runden=int(z[6]), usd=float(z[7])) for z in extra if z[1] == a]
        mm = {k: st.mean(r[k] for r in rows) for k in ARTEN}
        t = {k: mm[k] * preis[k] / 1e6 for k in ARTEN}; gem = st.mean(r["usd"] for r in rows)
        print(f"Arm {a}: {len(rows)} Laeufe; Mittel Tokens " + ", ".join(f"{k} {mm[k]:.0f}" for k in ARTEN)
              + f"; USD gemessen {gem:.3f}, nach Tarif 8 {sum(t.values()):.3f}; Verhaeltnis {a}/A {gem / a8:.2f}")
        print(f"  Anteile {a}: " + ", ".join(f"{k} {v:.3f}" for k, v in t.items()) + f" (Summe {sum(t.values()):.3f})")
        print(f"  Tokens {a}/B: " + ", ".join(f"{k} {mm[k] / m['B'][k]:.2f}" for k in ("cacheWrite", "cacheRead", "output")))


if __name__ == "__main__":
    if sys.argv[1:2] == ["--aus-laeufen"]:
        aus_laeufen(sys.argv[2])
    else:
        zerlegen(*sys.argv[1:])
