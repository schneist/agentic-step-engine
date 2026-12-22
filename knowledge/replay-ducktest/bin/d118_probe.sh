#!/bin/bash
# Probe zu D#118: je Arm ein Lauf der Pruefkette auf V174 (nicht in der Serie, L#65), gleichzeitig gestartet.
#   d118_probe.sh <verzeichnis>      erwartet dort ase-alt/ (vor D#118) und ase-neu/ (mit D#118), beide gebaut
set -u; D=$1; B=$(cd "$(dirname "$0")" && pwd); pids=(); rc=0
for arm in alt neu; do
  git clone -q /home/user/ducktest "$D/probe-$arm" && git -C "$D/probe-$arm" checkout -q f07cdc48 || exit 8
  ASE_KLON="$D/ase-$arm" ASE_PROGRAMM="$B/ase_klon.sh" "$B/a_lauf.sh" "$D/probe-$arm" 174 172 97 "$D/probe-$arm.erg" & pids+=($!)
done
for p in "${pids[@]}"; do wait "$p" || rc=$?; done
exit $rc
