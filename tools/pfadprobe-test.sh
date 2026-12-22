#!/usr/bin/env bash
# Probe für tools/pfadprobe.py (L#90) an einem kleinen Repository.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
g() { git -C "$d/r" -c user.name=t -c user.email=t@example.invalid -c core.hooksPath=/dev/null "$@"; }
git init -q "$d/r"; mkdir -p "$d/r/cfd_diagnose/fein" "$d/r/bin"; printf 'a\nb\nc\n' > "$d/r/cfd_diagnose/fein/durchsicht.md"; echo x > "$d/r/bin/x.py"
g add -A; g commit -qm eins; g branch strang/eins; c=$(g rev-parse HEAD); echo y > "$d/r/bin/spaeter.py"; g add -A; g commit -qm zwei
probe() { # <Name> <Exit> <Text> <erwartet> [Argumente …]
  local name=$1 soll=$2 text=$3 will=$4 out rc; shift 4; printf '%s\n' "$text" > "$d/a.md"
  out=$("$here/pfadprobe.py" "$@" "$d/a.md" "$d/r" "$c" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
probe gut 0 'Siehe `cfd_diagnose/fein/durchsicht.md:2-3`, `fein/`, `x.py`, `bin/*.py`, `cfd_diagnose/**/durch*.md`, `cfd_diagnose/…`.' '6 Pfade gefunden, 0 Mängel'
probe geraten 1 'Siehe `cfd_plan/fein/durchsicht.md`.' 'gemeint cfd_diagnose/fein/durchsicht.md?'
probe gekuerzt 1 'Siehe `.../fein/durchsicht.md`.' 'gekürzt'
probe zeile 1 'Siehe `bin/x.py:9`.' 'nur 1 Zeilen'
probe commit 1 'Siehe `bin/spaeter.py`.' 'nicht auf dem Commit'
probe stern 1 'Siehe `bin/*.sh`.' 'nicht auf dem Commit'
probe erlaubt 0 'Neu: `bin/neu.py`.' 'erlaubt: bin/neu.py' --erlaubt bin/neu.py
probe aussen 2 '`~/x/y.py`, `/root/y`, `strang/eins`, `entscheidungen/k`, `https://a.b/c`, `a/<n>.py`, `tau=4.0`' 'nicht geprüft 6'
"$here/pfadprobe.py" "$d/a.md" "$d/r" nichts > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: unbekannter Commit muss Exit 1 geben"; exit 1; }
echo "pfadprobe: $((n+1)) Proben grün"
