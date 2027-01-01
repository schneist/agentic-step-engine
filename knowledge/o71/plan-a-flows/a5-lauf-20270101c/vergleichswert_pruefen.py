"""Einwand 5 aus dem dritten Lauf von a5-lesen: Ist der gespeicherte Überschuss, von dem die eigene Sparte unter der Pivot-Regel abzieht
(warteschlange() in agents/firma/auswertung.py), in jeder Runde gleich dem, den raeumung.py für die wahren Meldungen selbst rechnet?
    python3 knowledge/o71/plan-a-flows/a5-lauf-20270101c/vergleichswert_pruefen.py <auction-klon>
Kein Modell. Exit 0, wenn alle gleich sind, sonst 1."""
import os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
firma = Path(sys.argv[1]).resolve() / "agents/firma"
sys.path[:0] = [str(firma), str(firma.parent)]
import auswertung, raeumung  # noqa: E402
from gemeinsam import runden  # noqa: E402


def eine(job):
    return raeumung.raeumen(job)[0]


if __name__ == "__main__":
    anders = 0
    for satz, rr in runden().items():
        q = auswertung.warteschlange(satz)
        with ProcessPoolExecutor(os.cpu_count()) as ex:
            selbst = list(ex.map(eine, [(satz, r["id"], ("t",) * len(r["orders"])) for r in rr]))
        ab = [(r["id"], q[r["id"]][0], s) for r, s in zip(rr, selbst) if q[r["id"]][0] != s]
        arten = sorted({type(q[r["id"]][0]).__name__ for r in rr} | {type(s).__name__ for s in selbst})
        print(f"{satz}: {len(rr) - len(ab)} von {len(rr)} Runden gleich (Zahlen vom Typ {', '.join(arten)}); Summe gespeichert {sum(q[r['id']][0] for r in rr)}, gerechnet {sum(selbst)}")
        for x in ab[:5]:
            print("  anders:", *x)
        anders += len(ab)
    sys.exit(1 if anders else 0)
