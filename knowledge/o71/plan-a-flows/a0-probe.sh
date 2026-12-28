#!/usr/bin/env bash
# Probe von a0-freigabe ohne Modell (tools/ersatzmodell.py, L#105): kein Modell, kein Netz, kein Geld.
#   knowledge/o71/plan-a-flows/a0-probe.sh
# Das Ersatzmodell schreibt die Datei mit den Entscheidungen, der Nutzer antwortet aus einer Liste. Geprüft wird je Fall
# der Exit und was im Lauf steht:
#   a  richtige Datei, überall „ja“: bis zum Ende, die Fassung des Plans und der Auszug entstehen
#   b  erst fehlt E3 (Abnahme rot), dann berichtigt der Agentenschritt die Datei mit EditFile: bis zum Ende
#   c  E3 fehlt in jedem Durchlauf: Das Tor nach der Abnahme bricht ab; die letzte Frage kommt nicht, die Fassung entsteht nicht
#   d  zweiter Start, die Datei liegt schon da, der Nutzer weicht bei E5 ab: berichtigt mit EditFile, dann Abbruch vor der
#      letzten Frage, weil eine Entscheidung vom Vorschlag abweicht
#   e  zweiter Start, die Datei liegt richtig da, überall „ja“: bis zum Ende
#   f  richtige Datei, am Ende „nein“: nicht freigegeben, die Fassung entsteht nicht
#   g  im Plan ist eine Entscheidung offen, deren Vorschlag den Plan ändert: Abbruch vor der ersten Frage
# In den Fällen a bis f steht im Plan der Kopie keine solche Entscheidung; in Fall g ist E1 so gekennzeichnet.
# Die Fälle laufen zugleich, jeder in seiner Kopie. Exit 1 mit „a0-probe: …“, wenn ein Fall anders ausgeht.
set -u
hier="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$hier/../../.." && pwd)"; cd "$repo" || exit 1
export LC_ALL=C.UTF-8
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
D=knowledge/o71; datei="$D/artikel-a-entscheidungen.md"
vorlage="$tmp/vorlage"; mkdir -p "$vorlage/$D" "$vorlage/tools/artikel-a"
# was der Flow braucht: der Plan, sein Skript samt den Dateien, aus denen es Tabellen liest, und die Abnahme
for f in plan-folgeartikel.py ANFRAGE_MODELLLISTE.md entwurf-paper1.md zusatz-paper1.md stoff-artikel-2.md; do cp -p "$D/$f" "$vorlage/$D/" || exit 1; done
cp -p tools/artikel-a/entscheidungen-pruefen.sh "$vorlage/tools/artikel-a/" || exit 1
python3 - "$D/plan-folgeartikel.md" "$tmp" <<'PY' || exit 1
import json, re, sys
from pathlib import Path
plan = Path(sys.argv[1]).read_text()
marke = "fällt vor dem Flow a0-freigabe"
frei = plan.replace(marke, "fiel vor dem Flow")  # keine Entscheidung mehr, die vorab fallen muss
e1 = next(z for z in frei.splitlines() if z.startswith("- **E1,"))
Path(sys.argv[2], "plan-frei.md").write_text(frei)
Path(sys.argv[2], "plan-vorab.md").write_text(frei.replace(e1, e1 + f" Diese Entscheidung {marke}."))
teil = frei.split("## 4 Entscheidungen des Nutzers")[1].split("\n## ")[0]
alle = [(m[1], "entschieden am" in z) for z in teil.splitlines() if (m := re.match(r"- \*\*(E\d+)[,:]", z))]
offen = [n for n, fest in alle if not fest]
assert len(offen) >= 3 and "E3" in offen and "E5" in offen, offen
zeile = lambda n, fest, a="ja", v="ja": f"{n}: {'entschieden' if fest else a} | folgt dem Vorschlag: {v}\n"
gut = "".join(zeile(n, fest) for n, fest in alle)
ohne_e3 = gut.replace(zeile("E3", False), "")
vor_e3 = zeile(*alle[[n for n, _ in alle].index("E3") - 1])  # die Zeile davor, offen oder entschieden
datei = "knowledge/o71/artikel-a-entscheidungen.md"
fertig = {"type": "Done", "summary": "fertig"}
schreibt = lambda text: {"type": "Seq", "steps": [{"type": "WriteFile", "path": datei, "content": text}, fertig]}
aendert = lambda alt, neu: {"type": "Seq", "steps": [{"type": "EditFile", "path": datei, "expectedOld": alt, "replacement": neu}, fertig]}
ja = ["ja"] * len(offen)
abweichend = ["nein, ohne Z14" if n == "E5" else "ja" for n in offen]
faelle = {
    "a": {"modell": [schreibt(gut)], "nutzer": ja + ["ja"]},
    "b": {"modell": [schreibt(ohne_e3), aendert(vor_e3, vor_e3 + zeile("E3", False))], "nutzer": ja + ["ja"]},
    "c": {"modell": [schreibt(ohne_e3), fertig, fertig], "nutzer": ja + ["ja"]},
    "d": {"modell": [aendert(zeile("E5", False), zeile("E5", False, "nein, ohne Z14", "nein"))], "nutzer": abweichend + ["ja"]},
    "e": {"modell": [fertig], "nutzer": ja + ["ja"]},
    "f": {"modell": [schreibt(gut)], "nutzer": ja + ["nein"]},
    "g": {"modell": [], "nutzer": ["ja"]},
}
for name, f in faelle.items():
    Path(sys.argv[2], f"{name}.json").write_text(json.dumps(f, ensure_ascii=False))
Path(sys.argv[2], "gut.md").write_text(gut)
Path(sys.argv[2], "fragen").write_text(str(len(offen)))
PY
fragen="$(cat "$tmp/fragen")"
fall() {  # Name, Beschreibung, erwarteter Exit, liegt die Datei schon da (ja|nein), dann: Text, der im Lauf stehen muss (+; als Muster ~) oder nicht stehen darf (-)
  # Die Ausgabe enthält vor jedem Lauf auch den Explain des Plans; die Texte unten kommen nur in den Zeilen des Laufs vor (done, exit, Lauf abgebrochen)
  local name="$1" was="$2" soll="$3" da="$4"; shift 4
  local ws="$tmp/ws-$name"; cp -rp "$vorlage" "$ws"; cp "$tmp/plan-${PLANF:-frei}.md" "$ws/$D/plan-folgeartikel.md"
  [ "$da" = ja ] && cp "$tmp/gut.md" "$ws/$datei"
  tools/ersatzmodell.py "$tmp/$name.json" "$hier/a0-freigabe.flow.json" "$hier/a0-freigabe.envelope.json" "$hier/config-text.json" "$ws" > "$tmp/$name.aus" 2>&1; local ist=$?
  [ "$ist" = "$soll" ] || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a0-probe: Fall $name ($was): Exit $ist statt $soll"; exit 1; }
  local t
  for t in "$@"; do
    case "$t" in
      +*) grep -qF -- "${t#+}" "$tmp/$name.aus" || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a0-probe: Fall $name ($was): im Lauf fehlt „${t#+}“"; exit 1; } ;;
      ~*) grep -qE -- "${t#\~}" "$tmp/$name.aus" || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a0-probe: Fall $name ($was): im Lauf fehlt das Muster „${t#\~}“"; exit 1; } ;;
      -*) ! grep -qF -- "${t#-}" "$tmp/$name.aus" || { echo "a0-probe: Fall $name ($was): im Lauf steht „${t#-}“"; exit 1; } ;;
    esac
  done
  echo "ok    Fall $name ($was)"
}
namen=()
start() { namen+=("$1"); ( fall "$@" ) > "$tmp/$1.erg" 2>&1 & }
alle="$((fragen + 1)) von $((fragen + 1)) Antworten des Nutzers gegeben"; ohne_letzte="$fragen von $((fragen + 1)) Antworten des Nutzers gegeben"
gibt_frei="done   Freigegeben:"; json="plan-folgeartikel.py --json knowledge/o71/artikel-a-plan.json exit 0"; auszug="plan-folgeartikel.py --auszug knowledge/o71/artikel-a-plan-auszug.md exit 0"
ab="Lauf abgebrochen: Schritt [0-9]+ bricht ab:"
start a "richtige Datei, überall ja" 0 nein "+1 Aufrufe, 1 Antworten vorgegeben, $alle" "+$json" "+$auszug" "+$gibt_frei"
start b "erst fehlt E3, dann mit EditFile berichtigt" 0 nein "+2 Aufrufe, 2 Antworten vorgegeben, $alle" "+verify nicht bestanden (Durchlauf 1)" "+verify bestanden (Durchlauf 2)" "+CAS ok" "+$json" "+$gibt_frei"
start c "E3 fehlt in jedem Durchlauf" 3 nein "+3 Aufrufe, 3 Antworten vorgegeben, $ohne_letzte" "+verify nicht bestanden (Durchlauf 3)" "~$ab Die Abnahme ./tools/artikel-a/entscheidungen-pruefen.sh ist auch im letzten von 3 Durchläufen nicht bestanden" "-$gibt_frei" "-$json"
start d "zweiter Start, E5 weicht ab" 3 ja "+1 Aufrufe, 1 Antworten vorgegeben, $ohne_letzte" "+CAS ok" "+verify bestanden (Durchlauf 1)" "~$ab Nicht freigegeben: Eine Entscheidung weicht vom Vorschlag ab oder ist unklar" "-$gibt_frei" "-$json"
start e "zweiter Start, Datei liegt richtig da" 0 ja "+1 Aufrufe, 1 Antworten vorgegeben, $alle" "+verify bestanden (Durchlauf 1)" "+$json" "+$gibt_frei"
PLANF=vorab start g "eine Entscheidung muss vorab fallen" 3 nein "+0 Aufrufe, 0 Antworten vorgegeben, 0 von 1 Antworten des Nutzers gegeben" "~$ab Eine Entscheidung, deren Vorschlag den Plan ändert, ist noch offen" "-$gibt_frei" "-$json"
start f "am Ende nein" 3 nein "+1 Aufrufe, 1 Antworten vorgegeben, $alle" "~$ab Nicht freigegeben. Stimmt eine Zeile nicht" "-$gibt_frei" "-$json"
wait
rot=0
for n in "${namen[@]}"; do cat "$tmp/$n.erg"; grep -q "^ok    Fall $n " "$tmp/$n.erg" || rot=1; done
[ $rot = 0 ] || exit 1
echo "a0-probe: alle Fälle wie erwartet"
