#!/bin/bash
# Kette ohne Modell: dieselben Befehle wie im Flow, dann kennzahlen. nur_kette.sh <klon> <v>
set -u; cd "$1" || exit 10
export PATH="$HOME/ducktest-venv/bin:/usr/local/bin:/usr/bin:/bin"
python3 "$(dirname "$0")/b_prompt.py" ase/pruefkette-vergleich.json "$2" 175 97 | sed -n 's/^- //p' | while read -r cmd; do
  read -ra a <<< "$cmd"; "${a[@]}" > /dev/null 2>&1; echo "$cmd -> $?"; done
