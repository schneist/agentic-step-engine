# variante.py <name> <klon>: baut eine Variante in einem frischen Klon (Basis d788723c) und committet sie
import subprocess, sys
name, k = sys.argv[1:3]
def ersetze(datei, alt, neu):
    p = f"{k}/{datei}"; t = open(p, encoding="utf-8").read()
    assert t.count(alt) == 1, (datei, alt, t.count(alt)); open(p, "w", encoding="utf-8").write(t.replace(alt, neu))
if name == "R": pass
elif name == "N":
    ersetze("gen_heck.py", '    add("       SPANTFLAECHENKURVE  (Bezug: Gleitebene, nicht Wasserlinie)")\n',
            '    add("       SPANTFLAECHENKURVE  (Bezug: Gleitebene, nicht Wasserlinie)")\n    add("       Spant bei 10 % der Laenge: nan cm2")\n')
elif name == "X":
    ersetze("vorstag.py", 'if __name__ == "__main__":\n    raise SystemExit(main())', 'if __name__ == "__main__":\n    main()\n    raise SystemExit(1)')
elif name == "W":
    ersetze("scantlings.py", 'DONOR_EUR = 10000.0 ', 'DONOR_EUR = 11500.0 ')
else: sys.exit("unbekannt")
g = lambda *a: subprocess.run(["git", "-C", k, *a], check=True, capture_output=True)
if name != "R":
    g("-c", "user.name=replay", "-c", "user.email=replay@invalid", "commit", "-qam", f"Replay-Variante {name}")
print(name, "ok")
