#!/bin/bash
# Arm A: Pruefkette ueber ase. a_lauf.sh <klon> <v> <vorher> <prev> <ausgabe-praefix>
set -u  # ASE_PROGRAMM: anderer Aufruf von ase (bin/ase_klon.sh), Vorgabe ~/bin/ase
K=$1; V=$2; VOR=$3; P=$4; O=$5
cd "$K" || exit 10
"${ASE_PROGRAMM:-$HOME/bin/ase}" plan --flow ase/pruefkette-vergleich.json v=$V vorher=$VOR prev=$P --envelope ase/envelope.json \
  --config ~/ase-cloud/ase.json --workspace . --out "$O.plan.json" > "$O.plan.txt" 2>&1 || exit 11
H=$(awk '$1=="hash"{print $2}' "$O.plan.txt"); [ -n "$H" ] || exit 12
start=$(date +%s)
"${ASE_PROGRAMM:-$HOME/bin/ase}" run --plan "$O.plan.json" --envelope ase/envelope.json --config ~/ase-cloud/ase.json --workspace . \
  --approve "$H" --no-ask --record "$O.record.log" > "$O.run.txt" 2>&1
rc=$?
echo $(( $(date +%s) - start )) > "$O.sekunden"
cp -f summary.json "$O.summary.json" 2>/dev/null; find . -maxdepth 2 -name 'summary.json' -newer "$O.plan.json" -exec cp {} "$O.summary.json" \; 2>/dev/null
exit $rc
