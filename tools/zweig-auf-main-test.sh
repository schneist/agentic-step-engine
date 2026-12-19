#!/usr/bin/env bash
# Proben für tools/zweig-auf-main.sh (L#81) an einem Wegwerf-Repository mit eigenem origin. Exit 0: grün; 1: rot.
set -u
here=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
rc=0; ok() { echo "ok   $1"; }; rot() { echo "rot  $1" >&2; rc=1; }
g() { git -c user.name=t -c user.email=t@t -c commit.gpgsign=false -c core.hooksPath=/dev/null "$@"; }
g init -q --bare -b main "$T/origin.git"
g clone -q "$T/origin.git" "$T/a" 2> /dev/null; cd "$T/a"
echo 1 > f; g add f; g commit -qm eins; g push -q origin HEAD:main 2> /dev/null
g checkout -qb sitzung; echo 2 > f; g commit -qam zwei; g push -q origin sitzung 2> /dev/null
# 1: origin/sitzung trägt einen Commit, der nicht auf main ist -> Abbruch, nichts geändert
vorher=$(git rev-parse sitzung)
if bash "$here/zweig-auf-main.sh" sitzung 2> "$T/err1"; then rot "ungemergter Commit: nicht abgelehnt"
elif grep -q 'zwei' "$T/err1" && [ "$(git rev-parse sitzung)" = "$vorher" ]; then ok "ungemergter Commit auf origin: abgelehnt, Zweig unverändert"
else rot "ungemergter Commit: falscher Grund oder Zweig geändert: $(cat "$T/err1")"; fi
# 2: nach dem Merge nach main -> gesetzt
g checkout -q main; g merge -q --no-ff sitzung -m merge; g push -q origin main; g checkout -q sitzung 2> /dev/null
if bash "$here/zweig-auf-main.sh" sitzung > /dev/null 2> "$T/err2" && [ "$(git rev-parse sitzung)" = "$(git rev-parse origin/main)" ]; then
  ok "nach dem Merge: auf origin/main gesetzt"
else rot "nach dem Merge nicht gesetzt: $(cat "$T/err2")"; fi
# 3: lokaler Commit, noch nicht gepusht -> Abbruch
echo 3 > f; g commit -qam drei
if bash "$here/zweig-auf-main.sh" sitzung 2> "$T/err3"; then rot "lokaler Commit: nicht abgelehnt"
elif grep -q 'drei' "$T/err3"; then ok "lokaler Commit: abgelehnt"
else rot "lokaler Commit: falscher Grund: $(cat "$T/err3")"; fi
exit $rc
