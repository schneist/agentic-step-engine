#!/usr/bin/env bash
# Probe für die Ausnahme in tools/auction-commit.sh (L#43): ohne Tests nur auf `rohdaten` und nur für agents/rohdaten/.
#   tools/probe-auction-commit.sh <leeres arbeitsverzeichnis>
# Legt dort ein Repository ohne Tests an (pytest scheitert darin: „no tests ran“), sodass ein Commit nur über die
# Ausnahme gelingt. Exit 0, wenn alle drei Fälle stimmen; 1 mit dem Grund sonst.
set -uo pipefail
[ $# -eq 1 ] || { echo "Aufruf: $0 <arbeitsverzeichnis>" >&2; exit 2; }
t=$(cd "$(dirname "$0")" && pwd); d=$1; mkdir -p "$d"; d=$(cd "$d" && pwd)
rot() { echo "probe-auction-commit: ROT: $1" >&2; exit 1; }
r="$d/klon"; rm -rf "$r"; git init -q -b rohdaten "$r" || rot "git init"
git -C "$r" config user.email probe@example.invalid; git -C "$r" config user.name probe
echo "Probe" > "$d/msg.txt"; mkdir -p "$r/agents/rohdaten"
zahl() { git -C "$r" rev-list --count HEAD 2> /dev/null || echo 0; }
# 1. rohdaten, nur agents/rohdaten/: Commit ohne Tests
echo a > "$r/agents/rohdaten/v.tgz"; git -C "$r" add agents/rohdaten/v.tgz
bash "$t/auction-commit.sh" "$r" "$d/msg.txt" > /dev/null 2>&1 || rot "Archiv auf rohdaten wurde nicht committet"
[ "$(zahl)" -eq 1 ] || rot "nach Fall 1 nicht genau 1 Commit"
# 2. rohdaten, auch eine Datei außerhalb: Tests laufen (und scheitern hier), kein Commit
echo b > "$r/agents/rohdaten/w.tgz"; echo c > "$r/agents/x.py"; git -C "$r" add agents/rohdaten/w.tgz agents/x.py
bash "$t/auction-commit.sh" "$r" "$d/msg.txt" > /dev/null 2>&1; [ $? -eq 1 ] || rot "Datei außerhalb von agents/rohdaten/ ging ohne Tests durch"
[ "$(zahl)" -eq 1 ] || rot "Fall 2 hat committet"
# 3. anderer Zweig, nur agents/rohdaten/: Tests laufen, kein Commit
git -C "$r" reset -q; rm "$r/agents/x.py"; git -C "$r" checkout -q -b boerse; git -C "$r" add agents/rohdaten/w.tgz
bash "$t/auction-commit.sh" "$r" "$d/msg.txt" > /dev/null 2>&1; [ $? -eq 1 ] || rot "Archiv auf einem anderen Zweig ging ohne Tests durch"
[ "$(zahl)" -eq 1 ] || rot "Fall 3 hat committet"
echo "probe-auction-commit: grün (ohne Tests nur auf rohdaten und nur für agents/rohdaten/)"
