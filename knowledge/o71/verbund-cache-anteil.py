#!/usr/bin/env python3
"""Anteile je Tokenart am Unterschied „fremd“ weniger „zusammen“ (Tabelle E.16 in anhang-e.md, gerundete USD).

Prüft die Summe der Teile gegen die gedruckte Differenz (höchstens 0,0002 USD Rundung), sonst Exit 1.
Eine Aufteilung der Kosten, keine Ursache.
"""
import pathlib, sys
t = (pathlib.Path(__file__).parent / "anhang-e.md").read_text()
zeilen = t[t.index("**Table E.16.**"):].split("\n\n")[1].split("\n")[2:]
if len(zeilen) != 3:
    sys.exit(f"Tabelle E.16: {len(zeilen)} Zeilen statt 3")
for z in zeilen:
    modell, *w = [c.strip() for c in z.strip("|").split("|")]
    d, aus, schr, les, ein = map(float, w)
    s = aus + schr + les + ein
    if abs(s - d) > 0.0002:
        sys.exit(f"{modell}: Teile {s:.4f}, Tabelle {d}")
    print(f"{modell}: Cache {100*(schr+les)/s:.0f} % (schreiben {100*schr/s:.0f}, lesen {100*les/s:.0f}), Ausgabe {100*aus/s:.0f} %")
