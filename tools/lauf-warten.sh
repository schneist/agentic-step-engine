#!/usr/bin/env bash
# Wartet im Vordergrund auf einen Lauf von tools/lauf.sh (L#35): Der Container einer Cloud-Session startet neu,
# sobald die Session ruht, und beendet dabei auch abgelöste Prozesse. Ein Lauf wird nur fertig, solange ein Zug
# der Session läuft; also nach dem Start hiermit warten, statt den Zug zu beenden.
#   tools/lauf-warten.sh <name> <verzeichnis> [höchstens-sekunden, Standard 540]
# Exit: der Exit-Code des Laufs, wenn er fertig ist; 4, wenn die Zeit um ist und er noch läuft (noch einmal
# aufrufen); 5, wenn er ohne Fertig-Datei beendet wurde (neu starten); 2 bei falschem Aufruf.
set -uo pipefail
[ $# -ge 2 ] || { echo "Aufruf: $0 <name> <verzeichnis> [höchstens-sekunden]" >&2; exit 2; }
name=$1; dir=$2; max=${3:-540}
fertig="$dir/$name.fertig"; lock="$dir/$name.lock"
[ -e "$lock" ] || { echo "lauf-warten: $lock fehlt, kein Lauf unter diesem Namen" >&2; exit 2; }
ende=$(( $(date +%s) + max ))
while :; do
  if [ -f "$fertig" ]; then
    rc=$(cat "$fertig"); dauer=$(cat "$dir/$name.dauer" 2> /dev/null || echo "?")
    schlaf=$(cat "$dir/$name.schlaf" 2> /dev/null || echo 0); [ "$schlaf" = 0 ] && schlaf= || schlaf=" (davon $schlaf s Ruhezustand)"
    echo "lauf-warten: $name fertig, Exit $rc, Dauer $dauer s$schlaf"; exit "$rc"
  fi
  # hält niemand mehr die Sperre, ist der Wächter beendet worden (Neustart des Containers)
  if ( exec 8> "$lock"; flock -n 8 ); then
    [ -f "$fertig" ] && continue
    echo "lauf-warten: $name wurde ohne Fertig-Datei beendet; neu starten" >&2; exit 5
  fi
  [ "$(date +%s)" -ge "$ende" ] && { echo "lauf-warten: $name läuft noch nach $max s"; exit 4; }
  sleep 5
done
