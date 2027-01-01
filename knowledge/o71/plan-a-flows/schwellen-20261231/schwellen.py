#!/usr/bin/env python3
"""Wie scharf ist auswertung-pruefen.sh an den Schwellen? Je Änderung im echten auswertung.py des Baus: rot oder grün.
schwellen.py <klon-von-auction mit Bau> <ordner der abnahme> [<nur diese Kennungen>]   (nur Stufe 2, ohne zeilen.py)

Kein Modell. Gelaufen am 31.12.2026 am Bau aus auction 5bef338: alt.txt mit der Abnahme aus ase ea7256f, neu.txt mit der geschärften.
Das Ziehen der Runden läuft je Satz einmal; je Änderung werden nur die Vorhersagen und die Ausgänge neu gerechnet."""
import json, re, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
klon, abn = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
sys.path.insert(0, str(abn)); import auswertung_pruefen as ap, zellen_pruefen as zp
import os; os.chdir(klon)
bau = klon / "agents/firma"; plan = json.loads((bau / "plan.json").read_text()); q = (bau / "auswertung.py").read_text()
M = {}
for neu in ("4", "4.8", "5.2", "6", "7"):
    M[f"über5→{neu}"] = ("da.anteil(g[1], m)[0] > 5)", f"da.anteil(g[1], m)[0] > {neu})")
    M[f"unter5→{neu}"] = ("da.anteil(g[1], m)[0] < -5)", f"da.anteil(g[1], m)[0] < -{neu})")
    M[f"entfernt5→{neu}"] = ("da.anteil(g[1], m)[0]) > 5)", f"da.anteil(g[1], m)[0]) > {neu})")
for neu in ("85", "89", "89.8", "90.2", "91", "95"):
    M[f"90→{neu}"] = (">= 90)", f">= {neu})")
for neu in ("2.1", "2.02", "1.98", "1.9"):
    M[f"hälfte 2→{neu}"] = ("lambda da, m, g, mk: 2 * sum", f"lambda da, m, g, mk: {neu} * sum")
for neu in ("15", "19", "19.8", "20.2", "21", "25"):
    M[f"platz20→{neu}"] = ("if platz < PLATZ", f"if platz < {neu}")
M["ohne abs"] = ("lambda da, m, g, mk: abs(da.anteil", "lambda da, m, g, mk: (da.anteil")
M["abs andersherum"] = ("lambda da, m, g, mk: abs(da.anteil(g[0], m)[0] - da.anteil(g[1], m)[0])", "lambda da, m, g, mk: (da.anteil(g[1], m)[0] - da.anteil(g[0], m)[0])")
M["Platz vor stärker"] = ('"stärker" if bis < 0 else "nicht entscheidbar" if platz < PLATZ else "nicht stärker"', '"nicht entscheidbar" if platz < PLATZ else "stärker" if bis < 0 else "nicht stärker"')
M["ohne Änderung"] = ("import json\n", "import json\n")
nur = sys.argv[3:]; M = {k: v for k, v in M.items() if not nur or any(n in k for n in nur)}
eintraege = ap.eintraege_lesen(bau)
with tempfile.TemporaryDirectory(dir=os.environ.get("TMPDIR", "/tmp")) as tmp:
    tmp = Path(tmp); subprocess.run([sys.executable, "-B", bau / "fragen.py", tmp / "f"], check=True, stdout=subprocess.DEVNULL)
    faelle = {}
    for z in plan["zellen"] + plan["teil_h"]["zellen"]:
        n = [p.stem for p in (tmp / "f" / z["zelle"] / "lauf1/prompts").glob("*.txt")]
        faelle[z["zelle"]] = sorted((m.group(1), int(m.group(2)), x) for x in n for m in [zp.FALL.match(x + ".txt")])
    soll, gesehen = {}, {}
    for satz in ap.SAETZE:
        zeilen = ap.zeilen_des_satzes(plan, faelle, satz)
        knapp = frozenset((z, m) for t in ap.SAETZE[satz].values() for m, st in t.items() for z, s in st.items() if s.startswith("knapp"))
        soll[satz] = ap.Soll(plan, zeilen, knapp)
        for teil, inhalt in zeilen.items():
            for name, ks in inhalt.items():
                for k, zs in ks.items():
                    o = tmp / satz / teil / name / f"lauf{k}"; o.mkdir(parents=True); (o / "zeilen.json").write_text(json.dumps(zs))
    for s in soll.values(): ap.faelle_der_masse(s, eintraege, gesehen)
    for k, f in gesehen.items():
        if f["soll"] - f["ist"]: print("FALL FEHLT", k, f["soll"] - f["ist"])
    import types, contextlib, io
    sys.path.insert(0, str(bau))
    def modul(quelle):
        m = types.ModuleType("m"); m.__file__ = str(bau / "auswertung.py"); exec(compile(quelle, "auswertung.py", "exec"), m.__dict__); return m
    t = time.time(); basis = {}
    def grund(satz):
        m = modul(q); da = m.Daten([str(tmp / satz / "alle"), str(tmp / satz / "g")]); cache = {}
        iv_cache = {}
        roh, summe = m.Daten.anteil, m.Daten.summe
        def anteil(self, z, mo):
            if (z, mo) not in cache: cache[z, mo] = roh(self, z, mo)
            return cache[z, mo]
        def su(self, paare, mo, alpha=0.05):
            k = (tuple(paare), mo, alpha)
            if k not in iv_cache: iv_cache[k] = summe(self, paare, mo, alpha)
            return iv_cache[k]
        m.Daten.anteil, m.Daten.summe = anteil, su
        (tmp / f"g{satz}").mkdir(); m.Daten = (lambda d: lambda ordner: d)(da); m.main(["--ohne-markt", str(tmp / f"g{satz}"), "x"])
        return satz, da, json.loads((tmp / f"g{satz}" / "auswertung.json").read_text())
    for satz, da, d in map(grund, soll): basis[satz] = (da, d)
    print(f"Grundlage {time.time() - t:.0f} s", flush=True)
    for name, (alt, neu) in M.items():
        assert q.count(alt) >= 1, name
        m = modul(q.replace(alt, neu, 1)); maengel = []
        for satz, (da, d) in basis.items():
            type(da).regel = m.Daten.regel
            d2 = dict(d, vorhersagen=m.vorhersagen(da, None), regelvergleich=[dict(e, ausgang=da.regel(e["runden"], e["modell"])["ausgang"]) for e in d["regelvergleich"]])
            ap.satz_pruefen(soll[satz], eintraege, json.loads(json.dumps(d2)), maengel)
        print(f"{'rot ' if maengel else 'grün'} {name}  {maengel[0][:200] if maengel else ''}", flush=True)
    print(f"{time.time() - t:.0f} s")
