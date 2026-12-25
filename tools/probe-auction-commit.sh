#!/usr/bin/env bash
# Probe für die Ausnahme in tools/auction-commit.sh (L#43): ohne Tests nur auf `rohdaten` und nur für agents/rohdaten/.
#   tools/probe-auction-commit.sh <leeres arbeitsverzeichnis>
# Legt dort ein Repository ohne Tests an (pytest scheitert darin: „no tests ran“), sodass ein Commit nur über die
# Ausnahme gelingt; danach mit kleinen Tests die Gruppen (L#109). Exit 0, wenn alle Fälle stimmen; 1 mit dem Grund sonst.
set -uo pipefail
export PYTHONDONTWRITEBYTECODE=1  # sonst gilt eine gleich große Testdatei aus derselben Sekunde als unverändert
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
# 1b. bis 1f. die Suche in den Archiven (L#120)
packe() { mkdir -p "$d/p"; printf '%s\n' "$1" > "$d/p/result.json"; tar czf "$d/innen.tgz" -C "$d/p" result.json; tar czf "$r/agents/rohdaten/s.tgz" -C "$d" innen.tgz; git -C "$r" add agents/rohdaten/s.tgz; }
suche() { # <Name> <Exit> <Commits> <erwarteter Text> [ASE_TREFFER]
  local out rc; out=$(ASE_TREFFER=${5:-} bash "$t/auction-commit.sh" "$r" "$d/msg.txt" 2>&1); rc=$?
  [ "$rc" -eq "$2" ] || rot "$1: Exit $rc statt $2: $out"; [ "$(zahl)" -eq "$3" ] || rot "$1: $(zahl) Commits statt $3"
  case "$out" in *"$4"*) ;; *) rot "$1: „$4“ fehlt: $out";; esac
}
packe "key AKIA$(printf 'A%.0s' {1..16}) und 123456789012"; suche "Schlüssel im Archiv eines Archivs" 1 1 "2 Treffer in 1 von 1 durchsuchten Dateien"
suche "falsche Zahl angesehener Treffer" 1 1 "nichts committet" 1
suche "angesehen" 0 2 "2 Treffer" 2
packe "Cost_per_ms = 27/7000 = 0.003857142857, price 388 @ 92000ms"; suche "harmlos wie am 23.12." 0 3 "0 Treffer in 0 von 1 durchsuchten Dateien"
printf 'kein Archiv' | gzip | head -c 20 > "$r/agents/rohdaten/s.tgz"; git -C "$r" add agents/rohdaten/s.tgz; suche "kaputtes Archiv" 1 3 "Suche gescheitert"
tar czf "$r/agents/rohdaten/s.tgz" -T /dev/null; git -C "$r" add agents/rohdaten/s.tgz; suche "leeres Archiv" 1 3 "keine Datei durchsucht"
git -C "$r" reset -q --hard HEAD~2
# 2. rohdaten, auch eine Datei außerhalb: Tests laufen (und scheitern hier), kein Commit
echo b > "$r/agents/rohdaten/w.tgz"; echo c > "$r/agents/x.py"; git -C "$r" add agents/rohdaten/w.tgz agents/x.py
bash "$t/auction-commit.sh" "$r" "$d/msg.txt" > /dev/null 2>&1; [ $? -eq 1 ] || rot "Datei außerhalb von agents/rohdaten/ ging ohne Tests durch"
[ "$(zahl)" -eq 1 ] || rot "Fall 2 hat committet"
# 3. anderer Zweig, nur agents/rohdaten/: Tests laufen, kein Commit
git -C "$r" reset -q; rm "$r/agents/x.py"; git -C "$r" checkout -q -b boerse; git -C "$r" add agents/rohdaten/w.tgz
bash "$t/auction-commit.sh" "$r" "$d/msg.txt" > /dev/null 2>&1; [ $? -eq 1 ] || rot "Archiv auf einem anderen Zweig ging ohne Tests durch"
[ "$(zahl)" -eq 1 ] || rot "Fall 3 hat committet"
# 4. bis 11. mit Tests (L#109): Gruppen zugleich; ein roter Test in jeder Gruppe und ein fehlender Test halten den Commit auf
git -C "$r" reset -q; rm -rf "$r/agents"; mkdir "$r/tests"
lang() { printf 'def test_gap_setting():\n    assert %s\ndef test_other():\n    assert %s\n' "$1" "$2" > "$r/tests/test_benders.py"; printf 'def test_rest():\n    assert %s\n' "$3" > "$r/tests/test_rest.py"; git -C "$r" add tests; }
fall() { # <Name> <Exit> <Commits> <erwarteter Text> [Kerne]
  local out rc; out=$(ASE_KERNE=${5:-4} bash "$t/auction-commit.sh" "$r" "$d/msg.txt" 2>&1); rc=$?
  [ "$rc" -eq "$2" ] || rot "$1: Exit $rc statt $2: $out"
  [ "$(zahl)" -eq "$3" ] || rot "$1: $(zahl) Commits statt $3"
  case "$out" in *"$4"*) ;; *) rot "$1: „$4“ fehlt: $out";; esac
}
lang False True True; fall "rot in Gruppe 1" 1 1 "test_gap_setting"
lang True False True; fall "rot in Gruppe 2" 1 1 "test_other"
lang True True False; fall "rot in Gruppe 3" 1 1 "test_rest"
lang True True True; printf 'import nichtda\n' > "$r/tests/test_kaputt.py"; git -C "$r" add tests; fall "Datei lädt nicht" 1 1 "nichtda"
rm "$r/tests/test_kaputt.py"
# bestanden, aber ein Fehler beim Aufräumen: die Zählung stimmt, nur das Tor „failed oder error“ sieht es
lang True True True; printf 'import pytest\n@pytest.fixture\ndef f():\n    yield\n    raise OSError("aufraeumen")\ndef test_f(f):\n    pass\n' > "$r/tests/test_f.py"; git -C "$r" add tests; fall "Fehler beim Aufräumen" 1 1 "aufraeumen"
rm "$r/tests/test_f.py"; git -C "$r" add -A tests; fall "alles grün" 0 2 "3 von 3 gesammelten"
echo "# x" >> "$r/tests/test_rest.py"; git -C "$r" add tests; fall "ein Prozess" 0 3 "3 von 3 gesammelten" 1
sed -i s/gap_setting/anders/ "$r/tests/test_benders.py"; git -C "$r" add tests; fall "Name der ersten Gruppe trifft nichts" 0 4 "3 von 3 gesammelten"
echo "probe-auction-commit: grün (ohne Tests nur auf rohdaten und nur für agents/rohdaten/; sonst nur, wenn jede Gruppe grün ist und kein Test fehlt)"
