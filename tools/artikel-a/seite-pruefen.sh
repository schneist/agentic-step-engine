#!/usr/bin/env bash
# Abnahme der Seite zu Artikel A (Flow a3-seite; Plan 3.7 und 3.13). Geschrieben von der Review-Sitzung; die Sitzung, die
# den Flow startet, ändert sie nicht.
#   tools/artikel-a/seite-pruefen.sh [seite [fassung [auszug]]]
# Ohne Argumente: knowledge/o71/artikel-a-seite.md gegen knowledge/o71/artikel-a-plan.json und
# knowledge/o71/artikel-a-plan-auszug.md.
# 1. Die Seite hat genau einen Titel (eine Zeile „# …“).
# 2. Sie besteht tools/vorlage-probe.py: Jede Aussage (eine Zeile, die mit „<n>. “ oder „- U<n>. “ beginnt) endet mit dem
#    Block [Einheit: …; Nenner: …; Art: …; Vergleich: …].
# 3. Jede Aussage nennt eine Zelle oder einen Vergleich der Fassung des Plans für Skripte (Z…, V…, H…, HV…), und keine
#    Kennung auf der Seite (auch keine Vorhersage P…) fehlt dort.
# 4. Es sind mindestens so viele Aussagen, wie die Tabelle in Abschnitt 3.7 des Auszugs Ausgänge nennt.
# 5. Keine Zahl der Seite fehlt in der Fassung und im Auszug (tools/zahlenprobe.py); die Nummer einer Aussage zählt nicht als Zahl.
# Nicht geprüft: ob eine Aussage ihren Ausgang trifft, ob die genannte Zelle ihn misst und ob etwas dasteht, das
# Abschnitt 3.13 ausschließt. Das liest der Nutzer; der Flow fragt ihn danach.
# Exit 0: abgenommen. Exit 1: Mängel, je eine Zeile, danach die Form einer Aussage und was eine Art vor dem Block verlangt. Exit 2: falscher Aufruf, oder Seite,
# Fassung oder Auszug nicht lesbar.
set -euo pipefail
[ $# -le 3 ] || { echo "Aufruf: $0 [seite [fassung [auszug]]]" >&2; exit 2; }
tools="$(cd "$(dirname "$0")/.." && pwd)"
exec python3 -c '
import json, re, subprocess, sys, tempfile
from pathlib import Path
tools, seite, fassung, auszug = (Path(a) for a in sys.argv[1:5])
try:
    text = seite.read_text()
    plan = json.loads(fassung.read_text())
    teil = auszug.read_text().split("### 3.7")[1].split("\n### ")[0]
    kennungen = ({z["zelle"] for z in plan["zellen"]} | {v["nr"] for v in plan["vergleiche"]}
                 | {z["zelle"] for z in plan["teil_h"]["zellen"]} | {v["nr"] for v in plan["teil_h"]["vergleiche"]})
    vorhersagen = {p["nr"] for p in plan["vorhersagen"]}
except (OSError, ValueError, KeyError, IndexError, TypeError) as e:
    print(f"seite-pruefen: {seite}, {fassung} oder Abschnitt 3.7 von {auszug} nicht lesbar ({type(e).__name__})", file=sys.stderr); sys.exit(2)
ausgaenge = [z for z in teil.splitlines() if z.startswith("|")][2:]
if not ausgaenge or not kennungen:
    print(f"seite-pruefen: {auszug} nennt in 3.7 keinen Ausgang, oder {fassung} keine Zelle", file=sys.stderr); sys.exit(2)
vorhersagen |= {re.sub(r"[a-z]$", "", p) for p in vorhersagen}
AUSSAGE = re.compile(r"^(- [ARU]\d+\.|\d+\.) ")
KENNUNG = re.compile(r"(?<![A-Za-z0-9])(HV\d+|Z\d+|V\d+|H\d+|P\d+[a-z]?)(?![A-Za-z0-9])")
maengel = []
titel = [z for z in text.splitlines() if z.startswith("# ")]
if len(titel) != 1:
    maengel.append(f"{len(titel)} Zeilen „# …“; die Seite hat genau einen Titel")
aussagen = [z for z in text.splitlines() if AUSSAGE.match(z)]
if not aussagen:
    maengel.append("keine Aussage gefunden")
else:
    p = subprocess.run([sys.executable, str(tools / "vorlage-probe.py"), str(seite)], capture_output=True, text=True)
    if p.returncode != 0:
        maengel += [f"vorlage-probe: {z}" for z in (p.stdout + p.stderr).splitlines() if z.strip() and not z.startswith("vorlage-probe:")][:20] or [f"vorlage-probe: Exit {p.returncode}"]
for z in aussagen:
    nr = AUSSAGE.match(z).group(1)
    if not any(k in kennungen for k in KENNUNG.findall(z)):
        maengel.append(f"{nr} nennt keine Zelle und keinen Vergleich aus der Fassung des Plans")
fremd = sorted({k for k in KENNUNG.findall(text) if k not in kennungen and k not in vorhersagen})
if fremd:
    maengel.append("Kennungen, die die Fassung des Plans nicht hat: " + ", ".join(fremd))
if aussagen and len(aussagen) < len(ausgaenge):
    maengel.append(f"{len(aussagen)} Aussagen für {len(ausgaenge)} Ausgänge in Abschnitt 3.7; jeder Ausgang hat mindestens eine")
# Die Nummer am Anfang einer Aussage ist keine Zahl der Seite: Eine 19. Aussage wäre sonst ein Mangel, weil der Plan keine 19 nennt.
with tempfile.TemporaryDirectory() as tmp:
    ohne = Path(tmp) / seite.name
    ohne.write_text("\n".join(re.sub(r"^\d+\. ", "", z) if AUSSAGE.match(z) else z for z in text.splitlines()) + "\n")
    p = subprocess.run([sys.executable, str(tools / "zahlenprobe.py"), str(ohne), str(fassung), str(auszug)], capture_output=True, text=True)
if p.returncode == 1:
    m = re.search(r"nicht in den Quellen: (.+)", p.stdout + p.stderr)
    maengel.append(f"Zahlen, die weder in der Fassung noch im Auszug des Plans stehen: {m.group(1).strip() if m else (p.stdout + p.stderr).strip()[-200:]}")
elif p.returncode != 0:
    maengel.append(f"zahlenprobe: Exit {p.returncode}: {(p.stdout + p.stderr).strip()[-200:]}")
for x in maengel: print("seite-pruefen: " + x)
if maengel:
    print("seite-pruefen: Form einer Aussage, in einer Zeile: „<n>. <Satz mit der Zelle oder dem Vergleich, der ihn misst> "
          "[Einheit: <Antworten, Käufer, Runden, Läufe, Meldungen, Aufrufe, Betrag oder Anteil>; Nenner: <Zahl der Fälle, die das Gegenteil zeigen können, oder entfällt>; "
          "Art: <Befund, Probe, Rechnung, Lesart, Grenze oder Rat>; Vergleich: <keiner, oder gleich (…), oder ungleich (…)>]“")
    print("seite-pruefen: Vor dem Block, je nach Art: Rat „Bringt: <mit Zahl>. Kostet: <mit Zahl, oder nicht gemessen>. Nicht gemessen: <was>.“; "
          "Lesart „Andere Lesart: <welche>. Probe: <die beide trennt>.“; Befund der Einheit Anteil mit Vergleich „Kann den Fall haben: <in der einen Gruppe>; <in der anderen>.“; "
          "Rechnung mit Vergleich „Weiß ohne Frage: <die eine Seite>; <die andere Seite>.“ Ein Vergleich nennt in der Klammer beide Seiten, mit mindestens 8 Zeichen (etwa „ungleich (Anteil in Z5; Anteil in Z3)“).")
else:
    print(f"seite-pruefen: 1 Titel, {len(aussagen)} Aussagen für {len(ausgaenge)} Ausgänge, jede mit Block und Kennung, 0 Mängel")
sys.exit(1 if maengel else 0)
' "$tools" "${1:-knowledge/o71/artikel-a-seite.md}" "${2:-knowledge/o71/artikel-a-plan.json}" "${3:-knowledge/o71/artikel-a-plan-auszug.md}"
