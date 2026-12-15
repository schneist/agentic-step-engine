#!/usr/bin/env bash
# Probe O#73 (Prototyp, nicht auf main): Eval 9 mit Abnahme, je Modell und Arm ein Lauf, der Reihe nach haiku, sonnet,
# opus. Arm heute: jeder Fill ein eigener Aufruf ohne Verlauf; Arm gemeinsam: die Fills eines Laufs in einer Sitzung
# (sharedSession). Nach jedem Lauf die Kosten nach Tarif aus fillTokens (summary.json, D#113) und dem Tarif nach Art;
# vor jedem Lauf: Summe plus Vorsicht für das Modell muss unter DECKEL bleiben, sonst Stopp mit Exit 3.
#   evals/9-zwei-fehler/o73/probe.sh <ausgabe> <tarif-arten.json> <deckel-usd>
# Exit 0: alle sechs Läufe gelaufen; 3: am Deckel angehalten; 1: ein Lauf ohne fillTokens oder ein Fehler.
set -euo pipefail
[ $# -eq 3 ] || { echo "Aufruf: $0 <ausgabe> <tarif-arten.json> <deckel-usd>" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../.." && pwd)
mkdir -p "$1"; out=$(cd "$1" && pwd); tarif=$2; deckel=$3
: > "$out/kosten.tsv"
for m in haiku sonnet opus; do
  for arm in heute gemeinsam; do
    vorsicht=$(case $m in haiku) echo 0.05 ;; sonnet) echo 0.40 ;; opus) echo 0.80 ;; esac)
    if ! python3 "$here/kosten.py" pruefe "$out/kosten.tsv" "$vorsicht" "$deckel"; then
      echo "Stopp vor $m $arm: Deckel $deckel USD" >&2; exit 3
    fi
    bash "$repo/evals/series.sh" "$repo/evals/9-zwei-fehler" 1 "$out/$m-$arm" --config "$here/$m-$arm.json" \
      --flow "$repo/evals/9-zwei-fehler/mit-abnahme.json" > "$out/$m-$arm.txt" 2>&1 || true
    python3 "$here/kosten.py" lauf "$out/$m-$arm/run-1/summary.json" "$tarif" "$m" "$m-$arm" >> "$out/kosten.tsv"
  done
done
python3 "$here/kosten.py" pruefe "$out/kosten.tsv" 0 "$deckel"
