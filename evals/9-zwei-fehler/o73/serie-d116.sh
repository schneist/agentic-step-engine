#!/usr/bin/env bash
# Messung D#116: Eval 9 mit Abnahme, Arm heute (mit-abnahme.json, jeder Fill ohne Verlauf) gegen Arm sitzung
# (mit-abnahme-sitzung.json: Ursache und Reparatur in Sitzung „reparatur“, Bericht ohne), beide mit derselben
# Konfiguration <modell>-heute.json; haiku, sonnet, opus, je N Läufe. Reihenfolge wie serie.sh: Lauf i je Modell beide
# Arme, in ungeraden i erst heute, in geraden erst sitzung (L#65); ein Neustart überspringt Läufe in kosten.tsv (L#49).
# Vor jedem Lauf: Summe plus Vorsicht für das Modell unter DECKEL, sonst Stopp mit Exit 3. Ein Lauf ohne fillTokens
# beendet die Serie mit Exit 1. N=1 ist die Probe (je Modell und Arm ein Lauf).
#   evals/9-zwei-fehler/o73/serie-d116.sh <ausgabe> <tarif-arten.json> <deckel-usd> <n>
set -euo pipefail
[ $# -eq 4 ] || { echo "Aufruf: $0 <ausgabe> <tarif-arten.json> <deckel-usd> <n>" >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
repo=$(cd "$here/../../.." && pwd)
mkdir -p "$1"; out=$(cd "$1" && pwd); tarif=$2; deckel=$3; n=$4
touch "$out/kosten.tsv"
for i in $(seq 1 "$n"); do
  if [ $((i % 2)) -eq 1 ]; then arms="heute sitzung"; else arms="sitzung heute"; fi
  for m in haiku sonnet opus; do
    for arm in $arms; do
      name="$m-$arm-$i"
      grep -q "^$name	" "$out/kosten.tsv" && continue
      vorsicht=$(case $m in haiku) echo 0.05 ;; sonnet) echo 0.40 ;; opus) echo 0.80 ;; esac)
      if ! python3 "$here/kosten.py" pruefe "$out/kosten.tsv" "$vorsicht" "$deckel"; then
        echo "Stopp vor $name: Deckel $deckel USD" >&2; exit 3
      fi
      flow=$(case $arm in heute) echo mit-abnahme.json ;; sitzung) echo mit-abnahme-sitzung.json ;; esac)
      rm -rf "$out/$m-$arm/lauf-$i"; mkdir -p "$out/$m-$arm"
      bash "$repo/evals/series.sh" "$repo/evals/9-zwei-fehler" 1 "$out/$m-$arm/lauf-$i" --config "$here/$m-heute.json" \
        --flow "$repo/evals/9-zwei-fehler/$flow" > "$out/$m-$arm/lauf-$i.txt" 2>&1 || true
      python3 "$here/kosten.py" lauf "$out/$m-$arm/lauf-$i/run-1/summary.json" "$tarif" "$m" "$name" >> "$out/kosten.tsv"
      echo "$name fertig" >&2
    done
  done
done
python3 "$here/kosten.py" pruefe "$out/kosten.tsv" 0 "$deckel"
