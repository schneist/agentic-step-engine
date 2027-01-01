#!/usr/bin/env bash
# Probe für tools/holen-erinnern.sh (L#152) an einem kleinen Klon mit Remote.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
g() { git -c user.name=t -c user.email=t@example.invalid -c core.hooksPath=/dev/null "$@"; }
git init -q --bare "$d/origin.git"; git init -q "$d/quelle"; echo a > "$d/quelle/a.txt"; g -C "$d/quelle" add -A; g -C "$d/quelle" commit -qm eins
g -C "$d/quelle" push -q "$d/origin.git" HEAD:refs/heads/main 2>/dev/null; git clone -q -b main "$d/origin.git" "$d/klon" 2>/dev/null || { echo "test: der Klon ließ sich nicht anlegen"; exit 2; }; git init -q "$d/ohne-remote"; mkdir -p "$d/klon/neu/tief" "$d/draussen"
probe() { # <Name> <Exit> <Datei> <erwartet auf stderr, oder leer>
  local out rc; out=$(printf '{"tool_input": {"file_path": "%s"}}' "$3" | "$here/holen-erinnern.sh" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$4"*) ;; *) echo "test $1: erwartet „$4“: $out"; exit 1;; esac
}
alt() { touch -d "$1 minutes ago" "$2"; }
git -C "$d/klon" fetch -q origin
probe frisch-geholt 0 "$d/klon/a.txt" ''
alt 31 "$d/klon/.git/FETCH_HEAD"
probe alt 2 "$d/klon/a.txt" 'das letzte git fetch in '
probe alt-hinweis 0 "$d/klon/a.txt" ''                       # einmal erinnert: der nächste Versuch geht durch
rm "$d/klon/.git/ase-holen-erinnert"; probe alt-wortlaut 2 "$d/klon/neu/tief/noch/nicht/da.txt" "zweig-stand.sh $d/klon"   # eine Datei, deren Ordner es noch nicht gibt
alt 31 "$d/klon/.git/ase-holen-erinnert"
probe wieder-nach-frist 2 "$d/klon/a.txt" 'ist 31 Minuten her (Frist 30)'
git -C "$d/klon" fetch -q origin
probe nach-dem-holen 0 "$d/klon/a.txt" ''
alt 31 "$d/klon/.git/FETCH_HEAD"; alt 40 "$d/klon/.git/ase-holen-erinnert"
probe alte-erinnerung 2 "$d/klon/a.txt" 'das letzte git fetch in '   # eine Erinnerung von vor dem Holen gilt nicht weiter
alt 29 "$d/klon/.git/FETCH_HEAD"; rm -f "$d/klon/.git/ase-holen-erinnert"
probe in-der-frist 0 "$d/klon/a.txt" ''
alt 31 "$d/klon/.git/FETCH_HEAD"
out=$(printf '{"tool_input": {"file_path": "%s"}}' "$d/klon/a.txt" | ASE_HOLEN_MINUTEN=60 "$here/holen-erinnern.sh" 2>&1); rc=$?; n=$((n+1)); [ $rc -eq 0 ] || { echo "test frist-gesetzt: Exit $rc statt 0: $out"; exit 1; }
probe draussen 0 "$d/draussen/x.txt" ''
alt 90 "$d/ohne-remote/.git/HEAD"; probe ohne-remote 0 "$d/ohne-remote/x.txt" ''
rm -f "$d/klon/.git/FETCH_HEAD"; alt 90 "$d/klon/.git/HEAD"; probe nie-geholt 2 "$d/klon/a.txt" 'ist 90 Minuten her'
out=$(printf '{"tool_input": {"notebook_path": "%s"}}' "$d/klon/a.ipynb" | "$here/holen-erinnern.sh" 2>&1); rc=$?; n=$((n+1)); [ $rc -eq 0 ] || { echo "test notebook-nach-erinnerung: Exit $rc statt 0: $out"; exit 1; }
out=$(printf 'kein json' | "$here/holen-erinnern.sh" 2>&1); rc=$?; n=$((n+1)); [ $rc -eq 0 ] || { echo "test kein-json: Exit $rc statt 0: $out"; exit 1; }
echo "holen-erinnern: $n Proben grün"
