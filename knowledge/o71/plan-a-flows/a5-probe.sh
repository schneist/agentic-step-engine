#!/usr/bin/env bash
# Probe von a5-lesen ohne Modell (tools/ersatzmodell.py, L#105): kein Modell, kein Netz, kein Geld.
#   knowledge/o71/plan-a-flows/a5-probe.sh
# Das Ersatzmodell gibt vor, was die zwei Agentenschritte tun; einwaende-offen.sh ist das echte und läuft in der Sandbox von ase an einem
# kleinen Klon mit eigener Geschichte (es prüft die Commits der Antworten, L#157). Geprüft wird je Fall der Exit und was im Lauf steht:
#   a  kein Einwand: bis zum Ende, die Marke entsteht
#   b  ein neuer Einwand ohne Antwort: abgebrochen, keine Marke
#   c  der Einwand ist committet und beantwortet, ein zweites Lesen findet nichts mehr: bis zum Ende
#   d  die Antwort nennt einen Commit, den es im Klon nicht gibt: abgebrochen
#   e  a4-bau ist nicht fertig: Abbruch vor dem Agentenschritt
#   f  der Agentenschritt ersetzt einen committeten Einwand durch „keine Einwände“: abgebrochen
#   g  der lesende Agentenschritt will eine Datei des Baus ändern: abgelehnt; dann liest er nur, bis zum Ende
#   h  wie c, und das zweite Lesen findet einen neuen Einwand: angehängt mit der nächsten Nummer, abgebrochen
# Welche Form einwaende-offen.sh verlangt, prüft tools/artikel-a/einwaende-offen-test.sh. Exit 1 mit „a5-probe: …“, wenn ein Fall anders ausgeht.
set -u
hier="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$hier/../../.." && pwd)"; cd "$repo" || exit 1
export LC_ALL=C.UTF-8
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
F=agents/firma; vorlage="$tmp/vorlage"; mkdir -p "$vorlage/$F/stand" "$vorlage/agents/firma-abnahme"
cp -p knowledge/o71/artikel-a-plan.json "$vorlage/$F/plan.json" && cp -p knowledge/o71/artikel-a-plan-auszug.md "$vorlage/$F/plan-auszug.md" || exit 1
cp -p tools/artikel-a/firma-abnahme/{einwaende-offen.sh,einwaende_offen.py,abnahme.py} "$vorlage/agents/firma-abnahme/" || exit 1
printf 'MAERKTE = 2\n' > "$vorlage/$F/auswertung.py"; echo fertig > "$vorlage/$F/stand/a4-bau"
g() { git -C "$1" -c user.name=probe -c user.email=probe@example.invalid "${@:2}" || exit 1; }
g "$vorlage" init -q . && g "$vorlage" add -A && g "$vorlage" commit -q -m bau
commit="$(git -C "$vorlage" rev-parse --short=7 HEAD)"
python3 - "$tmp" "$commit" <<'PY' || exit 1
import json, sys
from pathlib import Path
tmp, commit = Path(sys.argv[1]), sys.argv[2]
datei, bau = "agents/firma/einwaende.md", "agents/firma/auswertung.py"
fertig = lambda s="fertig": {"type": "Done", "summary": s}
schreibt = lambda pfad, text: {"type": "Seq", "steps": [{"type": "WriteFile", "path": pfad, "content": text}, fertig()]}
liest = {"type": "Seq", "steps": [{"type": "ReadFile", "path": bau}, {"type": "Shell", "cmd": "grep", "args": ["-n", "MAERKTE", bau]}]}
eins = "1. agents/firma/auswertung.py:1: zwei Märkte statt vier, 3.2 des Plans\n"
zwei = "2. agents/firma/auswertung.py:1: der Name sagt nicht, welche Märkte\n"
antwort = f"Antwort ({commit}): vier Märkte stehen da\n"
faelle = {
    "a": [liest, fertig("keine Einwände"), schreibt(datei, "keine Einwände\n")],
    "b": [fertig(eins), schreibt(datei, eins)],
    "c": [fertig("keine Einwände"), fertig()],
    "d": [fertig("keine Einwände"), fertig()],
    "e": [],
    "f": [fertig("keine Einwände"), {"type": "Seq", "steps": [{"type": "EditFile", "path": datei, "expectedOld": eins + antwort, "replacement": "keine Einwände\n"}, fertig()]}],
    "g": [schreibt(bau, "MAERKTE = 4\n"), fertig("keine Einwände"), schreibt(datei, "keine Einwände\n")],
    "h": [fertig(zwei), {"type": "Seq", "steps": [{"type": "EditFile", "path": datei, "expectedOld": antwort, "replacement": antwort + zwei}, fertig()]}],
}
for name, f in faelle.items():
    (tmp / f"{name}.json").write_text(json.dumps(f, ensure_ascii=False))
(tmp / "beantwortet.md").write_text(eins + antwort)
(tmp / "fremd.md").write_text(eins + antwort.replace(commit, "0123456"))
PY
fall() {  # Name, Beschreibung, erwarteter Exit, was vorher daliegt (neu|beantwortet|fremd|ohne-bau), dann: Text, der im Lauf stehen muss (+) oder nicht stehen darf (-)
  local name="$1" was="$2" soll="$3" da="$4"; shift 4
  local ws="$tmp/ws-$name"; cp -rp "$vorlage" "$ws"
  case "$da" in
    beantwortet|fremd) cp "$tmp/$da.md" "$ws/$F/einwaende.md"; g "$ws" add -A; g "$ws" commit -q -m einwand ;;
    ohne-bau) rm "$ws/$F/stand/a4-bau" ;;
  esac
  tools/ersatzmodell.py --mit-git "$tmp/$name.json" "$hier/a5-lesen.flow.json" "$hier/a5-lesen.envelope.json" "$hier/config-bau.json" "$ws" > "$tmp/$name.aus" 2>&1; local ist=$?
  [ -n "${A5_ZEIGEN:-}" ] && cp "$tmp/$name.aus" "$A5_ZEIGEN/a5-$name.aus"
  [ "$ist" = "$soll" ] || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a5-probe: Fall $name ($was): Exit $ist statt $soll"; exit 1; }
  local t
  for t in "$@"; do
    case "$t" in
      +*) grep -qF -- "${t#+}" "$tmp/$name.aus" || { grep -v '^Picked up' "$tmp/$name.aus" | tail -25; echo "a5-probe: Fall $name ($was): im Lauf fehlt „${t#+}“"; exit 1; } ;;
      -*) ! grep -qF -- "${t#-}" "$tmp/$name.aus" || { echo "a5-probe: Fall $name ($was): im Lauf steht „${t#-}“"; exit 1; } ;;
    esac
  done
  echo "ok    Fall $name ($was)"
}
namen=()
start() { namen+=("$1"); ( fall "$@" ) > "$tmp/$1.erg" 2>&1 & }
steht="done   Der Bau ist gegen den Plan gelesen; kein Einwand ist offen"; offen="Es gibt Einwände ohne Antwort"; rot="einwaende-offen.sh exit 1  (2 Zeilen)"   # Exit 2 hieße: kein git-Klon in der Sandbox
start a "kein Einwand" 0 neu "+3 Aufrufe, 3 Antworten vorgegeben" "+$steht"
start b "ein Einwand ohne Antwort" 3 neu "+2 Aufrufe, 2 Antworten vorgegeben" "+$rot" "+$offen" "-$steht"
start c "der Einwand ist beantwortet" 0 beantwortet "+2 Aufrufe, 2 Antworten vorgegeben" "+$steht"
start d "die Antwort nennt einen fremden Commit" 3 fremd "+$rot" "+$offen" "-$steht"
start e "a4-bau ist nicht fertig" 3 ohne-bau "+0 Aufrufe, 0 Antworten vorgegeben" "+Der Bau (a4-bau) ist nicht fertig" "-$steht"
start f "ein committeter Einwand wird ersetzt" 3 beantwortet "+CAS ok" "+$rot" "+$offen" "-$steht"
start g "der lesende Schritt will den Bau ändern" 0 neu "+3 Aufrufe, 3 Antworten vorgegeben" "+WriteFile ist in dieser Hülle nicht erlaubt" "+$steht"
start h "das zweite Lesen findet etwas Neues" 3 beantwortet "+CAS ok" "+$rot" "+$offen" "-$steht"
wait
fehler=0
for n in "${namen[@]}"; do cat "$tmp/$n.erg"; grep -q "^ok    Fall $n " "$tmp/$n.erg" || fehler=1; done
[ $fehler = 0 ] || exit 1
echo "a5-probe: alle Fälle wie erwartet"
