#!/usr/bin/env bash
# Probe für tools/entwurf-pruefen.sh und das Tor in tools/entwurf-pdf.sh (L#140): tools/entwurf-pruefen-test.sh <auction-klon>
# In einem Klon mit drei falschen Zahlen und einer erfundenen Reihe in Tabelle S4 müssen die Prüfungen, die sie sehen können, rot sein, die anderen nicht; ein
# roter Stand wird nicht gemerkt und bekommt kein PDF. Etwa 45 Sekunden; ASE_ROH spart das Auspacken der Rohantworten.
set -u
here=$(cd "$(dirname "$0")" && pwd); a=$(cd "${1:?auction-klon}" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
git clone -q --shared "$here/.." "$d/k" && cp "$here"/* "$d/k/tools/" 2> /dev/null; cd "$d/k" || exit 2; git remote remove origin
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
e=knowledge/o71/entwurf-paper1.md
z=knowledge/o71/zusatz-paper1.md
python3 - "$e" "$z" <<'E' || exit 1
import re, sys
for f, a, b in ((1, r"20\.7 to 68\.9", "21.7 to 68.9"), (1, r"98\.17", "98.71"), (2, r"207 to 222 of 222", "206 to 222 of 222")):
    s, n = re.subn(a, b, open(sys.argv[f]).read(), count=1 if a != r"98\.17" else 0)
    assert n, a
    open(sys.argv[f], "w").write(s)
s, a = open(sys.argv[2]).read(), "| Room to reason | the eight |"          # L#146
assert s.count(a) == 1
open(sys.argv[2], "w").write(s.replace(a, "| Invented series | the eight | 1 | 0.01 |\n" + a))
E
out=$(tools/entwurf-pruefen.sh "$a" HEAD); rc=$?
[ "$rc" -eq 1 ] || { echo "test falsch: Exit $rc statt 1: $out"; exit 1; }
for n in anfang zahlen saetze tab4 aufbau; do grep -q "^ROT  $n:" <<< "$out" || { echo "test falsch: $n ist nicht rot: $out"; exit 1; }; done
for n in quellen kosten intervalle tab3b; do grep -q "^ok   $n:" <<< "$out" || { echo "test falsch: $n ist nicht ok: $out"; exit 1; }; done
[ ! -s .git/entwurf-pruefen.gruen ] || { echo "test: roter Stand gemerkt"; exit 1; }
git checkout -q -- "$e" "$z"; git -c core.hooksPath=/dev/null commit -q --allow-empty -am x
out=$(tools/entwurf-pdf.sh "$e" "$d/x.pdf" ungelesen 2>&1); rc=$?
[ "$rc" -eq 1 ] && grep -q "ist nicht geprüft (L#140)" <<< "$out" || { echo "test pdf: Exit $rc: $out"; exit 1; }
tools/entwurf-pruefen.sh "$a" gibtsnicht > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: Aufruf ohne Commit muss Exit 2 geben"; exit 1; }
echo "entwurf-pruefen: 12 Proben grün"
