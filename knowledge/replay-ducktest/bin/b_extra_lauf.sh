#!/bin/bash
# Zusatzarme zu B. b_extra_lauf.sh <arm K|T> <klon> <v> <vorher> <prev> <ausgabe-praefix>
# K: Ausgaben ueber kurz.py auf 16 kB; T: wenige Runden (--max-turns 8). Sonst wie b_lauf.sh.
# Ausgabe als stream-json (<praefix>.stream.jsonl), letzte Zeile als <praefix>.result.json, damit die Befolgung pruefbar ist.
set -u
ARM=$1; K=$2; V=$3; VOR=$4; P=$5; O=$6; B=$(cd "$(dirname "$0")" && pwd)
cd "$K" || exit 10
rm -rf CLAUDE.md .claude
AUS="$O.aus"; mkdir -p "$AUS"
PROMPT=$(python3 "$B/b_extra_prompt.py" "$ARM" ase/pruefkette-vergleich.json "$V" "$VOR" "$P" "$B/kurz.py" "$AUS") || exit 11
echo "$PROMPT" > "$O.prompt.txt"
MAXT=(); [ "$ARM" = T ] && MAXT=(--max-turns 8)
start=$(date +%s)
PATH="$HOME/ducktest-venv/bin:/opt/node22/bin:/usr/local/bin:/usr/bin:/bin" \
claude --print --model claude-opus-5-5 --effort high --output-format stream-json --verbose --strict-mcp-config --setting-sources "" \
  --no-session-persistence --tools Bash Read Write Edit Grep Glob --allowedTools Bash Read Write Edit Grep Glob \
  --permission-mode bypassPermissions "${MAXT[@]}" "$PROMPT" > "$O.stream.jsonl" 2> "$O.stderr"
rc=$?
echo $(( $(date +%s) - start )) > "$O.sekunden"
grep '"type":"result"' "$O.stream.jsonl" | tail -n 1 > "$O.result.json"
[ -s "$O.result.json" ] || { echo "kein result im Stream" >> "$O.stderr"; [ $rc -eq 0 ] && rc=12; }
exit $rc
