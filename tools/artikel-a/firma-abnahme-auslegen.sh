#!/usr/bin/env bash
# Legt die Abnahmen für den Bau von Artikel A in einen Klon von auction (Flow a4-bau): die Dateien aus tools/artikel-a/firma-abnahme/
# unverändert nach <klon>/agents/firma-abnahme/, dazu die Fassung des Plans, gegen die sie prüfen: plan.json und plan-auszug.md aus
# knowledge/o71/artikel-a-plan.json und knowledge/o71/artikel-a-plan-auszug.md von ase, fassung.txt aus <klon>/agents/firma/ (von K1).
# Dorthin schreibt kein Agentenschritt des Baus; die Abnahmen lehnen ab, wenn eine der drei Dateien unter agents/firma/ davon abweicht.
#   tools/artikel-a/firma-abnahme-auslegen.sh <auction-klon>
# Exit 0: ausgelegt, jede Kopie gleicht ihrer Quelle; die letzte Zeile nennt den Commit von ase für die Commit-Nachricht in auction.
# Exit 1: nichts ausgelegt (Quellen in ase nicht committet; eine Zusage des Plans ohne Stelle, zusagen-pruefen.py, L#157; plan.json, plan-auszug.md oder fassung.txt des Baus fehlt oder ist nicht
# die Fassung dieses Stands von ase; die Sicherung einer Gegenprobe liegt neben einer Abnahme), oder eine Kopie weicht ab. Exit 2: Aufruf.
set -u
[ $# -eq 1 ] && [ -d "$1/agents" ] || { echo "Aufruf: tools/artikel-a/firma-abnahme-auslegen.sh <auction-klon>" >&2; exit 2; }
ase=$(cd "$(dirname "$0")/../.." && pwd) || exit 2; klon=$(cd "$1" && pwd) || exit 2
q="$ase/tools/artikel-a/firma-abnahme"; z="$klon/agents/firma-abnahme"; b="$klon/agents/firma"; me=firma-abnahme-auslegen
quellen=(tools/artikel-a/firma-abnahme knowledge/o71/plan-folgeartikel.md knowledge/o71/artikel-a-zusagen.md knowledge/o71/artikel-a-plan.json knowledge/o71/artikel-a-plan-auszug.md)
# L#151: Liegt die Sicherung einer Gegenprobe neben einer Abnahme, läuft die Gegenprobe noch oder ihr Fehler steht noch in der Datei.
for f in "$q"/*.gegenprobe; do
  [ -e "$f" ] && { echo "$me: nichts ausgelegt: $f liegt da, die Sicherung einer Gegenprobe (tools/gegenprobe.sh); erst zurücknehmen"; exit 1; }
done
if [ -n "$(git -C "$ase" status --porcelain -- "${quellen[@]}" 2>&1)" ]; then
  echo "$me: nichts ausgelegt: Die Quellen in ase sind nicht committet (${quellen[*]}); der Commit ließe sich nicht nennen"; exit 1
fi
commit=$(git -C "$ase" rev-parse --short HEAD) || { echo "$me: nichts ausgelegt: $ase ist kein Klon von ase"; exit 1; }
zusagen=$(python3 -B "$ase/tools/artikel-a/zusagen-pruefen.py" 2>&1) || { echo "$zusagen"; echo "$me: nichts ausgelegt: Der Plan sagt dem Artikel etwas zu, das keine Stelle hat (knowledge/o71/artikel-a-zusagen.md)"; exit 1; }
for paar in "knowledge/o71/artikel-a-plan.json plan.json" "knowledge/o71/artikel-a-plan-auszug.md plan-auszug.md"; do
  set -- $paar
  cmp -s "$ase/$1" "$b/$2" || { echo "$me: nichts ausgelegt: $b/$2 fehlt oder ist nicht $1 dieses Stands von ase ($commit)"; exit 1; }
done
[ -s "$b/fassung.txt" ] || { echo "$me: nichts ausgelegt: $b/fassung.txt fehlt (K1, a2-rechnungen)"; exit 1; }
mkdir -p "$z" || exit 1
n=0; ab=0
lege() { cp "$1" "$2" && cmp -s "$1" "$2" && n=$((n + 1)) || { ab=1; echo "$me: $2 gleicht $1 nicht"; }; }
for f in "$q"/*; do [ -f "$f" ] && lege "$f" "$z/$(basename "$f")"; done
lege "$ase/knowledge/o71/artikel-a-plan.json" "$z/plan.json"; lege "$ase/knowledge/o71/artikel-a-plan-auszug.md" "$z/plan-auszug.md"; lege "$b/fassung.txt" "$z/fassung.txt"
[ $ab -eq 0 ] || exit 1
echo "$me: $n Dateien nach $z, jede gleicht ihrer Quelle; Fassung $(head -1 "$z/fassung.txt"); aus ase $commit"
