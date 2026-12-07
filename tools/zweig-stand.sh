#!/usr/bin/env bash
# Stand des eigenen Zweigs gegen origin/main, je Repository (L#17): vor jedem neuen Schritt, nicht erst beim Pull-Request.
#   tools/zweig-stand.sh <repo> [<repo> …]
# Holt origin/main; druckt je Repository, wie viele Commits main voraus ist und welche dort geänderten Dateien
# auch der eigene Zweig geändert hat (dort droht ein Konflikt). Exit 0: nichts zurück. Exit 3: mindestens ein
# Repository liegt hinter main. Exit 1: git fetch gescheitert oder kein Repository. Exit 2: falscher Aufruf.
set -euo pipefail
[ $# -ge 1 ] || { echo "Aufruf: tools/zweig-stand.sh <repo> [<repo> …]" >&2; exit 2; }
zurueck=0
for repo in "$@"; do
  git -C "$repo" rev-parse --git-dir > /dev/null 2>&1 || { echo "zweig-stand: $repo ist kein Repository" >&2; exit 1; }
  git -C "$repo" fetch -q origin main || { echo "zweig-stand: git fetch in $repo gescheitert, Stand unbekannt" >&2; exit 1; }
  hinter=$(git -C "$repo" rev-list --count HEAD..origin/main)
  vor=$(git -C "$repo" rev-list --count origin/main..HEAD)
  echo "$repo: $vor voraus, $hinter hinter origin/main"
  if [ "$hinter" -gt 0 ]; then
    zurueck=1
    git -C "$repo" log --oneline HEAD..origin/main | sed 's/^/  main: /'
    basis=$(git -C "$repo" merge-base HEAD origin/main)
    comm -12 <(git -C "$repo" diff --name-only "$basis" origin/main | sort) <(git -C "$repo" diff --name-only "$basis" HEAD | sort) | sed 's/^/  beide geändert: /'
  fi
done
[ "$zurueck" -eq 0 ] || exit 3
