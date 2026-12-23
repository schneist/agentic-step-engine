#!/usr/bin/env bash
# Commit in einem Klon von auction, gebunden an das Ergebnis der Tests (L#28, L#41).
#   tools/auction-commit.sh <klon> <nachrichtendatei>
# Lässt im Klon `python3 -m pytest -q` laufen und committet das Vorgemerkte (git add vorher) nur, wenn pytest mit 0
# endet, weder „failed“ noch „error“ nennt und so viele Tests liefen, wie es sammelt; mit mindestens 4 Kernen (ASE_KERNE)
# in drei Gruppen zugleich (L#109). Danach prüft der pre-commit dieses Repositories das Vorgemerkte auf Konfliktmarker
# (L#7). Pusht nicht.
# Ausnahme (L#43, Nutzer 2026-12-10): Auf dem Zweig `rohdaten` committet es ohne Tests, wenn alles Vorgemerkte unter
# agents/rohdaten/ liegt (Archive der Rohantworten, die nie gemergt werden und über die die Tests nichts sagen).
# Dort sucht vorher tools/archiv-suche.py in jeder vorgemerkten Datei nach Schlüsseln, Kontonummern, Adressen und Pfaden (L#120);
# mit Treffern committet es nicht, bis sie angesehen sind und der Aufruf ihre Zahl nennt: ASE_TREFFER=<n>.
# Exit 0 nach dem Commit; 1, wenn Tests oder Hook scheitern (nichts committet); 2 bei falschem Aufruf oder wenn
# nichts vorgemerkt ist. Liegt der Zweig hinter origin, committet es nichts und sagt, was zu tun ist (L#88).
set -uo pipefail
[ $# -eq 2 ] || { echo "Aufruf: $0 <klon> <nachrichtendatei>" >&2; exit 2; }
hook="$(cd "$(dirname "$0")/.." && pwd)/.githooks/pre-commit"
[ -x "$hook" ] || { echo "auction-commit: Hook fehlt: $hook" >&2; exit 2; }
[ -s "$2" ] || { echo "auction-commit: Nachrichtendatei fehlt oder ist leer: $2" >&2; exit 2; }
msg=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
cd "$1" || exit 2
git rev-parse --git-dir > /dev/null 2>&1 || { echo "auction-commit: kein git-Klon: $1" >&2; exit 2; }
if git diff --cached --quiet; then echo "auction-commit: nichts vorgemerkt (erst git add)" >&2; exit 2; fi
# L#88: ein Zweig, der hinter origin liegt (dort neu geschrieben oder von einer anderen Sitzung weitergeführt), wird
# nicht weiter committet; der Push würde abgelehnt, und ein Zurücksetzen von Hand kann Commits verwerfen.
zweig=$(git symbolic-ref --short -q HEAD)
if [ -n "$zweig" ] && git ls-remote --exit-code --heads origin "$zweig" > /dev/null 2>&1; then
  git fetch -q origin "$zweig" || { echo "auction-commit: git fetch origin $zweig gescheitert, nichts committet" >&2; exit 1; }
  hinter=$(git rev-list --count HEAD..FETCH_HEAD); voraus=$(git rev-list --count FETCH_HEAD..HEAD)
  if [ "$hinter" -gt 0 ]; then
    echo "auction-commit: $zweig liegt $hinter Commits hinter origin/$zweig ($voraus voraus), nichts committet (L#88)." >&2
    if [ "$voraus" -eq 0 ]; then echo "  Erst: git merge --ff-only FETCH_HEAD" >&2
    else echo "  Abgewichen: Lage prüfen (git log HEAD...FETCH_HEAD); eigene Commits mit git cherry-pick auf origin/$zweig setzen, nichts von Hand verwerfen." >&2; fi
    exit 1
  fi
fi
if [ "$(git symbolic-ref --short -q HEAD)" = rohdaten ] && ! git diff --cached --name-only | grep -qv '^agents/rohdaten/'; then
  echo "pytest: ausgelassen (Zweig rohdaten, nur agents/rohdaten/ vorgemerkt, L#43)"
  mapfile -d '' -t dateien < <(git diff --cached --name-only --diff-filter=d -z)
  if [ "${#dateien[@]}" -gt 0 ]; then
    fund=$(cd "$(git rev-parse --show-toplevel)" && "$(dirname "$hook")/../tools/archiv-suche.py" "${dateien[@]}"); rc=$?; printf '%s\n' "$fund"
    zahl=$(printf '%s\n' "$fund" | sed -n 's/^archiv-suche: \([0-9]*\) Treffer.*/\1/p')
    if [ "$rc" -gt 1 ] || [ -z "$zahl" ]; then echo "auction-commit: Suche gescheitert, nichts committet (L#120)" >&2; exit 1; fi
    if [ "$zahl" -gt 0 ] && [ "${ASE_TREFFER:-}" != "$zahl" ]; then
      echo "auction-commit: $zahl Treffer, nichts committet (L#120). Jeden ansehen; sind alle harmlos, mit ASE_TREFFER=$zahl noch einmal." >&2; exit 1
    fi
  fi
  "$hook" || { echo "auction-commit: pre-commit lehnt ab, nichts committet" >&2; exit 1; }
  git commit -q -F "$msg" || { echo "auction-commit: git commit gescheitert" >&2; exit 1; }
  echo "auction-commit: $(git log --oneline -1)"; exit 0
fi
# L#109: drei Gruppen zugleich statt eines Prozesses. Zusammen sind sie jeder Test: die Gruppen teilen sich die Datei mit den
# längsten Tests nach Namen (-k X, -k "not X") und den Rest (--ignore); gezählt wird gegen --collect-only.
lang=tests/test_benders.py; teil=gap_setting; kerne=${ASE_KERNE:-$(nproc)}
tmp=$(mktemp -d) || exit 2; trap 'rm -rf "$tmp"' EXIT
gruppe() { python3 -m pytest -q -p no:cacheprovider "${@:2}" > "$tmp/$1" 2>&1; echo $? > "$tmp/$1.rc"; }
if [ -f "$lang" ] && [ "$kerne" -ge 4 ]; then
  gruppe 1 "$lang" -k "$teil" & gruppe 2 "$lang" -k "not $teil" & gruppe 3 --ignore="$lang" & wait
else gruppe 1; fi
soll=$(python3 -m pytest --collect-only -q -p no:cacheprovider 2> /dev/null | sed -n 's/^\([0-9][0-9]*\) tests\{0,1\} collected.*/\1/p')
ist=0; gut=1
for f in "$tmp"/?; do
  rc=$(cat "$f.rc" 2> /dev/null || echo 1); zeile=$(tail -1 "$f"); echo "pytest: $zeile"
  for z in $(printf '%s' "$zeile" | grep -oE '(^|[ ,])[0-9]+ (passed|skipped|xfailed|xpassed)' | grep -oE '[0-9]+'); do ist=$((ist + z)); done
  # Exit 5: die Auswahl trifft keinen Test; ob einer fehlt, sagt die Zählung unten
  if { [ "$rc" -ne 0 ] && [ "$rc" -ne 5 ]; } || printf '%s' "$zeile" | grep -qE 'failed|error'; then gut=0; tail -15 "$f" >&2; fi
done
echo "pytest: $ist von ${soll:-?} gesammelten Tests gelaufen"
if [ "$gut" -ne 1 ] || [ "$ist" -eq 0 ] || [ "$ist" != "$soll" ]; then
  echo "auction-commit: Tests nicht grün oder nicht vollständig, nichts committet" >&2
  exit 1
fi
"$hook" || { echo "auction-commit: pre-commit lehnt ab, nichts committet" >&2; exit 1; }
git commit -q -F "$msg" || { echo "auction-commit: git commit gescheitert" >&2; exit 1; }
echo "auction-commit: $(git log --oneline -1)"
