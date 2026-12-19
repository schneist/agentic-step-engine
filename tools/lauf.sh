#!/usr/bin/env bash
# Startet einen langen Lauf abgelöst von der Session (L#8) und höchstens einmal je Name (L#16).
#   tools/lauf.sh <name> <verzeichnis> <programm> [argumente …]
# Schreibt <verzeichnis>/<name>.log und am Ende <verzeichnis>/<name>.fertig mit dem Exit-Code des Programms.
# Läuft unter demselben Namen schon einer (Sperre <verzeichnis>/<name>.lock), startet nichts: Exit 3.
# Liegt das aktuelle Verzeichnis in einem Klon, trägt es den Lauf dort unter <git-dir>/ase-laeufe/<name> ein; solange
# er läuft, lehnen der pre-commit-Hook und der Schreib-Hook (tools/lauf-sperre-schreiben.sh) Änderungen ab (L#75).
# Der Wächter hält den Rechner bis zum Ende wach, wo es systemd-inhibit gibt, und misst die Schlafzeit (L#83).
# Exit 0, wenn gestartet; 2 bei falschem Aufruf. Kein sh -c: Programm und Argumente gehen als Liste weiter.
set -euo pipefail
[ $# -ge 3 ] || { echo "Aufruf: $0 <name> <verzeichnis> <programm> [argumente …]" >&2; exit 2; }
name=$1; dir=$2; shift 2
mkdir -p "$dir"; dir=$(cd "$dir" && pwd)
exec 9> "$dir/$name.lock"
flock -n 9 || { echo "lauf: $name läuft schon (Sperre $dir/$name.lock), nichts gestartet" >&2; exit 3; }
rm -f "$dir/$name.fertig"
if gitdir=$(git rev-parse --path-format=absolute --git-common-dir 2>/dev/null); then
  mkdir -p "$gitdir/ase-laeufe" && echo "$dir/$name.lock" > "$gitdir/ase-laeufe/$name"
  echo "lauf: $name benutzt den Klon $(git rev-parse --show-toplevel 2>/dev/null || echo "$gitdir"); bis zum Ende dort nichts schreiben (L#75)"
fi
# der Wächter erbt die Sperre (fd 9) und hält sie, bis das Programm endet
setsid nohup bash "$(cd "$(dirname "$0")" && pwd)/lauf-waechter.sh" "$dir/$name.fertig" "$@" < /dev/null > "$dir/$name.log" 2>&1 &
disown
echo "lauf: $name gestartet, Log $dir/$name.log, fertig $dir/$name.fertig"
# der Eintrag im Leitstand gehört zum Start, nicht zum Ende des Wartens (L#42)
zeit=$(bash "$(cd "$(dirname "$0")" && pwd)/leitstand-zeit.sh" | sed -n 's/^zeit //p')
echo "lauf: jetzt im Leitstand eintragen, vor dem Warten: laeufe/ase-$name, status laeuft, aktualisiert $zeit"
