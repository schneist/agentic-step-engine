#!/usr/bin/env bash
# Probe für tools/limit-fenster.py (L#51, L#63, L#77): zählt nur Antworten im Fenster, keine Ergebnisse einer Attrappe, und
# verweigert über der Grenze.
set -u
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
mkdir -p "$t/s/m/alt/run-1" "$t/s/m/neu/run-1" "$t/s/m/attrappe/run-1"
echo '{"total_cost_usd": 50, "session_id": "a"}' > "$t/s/m/alt/run-1/result.json"; touch -d '6 hours ago' "$t/s/m/alt/run-1/result.json"
echo '{"total_cost_usd": 40, "session_id": "b"}' > "$t/s/m/neu/run-1/result.json"
echo '{"total_cost_usd": 500}' > "$t/s/m/attrappe/run-1/result.json"
out=$("$here/limit-fenster.py" --neu 15 "$t/s") || { echo "test: 40 + 15 liegt unter 60, Exit ungleich 0: $out"; exit 1; }
case "$out" in *"40.00 USD in 1 Antworten"*"55.00 USD"*) ;; *) echo "test: Summe falsch (die alte Antwort und die Attrappe dürfen nicht zählen): $out"; exit 1;; esac
case "$out" in *"1 Ergebnisse ohne session_id"*) ;; *) echo "test: das Ergebnis der Attrappe muss genannt sein: $out"; exit 1;; esac
"$here/limit-fenster.py" --neu 25 "$t/s" > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: 40 + 25 liegt über 60 und muss Exit 1 geben"; exit 1; }
out=$("$here/limit-fenster.py" --neu 25 "$t/s" 2>&1 > /dev/null)
case "$out" in *"Betrag des ersten Laufs"*) ;; *) echo "test: über der Grenze muss stehen, dass ein Lauf nach dem Fenster wie der erste kostet: $out"; exit 1;; esac
"$here/limit-fenster.py" --neu 25 --grenze 70 "$t/s" > /dev/null || { echo "test: mit Grenze 70 muss 65 durchgehen"; exit 1; }
"$here/limit-fenster.py" --neu 15 --stunden 7 "$t/s" > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: mit 7 Stunden zählt die alte Antwort mit (105) und muss Exit 1 geben"; exit 1; }
mkdir -p "$t/ase/serie" "$t/ase/alt"; printf 'haiku-heute-1\t0.0118\t16\nsonnet-heute-1\t9.9882\t18\n' > "$t/ase/serie/kosten.tsv"
printf 'opus-heute-1\t30.0\t5\n' > "$t/ase/alt/kosten.tsv"; touch -d '6 hours ago' "$t/ase/alt/kosten.tsv"
out=$("$here/limit-fenster.py" --neu 5 "$t/ase") || { echo "test: 10 + 5 liegt unter 60: $out"; exit 1; }
case "$out" in *"10.00 USD in 2 Antworten"*) ;; *) echo "test: die kosten.tsv einer ase-Serie im Fenster muss zählen, die alte nicht (L#77): $out"; exit 1;; esac
"$here/limit-fenster.py" "$t/s" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: ohne --neu muss Exit 2 geben"; exit 1; }
echo "limit-fenster: 9 Proben grün"
