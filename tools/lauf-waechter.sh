#!/usr/bin/env bash
# Teil von tools/lauf.sh: führt das Programm aus und schreibt dessen Exit-Code in die Fertig-Datei, davor die
# gemessene Dauer in Sekunden nach <name>.dauer (L#37: Dauern in Doku kommen aus dieser Datei, nicht aus dem Kopf).
fertig=$1; shift
export ASE_LAUF=1   # Serienskripte verweigern den Start ohne (L#19)
echo "$$" > "${fertig%.fertig}.pgid"   # lauf.sh startet den Wächter mit setsid: $$ ist die Prozessgruppe des Laufs (L#45)
start=$(date +%s)
"$@"; rc=$?
echo "$(( $(date +%s) - start ))" > "${fertig%.fertig}.dauer"
echo "$rc" > "$fertig"
exit "$rc"
