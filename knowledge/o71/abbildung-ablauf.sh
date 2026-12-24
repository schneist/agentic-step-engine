#!/usr/bin/env bash
# Baut abbildung-ablauf-paper1.svg aus abbildung-ablauf.d2 und prüft vorher die Zahlen darin gegen die Rohdaten.
#   abbildung-ablauf.sh AUCTION [ZIEL.svg]    AUCTION: Klon von auction mit origin/rohdaten und origin/boerse
# PYTHON: Python mit der requirements.txt von auction (Vorgabe python3).
# Braucht go; D2 kommt in fester Fassung als Go-Modul seines Projekts (github.com/d2lang/d2) nach ~/.cache.
# Die Fassung liest `go version -m`, weil dieses Modul sich mit --version als v0.7.1-HEAD meldet.
# Exit 0 gebaut; 1 Zahlen weichen ab, die Schrift wäre im Druck zu klein oder ein Schritt scheitert; 2 falscher Aufruf.
set -euo pipefail
[ $# -ge 1 ] && [ $# -le 2 ] || { sed -n '2,7p' "$0" >&2; exit 2; }
hier=$(cd "$(dirname "$0")" && pwd); quelle=$hier/abbildung-ablauf.d2; ziel=${2:-$hier/abbildung-ablauf-paper1.svg}
fassung=v0.7.2; bin=${XDG_CACHE_HOME:-$HOME/.cache}/ase-d2/$fassung
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
git -C "$1" cat-file blob origin/rohdaten:agents/rohdaten/v62.tgz | tar xz -C "$tmp" --wildcards fragen/cases.json 'serie/qwen3-235b/kein-rabatt-2-k?-pivot/run-1/result.json'
git -C "$1" archive origin/boerse agents auction examples --format=tar | tar x -C "$tmp" --one-top-level=klon
"${PYTHON:-python3}" "$hier/abbildung-ablauf-pruefen.py" "$tmp/klon" "$tmp" "$quelle"
[ -x "$bin/d2" ] || GOBIN=$bin go install "oss.terrastruct.com/d2@$fassung"
go version -m "$bin/d2" | grep -qP "\tmod\toss.terrastruct.com/d2\t$fassung\t" || { echo "abbildung-ablauf: $bin/d2 is not $fassung" >&2; exit 1; }
"$bin/d2" --layout elk --elk-nodeNodeBetweenLayers 34 --elk-edgeNodeBetweenLayers 18 \
  --elk-padding "[top=16,left=100,bottom=16,right=20]" --theme 0 --pad 6 "$quelle" "$ziel"
# Lesbar im Druck: Schrift 17 im Bild, Textbreite des PDF 481 pt; ab Breite 1022 ist sie kleiner als 8 pt.
breite=$(grep -oP -m1 'viewBox="0 0 \K[0-9]+' "$ziel" | head -1)
[ "$breite" -le 1022 ] || { echo "abbildung-ablauf: letters below 8 pt in print, drawing is $breite wide (at most 1022)" >&2; exit 1; }
