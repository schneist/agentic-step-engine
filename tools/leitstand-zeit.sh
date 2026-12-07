#!/usr/bin/env bash
# Zeit für Einträge im Leitstand, aus der Uhr statt von Hand (L#23).
# Aufruf: tools/leitstand-zeit.sh [kurz]
# Gibt zwei Zeilen aus: den Zeitstempel für `aktualisiert`, `start`, `ende`, `zeit` und den Schlüssel für `verlauf/…`.
# Exit 0, bei falschem Aufruf 2.
set -u
[ $# -le 1 ] || { echo "Aufruf: $0 [kurz]" >&2; exit 2; }
now=$(date -u +%s) || exit 1
echo "zeit $(date -u -d "@$now" +%Y-%m-%dT%H:%M:00Z)"
echo "verlauf $(date -u -d "@$now" +%Y%m%d-%H%M)${1:+-$1}"
