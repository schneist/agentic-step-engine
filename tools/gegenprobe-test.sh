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
  [ "$name" = sicherung-liegt ] || [ ! -e "$d/x.gegenprobe" ] || { echo "test $name: die Sicherung $d/x.gegenprobe liegt noch da"; exit 1; }
}
probe rot 0 'zurückgenommen' --grund 'Wert zu klein' "$d/x" 's/4/2/' "$d/test" "$d/x"
probe gruen 1 'GRÜN' --grund 'Wert zu klein' "$d/x" 's/4/3/' "$d/test" "$d/x"
probe ohne-grund 2 'Aufruf' "$d/x" 's/4/2/' "$d/test" "$d/x"
probe unveraendert 3 'ändert' --grund 'Wert zu klein' "$d/x" 's/9/2/' "$d/test" "$d/x"
probe falscher-grund 4 'nicht aus dem genannten Grund' --grund 'Wert zu klein' "$d/x" 's/4/kaputt/' "$d/test" "$d/x"
probe schon-rot 5 'schon ohne Fehlverhalten rot' --grund 'Wert zu klein' "$d/x" 's/4/2/' false
probe grund-immer 5 'kein Grund' --grund 'gut' "$d/x" 's/4/2/' "$d/test" "$d/x"
# L#151: Während der Gegenprobe liegt die Sicherung neben der Datei; liegt eine da, startet nichts.
printf '#!/usr/bin/env bash\n[ -e "$1.gegenprobe" ] || { echo "Sicherung fehlt"; exit 1; }\n. "$1"\n[ "$wert" -ge 3 ] || { echo "Wert zu klein: $wert"; exit 1; }\necho gut\n' > "$d/test2"; chmod +x "$d/test2"
probe sicherung-waehrend 0 'zurückgenommen' --grund 'Wert zu klein' "$d/x" 's/4/2/' "$d/test2" "$d/x"
printf 'wert=2\n' > "$d/x.gegenprobe"
probe sicherung-liegt 6 'liegt da, nichts gestartet' --grund 'Wert zu klein' "$d/x" 's/4/2/' "$d/test" "$d/x"
n=$((n+1)); [ "$(cat "$d/x.gegenprobe")" = wert=2 ] || { echo "test sicherung-bleibt: die liegen gebliebene Sicherung ist verändert oder fort"; exit 1; }
rm "$d/x.gegenprobe"
# der Haken: ein Commit geht nicht durch, solange irgendwo im Klon eine Sicherung liegt (auch eine, die .gitignore ausnimmt)
mkdir "$d/klon" && (cd "$d/klon" && git init -q . && printf '*.gegenprobe\n' > .gitignore && mkdir -p a/b && echo eins > a/b/datei && git add . \
  && git -c user.name=probe -c user.email=probe@example.invalid commit -q -m start) || exit 2
haken() { # <Name> <Exit> <erwarteter Text>
  local out rc; out=$(cd "$d/klon" && "$here/../.githooks/pre-commit" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: erwartet „$3“: $out"; exit 1;; esac
}
haken haken-frei 0 ''
echo eins > "$d/klon/a/b/datei.gegenprobe"; haken haken-sicherung 1 'a/b/datei.gegenprobe'
rm "$d/klon/a/b/datei.gegenprobe"; haken haken-wieder-frei 0 ''
echo "gegenprobe: $n Proben grün"
