#!/usr/bin/env bash
# Commit in einem Klon von auction, gebunden an das Ergebnis der Tests (L#28, L#41).
#   tools/auction-commit.sh <klon> <nachrichtendatei>
# Lässt im Klon `python3 -m pytest -q` laufen und committet das Vorgemerkte (git add vorher) nur, wenn pytest mit 0
# endet, seine Ergebniszeile „passed“ nennt und weder „failed“ noch „error“; davor prüft der pre-commit dieses
# Repositories das Vorgemerkte auf Konfliktmarker (L#7). Pusht nicht.
# Ausnahme (L#43, Nutzer 2026-12-10): Auf dem Zweig `rohdaten` committet es ohne Tests, wenn alles Vorgemerkte unter
# agents/rohdaten/ liegt (Archive der Rohantworten, die nie gemergt werden und über die die Tests nichts sagen).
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
  "$hook" || { echo "auction-commit: pre-commit lehnt ab, nichts committet" >&2; exit 1; }
  git commit -q -F "$msg" || { echo "auction-commit: git commit gescheitert" >&2; exit 1; }
  echo "auction-commit: $(git log --oneline -1)"; exit 0
fi
out=$(python3 -m pytest -q 2>&1); rc=$?
zeile=$(printf '%s\n' "$out" | tail -1)
echo "pytest: $zeile"
if [ "$rc" -ne 0 ] || ! printf '%s' "$zeile" | grep -qE '[0-9]+ passed' || printf '%s' "$zeile" | grep -qE 'failed|error'; then
  printf '%s\n' "$out" | tail -15 >&2
  echo "auction-commit: Tests nicht grün (Exit $rc), nichts committet" >&2
  exit 1
fi
"$hook" || { echo "auction-commit: pre-commit lehnt ab, nichts committet" >&2; exit 1; }
git commit -q -F "$msg" || { echo "auction-commit: git commit gescheitert" >&2; exit 1; }
echo "auction-commit: $(git log --oneline -1)"
