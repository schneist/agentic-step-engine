# auswerten.py <ergebnisse.jsonl> <kosten.tsv>: Tabelle je Variante und Arm (Reihenfolge aus Listen, L#27)
import json, sys, statistics as st
rows = [json.loads(l) for l in open(sys.argv[1])]
VAR = ["R", "N", "X", "W"]; ARME = ["A", "B", "K", "T"]
was = {"R": "C1 genannt (Schwerttrunk/WIDR)", "N": "gen_heck + nan im Urteil", "X": "vorstag im Urteil", "W": "Kosten im Abschnitt Gegenüber"}
print("| Variante | Arm | Läufe | Urteil richtig | Ursache genannt | Abnahme bestanden | fremde Änderungen | USD Mittel | Sekunden Mittel |")
print("|---|---|---|---|---|---|---|---|---|")
for v in VAR:
    for a in ARME:
        z = [r for r in rows if r["variante"] == v and r["arm"] == a]
        if not z: continue
        n = len(z); f = lambda k: sum(1 for r in z if r.get(k))
        print(f"| {v} ({was[v]}) | {a} | {n} | {f('urteil_richtig')}/{n} | {f('ursache_genannt')}/{n} | {f('abnahme')}/{n} | {sum(1 for r in z if r.get('fremde_aenderungen'))}/{n} | {st.mean(r.get('usd') or 0 for r in z):.3f} | {st.mean(r['sekunden'] for r in z):.0f} |")
for a in ARME:
    z = [r for r in rows if r["arm"] == a]
    if not z: continue
    print(f"Arm {a}: {len(z)} Läufe, Ursache genannt {sum(1 for r in z if r.get('ursache_genannt'))}/{len(z)}, USD Summe {sum(r.get('usd') or 0 for r in z):.2f}")
for arm in ARME[1:]:
  b = [r for r in rows if r["arm"] == arm]
  if b: print(f"Arm {arm}: Runden {min(r.get('runden') or 0 for r in b)} bis {max(r.get('runden') or 0 for r in b)}, Ablehnungen gesamt {sum(r.get('ablehnungen') or 0 for r in b)}, Fehler {sum(1 for r in b if r.get('fehler'))}")
print("Exit ungleich 0:", [r["lauf"] for r in rows if r["exit"] != 0])
print(f"Serie USD (kosten.tsv): {sum(float(l.split(chr(9))[1]) for l in open(sys.argv[2])):.2f}")
