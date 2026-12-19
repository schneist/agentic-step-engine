#!/usr/bin/env bash
# Teil von tools/lauf.sh: führt das Programm aus und schreibt dessen Exit-Code in die Fertig-Datei, davor die
# gemessene Dauer in Sekunden nach <name>.dauer (L#37: Dauern in Doku kommen aus dieser Datei, nicht aus dem Kopf).
# Solange es läuft, hält systemd-inhibit den Rechner wach, wo es das gibt (L#83). Schläft er trotzdem, steht die
# Schlafzeit in Sekunden in <name>.schlaf; sie ist in <name>.dauer enthalten („?“, wenn nicht messbar).
fertig=$1; shift
export ASE_LAUF=1   # Serienskripte verweigern den Start ohne (L#19)
echo "$$" > "${fertig%.fertig}.pgid"   # lauf.sh startet den Wächter mit setsid: $$ ist die Prozessgruppe des Laufs (L#45)
# eigene Gruppe und ohne die Sperre (fd 9): endet von selbst, sobald dieser Wächter endet, auch nach einem Abbruch
setsid systemd-inhibit --what=idle:sleep --mode=block --who=ase --why="Lauf $(basename "${fertig%.fertig}")" \
  tail --pid=$$ -f /dev/null < /dev/null > /dev/null 2>&1 9>&- &
disown
# Sekunden, die der Rechner seit dem Start geschlafen hat: BOOTTIME zählt den Schlaf mit, MONOTONIC nicht
schlaf() { python3 -c 'import time; print(round(time.clock_gettime(time.CLOCK_BOOTTIME) - time.clock_gettime(time.CLOCK_MONOTONIC)))' 2> /dev/null; }
start=$(date +%s); vorher=$(schlaf)
"$@"; rc=$?
echo "$(( $(date +%s) - start ))" > "${fertig%.fertig}.dauer"
nachher=$(schlaf)
if [ -n "$vorher" ] && [ -n "$nachher" ]; then echo "$((nachher - vorher))"; else echo "?"; fi > "${fertig%.fertig}.schlaf"
echo "$rc" > "$fertig"
exit "$rc"
