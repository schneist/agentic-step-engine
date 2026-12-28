#!/usr/bin/env bash
# Nächste freie Nummern für D#, O#, L#, M# über alle Zweige von origin (L#15), nicht nur den eigenen, und mit dem Klon von auction
# auch die der Aussagen: A (Sitzung auction), R (Review-Sitzung) und U (Sitzung zu Artikel A), „- A<n>.“ in jeder .md beider
# Repositorys (L#144).
#   tools/freie-nummern.sh [repo [auction-klon]]   vorher holt es mit git fetch den Stand; scheitert das, Exit 1.
# Liest findings.md jedes Zweigs und des Arbeitsverzeichnisses; druckt je Art die höchste Nummer, den Zweig, die nächste freie.
set -euo pipefail
repo=${1:-.}; auction=${2:-}; [ -z "$auction" ] || auction=$(cd "$auction" && pwd); cd "$repo"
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
[ -n "$auction" ] || { echo "A, R, U: nicht gezählt; tools/freie-nummern.sh <ase> <auction-klon> zählt auch die Aussagen"; exit 0; }
git -C "$auction" fetch -q origin || { echo "freie-nummern: git fetch in $auction gescheitert" >&2; exit 1; }
for art in A R U; do
  best=0; wo="keine"
  while IFS=: read -r n ort; do
    if [ "$n" -gt "$best" ]; then best=$n; wo=$ort; fi
  done < <(for r in "$PWD" "$auction"; do
    { git -C "$r" grep -hoE "^- $art[0-9]+\." -- '*.md' | sed "s#^- $art\([0-9]*\)\.#\1:$(basename "$r"), Arbeitsverzeichnis#" || true; }
    while IFS= read -r b; do
      { git -C "$r" grep -hoE "^- $art[0-9]+\." "$b" -- '*.md' | sed "s#^- $art\([0-9]*\)\.#\1:$(basename "$r"), $b#" || true; }
    done < <(git -C "$r" for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v '/HEAD$' | grep -v '^origin$')
  done | sort -t: -k1,1n | tail -1)
  echo "$art: höchste $best ($wo), nächste frei $((best + 1))"
done
