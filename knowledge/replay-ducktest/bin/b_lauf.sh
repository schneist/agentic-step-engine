#!/bin/bash
# Arm B: dieselbe Aufgabe ohne ase, claude --print mit eigenem Werkzeug-Loop. b_lauf.sh <klon> <v> <vorher> <prev> <ausgabe-praefix>
set -u
K=$1; V=$2; VOR=$3; P=$4; O=$5
cd "$K" || exit 10
rm -rf CLAUDE.md .claude   # wie Arm A (eigenes workDir): keine Projektregeln der Sitzung im Lauf
PROMPT=$(python3 "$(dirname "$0")/b_prompt.py" ase/pruefkette-vergleich.json "$V" "$VOR" "$P") || exit 11
start=$(date +%s)
PATH="$HOME/ducktest-venv/bin:/opt/node22/bin:/usr/local/bin:/usr/bin:/bin" \
claude --print --model claude-opus-5-5 --effort high --output-format json --strict-mcp-config --setting-sources "" \
  --no-session-persistence --tools Bash Read Write Edit Grep Glob --allowedTools Bash Read Write Edit Grep Glob \
  --permission-mode bypassPermissions "$PROMPT" > "$O.result.json" 2> "$O.stderr"
rc=$?
echo $(( $(date +%s) - start )) > "$O.sekunden"
exit $rc
