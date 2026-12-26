#!/usr/bin/env bash
# Stand des eigenen Zweigs gegen origin/main, je Repository (L#17), und was andere Sitzungen seit dem letzten Aufruf
# gepusht haben (L#115): vor jedem neuen Schritt, nicht erst beim Pull-Request.
#   tools/zweig-stand.sh <repo> [<repo> …]
# Holt alle Zweige von origin; druckt je Repository, wie viele Commits main voraus ist und welche dort geänderten Dateien
# auch der eigene Zweig geändert hat (dort droht ein Konflikt). Danach je anderem Zweig die Commits seit dem letzten
# Aufruf, höchstens 5 mit Zeit und die Zahl aller; Commits, die ein lokaler Zweig schon trägt, zählen nicht. Der Stand
# liegt in .git/zweig-stand.refs; ein Eintrag gilt nach dem Drucken als gesehen. Der erste Aufruf legt ihn nur an.
# Am Ende nennt es Hooks von ase, die im Projekt der Sitzung fehlen (L#141; tools/sitzung-hooks.sh --pruefe, ASE_PROJEKT nennt
# einen anderen Projektordner); auch das ändert den Exit nicht.
# Exit 0: nichts zurück. Exit 3: mindestens ein Repository liegt hinter main (neue Commits auf anderen Zweigen ändern den
# Exit nicht). Exit 1: git fetch gescheitert oder kein Repository. Exit 2: falscher Aufruf.
set -euo pipefail
[ $# -ge 1 ] || { echo "Aufruf: tools/zweig-stand.sh <repo> [<repo> …]" >&2; exit 2; }
zurueck=0
for repo in "$@"; do
  git -C "$repo" rev-parse --git-dir > /dev/null 2>&1 || { echo "zweig-stand: $repo ist kein Repository" >&2; exit 1; }
  git -C "$repo" fetch -q origin '+refs/heads/*:refs/remotes/origin/*' || { echo "zweig-stand: git fetch in $repo gescheitert, Stand unbekannt" >&2; exit 1; }
  hinter=$(git -C "$repo" rev-list --count HEAD..origin/main)
  vor=$(git -C "$repo" rev-list --count origin/main..HEAD)
  echo "$repo: $vor voraus, $hinter hinter origin/main"
  if [ "$hinter" -gt 0 ]; then
    zurueck=1
    git -C "$repo" log --oneline HEAD..origin/main | sed 's/^/  main: /'
    basis=$(git -C "$repo" merge-base HEAD origin/main)
    comm -12 <(git -C "$repo" diff --name-only "$basis" origin/main | sort) <(git -C "$repo" diff --name-only "$basis" HEAD | sort) | sed 's/^/  beide geändert: /'
  fi
  stand=$(git -C "$repo" rev-parse --path-format=absolute --git-common-dir)/zweig-stand.refs
  jetzt=$(git -C "$repo" for-each-ref --format='%(objectname) %(refname:lstrip=3)' refs/remotes/origin | grep -v ' HEAD$')
  if [ ! -f "$stand" ]; then
    echo "  andere Zweige: erster Stand angelegt ($(printf '%s\n' "$jetzt" | wc -l) Zweige), Neues ab dem nächsten Aufruf"
  else
    neu=0
    # was beim letzten Aufruf auf irgendeinem Zweig stand, ist gesehen
    ohne=(--not --branches HEAD origin/main)
    while read -r alt _; do git -C "$repo" cat-file -e "$alt" 2> /dev/null && ohne+=("$alt"); done < "$stand"
    while read -r sha zweig; do
      [ "$zweig" != main ] || continue
      alt=$(awk -v z="$zweig" '$2 == z { print $1 }' "$stand")
      [ "$alt" != "$sha" ] || continue
      zahl=$(git -C "$repo" rev-list --count "$sha" "${ohne[@]}")
      [ "$zahl" -gt 0 ] || continue
      neu=1
      echo "  neu auf $zweig: $zahl Commits seit $(date -u -r "$stand" '+%d.%m. %H:%M UTC')$([ -n "$alt" ] || echo ' (neuer Zweig)')"
      TZ=UTC git -C "$repo" log -n 5 --date=format-local:'%d.%m. %H:%M' --format='    %h %cd %s' "$sha" "${ohne[@]}"
    done <<< "$jetzt"
    [ "$neu" -eq 1 ] || echo "  andere Zweige: nichts Neues seit $(date -u -r "$stand" '+%d.%m. %H:%M UTC')"
  fi
  printf '%s\n' "$jetzt" > "$stand"
done
"$(cd "$(dirname "$0")" && pwd)/sitzung-hooks.sh" --pruefe ${ASE_PROJEKT:+"$ASE_PROJEKT"} || true
[ "$zurueck" -eq 0 ] || exit 3
