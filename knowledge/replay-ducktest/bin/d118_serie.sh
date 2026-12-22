#!/bin/bash
# Serie zu D#118: 4 Varianten x Arme alt/neu x n=5 in Wellen zu 5, nur unter tools/lauf.sh (L#19).
#   d118_serie.sh <verzeichnis> <deckel-usd>     braucht dort ase-alt/ und ase-neu/, gebaut
# Keine Welle, wenn Summe plus Laeufe der Welle x teuerster Lauf ueber dem Deckel liegt. Ein Neustart ueberspringt Laeufe,
# die in kosten.tsv stehen (L#49). D118_LAUF ersetzt a_lauf.sh in der Probe ohne Modell.
set -u
D=$1; DECKEL=$2; B=$(cd "$(dirname "$0")" && pwd); LAUF=${D118_LAUF:-$B/a_lauf.sh}; mkdir -p "$D/laeufe"
touch "$D/kosten.tsv" "$D/ergebnisse.jsonl"
JOBS=()
for i in 1 2 3 4 5; do for v in R N X W; do
  if [ $((i % 2)) -eq 1 ]; then arme="alt neu"; else arme="neu alt"; fi
  for a in $arme; do cut -f1 "$D/kosten.tsv" | grep -qx "$v-$a-$i" || JOBS+=("$v $a $i"); done
done; done
rechne() { awk -F'\t' -v n="$1" 'BEGIN{m=0.65} {s+=$2; if($2>m)m=$2} END{printf "%.4f", s+n*m}' "$D/kosten.tsv"; }
for ((s=0; s<${#JOBS[@]}; s+=5)); do
  welle=("${JOBS[@]:s:5}"); naechste=$(rechne ${#welle[@]})
  if awk "BEGIN{exit !($naechste > $DECKEL)}"; then echo "Deckel: Halt vor ${welle[0]} ($(rechne 0) USD, mit Welle $naechste > $DECKEL)" | tee -a "$D/serie.status"; exit 7; fi
  echo "Welle ab ${welle[0]} $(date -u +%H:%M:%S), bisher $(rechne 0) USD" | tee -a "$D/serie.status"
  pids=()
  for job in "${welle[@]}"; do
    read -r v a i <<< "$job"; n="$v-$a-$i"; k="$D/laeufe/$n"; rm -rf "$k" "$k".erg.*
    git clone -q /home/user/ducktest "$k" && git -C "$k" checkout -q d788723c && python3 "$B/variante.py" "$v" "$k" > /dev/null || { echo "Aufbau $n gescheitert"; exit 8; }
    ASE_KLON="$D/ase-$a" ASE_PROGRAMM="$B/ase_klon.sh" "$LAUF" "$k" 176 175 97 "$k.erg" > /dev/null 2>&1 & pids+=($!)
  done
  halt=0
  for j in "${!pids[@]}"; do
    wait "${pids[$j]}"; rc=$?; read -r v a i <<< "${welle[$j]}"; n="$v-$a-$i"; k="$D/laeufe/$n"
    # bewerte.py rechnet die Kosten eines ase-Laufs unter dem Arm A
    zeile=$(python3 "$B/bewerte.py" "$k" "$v" A "$k.erg" | python3 -c "import json,sys; d=json.load(sys.stdin); d.update(arm='$a',lauf='$n',exit=$rc,sekunden=int(open('$k.erg.sekunden').read())); print(json.dumps(d,ensure_ascii=False))")
    usd=$(python3 -c "import json,sys; print(json.loads(sys.argv[1]).get('usd') or 0)" "$zeile" 2>/dev/null || echo 0)
    if [ "$usd" = 0 ]; then echo "Lauf $n ohne Kosten (Exit $rc): Modell abgewiesen? Halt nach dieser Welle, Lauf nicht gezaehlt." | tee -a "$D/serie.status"; halt=1; continue; fi
    cp -f "$k/PRUEFUNG_V176.md" "$k.bericht.md" 2>/dev/null
    echo "$zeile" >> "$D/ergebnisse.jsonl"; printf '%s\t%s\n' "$n" "$usd" >> "$D/kosten.tsv"; rm -rf "$k"
  done
  [ $halt = 0 ] || exit 9
done
echo "fertig, $(rechne 0) USD" | tee -a "$D/serie.status"
