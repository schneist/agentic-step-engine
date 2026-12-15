#!/usr/bin/env bash
# Läuft gerade ein Lauf aus tools/lauf.sh, der diesen Klon benutzt? (L#75)
#   tools/lauf-aktiv.sh [<pfad>]
# tools/lauf.sh trägt jeden Lauf, der in einem Klon gestartet wird, unter <git-dir>/ase-laeufe/<name> ein (die Zeile
# ist der Pfad seiner Sperre). Aktiv ist ein Lauf, solange seine Sperre gehalten wird; Einträge abgelaufener Läufe
# werden hier entfernt. Anlass: Am 15.12. hielt die Serie o73-serie nach 2 Läufen an („Arbeitsbaum nicht sauber“),
# weil während des Laufs eine Datei in den Klon geschrieben wurde, den sie misst.
# Exit 0: kein aktiver Lauf (oder <pfad> liegt in keinem Klon); 1: aktive Läufe, je einer auf stdout; 2: Aufruf.
set -uo pipefail
[ $# -le 1 ] || { echo "Aufruf: $0 [<pfad>]" >&2; exit 2; }
p=${1:-.}
# tiefstes existierendes Verzeichnis des Pfades (die Zieldatei gibt es vielleicht noch nicht)
while [ ! -d "$p" ]; do
  q=$(dirname "$p"); [ "$q" = "$p" ] && exit 0; p=$q
done
gitdir=$(git -C "$p" rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || exit 0
aktiv=0
for eintrag in "$gitdir"/ase-laeufe/*; do
  [ -f "$eintrag" ] || continue
  sperre=$(head -n 1 "$eintrag")
  if [ -f "$sperre" ] && ! flock -n "$sperre" true 2>/dev/null; then
    echo "$(basename "$eintrag") (Sperre $sperre)"; aktiv=1
  else
    rm -f "$eintrag"
  fi
done
exit "$aktiv"
