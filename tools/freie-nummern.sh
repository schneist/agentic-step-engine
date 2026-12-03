#!/usr/bin/env bash
# Nächste freie Nummern für D#, O#, L#, M# über alle Zweige von origin (L#15), nicht nur den eigenen.
#   tools/freie-nummern.sh [repo]     vorher holt es mit git fetch den Stand; scheitert das, Exit 1.
# Liest findings.md jedes Zweigs und des Arbeitsverzeichnisses; druckt je Art die höchste Nummer, den Zweig, die nächste freie.
set -euo pipefail
repo=${1:-.}; cd "$repo"
git fetch -q origin || { echo "freie-nummern: git fetch gescheitert, Stand der Zweige unbekannt" >&2; exit 1; }
for art in D O L M; do
  best=0; wo="Arbeitsverzeichnis"
  n=$(grep -oE "^- $art#[0-9]+" findings.md | grep -oE "[0-9]+" | sort -n | tail -1 || true); best=${n:-0}
  while IFS= read -r b; do
    n=$(git show "$b:findings.md" 2> /dev/null | grep -oE "^- $art#[0-9]+" | grep -oE "[0-9]+" | sort -n | tail -1 || true)
    if [ "${n:-0}" -gt "$best" ]; then best=$n; wo=$b; fi
  done < <(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v '/HEAD$' | grep -v '^origin$')
  echo "$art#: höchste $best ($wo), nächste frei $((best + 1))"
done
