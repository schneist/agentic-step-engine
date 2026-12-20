#!/usr/bin/env bash
# Zeit für Einträge im Leitstand, aus der Uhr statt von Hand (L#23).
# Aufruf: tools/leitstand-zeit.sh [kurz]
# Gibt zwei Zeilen aus: den Zeitstempel für `aktualisiert`, `start`, `ende`, `zeit` und den Schlüssel für `verlauf/…`.
# Merkt sich beide in ASE_LEITSTAND_ZEITEN (Vorgabe ~/.ase-leitstand-zeiten); tools/leitstand-zeit-pruefen.sh lässt im
# Leitstand nur gemerkte Zeiten zu (L#85).
# Exit 0, bei falschem Aufruf 2.
set -u
[ $# -le 1 ] || { echo "Aufruf: $0 [kurz]" >&2; exit 2; }
now=$(date -u +%s) || exit 1
zeit=$(date -u -d "@$now" +%Y-%m-%dT%H:%M:00Z)
schluessel=$(date -u -d "@$now" +%Y%m%d-%H%M)
printf '%s %s\n' "$zeit" "$schluessel" >> "${ASE_LEITSTAND_ZEITEN:-$HOME/.ase-leitstand-zeiten}" || { echo "leitstand-zeit: kann die Zeit nicht merken" >&2; exit 1; }
echo "zeit $zeit"
echo "verlauf $schluessel${1:+-$1}"
