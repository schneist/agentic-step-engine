#!/bin/bash
# Replay-Serie: 4 Varianten x 2 Arme x n=5 in Wellen zu 5, Deckel in USD. serie.sh <verzeichnis> <deckel-usd>
set -u
D=$1; DECKEL=$2; B=$(dirname "$0"); mkdir -p "$D/laeufe"
JOBS=()
for i in 1 2 3 4 5; do for v in R N X W; do
  if [ $((i % 2)) -eq 1 ]; then JOBS+=("$v A $i" "$v B $i"); else JOBS+=("$v B $i" "$v A $i"); fi
done; done
: > "$D/kosten.tsv"; : > "$D/ergebnisse.jsonl"
summe() { awk -F'\t' '{s+=$2} END{printf "%.4f", s+0}' "$D/kosten.tsv"; }
max_lauf() { awk -F'\t' 'BEGIN{m=0.8} {if($2>m)m=$2} END{printf "%.4f", m}' "$D/kosten.tsv"; }
w=0
for ((s=0; s<${#JOBS[@]}; s+=5)); do
  w=$((w+1)); naechste=$(python3 -c "print($(summe) + 5*$(max_lauf))")
  if python3 -c "import sys; sys.exit(0 if $naechste <= $DECKEL else 1)"; then :; else
    echo "Deckel: Welle $w nicht gestartet ($(summe) USD bisher, mit Welle $naechste > $DECKEL)" | tee -a "$D/serie.status"; exit 7; fi
  echo "Welle $w Start $(date -u +%H:%M:%S), bisher $(summe) USD" | tee -a "$D/serie.status"
  pids=(); namen=()
  for job in "${JOBS[@]:s:5}"; do
    read -r v arm i <<< "$job"; n="$v-$arm-$i"; k="$D/laeufe/$n"
    git clone -q /home/user/ducktest "$k" && git -C "$k" checkout -q d788723c && python3 "$B/variante.py" "$v" "$k" > /dev/null || { echo "Aufbau $n gescheitert"; exit 8; }
    if [ "$arm" = A ]; then "$B/a_lauf.sh" "$k" 176 175 97 "$k.erg" > /dev/null 2>&1 & else "$B/b_lauf.sh" "$k" 176 175 97 "$k.erg" > /dev/null 2>&1 & fi
    pids+=($!); namen+=("$n")
  done
  for j in "${!pids[@]}"; do
    wait "${pids[$j]}"; rc=$?; n=${namen[$j]}; read -r v arm i <<< "${n//-/ }"
    zeile=$(python3 "$B/bewerte.py" "$D/laeufe/$n" "$v" "$arm" "$D/laeufe/$n.erg" | python3 -c "import json,sys; d=json.load(sys.stdin); d['lauf']='$n'; d['exit']=$rc; d['sekunden']=int(open('$D/laeufe/$n.erg.sekunden').read()); print(json.dumps(d,ensure_ascii=False))")
    echo "$zeile" >> "$D/ergebnisse.jsonl"
    usd=$(echo "$zeile" | python3 -c "import json,sys; print(json.load(sys.stdin).get('usd') or 0)")
    printf '%s\t%s\n' "$n" "$usd" >> "$D/kosten.tsv"
    if [ "$arm" = B ] && echo "$zeile" | grep -q '"usd": 0[,}]\|"usd": null'; then echo "Lauf $n ohne Kosten: Modell abgewiesen? Halt." | tee -a "$D/serie.status"; exit 9; fi
  done
done
echo "fertig, $(summe) USD" | tee -a "$D/serie.status"
