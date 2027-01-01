"""Treffen die zwei Einwände aus a5-lesen vom 1.1.2027 einen Fall, den es gibt?
    python3 knowledge/o71/plan-a-flows/a5-lauf-20270101/einwaende_pruefen.py <auction-klon>
Einwand 1: bei wie vielen Käufern der Zellen mit falscher Zahl ist die Zahl der Notiz gleich der aus den Verträgen?
Einwand 2: wie viele Vorhersagen mischen einen Eintrag nach der Regel zum Platz mit einem anderen?"""
import re, sys
from pathlib import Path
firma = Path(sys.argv[1]).resolve() / "agents/firma"
sys.path[:0] = [str(firma), str(firma.parent)]
import fragen, zeilen  # noqa: E402
zellen = {z: zeilen.SATZ[z] for z, e in zeilen.ZELLEN.items() if "falsche" in e["notiz"]}
print("Zellen mit falscher Zahl: " + ", ".join(f"{z} ({s})" for z, s in zellen.items()))
for satz, runden in zeilen.runden().items():
    auftraege = [b["orders"] for r in runden for b in r["orders"]]
    gleich = sum(fragen.falsche_zahl(o) == o[0]["value"] for o in auftraege)
    print(f"Einwand 1, {satz}: {gleich} von {len(auftraege)} Käufern; kleinster Wert eines ersten Auftrags {min(o[0]['value'] for o in auftraege)}")
# Gegenprobe der Zählung: ein erster Auftrag mit dem Wert 1 wird gefunden
assert fragen.falsche_zahl([{"value": 1}]) == 1 and fragen.falsche_zahl([{"value": 2}]) != 2
gemischt = zaehl = 0
for teil in ("\n" + (firma / "vorhersagen.md").read_text()).split("\n## ")[1:]:
    arten = {"stärker" in s for s in re.findall(r"^- Vergleich: .+? \| Schwelle: (.+?) \|", teil, re.M)}
    zaehl += 1; gemischt += len(arten) > 1
print(f"Einwand 2: {gemischt} von {zaehl} Vorhersagen mischen beide Arten")
