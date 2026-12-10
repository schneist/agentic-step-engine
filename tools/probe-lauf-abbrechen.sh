#!/usr/bin/env bash
# Probe für tools/lauf-abbrechen.sh (L#45): bricht einen von zwei Läufen ab und prüft, dass genau dieser endet.
#   tools/probe-lauf-abbrechen.sh <leeres arbeitsverzeichnis>
# Exit 0, wenn alles stimmt; 1 mit dem Grund sonst.
set -uo pipefail
[ $# -eq 1 ] || { echo "Aufruf: $0 <arbeitsverzeichnis>" >&2; exit 2; }
t=$(cd "$(dirname "$0")" && pwd); d=$1; mkdir -p "$d"; d=$(cd "$d" && pwd)
rot() { echo "probe-lauf-abbrechen: ROT: $1" >&2; bash "$t/lauf-abbrechen.sh" probe-b "$d" > /dev/null 2>&1; pkill -f "sleep 31[37]\.5" 2> /dev/null; exit 1; }
bash "$t/lauf.sh" probe-a "$d" bash -c 'sleep 313.5 & sleep 313.5' > /dev/null || rot "probe-a startet nicht"
bash "$t/lauf.sh" probe-b "$d" sleep 317.5 > /dev/null || rot "probe-b startet nicht"
sleep 1
a=$(cat "$d/probe-a.pgid"); b=$(cat "$d/probe-b.pgid")
gruppe() { pgrep -g "$1" -c; }   # Prozesse der Gruppe: Wächter, Programm und dessen Kinder
[ "$(gruppe "$a")" -ge 3 ] || rot "probe-a läuft nicht mit Wächter und 2 Programmen"
bash "$t/lauf-abbrechen.sh" probe-a "$d" || rot "lauf-abbrechen meldet Exit $?"
[ "$(gruppe "$a")" -eq 0 ] || rot "Programme von probe-a laufen noch"
[ "$(gruppe "$b")" -eq 2 ] || rot "probe-b wurde mit beendet"
[ "$(cat "$d/probe-a.fertig")" = 143 ] || rot "Fertig-Datei von probe-a ist nicht 143"
bash "$t/lauf-warten.sh" probe-a "$d" 5 > /dev/null; [ $? -eq 143 ] || rot "lauf-warten meldet den Abbruch nicht als 143"
bash "$t/lauf-abbrechen.sh" probe-a "$d" > /dev/null 2>&1; [ $? -eq 3 ] || rot "zweiter Abbruch meldet nicht Exit 3"
bash "$t/lauf-abbrechen.sh" probe-b "$d" > /dev/null || rot "probe-b lässt sich nicht abbrechen"
[ "$(gruppe "$b")" -eq 0 ] || rot "probe-b läuft noch"
echo "probe-lauf-abbrechen: grün (nur der genannte Lauf endet, mit allen seinen Programmen; Exit 143; zweiter Abbruch Exit 3)"
