#!/usr/bin/env python3
"""Zählt je Abschnitt des Entwurfs, wie oft Wörter vorkommen, die dasselbe meinen können. Kein Modellaufruf.

    begriffe-paper1.py [ENTWURF]                         druckt die Tabelle (ohne Angabe entwurf-paper1.md im selben Ordner)
    begriffe-paper1.py --verboten "wort,wort" [ENTWURF]  Exit 1, wenn eines der Wörter im Text der Abschnitte steht

Anlass: Fünf Leser ohne Vorwissen verloren den Faden an Wörtern, die wechseln (ANFRAGE_ABSCHNITTE_OHNE_VORWISSEN.md).
Die letzten vier Familien kamen nach dem zweiten Lesen dazu (ANFRAGE_ZWEITES_LESEN_OHNE_VORWISSEN.md).
Gezählt ist das Wort, gleich in welchem Sinn es dasteht; die Tabelle sagt, wo nachzusehen ist, nicht, was gemeint ist.
Gezählt wird von „## Title“ bis vor „## Declarations“, ohne Groß- und Kleinschreibung, Zeilenumbrüche als Leerzeichen.
Mit --verboten wird daraus eine Probe, wenn ein Name festgelegt ist und die anderen nicht mehr vorkommen sollen.
"""
import re
import sys
from pathlib import Path

FAMILIEN = [
    ("what is counted", ["own orders", "given figures", "true figures", "true statements?", "truthful"]),
    ("the queue of comparison", ["informed queue", "baseline", "yardstick", "queue whose buyers", "queue with true figures"]),
    ("urgency", ["costs? of time", "costs? of waiting", "urgen\\w+", "deadlines?"]),
    ("who runs the market", ["exchange", "coordinator"]),
    ("what an agent hands in", ["statements?", "bids?", "answers?"]),
    ("groups of models", ["the five", "the four models of the tools", "the eight", "thirteen", "fourteen"]),
    ("parts of a trial", ["arms?", "series", "trials?", "cells?", "round-runs?", "runs?"]),
    ("what a model does with the figures", ["keeps?|kept", "returns?", "moves?", "follows?", "best level"]),
    # Nach dem zweiten Lesen ohne Vorwissen (ANFRAGE_ZWEITES_LESEN_OHNE_VORWISSEN.md):
    ("one word, two senses", ["discounts?", "follows? the rule", "crossed|crosses", "verdicts?", "twenty answers", "twenty buyers"]),
    ("whether an answer counts", ["valid", "readable"]),
    ("what is asked for", ["requests?", "jobs?", "orders?"]),
    ("an interval and zero", ["holds? zero", "without zero", "separated from zero", "excludes? zero", "not shown"]),
]


def abschnitte(text):
    """Liste (Name, Text) in der Reihenfolge des Entwurfs; Title und Abstract sind eine Spalte, 6.5.1 bis 6.5.3 zählen zu 6.5."""
    teile = []
    for z in text.split("\n"):
        m = re.match(r"^(##|###) (.+)$", z)
        if m:
            kopf = m.group(2).strip()
            if kopf.startswith("Declarations"):
                break
            nr = re.match(r"^(\d+(?:\.\d+)?)\s", kopf)
            name = nr.group(1) if nr else ("T/A" if kopf in ("Title", "Abstract") else None)
            if name is None:
                sys.exit(f"begriffe: heading not known: {kopf}")
            if not teile or teile[-1][0] != name:
                teile.append((name, []))
            continue
        if teile:
            teile[-1][1].append(z)
    out = [(n, " ".join(" ".join(zeilen).split())) for n, zeilen in teile]
    return [(n, t) for n, t in out if t]


def zaehle(muster, text):
    return len(re.findall(rf"(?<![\w-])(?:{muster})(?![\w-])", text, re.I))


def main():
    args = sys.argv[1:]
    verboten = None
    if args and args[0] == "--verboten":
        if len(args) < 2:
            sys.exit(2)
        verboten, args = [w.strip() for w in args[1].split(",") if w.strip()], args[2:]
    datei = Path(args[0]) if args else Path(__file__).resolve().parent / "entwurf-paper1.md"
    teile = abschnitte(datei.read_text())
    if not teile:
        sys.exit("begriffe: no sections found")
    if verboten is not None:
        treffer = [(w, n, zaehle(re.escape(w), t)) for w in verboten for n, t in teile]
        treffer = [x for x in treffer if x[2]]
        for w, n, k in treffer:
            print(f"begriffe: forbidden word in the draft: \"{w}\", {k} in Section {n}")
        print(f"begriffe: {len(verboten)} words looked for, {sum(k for _, _, k in treffer)} found")
        sys.exit(1 if treffer else 0)
    namen = [n for n, _ in teile]
    print("| family | word | " + " | ".join(namen) + " | all |")
    print("|---|---|" + "---|" * (len(namen) + 1))
    for familie, woerter in FAMILIEN:
        for w in woerter:
            z = [zaehle(w, t) for _, t in teile]
            wort = w.replace("\\w+", "…").replace("s?", "(s)").replace("|", " / ")
            print(f"| {familie} | {wort} | " + " | ".join(str(k) if k else "" for k in z) + f" | {sum(z)} |")


if __name__ == "__main__":
    main()
