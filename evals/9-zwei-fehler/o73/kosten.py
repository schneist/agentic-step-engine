#!/usr/bin/env python3
"""Kosten eines Laufs nach Tarif aus fillTokens (D#113) und die Prüfung gegen den Deckel (Probe O#73).
    kosten.py lauf <summary.json> <tarif-arten.json> <haiku|sonnet|opus> <name>   druckt: name, Kosten, Tokens je Art
    kosten.py pruefe <kosten.tsv> <vorsicht-usd> <deckel-usd>                   Exit 0, wenn Summe + Vorsicht < Deckel
Ein Lauf ohne fillTokens (ein Fill ohne Aufteilung) bricht ab: Kosten aus einer Summe wären geraten."""
import json, sys

def kosten(parts, preise):
    return sum(parts[k] * preise[k] for k in ("input", "output", "cacheWrite", "cacheRead")) / 1e6

def main(a):
    if a[:1] == ["lauf"] and len(a) == 5:
        s = json.load(open(a[1]))
        p = s.get("fillTokens")
        if not p:
            sys.exit(f"{a[1]}: keine fillTokens")
        preise = json.load(open(a[2]))["perMillionTokens"][a[3]]
        print(f"{a[4]}\t{kosten(p, preise):.4f}\t{p['input']}\t{p['output']}\t{p['cacheWrite']}\t{p['cacheRead']}\t{s.get('modelCalls')}")
    elif a[:1] == ["pruefe"] and len(a) == 4:
        summe = sum(float(l.split("\t")[1]) for l in open(a[1]) if l.strip())
        print(f"Summe {summe:.4f} USD, Vorsicht {float(a[2]):.2f}, Deckel {float(a[3]):.2f}")
        sys.exit(0 if summe + float(a[2]) < float(a[3]) else 1)
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main(sys.argv[1:])
