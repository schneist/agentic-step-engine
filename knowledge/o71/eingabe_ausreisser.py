"""Zaehlt je Modell die Aufrufe einer CLI-Serie, vor deren Frage viel mehr stand als ueblich: Summe der Eingabe-Tokens
(input + cache_creation + cache_read) ueber dem Dreifachen des Medians des Modells. Anlass: Harrysole fand in Versuch 63 B
2 von 1701 Aufrufen mit rund 86 000 Eingabe-Tokens (Werkzeuge der Konnektoren). Aufruf: python3 -I eingabe_ausreisser.py <ordner>"""
import json, sys, os, statistics, collections
werte = collections.defaultdict(list)
for wurzel, _, dateien in os.walk(sys.argv[1]):
    if "result.json" in dateien:
        try:
            r = json.load(open(os.path.join(wurzel, "result.json")))
        except Exception:
            continue
        u = r.get("usage") or {}
        n = (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
        teile = os.path.relpath(wurzel, sys.argv[1]).split(os.sep)
        werte[(teile[0], teile[1])].append((n, os.path.relpath(wurzel, sys.argv[1])))
gesamt = aus = 0
for (teil, modell), w in sorted(werte.items()):
    med = statistics.median(x for x, _ in w); hoch = [(x, p) for x, p in w if x > 3 * med]
    gesamt += len(w); aus += len(hoch)
    print(f"{teil:6s} {modell:7s} Aufrufe {len(w):5d}  Median {med:8.0f}  groesster {max(x for x, _ in w):7d}  ueber dem Dreifachen: {len(hoch)}" + ("  " + "; ".join(f"{p} ({x})" for x, p in hoch[:3]) if hoch else ""))
print(f"zusammen: {aus} von {gesamt} Aufrufen ueber dem Dreifachen des Medians ihres Modells")
