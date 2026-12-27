#!/usr/bin/env python3
"""Schnittplan für eine dünne Fassung von Paper 1: je Abschnitt des Entwurfs Absätze, Wörter und ein Vorschlag.

    python3 knowledge/o71/schnittplan-duenn.py knowledge/o71/entwurf-paper1.md knowledge/o71/lesefassung-notizen.txt

Absätze wie in lesefassung.py (ein Block zwischen Leerzeilen von Abstract bis Declarations). Wörter: Folgen aus Buchstaben und
Ziffern im Fließtext; Tabellen und Bilder mit ihrer Unterschrift zählen als Absatz, ihre Wörter aber nicht. Der Vorschlag je
Abschnitt steht unten in PLAN und ist ein Urteil der Review-Sitzung, keine Rechnung.
Proben (Exit 1 mit Meldung): Jeder Abschnitt mit Absätzen hat einen Vorschlag und jeder Vorschlag einen Abschnitt; die Zahl der
Absätze ist die Zahl der Notizen der Lesefassung (anderer Weg: die Notizen wurden je Absatz von Hand geschrieben); die Summen
der vier Gruppen ergeben die Summe aller Abschnitte.
"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lesefassung import bloecke

GRUPPEN = ["bleibt", "bleibt, gekürzt", "ins Zusatzmaterial", "in den neuen Artikel"]
PLAN = [  # (Anfang der Überschrift, Gruppe, was damit geschieht)
    ("Abstract", "bleibt", "neu geschrieben nach dem Ergebnis von Versuch 75"),
    ("1 Introduction", "bleibt, gekürzt", "nur der Fall und die Frage; die Auswege fallen weg"),
    ("2 Related work", "bleibt, gekürzt", "die Arbeiten zum Melden; die zu Schlangen fallen weg"),
    ("3 The market", "bleibt", "Markt und drei Regeln"),
    ("4 Experimental", "bleibt", "Aufbau des Hauptversuchs"),
    ("5 Controls", "ins Zusatzmaterial", "worauf eine wahre Angabe der fünf beruht"),
    ("6.1 ", "bleibt", "Hauptbefund: wer die Wahrheit nennt und was es kostet"),
    ("6.2 ", "bleibt, gekürzt", "eine einfachere Regel kann besser sein"),
    ("6.3 ", "ins Zusatzmaterial", "Schlange, Mittelwerte, Wählen; im Text bleibt der eine Vergleich mit der informierten Schlange"),
    ("6.4 Another", "bleibt, gekürzt", "Überleitung"),
    ("6.4.1 ", "bleibt, gekürzt", "wird der Ort von Versuch 75: gesagt, angewiesen, ohne Erlaubnis"),
    ("6.4.2 ", "bleibt, gekürzt", "Abstand der fünf zu den acht: ein Absatz, der Rest ins Zusatzmaterial"),
    ("6.5 What", "ins Zusatzmaterial", "Überleitung zu den Kontrollen"),
    ("6.5.1 ", "ins Zusatzmaterial", "geänderte Zahlung"),
    ("6.5.2 ", "ins Zusatzmaterial", "keine Zahlung beschrieben"),
    ("6.5.3 ", "in den neuen Artikel", "Zahlen aus Verträgen: dort beginnt die neue Story"),
    ("7 What a coordinator", "in den neuen Artikel", "der Rat; hier bleiben zwei Sätze im Schluss"),
    ("8 Limitations", "bleibt, gekürzt", "nur die Grenzen dessen, was bleibt"),
    ("9 Conclusion", "bleibt, gekürzt", "neu nach Versuch 75"),
]


def woerter(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", s))


def main(argv):
    if len(argv) != 2:
        print(__doc__, file=sys.stderr); return 2
    text, notizen = Path(argv[0]).read_text(), Path(argv[1]).read_text()
    sec, rows, order = None, {}, []
    for k, b in bloecke(text):
        s = b.strip()
        m = re.match(r"(#{2,4}) (.+)", s)
        if m and "\n" not in s:
            sec = m.group(2); continue
        if not k:
            continue
        if sec not in rows:
            rows[sec] = [0, 0]; order.append(sec)
        rows[sec][0] += 1
        if not (s.startswith("|") or s.startswith("**Table") and "\n|" in s or s.startswith("![")):
            rows[sec][1] += woerter(s)
    plan = {}
    for anfang, gruppe, was in PLAN:
        treffer = [s for s in order if s.startswith(anfang)]
        if len(treffer) != 1 or gruppe not in GRUPPEN:
            print(f"schnittplan: Vorschlag „{anfang}“ trifft {len(treffer)} Abschnitte, nicht genau einen, oder die Gruppe fehlt", file=sys.stderr); return 1
        plan[treffer[0]] = (gruppe, was)
    ohne = [s for s in order if s not in plan]
    if ohne:
        print(f"schnittplan: Abschnitt ohne Vorschlag: {ohne}", file=sys.stderr); return 1
    n_notizen = sum(1 for z in notizen.splitlines() if z.strip() and not z.startswith("#"))
    n_abs = sum(r[0] for r in rows.values())
    if n_abs != n_notizen:
        print(f"schnittplan: {n_abs} Absätze im Entwurf, {n_notizen} Notizen der Lesefassung", file=sys.stderr); return 1
    print("| Abschnitt | Wörter | Vorschlag | was damit geschieht |\n|---|---|---|---|")
    summe = {g: [0, 0] for g in GRUPPEN}
    for s in order:
        g, was = plan[s]
        summe[g][0] += rows[s][0]; summe[g][1] += rows[s][1]
        print(f"| {s} | {rows[s][1]} | {g} | {was} |")
    alle = sum(r[1] for r in rows.values())
    if sum(v[1] for v in summe.values()) != alle or sum(v[0] for v in summe.values()) != n_abs:
        print("schnittplan: die Gruppen ergeben nicht die Summe", file=sys.stderr); return 1
    print()
    print("| Gruppe | Absätze | Wörter | Anteil der Wörter |\n|---|---|---|---|")
    for g in GRUPPEN:
        print(f"| {g} | {summe[g][0]} | {summe[g][1]} | {100 * summe[g][1] / alle:.1f} % |")
    print(f"| alle | {n_abs} | {alle} | 100.0 % |")
    im_text = summe["bleibt"][1] + summe["bleibt, gekürzt"][1]
    print(f"\nIm Haupttext blieben höchstens {im_text} von {alle} Wörtern ({100 * im_text / alle:.1f} %), bevor gekürzt wird; "
          f"davon stehen {summe['bleibt, gekürzt'][1]} in Abschnitten, die gekürzt werden. Hinzu kommt der Text zu Versuch 75.")
    halb = summe["bleibt"][1] + summe["bleibt, gekürzt"][1] // 2
    print(f"Als Annahme, kein Befund: Gehen die gekürzten Abschnitte auf die Hälfte, sind es {halb} Wörter, {100 * halb / alle:.1f} % von heute.")
    print(f"Proben: {n_abs} Absätze wie {n_notizen} Notizen der Lesefassung; jeder der {len(order)} Abschnitte hat genau einen Vorschlag; die Gruppen ergeben die Summe.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
