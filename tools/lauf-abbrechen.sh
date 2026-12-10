#!/usr/bin/env bash
# Bricht einen Lauf von tools/lauf.sh ab: genau dessen Prozessgruppe, nichts sonst (L#45: ein `kill` nach Muster
# traf den Wächter statt des Programms).
#   tools/lauf-abbrechen.sh <name> <verzeichnis>
# Liest <verzeichnis>/<name>.pgid (vom Wächter geschrieben), prüft, dass der Lauf noch läuft (Sperre gehalten) und
# dass unter dieser Nummer der Wächter dieses Laufs steht, schickt der Gruppe TERM, nach 10 s KILL, und schreibt
# die Fertig-Datei mit 143, damit tools/lauf-warten.sh den Abbruch als Exit 143 meldet.
# Exit 0, wenn abgebrochen; 3, wenn unter dem Namen nichts läuft; 1, wenn danach noch ein Prozess der Gruppe lebt;
# 2 bei falschem Aufruf.
set -uo pipefail
[ $# -eq 2 ] || { echo "Aufruf: $0 <name> <verzeichnis>" >&2; exit 2; }
name=$1; dir=$(cd "$2" 2> /dev/null && pwd) || { echo "lauf-abbrechen: Verzeichnis fehlt: $2" >&2; exit 2; }
lock="$dir/$name.lock"; fertig="$dir/$name.fertig"; datei="$dir/$name.pgid"
[ -e "$lock" ] || { echo "lauf-abbrechen: $lock fehlt, kein Lauf unter diesem Namen" >&2; exit 2; }
if ( exec 8> "$lock"; flock -n 8 ); then echo "lauf-abbrechen: $name läuft nicht" >&2; exit 3; fi
[ -s "$datei" ] || { echo "lauf-abbrechen: $datei fehlt (Lauf mit altem Wächter gestartet?)" >&2; exit 2; }
pgid=$(cat "$datei")
case "$pgid" in ""|*[!0-9]*) echo "lauf-abbrechen: $datei enthält keine Nummer" >&2; exit 2;; esac
# steht unter der Nummer wirklich der Wächter dieses Laufs? (eine wiederverwendete Nummer träfe einen Fremden)
if ! tr '\0' ' ' < "/proc/$pgid/cmdline" 2> /dev/null | grep -qF "lauf-waechter.sh $fertig "; then
  echo "lauf-abbrechen: Prozess $pgid ist nicht der Wächter von $name, nichts beendet" >&2; exit 1
fi
kill -TERM -- "-$pgid" 2> /dev/null
for _ in $(seq 1 50); do pgrep -g "$pgid" > /dev/null || break; sleep 0.2; done
if pgrep -g "$pgid" > /dev/null; then kill -KILL -- "-$pgid" 2> /dev/null; sleep 1; fi
if pgrep -g "$pgid" > /dev/null; then echo "lauf-abbrechen: Prozesse der Gruppe $pgid leben noch" >&2; exit 1; fi
[ -f "$fertig" ] || echo 143 > "$fertig"
echo "lauf-abbrechen: $name abgebrochen (Gruppe $pgid), Fertig-Datei $(cat "$fertig")"
