#!/usr/bin/env python3
"""Karte fürs Kürzen des Entwurfs: wo die Wörter liegen und welche Sätze wiederholen, was im Hauptteil steht.

  kuerzungskarte.py abschnitte <entwurf.md>
  kuerzungskarte.py karte <entwurf.md> <von> <bis>          je Absatz: Wörter nach Art des Satzes
  kuerzungskarte.py saetze <entwurf.md> <nr> [<nr> …]       je Satz: Art, Fundstelle im Hauptteil, Kennung
  kuerzungskarte.py vorschlag <entwurf.md> <vorschlag.tsv>  Tabelle der Vorschläge mit Wörtern und Ersparnis
  kuerzungskarte.py gegen <entwurf.md> <gegen.tsv> <von> <bis>   was ein Absatz über seinen Kurzblock hinaus trägt

Absätze sind nummeriert wie die Kurzblöcke der Lesefassung (lesefassung.py absaetze). Hauptteil heißt hier: die Absätze
der Abschnitte 3 bis 6, Tabellen eingeschlossen. Ein Satz aus Einleitung, Abschnitt 7, 8 oder 9 ist

  W  wörtlich im Hauptteil: mindestens 70 % seiner Inhaltswörter stehen in einem Satz dort (oder zwei benachbarten),
     gerechnet wie tools/kuerzungsprobe.py; wer ihn streicht, antwortet dort mit „trägt: Absatz n“
  Z  Zahlen im Hauptteil: er nennt Zahlen, und jede davon steht auch in einem Absatz des Hauptteils
  E  eigene Zahl: mindestens eine seiner Zahlen steht in keinem Absatz des Hauptteils
  N  nur hier: keine Zahl und kein Satz des Hauptteils mit denselben Wörtern (Rahmen, Rat, Grenze, Überleitung)

Ein „!“ dahinter: der Satz hat ein einschränkendes Wort (not, only, but …); kuerzungsprobe.py verlangt für ihn
„trägt:“ oder „entbehrlich:“. Grenze: Die Karte vergleicht Wörter und Zahlen, nicht Bedeutung. Ein Satz der Art N kann
dasselbe sagen wie einer im Hauptteil, nur mit anderen Wörtern; ein Satz der Art Z kann mit denselben Zahlen etwas
anderes sagen. Sie sagt, wo nachzusehen ist, nicht, was gestrichen werden darf.
"""
import re
import subprocess
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent.parent / "tools"))
import kuerzungsprobe as kp  # noqa: E402

VERWEIS = r"\[[^\]]*\]|\b(?:Sections?|Tables?|Figures?|Box|Appendix|Proposition|Corollary|Remark) [A-Z]?[\w.]*\d(?:(?: to | and |, )[A-Z]?[\w.]*\d)*|\bS\d+[a-z]?\b|\b[A-Z]\.\d+\b"


def absaetze(entwurf):
    aus = subprocess.run([sys.executable, str(HIER / "lesefassung.py"), "absaetze", entwurf], capture_output=True, text=True, check=True).stdout
    out, cur, kopf = [], None, ""
    for zeile in aus.splitlines():
        m = re.match(r"\[(P-[0-9a-f]{6}|-)\] ?(.*)", zeile)
        if m:
            if m.group(1) == "-":
                if m.group(2).startswith("#"):
                    kopf = m.group(2).lstrip("# ").strip()
                cur = None
            else:
                cur = [m.group(1), kopf, m.group(2)]
                out.append(cur)
        elif cur is not None and zeile.strip():
            cur[2] += " " + zeile.strip()
    return out


def art(text):
    t = text.lstrip()
    return "Tabelle" if t.startswith("|") else "Bild" if t.startswith(("![", "**Figure", "*Figure")) else "Text"


def zahlen(satz):
    """Zahlen eines Satzes, die einen Befund tragen können: mit Dezimalpunkt oder ab 10; Verweise und Quellen zählen nicht."""
    s = re.sub(VERWEIS, " ", satz)
    return {z.replace(",", "") for z in re.findall(r"(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w]|\.\d)", s) if "." in z or int(z.replace(",", "")) >= 10}


def hauptteil(abs_):
    return [n for n, (_, k, _) in enumerate(abs_, 1) if re.match(r"[3-6]\b", k)]


def einordnen(abs_):
    """Zu jedem Satz der Absätze außerhalb des Hauptteils: (Art, Fundstelle, einschränkend)."""
    ht = hauptteil(abs_)
    dort = {n: kp.saetze(abs_[n - 1][2]) for n in ht if art(abs_[n - 1][2]) == "Text"}
    wo_zahl = {}
    for n in ht:
        for z in zahlen(abs_[n - 1][2]):
            wo_zahl.setdefault(z, n)
    out = {}
    for n, (_, _, t) in enumerate(abs_, 1):
        if n in ht or art(t) != "Text":
            continue
        zeilen = []
        for s in kp.saetze(t):
            best = max(((kp.anteil(s, ss), m) for m, ss in dort.items()), default=(0, 0))
            zs = zahlen(s)
            if len(kp.woerter(s)) >= 2 and best[0] >= kp.SCHWELLE:
                a, wo = "W", f"Absatz {best[1]}"
            elif zs and all(z in wo_zahl for z in zs):
                a, wo = "Z", "Absatz " + ", ".join(str(x) for x in sorted({wo_zahl[z] for z in zs}))
            elif zs:
                a, wo = "E", "nicht im Hauptteil: " + ", ".join(sorted(z for z in zs if z not in wo_zahl))
            else:
                a, wo = "N", ""
            zeilen.append((s, a, wo, bool(re.search(kp.EINSCHRAENKUNG, s, re.I))))
        out[n] = zeilen
    return out


def w(s):
    return len(s.split())


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    befehl, abs_ = argv[1], absaetze(argv[2])
    if befehl == "abschnitte":
        print("| Abschnitt | Absätze | Nr. | Wörter Text | Wörter Tabellen | Wörter Bildlegenden |\n|---|---|---|---|---|---|")
        sek, ges = {}, [0, 0, 0, 0]
        for n, (_, k, t) in enumerate(abs_, 1):
            s = sek.setdefault(k, {"von": n, "bis": n, "Text": 0, "Tabelle": 0, "Bild": 0, "n": 0})
            s["bis"], s["n"] = n, s["n"] + 1
            s[art(t)] += w(t)
        for k, s in sek.items():
            print(f"| {k} | {s['n']} | {s['von']} bis {s['bis']} | {s['Text']} | {s['Tabelle']} | {s['Bild']} |")
            ges = [ges[0] + s["n"], ges[1] + s["Text"], ges[2] + s["Tabelle"], ges[3] + s["Bild"]]
        print(f"| zusammen | {ges[0]} | | {ges[1]} | {ges[2]} | {ges[3]} |")
        return 0
    ein = einordnen(abs_)
    if befehl == "karte":
        von, bis = int(argv[3]), int(argv[4])
        print("| Nr. | Kennung | Wörter | W wörtlich im Hauptteil | Z Zahlen im Hauptteil | E eigene Zahl | N nur hier | davon einschränkend (E, N) |\n|---|---|---|---|---|---|---|---|")
        ges = [0] * 6
        for n in range(von, bis + 1):
            if n not in ein:
                continue
            je = {a: sum(w(s) for s, b, _, _ in ein[n] if b == a) for a in "WZEN"}
            grenze = sum(1 for _, b, _, e in ein[n] if e and b in "EN")
            zeile = [sum(je.values()), je["W"], je["Z"], je["E"], je["N"], grenze]
            ges = [a + b for a, b in zip(ges, zeile)]
            print(f"| {n} | {abs_[n - 1][0]} | " + " | ".join(str(x) for x in zeile[:5]) + f" | {grenze} Sätze |")
        print(f"| {von} bis {bis} | | " + " | ".join(str(x) for x in ges[:5]) + f" | {ges[5]} Sätze |")
        return 0
    if befehl == "saetze":
        for n in (int(x) for x in argv[3:]):
            print(f"## Absatz {n} {abs_[n - 1][0]} ({abs_[n - 1][1]})")
            for s, a, wo, e in ein.get(n, []):
                print(f"- {a}{'!' if e else ''} {w(s)} W {kp.kennung(s)}{' · ' + wo if wo else ''}: {s}")
        return 0
    if befehl == "vorschlag":
        print("| Maßnahme | Absätze | Wörter jetzt | Wörter danach (Vorschlag) | Ersparnis |\n|---|---|---|---|---|")
        gj = gd = 0
        for zeile in Path(argv[3]).read_text().splitlines():
            if not zeile.strip() or zeile.startswith("#"):
                continue
            name, nrn, ziel = zeile.split("\t")[:3]
            ns = [int(x) for teil in nrn.split(",") for x in (range(int(teil.split("-")[0]), int(teil.split("-")[-1]) + 1))]
            jetzt = sum(w(abs_[n - 1][2]) for n in ns)
            gj, gd = gj + jetzt, gd + int(ziel)
            print(f"| {name} | {nrn.replace('-', ' bis ').replace(',', ', ')} | {jetzt} | {ziel} | {jetzt - int(ziel)} |")
        print(f"| zusammen | | {gj} | {gd} | {gj - gd} |")
        return 0
    if befehl == "gegen":
        von, bis = int(argv[4]), int(argv[5])
        nach_id = {z.split("\t")[1]: z.split("\t") for z in Path(argv[3]).read_text().splitlines() if z and not z.startswith("#")}
        for n in range(von, bis + 1):
            f = nach_id.get(abs_[n - 1][0])
            if f and f[2] != "G" and f[4]:
                print(f"- {n} ({abs_[n - 1][0]}, {w(abs_[n - 1][2])} W): {f[4]}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
