#!/usr/bin/env bash
# Teil von tools/lauf.sh: führt das Programm aus und schreibt dessen Exit-Code in die Fertig-Datei.
fertig=$1; shift
export ASE_LAUF=1   # Serienskripte verweigern den Start ohne (L#19)
"$@"; rc=$?
echo "$rc" > "$fertig"
exit "$rc"
