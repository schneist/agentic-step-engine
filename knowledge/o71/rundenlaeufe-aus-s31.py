#!/usr/bin/env python3
"""Runden-Läufe mit lauter gültigen Antworten je Modell und Regel, für die Legende von Tabelle 2 (Anfrage ANFRAGE_GUTACHTEN_REST.md).

    rundenlaeufe-aus-s31.py <entwurf.md> <zusatz.md>

Liest aus Tabelle S31 des Zusatzmaterials, wie viele der 240 Runden-Läufe eines Modells unter jeder Regel eine ungültige
Antwort haben, und druckt den Rest. Proben aus einem zweiten Weg, bei Abweichung Abbruch: je Modell die Spalte
„round-runs“ von Tabelle 3 des Entwurfs (Pivot-Regel), über alle acht die Summen im Absatz „Who keeps the surplus“
(1846, 1840, 1771), und für nova-pro unter list prices die Zahl in der Legende von Tabelle 2.
"""
import re, sys

def zeilen(text, kopf):
    """Zeilen der Tabelle, deren Legende mit kopf beginnt: Liste von Listen der Zellen."""
    i = text.index(kopf); t = text[i:].split("\n\n")
    tab = next(b for b in t if b.lstrip().startswith("|"))
    return [[c.strip() for c in z.strip().strip("|").split("|")] for z in tab.strip().splitlines()[2:]]

def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    entwurf, zusatz = open(sys.argv[1]).read(), open(sys.argv[2]).read()
    regeln = ["pivot", "pay-as-bid", "list prices"]
    s31 = {z[0]: [int(x) for x in z[1].split(",")] for z in zeilen(zusatz, "**Table S31.**")}
    t3 = {z[0]: int(z[1]) for z in zeilen(entwurf, "**Table 3.**")}
    if len(s31) != 8: sys.exit(f"Tabelle S31: {len(s31)} Modelle statt 8")
    gut = {m: [240 - u for u in v] for m, v in s31.items()}
    for m, v in gut.items():
        if t3[m] != v[0]: sys.exit(f"{m}: Tabelle 3 nennt {t3[m]} Runden-Läufe unter der Pivot-Regel, aus S31 folgen {v[0]}")
    summen = [sum(v[i] for v in gut.values()) for i in range(3)]
    absatz = re.search(r"end below zero in \d+ of (\d+)\s+round-runs under pay-as-bid, against \d+ of (\d+) under the pivot rule and \d+ of\s+(\d+) under list prices", entwurf)
    if not absatz: sys.exit("Absatz 'Who keeps the surplus': Satz mit den drei Summen nicht gefunden")
    erwartet = [int(absatz.group(2)), int(absatz.group(1)), int(absatz.group(3))]
    if summen != erwartet: sys.exit(f"Summen {summen} aus S31, der Entwurf nennt {erwartet}")
    nova = re.search(r"nova-pro under list prices: (\d+) of 240 round-runs", entwurf)
    if not nova or int(nova.group(1)) != gut["nova-pro"][2]: sys.exit("Legende von Tabelle 2: nova-pro unter list prices passt nicht zu S31")
    print("| model | round-runs with every answer valid, of 240: pivot | pay-as-bid | list prices |\n|---|---|---|---|")
    for m, v in gut.items(): print(f"| {m} | {v[0]} | {v[1]} | {v[2]} |")
    print(f"| all eight, of 1920 | {summen[0]} | {summen[1]} | {summen[2]} |")
    print(f"Proben: Tabelle 3 nennt für jedes der 8 Modelle dieselbe Zahl unter der Pivot-Regel; die Summen stehen so im Absatz 'Who keeps the surplus'; nova-pro unter list prices steht so in der Legende von Tabelle 2.")

if __name__ == "__main__": main()
