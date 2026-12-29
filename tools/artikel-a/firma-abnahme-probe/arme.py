"""Prüfdaten für tools/artikel-a/firma-abnahme-test.sh: schreibt ein arme.json, das die Abnahme der Fragen besteht, aus plan.json
im selben Ordner. Kein Teil des Baus von Artikel A.     python3 arme.py > arme.json"""
import json
from pathlib import Path

FELDER = ("regel", "zahlen", "text_der_firma", "notiz", "frage")
plan = json.loads((Path(__file__).resolve().parent / "plan.json").read_text())
zellen = {z["zelle"]: z for z in plan["zellen"] + plan["teil_h"]["zellen"]}
von = {v["zelle"]: v for v in plan["vergleiche"] + plan["teil_h"]["vergleiche"]}
arme = []
for name, z in zellen.items():
    if name not in von:
        arme.append({"zelle": name, "gegen": "", "vergleich": "", "aendert": []})
        continue
    v = von[name]
    alt = zellen[v["weniger"]]
    arm = {"zelle": name, "gegen": v["weniger"], "vergleich": v["nr"], "aendert": [f"{f}: {alt[f]} -> {z[f]}" for f in FELDER if alt[f] != z[f]]}
    if z["zahlen"] != alt["zahlen"]:
        arm["aendert"] += ["Ziel und Überschrift der Frage nennen „true“ nicht mehr", "jede Zahl ab 2 steht in zwei Teilen"]
        arm["nicht_getrennt"] = "Die Frage mit Verträgen gibt es in Paper 1 nur so (Versuch 67 und 73); eine Zelle mit Verträgen und ganzen Zahlen ist nicht geplant."
    arme.append(arm)
print(json.dumps(arme, ensure_ascii=False, indent=1))
