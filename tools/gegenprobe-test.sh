#!/usr/bin/env bash
# Probe für tools/gegenprobe.sh (L#108): jeder Ausgang einmal, und die Datei ist danach wie vorher.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
printf 'wert=4\n' > "$d/x"; cp "$d/x" "$d/vorher"
printf '#!/usr/bin/env bash\n. "$1"\n[ "$wert" = kaputt ] && { echo "Absturz"; exit 1; }\n[ "$wert" -ge 3 ] || { echo "Wert zu klein: $wert"; exit 1; }\necho gut\n' > "$d/test"; chmod +x "$d/test"
probe() { # <Name> <Exit> <erwarteter Text> <Argumente …>
  local name=$1 soll=$2 will=$3 out rc; shift 3; out=$("$here/gegenprobe.sh" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
  cmp -s "$d/x" "$d/vorher" || { echo "test $name: Datei nicht zurückgenommen"; exit 1; }
}
probe rot 0 'zurückgenommen' --grund 'Wert zu klein' "$d/x" 's/4/2/' "$d/test" "$d/x"
probe gruen 1 'GRÜN' --grund 'Wert zu klein' "$d/x" 's/4/3/' "$d/test" "$d/x"
probe ohne-grund 2 'Aufruf' "$d/x" 's/4/2/' "$d/test" "$d/x"
probe unveraendert 3 'ändert' --grund 'Wert zu klein' "$d/x" 's/9/2/' "$d/test" "$d/x"
probe falscher-grund 4 'nicht aus dem genannten Grund' --grund 'Wert zu klein' "$d/x" 's/4/kaputt/' "$d/test" "$d/x"
probe schon-rot 5 'schon ohne Fehlverhalten rot' --grund 'Wert zu klein' "$d/x" 's/4/2/' false
probe grund-immer 5 'kein Grund' --grund 'gut' "$d/x" 's/4/2/' "$d/test" "$d/x"
echo "gegenprobe: $n Proben grün"
