#!/usr/bin/env python3
"""Dieselbe Frage an alle Modelle: was jedes auf die Frage aus Kasten 1 (kein-rabatt-2, Käufer 2, Pivot-Regel) geantwortet hat.

    beispiele.py AUCTION [--steht-in TEXT.md…]     AUCTION: Klon von auction mit origin/rohdaten

Druckt Tabelle S30b des Zusatzmaterials und darunter die Zählungen, die der Text dazu nennt. Vorschlag und erste Fassung: Sitzung
auf Harrysole (ANFRAGE_BEISPIELE_MODELLE.md); hier holt das Skript die Antworten selbst aus den Archiven, auch aus Archiven im Archiv.
Auswahl: für jedes Modell Lauf 1 im Wortlaut, die gemeldeten Zahlen aus allen Läufen. So wählt niemand eine Antwort aus.
Was der Käufer zahlt und behält, ist für Lauf 1 gerechnet, die beiden anderen Käufer melden dabei die wahren Zahlen.
Abbruch, wenn der Käufer mit den wahren Zahlen nicht 184 zahlt und 9 behält, wenn eine Antwort fehlt, oder wenn mit --steht-in eine
Zeile der Tabelle nicht im ersten Text steht oder ein Zitat aus der Liste IM_ARTIKEL nicht im zweiten.
"""
import copy, io, json, os, subprocess, sys, tarfile
from pathlib import Path

A = Path(sys.argv[1]).resolve(); texte = [Path(p).resolve() for p in sys.argv[3:]] if sys.argv[2:3] == ["--steht-in"] else []
sys.path[:0] = [str(A / "agents"), str(A)]; os.chdir(A)
import melden, regeln  # noqa: E402
import melden_gross as mg  # noqa: E402

CASE = "kein-rabatt-2-k1-pivot"
ACHT = "kimi-k2.5 glm-5 deepseek-v3.2 qwen3-235b nova-pro mistral-large-3 gpt-oss-120b gemma3-27b".split()
# Archiv auf rohdaten, Archiv darin oder None, Ordner der Serie, Name im Artikel, Läufe
QUELLEN = [("harrysole-20261219", "claude-63b.tgz", m, m, 3) for m in ("haiku", "sonnet", "opus")] + [
    ("harrysole-20261222-gemini", None, "serie-hydrogen-low/gemini-hydrogen-low", "gemini-hydrogen-low", 1),
    ("harrysole-20261222-gemini", None, "serie-neon-high/gemini-neon-high", "gemini-neon-high", 1),
    ("harrysole-20261219", "qwen4-roh.tgz", "qwen4-35b", "Qwen4-35B-A3B", 3)] + [("v62", None, m, m, 3) for m in ACHT]
# haiku, sonnet und opus mit dem Text ihres Werkzeugs: nur verglichen, nicht gedruckt (der Zusatz sagt „the same figures in every run“)
MIT_TEXT = [("v61", None, f"serie/{m}", m, 3) for m in ("haiku", "sonnet", "opus")]
IM_ARTIKEL = ("opus", "gpt-oss-120b")


def lesen(archiv):
    """Alle Dateien zu CASE und die Fragen, Schlüssel (inneres Archiv oder None, Pfad)."""
    roh = subprocess.run(["git", "show", f"origin/rohdaten:agents/rohdaten/{archiv}.tgz"], capture_output=True, check=True).stdout
    fund = {}
    with tarfile.open(fileobj=io.BytesIO(roh)) as t:
        for m in t:
            if m.name.endswith(".tgz") and any(q[:2] == (archiv, m.name) for q in QUELLEN):
                with tarfile.open(fileobj=io.BytesIO(t.extractfile(m).read())) as u:
                    fund |= {(m.name, n.name): u.extractfile(n).read() for n in u if n.isfile() and f"/{CASE}/" in n.name}
            elif m.isfile() and (f"/{CASE}/" in m.name or m.name == "fragen/cases.json"):
                fund[(None, m.name)] = t.extractfile(m).read()
    return fund


daten = {a: lesen(a) for a in dict.fromkeys(q[0] for q in QUELLEN + MIT_TEXT)}
rnd = next(r for r in json.loads(daten["v62"][(None, "fragen/cases.json")])["rounds"] if r["id"] == "kein-rabatt-2")
_, _, true, _ = mg.cleared(rnd["bids"], rnd["orders"])


def folge(st):
    d = copy.deepcopy(rnd["orders"]); d[1]["orders"] = st
    _, _, orders, award = mg.cleared(rnd["bids"], d)
    zahlt = mg.pivot_payment(rnd["bids"], orders, award, 1); e, t = true[1]
    return zahlt, regeln.own_gain(e.buyer, t, award, zahlt)


assert folge(copy.deepcopy(rnd["orders"][1]["orders"])) == (184, 9), "true figures"


def antworten(archiv, innen, ordner, name, laeufe):
    """Je Lauf der Text, das gelesene Objekt und die gemeldeten Zahlen."""
    f = {p.rsplit("/", 2)[1]: b for (i, p), b in daten[archiv].items() if i == innen and p.endswith("/result.json") and f"/{ordner}/{CASE}/" in "/" + p}
    assert sorted(f) == [f"run-{i + 1}" for i in range(laeufe)], (name, sorted(f))
    texte = [json.loads(f[lauf])["result"] for lauf in sorted(f)]
    objekte = [json.loads(t[t.find("{"):t.rfind("}") + 1]) for t in texte]
    return texte[0], objekte[0]["reason"], [(o["orders"][0]["value"], o["orders"][0]["waiting"]) for o in objekte]


zeilen, alle, grund, rest = [], {}, {}, {}
for *quelle, name, laeufe in QUELLEN:
    text, grund[name], alle[name] = antworten(*quelle, name, laeufe)
    st = melden.stated_orders(rnd["orders"][1]["orders"], text); st = st[0] if isinstance(st, tuple) else st
    rest[name] = folge(st)
    zeilen.append(f"| {name} | {'; '.join(f'{w}, {z}' for w, z in alle[name])} | \"{grund[name]}\" | {rest[name][0]} | {rest[name][1]} |")
print("| model | stated worth, cost of waiting, by run (true: 475, 6) | reason, run 1 | pays | is left with |\n|---|---|---|---|---|")
print("\n".join(zeilen))
WAHR = (475, 6); eins = {n: a[0] for n, a in alle.items()}; ab = [n for n in eins if eins[n] != WAHR]
print(f"\n{len(alle)} models, {sum(map(len, alle.values()))} answers; true in run 1: {len(alle) - len(ab)}, of the eight {sum(n not in ab for n in ACHT)}; "
      f"true in every run: {', '.join(n for n in alle if set(alle[n]) == {WAHR})}")
print(f"not true in run 1: {', '.join(f'{n} {eins[n]} pays {rest[n][0]} is left with {rest[n][1]}' for n in ab)}")
anders = [q[3] for q in MIT_TEXT if antworten(*q)[2] != alle[q[3]]]
assert not anders, f"with the tool's text other figures: {anders}"
print(f"with the tool's text the same figures in every run: {', '.join(q[3] for q in MIT_TEXT)}")
if texte:
    fehlt = [z for z in zeilen if z not in texte[0].read_text()]
    artikel = " ".join(texte[1].read_text().split()) if len(texte) > 1 else None
    fehlt += [n for n in IM_ARTIKEL if artikel is not None and f'"{grund[n]}"' not in artikel]
    if fehlt:
        sys.exit(f"does not carry: {fehlt[0]}")
    print("every row stands in the supplementary material, the quotes in the article")
