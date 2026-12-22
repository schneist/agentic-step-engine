#!/usr/bin/env bash
# Probe für tools/kosten-erster-lauf.py (L#102): Fall von Hand gerechnet, dazu das Replay gegen bin/erster_lauf.py.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
printf 'R-A-1\t1\nR-A-2\t0.1\nR-B-1\t2\nR-B-2\t2\n' > "$d/k.tsv"; out=$("$here/kosten-erster-lauf.py" "$d/k.tsv")
case "$out" in *"B/A: Lauf 1 2.00, alle Läufe 3.64; nur mit"*) ;; *) echo "test hand: $out"; exit 1;; esac
r="$here/../knowledge/replay-ducktest"; out=$("$here/kosten-erster-lauf.py" "$r/kosten.tsv" "$r/extra/kosten.tsv")
for v in B/A K/A T/A; do
  soll=$(sed -n "s|^Verhaeltnis Lauf 1: $v ||p" "$r/extra/erster_lauf.txt")
  case "$out" in *"$v: Lauf 1 $soll,"*) ;; *) echo "test replay $v: erwartet $soll: $out"; exit 1;; esac
done
printf 'R-A-2\t1\n' > "$d/ohne.tsv"; "$here/kosten-erster-lauf.py" "$d/ohne.tsv" > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: ohne Lauf 1 muss Exit 1 geben"; exit 1; }
printf 'R-A-1\t3\n' > "$d/anders.tsv"; "$here/kosten-erster-lauf.py" "$d/k.tsv" "$d/anders.tsv" > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: doppelter Name mit anderem Betrag muss Exit 1 geben"; exit 1; }
echo "kosten-erster-lauf: 6 Proben grün"
