#!/usr/bin/env bash
# Probe für tools/zweig-stand.sh (L#17, L#115) an einem kleinen Remote mit zwei Klonen.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
g() { local r=$1; shift; git -C "$d/$r" -c user.name=t -c user.email=t@example.invalid -c core.hooksPath=/dev/null "$@"; }
c() { echo "$2" >> "$d/$1/$2.txt"; g "$1" add -A; g "$1" commit -qm "$2"; }
probe() { # <Name> <Exit> <erwartet> <nicht erwartet> [Argumente …]
  local name=$1 soll=$2 will=$3 nie=$4 out rc; shift 4; out=$("$here/zweig-stand.sh" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
  [ -z "$nie" ] || case "$out" in *"$nie"*) echo "test $name: nicht erwartet „$nie“: $out"; exit 1;; esac
}
git init -q --bare -b main "$d/o"; git init -q -b main "$d/a"; g a remote add origin "$d/o"; c a eins; g a push -q origin main; g a push -q origin main:fremd
git clone -q "$d/o" "$d/b"; g b checkout -q -b fremd origin/fremd; g a checkout -q -b eigen
probe erster 0 "erster Stand angelegt (2 Zweige)" "neu auf" "$d/a"
probe nichts 0 "nichts Neues seit" "neu auf" "$d/a"
c b ergebnis; g b push -q origin fremd
probe fremd 0 "neu auf fremd: 1 Commits" "nichts Neues" "$d/a"
probe gesehen 0 "nichts Neues seit" "ergebnis" "$d/a"
c a meins; g a push -q origin eigen
probe eigener 0 "nichts Neues seit" "meins" "$d/a"
g b checkout -q -b harry; c b reihe; g b push -q origin harry
probe zweig 0 "(neuer Zweig)" "ergebnis" "$d/a"
g b checkout -q main; c b haupt; g b push -q origin main
probe main 3 "main: " "neu auf main" "$d/a"
probe kein-repo 1 "ist kein Repository" "" "$d"
probe aufruf 2 "Aufruf" ""
# L#141: Hooks, die im Projekt der Sitzung fehlen
mkdir -p "$d/p/.claude"; echo '{"hooks": {}}' > "$d/p/.claude/settings.json"; export ASE_PROJEKT="$d/p"
probe hook-fehlt 3 "Stop-Hook chat-zahlenprobe.py fehlt in" "" "$d/a"
"$here/sitzung-hooks.sh" "$d/p" > /dev/null || { echo "test: sitzung-hooks scheitert"; exit 1; }
probe hook-da 3 "main: " "fehlt in" "$d/a"
echo "zweig-stand: $n Proben grün"
