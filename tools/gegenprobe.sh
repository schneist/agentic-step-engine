#!/usr/bin/env bash
# Gegenprobe (L#10, L#21): baut ein Fehlverhalten in eine Datei ein, lässt die Tests laufen und nimmt es zurück.
#   tools/gegenprobe.sh <datei> <sed-ausdruck> <programm> [argumente …]
# Exit 0, wenn die Tests mit dem Fehlverhalten rot werden; 1, wenn sie grün bleiben (der Test prüft es nicht);
# 3, wenn der Ausdruck die Datei nicht ändert; 2 bei falschem Aufruf. Die Datei ist danach in jedem Fall wie vorher.
# Kein sh -c: Programm und Argumente gehen als Liste weiter.
set -uo pipefail
[ $# -ge 3 ] && [ -f "$1" ] || { echo "Aufruf: $0 <datei> <sed-ausdruck> <programm> [argumente …]" >&2; exit 2; }
datei=$1; ausdruck=$2; shift 2
sicher=$(mktemp) || exit 2
cp -p "$datei" "$sicher" || exit 2
trap 'cp -p "$sicher" "$datei"; rm -f "$sicher"' EXIT
sed -i -e "$ausdruck" "$datei" || exit 2
if cmp -s "$sicher" "$datei"; then echo "gegenprobe: der Ausdruck ändert $datei nicht" >&2; exit 3; fi
if "$@"; then echo "gegenprobe: GRÜN trotz Fehlverhalten in $datei, der Test prüft es nicht" >&2; exit 1; fi
echo "gegenprobe: rot mit Fehlverhalten in $datei, zurückgenommen"
