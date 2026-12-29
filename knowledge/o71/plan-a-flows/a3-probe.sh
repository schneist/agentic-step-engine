#!/usr/bin/env bash
# Probe von a3-seite ohne Modell (tools/ersatzmodell.py, L#105): kein Modell, kein Netz, kein Geld.
#   knowledge/o71/plan-a-flows/a3-probe.sh
# Das Ersatzmodell schreibt die Seite, der Nutzer antwortet aus einer Liste. Die Fassung des Plans und der Auszug kommen
# frisch aus dem Skript des Plans, die Seite der Probe aus beiden (je Ausgang aus 3.7 eine Aussage). Geprüft wird je Fall
# der Exit und was im Lauf steht:
#   a  richtige Seite, der Nutzer sagt ja: bis zum Ende
#   b  erst fehlt einer Aussage der Block (Abnahme rot), dann berichtigt der Agentenschritt sie mit EditFile: bis zum Ende
#   c  eine Zahl, die nicht im Plan steht, in jedem Durchlauf: Das Tor nach der Abnahme bricht ab; die Frage kommt nicht
#   d  richtige Seite, der Nutzer sagt nein: abgebrochen, die Seite ist nicht bestätigt
#   e  die Fassung des Plans fehlt: Abbruch vor dem Agentenschritt
# Welchen Mangel die Abnahme nennt, prüft tools/artikel-a/seite-pruefen-test.sh; hier zählt, dass der Flow danach richtig weitergeht.
# Die Fälle laufen zugleich, jeder in seiner Kopie. Exit 1 mit „a3-probe: …“, wenn ein Fall anders ausgeht.
set -u
hier="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$hier/../../.." && pwd)"; cd "$repo" || exit 1
export LC_ALL=C.UTF-8
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
D=knowledge/o71; seite="$D/artikel-a-seite.md"
vorlage="$tmp/vorlage"; mkdir -p "$vorlage/$D" "$vorlage/tools/artikel-a"
# was der Flow braucht: die Fassung des Plans, der Auszug, die Abnahme und die zwei Werkzeuge, die sie aufruft
python3 "$D/plan-folgeartikel.py" --json "$vorlage/$D/artikel-a-plan.json" > /dev/null || exit 1
python3 "$D/plan-folgeartikel.py" --auszug "$vorlage/$D/artikel-a-plan-auszug.md" > /dev/null || exit 1
cp -p tools/artikel-a/seite-pruefen.sh "$vorlage/tools/artikel-a/" || exit 1
cp -p tools/vorlage-probe.py tools/zahlenprobe.py "$vorlage/tools/" || exit 1
python3 - "$vorlage/$D" "$tmp" <<'PY' || exit 1
import json, sys
from pathlib import Path
ort, tmp = Path(sys.argv[1]), Path(sys.argv[2])
plan = json.loads((ort / "artikel-a-plan.json").read_text())
teil = (ort / "artikel-a-plan-auszug.md").read_text().split("### 3.7")[1].split("\n### ")[0]
ausgaenge = [z for z in teil.splitlines() if z.startswith("|")][2:]
v = [x["nr"] for x in plan["vergleiche"]]
assert len(ausgaenge) >= 3 and len(v) >= 3, (len(ausgaenge), len(v))
block = (f"Kann den Fall haben: entfällt (every buyer can misstate in both cells). [Einheit: Anteil; Nenner: {len(plan['modelle'])} Modelle; "
         "Art: Befund; Vergleich: gleich (dieselben Käufer und Läufe in beiden Zellen)]")
satz = lambda i: f"{i + 1}. If outcome {i + 1} of the plan comes about ({v[i % len(v)]}), the article says what the plan names for it."
kopf = "# A company, its divisions and their agents\n\n"
fuss = "\n\n## Abstract, skeleton\n\nSetting; design; one finding for each outcome above; limits.\n"
zeilen = [f"{satz(i)} {block}" for i in range(len(ausgaenge))]
gut = kopf + "\n".join(zeilen) + fuss
ohne_block = kopf + "\n".join([zeilen[0], satz(1)] + zeilen[2:]) + fuss
mit_zahl = gut.replace(satz(0), satz(0)[:-1] + ": the share falls to 61 %.")
assert ohne_block != gut and mit_zahl != gut
datei = "knowledge/o71/artikel-a-seite.md"
fertig = {"type": "Done", "summary": "fertig"}
schreibt = lambda text: {"type": "Seq", "steps": [{"type": "WriteFile", "path": datei, "content": text}, fertig]}
aendert = lambda alt, neu: {"type": "Seq", "steps": [{"type": "EditFile", "path": datei, "expectedOld": alt, "replacement": neu}, fertig]}
faelle = {
    "a": {"modell": [schreibt(gut)], "nutzer": ["ja"]},
    "b": {"modell": [schreibt(ohne_block), aendert(satz(1) + "\n", zeilen[1] + "\n")], "nutzer": ["ja"]},
    "c": {"modell": [schreibt(mit_zahl), fertig, fertig], "nutzer": ["ja"]},
    "d": {"modell": [schreibt(gut)], "nutzer": ["nein"]},
    "e": {"modell": [], "nutzer": ["ja"]},
}
for name, f in faelle.items():
    (tmp / f"{name}.json").write_text(json.dumps(f, ensure_ascii=False))
PY
fall() {  # Name, Beschreibung, erwarteter Exit, liegt die Fassung des Plans da (ja|nein), dann: Text, der im Lauf stehen muss (+; als Muster ~) oder nicht stehen darf (-)
  local name="$1" was="$2" soll="$3" da="$4"; shift 4
  local ws="$tmp/ws-$name"; cp -rp "$vorlage" "$ws"
  [ "$da" = ja ] || rm "$ws/$D/artikel-a-plan.json"
  tools/ersatzmodell.py "$tmp/$name.json" "$hier/a3-seite.flow.json" "$hier/a3-seite.envelope.json" "$hier/config-text.json" "$ws" > "$tmp/$name.aus" 2>&1; local ist=$?
  [ -n "${A3_ZEIGEN:-}" ] && cp "$tmp/$name.aus" "$A3_ZEIGEN/a3-$name.aus"
  [ "$ist" = "$soll" ] || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a3-probe: Fall $name ($was): Exit $ist statt $soll"; exit 1; }
  local t
  for t in "$@"; do
    case "$t" in
      +*) grep -qF -- "${t#+}" "$tmp/$name.aus" || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a3-probe: Fall $name ($was): im Lauf fehlt „${t#+}“"; exit 1; } ;;
      ~*) grep -qE -- "${t#\~}" "$tmp/$name.aus" || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a3-probe: Fall $name ($was): im Lauf fehlt das Muster „${t#\~}“"; exit 1; } ;;
      -*) ! grep -qF -- "${t#-}" "$tmp/$name.aus" || { echo "a3-probe: Fall $name ($was): im Lauf steht „${t#-}“"; exit 1; } ;;
    esac
  done
  echo "ok    Fall $name ($was)"
}
namen=()
start() { namen+=("$1"); ( fall "$@" ) > "$tmp/$1.erg" 2>&1 & }
# Was die Abnahme ausgibt, sieht der Agentenschritt, der Lauf nennt davon nur Exit und Zeilenzahl: 1 Zeile, wenn sie besteht; 2, wenn ein Mangel und die Form dastehen
steht="done   Die Seite steht und ist vom Nutzer gelesen"; besteht="seite-pruefen.sh exit 0  (1 Zeile)"; mangel="seite-pruefen.sh exit 1  (2 Zeilen)"
ab="Lauf abgebrochen: Schritt [0-9]+ bricht ab:"
start a "richtige Seite, der Nutzer sagt ja" 0 ja "+1 Aufrufe, 1 Antworten vorgegeben, 1 von 1 Antworten des Nutzers gegeben" "+verify bestanden (Durchlauf 1)" "+$besteht" "-$mangel" "+$steht"
start b "erst fehlt ein Block, dann mit EditFile berichtigt" 0 ja "+2 Aufrufe, 2 Antworten vorgegeben, 1 von 1 Antworten des Nutzers gegeben" "+verify nicht bestanden (Durchlauf 1)" "+$mangel" "+CAS ok" "+$besteht" "+verify bestanden (Durchlauf 2)" "+$steht"
start c "eine Zahl, die nicht im Plan steht, in jedem Durchlauf" 3 ja "+3 Aufrufe, 3 Antworten vorgegeben, 0 von 1 Antworten des Nutzers gegeben" "+$mangel" "-$besteht" "+verify nicht bestanden (Durchlauf 3)" "~$ab Die Abnahme ./tools/artikel-a/seite-pruefen.sh ist auch im letzten von 3 Durchläufen nicht bestanden" "-$steht"
start d "der Nutzer sagt nein" 3 ja "+1 Aufrufe, 1 Antworten vorgegeben, 1 von 1 Antworten des Nutzers gegeben" "+verify bestanden (Durchlauf 1)" "~$ab Der Nutzer hat die Seite nicht bestätigt" "-$steht"
start e "die Fassung des Plans fehlt" 3 nein "+0 Aufrufe, 0 Antworten vorgegeben, 0 von 1 Antworten des Nutzers gegeben" "~$ab knowledge/o71/artikel-a-plan.json fehlt" "-$steht"
wait
rot=0
for n in "${namen[@]}"; do cat "$tmp/$n.erg"; grep -q "^ok    Fall $n " "$tmp/$n.erg" || rot=1; done
[ $rot = 0 ] || exit 1
echo "a3-probe: alle Fälle wie erwartet"
