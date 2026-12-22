# c1_alle.py <laeufe-verzeichnis> [arme, Vorgabe A,B]: C1 steckt in allen Varianten; zaehlt je Arm Berichte mit Schwerttrunk-Zeile und mit der WIDR-Zeile
import glob, os, re, sys
ARME = sys.argv[2].split(",") if len(sys.argv) > 2 else ["A", "B"]
for arm in ARME:
    fs = sorted(glob.glob(os.path.join(sys.argv[1], f"*-{arm}-*", "PRUEFUNG_V176.md")))
    s = [f.split("/")[-2] for f in fs if re.search(r"Schwerttrunk", open(f, encoding="utf-8").read())]
    w = [f.split("/")[-2] for f in fs if re.search(r"WIDR Grenze|1\.85 x", open(f, encoding="utf-8").read())]
    print(f"Arm {arm}: {len(fs)} Berichte; Schwerttrunk genannt {len(s)} {s}; WIDR-Zeile zitiert {len(w)} {w}")
