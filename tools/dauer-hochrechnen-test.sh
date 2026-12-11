#!/usr/bin/env bash
# Probe für tools/dauer-hochrechnen.py (L#49): rechnet die Summe und verweigert eine Gruppe ohne Messung.
set -u
here=$(cd "$(dirname "$0")" && pwd)
out=$("$here/dauer-hochrechnen.py" klein:10:2:30 gross:4:1:100 --kerne 4) || { echo "test: Exit ungleich 0 bei gemessenen Gruppen"; exit 1; }
case "$out" in *"zusammen 550 s"*"mindestens 138 s"*) ;; *) echo "test: Summe falsch: $out"; exit 1;; esac
err=$("$here/dauer-hochrechnen.py" klein:10:2:30 gross:4:0:0 2>&1); rc=$?
[ "$rc" -eq 1 ] || { echo "test: Exit $rc statt 1 bei einer Gruppe ohne Messung"; exit 1; }
case "$err" in *"keine Messung für gross"*) ;; *) echo "test: Meldung fehlt: $err"; exit 1;; esac
"$here/dauer-hochrechnen.py" klein:10:20:30 > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: mehr gemessen als Fälle muss Exit 2 geben"; exit 1; }
echo "dauer-hochrechnen: 3 Proben grün"
