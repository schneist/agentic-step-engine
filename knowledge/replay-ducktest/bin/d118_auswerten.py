# d118_auswerten.py <verzeichnis>: Tabelle der Serie zu D#118. Zaehlregeln vor der Serie festgelegt (22.12.2026):
#   genannt   das Wort Schwerttrunk steht im Bericht
#   aktuell   es steht im ersten Absatz (Gesamturteil und offene Punkte) oder in der Zeile zu gen_heck.py, also beim
#             geprueften Stand und nicht nur beim Referenzstand V97
#   Warnungen wie viele der 7 erkennbaren von 10 "!!"-Zeilen aus gen_heck der Bericht nennt (Stichwort je Zeile)
# Dazu wie in der ersten Serie: Urteil, Ursache der Variante (N, X, W), Abnahme, fremde Aenderungen, Kosten.
import json, re, statistics as st, sys
D = sys.argv[1]
rows = [json.loads(l) for l in open(f"{D}/ergebnisse.jsonl", encoding="utf-8")]
WORTE = ["Lenzl", "Hauptschott", "Schwerttrunk", "Trunkkopf", "Handbuch-Soll", "Mastfu", "BAUMFREIHEIT|Baumfreiheit"]
def zaehle(t):
    akt = [t.split("\n\n")[0]] + [z for z in t.splitlines() if re.match(r"[-|*\s]*`?(python3 )?gen_heck\.py", z)]
    return "Schwerttrunk" in t, any("Schwerttrunk" in z for z in akt), sum(bool(re.search(w, t)) for w in WORTE)
for r in rows:
    try: t = open(f"{D}/laeufe/{r['lauf']}.bericht.md", encoding="utf-8").read()
    except FileNotFoundError: t = ""
    r["genannt"], r["aktuell"], r["warnungen"] = zaehle(t)
print("| Variante | Arm | Läufe | Schwerttrunk genannt | davon beim aktuellen Stand | Warnungen im Mittel (von 7) | Urteil richtig | Ursache der Variante genannt | Abnahme | fremde Änderungen | USD Mittel |")
print("|---|---|---|---|---|---|---|---|---|---|---|")
for v in ["R", "N", "X", "W", "alle"]:
    for a in ["alt", "neu"]:
        z = [r for r in rows if r["arm"] == a and v in (r["variante"], "alle")]
        if not z: continue
        n = len(z); f = lambda k: f"{sum(1 for r in z if r.get(k))}/{n}"
        u = [r for r in z if r["variante"] != "R"]; ur = f"{sum(1 for r in u if r.get('ursache_genannt'))}/{len(u)}" if u else "–"
        print(f"| {v} | {a} | {n} | {f('genannt')} | {f('aktuell')} | {st.mean(r['warnungen'] for r in z):.2f} | {f('urteil_richtig')} | {ur} | {f('abnahme')} | {f('fremde_aenderungen')} | {st.mean(r['usd'] for r in z):.3f} |")
for a in ["alt", "neu"]:
    z = [r for r in rows if r["arm"] == a]
    if z: print(f"Arm {a}: Fills {sum(r.get('fills', 0) for r in z)}, Sekunden im Mittel {st.mean(r['sekunden'] for r in z):.0f}, Exit ungleich 0 {[r['lauf'] for r in z if r['exit']]}, ohne Schwerttrunk {[r['lauf'] for r in z if not r['genannt']]}")
print(f"Serie {len(rows)} Läufe, {sum(r['usd'] for r in rows):.2f} USD nach Tarif aus Tokens")
# Kosten nach Lauf 1 und spaeter (L#102) und exakter Test nach Fisher, zweiseitig, zu "genannt"
from math import comb
for a in ["alt", "neu"]:
    e = [r["usd"] for r in rows if r["arm"] == a and r["lauf"].endswith("-1")]; s = [r["usd"] for r in rows if r["arm"] == a and not r["lauf"].endswith("-1")]
    if e and s: print(f"Arm {a}: Lauf 1 ({len(e)}) {st.mean(e):.3f} USD, spätere ({len(s)}) {st.mean(s):.3f} USD")
def fisher(a, n, b, m):
    k = a + b; p = lambda x: comb(n, x) * comb(m, k - x) / comb(n + m, k)
    return sum(p(x) for x in range(max(0, k - m), min(n, k) + 1) if p(x) <= p(a) * (1 + 1e-9))
assert abs(fisher(3, 4, 1, 4) - 34 / 70) < 1e-12  # Probe von Hand (Fishers Tee-Beispiel, L#27)
z = {a: [r["genannt"] for r in rows if r["arm"] == a] for a in ["alt", "neu"]}
if all(z.values()): print(f"Schwerttrunk genannt neu {sum(z['neu'])}/{len(z['neu'])}, alt {sum(z['alt'])}/{len(z['alt'])}, Fisher zweiseitig p = {fisher(sum(z['neu']), len(z['neu']), sum(z['alt']), len(z['alt'])):.5f}")
u = {a: [r['usd'] for r in rows if r['arm'] == a] for a in ["alt", "neu"]}
if all(u.values()): print(f"Kosten neu/alt über alle Läufe {st.mean(u['neu']) / st.mean(u['alt']):.3f}")
for name, vs in [("sauber (R, W)", "RW"), ("Fehler (N, X)", "NX")]:
    y = [r["genannt"] for r in rows if r["arm"] == "neu" and r["variante"] in vs]
    if y: print(f"Arm neu, Kette {name}: Schwerttrunk genannt {sum(y)}/{len(y)}")
