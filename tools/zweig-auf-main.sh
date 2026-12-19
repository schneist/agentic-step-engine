#!/usr/bin/env bash
# Den Sitzungszweig nach einem Merge auf origin/main setzen, ohne Commits zu verlieren (L#81).
#   tools/zweig-auf-main.sh [zweig]        (Vorgabe: der ausgecheckte Zweig)
# Holt origin, prüft, dass weder origin/<zweig> noch der lokale <zweig> Commits außerhalb von origin/main trägt, und
# setzt dann <zweig> auf origin/main (checkout -B) und pusht ihn mit -f. Sonst Abbruch mit der Liste der Commits, die
# verloren gingen. Anlass: Am 18.12. setzte `git checkout -B … origin/main` den Zweig zurück, während origin/<zweig>
# zwei noch nicht gemergte Commits trug. Ein unsauberer Arbeitsbaum bricht ebenfalls ab.
# Exit 0: gesetzt; 1: abgelehnt (Commits oder Änderungen genannt); 2: Aufruf oder git scheiterte.
set -uo pipefail
zweig=${1:-$(git rev-parse --abbrev-ref HEAD)} || exit 2
[ "$zweig" != "HEAD" ] && [ "$zweig" != "main" ] || { echo "zweig-auf-main: kein Sitzungszweig ($zweig)" >&2; exit 2; }
git fetch -q origin main "+refs/heads/$zweig:refs/remotes/origin/$zweig" 2> /dev/null || git fetch -q origin main || exit 2
if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
  echo "zweig-auf-main: Arbeitsbaum nicht sauber; erst committen" >&2; git status --short --untracked-files=no >&2; exit 1
fi
fehlt=""
if git rev-parse -q --verify "refs/remotes/origin/$zweig" > /dev/null; then
  fehlt=$(git log --format='%h %s' "origin/main..origin/$zweig")
fi
if git rev-parse -q --verify "refs/heads/$zweig" > /dev/null; then
  lokal=$(git log --format='%h %s' "origin/main..$zweig")
  [ -n "$lokal" ] && fehlt=$(printf '%s\n%s' "$fehlt" "$lokal" | sed '/^$/d' | sort -u)
fi
if [ -n "$fehlt" ]; then
  echo "zweig-auf-main: $zweig trägt Commits, die nicht auf origin/main sind; erst mergen:" >&2
  echo "$fehlt" >&2
  exit 1
fi
git checkout -q -B "$zweig" origin/main || exit 2
git push -q -f origin "$zweig" || exit 2
echo "zweig-auf-main: $zweig = origin/main ($(git rev-parse --short HEAD))"
