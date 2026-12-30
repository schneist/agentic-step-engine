#!/usr/bin/env bash
# PreToolUse-Hook für Write, Edit und NotebookEdit (.claude/settings.json, L#152): verweigert das Schreiben in einen Klon
# einmal, wenn dessen letztes `git fetch` länger als 30 Minuten her ist, mit dem Hinweis auf tools/zweig-stand.sh.
# Anlass: Am 29.12. bat die Sitzung eine andere um Einwände und schrieb dann eine Stunde weiter, ohne zu holen; die
# Antwort lag nach wenigen Minuten auf origin.
# Liest die Eingabe des Werkzeugs als JSON von stdin. Der Klon ist der, in dem die Datei liegt; eine Datei außerhalb
# eines Klons (Scratchpad) und ein Klon ohne Remote gehen durch. Das letzte Holen ist die Zeit von FETCH_HEAD (oder,
# wo noch nie geholt wurde, die des Klons selbst). Erinnert wird je Klon höchstens einmal in 30 Minuten: Die Zeit der
# Erinnerung steht in <git-dir>/ase-holen-erinnert; nach einem `git fetch` beginnt die Frist neu.
# ASE_HOLEN_MINUTEN setzt die Frist (Vorgabe 30). Exit 0: erlaubt; 2: einmal verweigert (der Grund geht auf stderr an das Modell).
set -uo pipefail
frist=$(( ${ASE_HOLEN_MINUTEN:-30} * 60 ))
pfad=$(python3 -c 'import json,sys; e=json.load(sys.stdin).get("tool_input") or {}; print(e.get("file_path") or e.get("notebook_path") or "")' 2>/dev/null) || exit 0
[ -n "$pfad" ] || exit 0
ordner=$(dirname "$pfad"); while [ ! -d "$ordner" ] && [ "$ordner" != / ]; do ordner=$(dirname "$ordner"); done
klon=$(git -C "$ordner" rev-parse --show-toplevel 2>/dev/null) || exit 0
[ -n "$(git -C "$klon" remote 2>/dev/null)" ] || exit 0
gitdir=$(git -C "$klon" rev-parse --path-format=absolute --git-dir 2>/dev/null) || exit 0
gemeinsam=$(git -C "$klon" rev-parse --path-format=absolute --git-common-dir 2>/dev/null) || exit 0
jetzt=$(date +%s); geholt=0
for f in "$gitdir/FETCH_HEAD" "$gemeinsam/FETCH_HEAD"; do
  [ -e "$f" ] && { z=$(stat -c %Y "$f") && [ "$z" -gt "$geholt" ] && geholt=$z; }
done
[ "$geholt" -gt 0 ] || geholt=$(stat -c %Y "$gemeinsam/HEAD" 2>/dev/null || echo 0)
[ $((jetzt - geholt)) -gt "$frist" ] || exit 0
merk="$gitdir/ase-holen-erinnert"
if [ -e "$merk" ]; then
  erinnert=$(stat -c %Y "$merk")
  # schon erinnert, und die Erinnerung ist jünger als die Frist (also auch jünger als das letzte Holen): durchlassen
  [ $((jetzt - erinnert)) -le "$frist" ] && exit 0
fi
: > "$merk" || exit 0
echo "holen-erinnern: das letzte git fetch in $klon ist $(( (jetzt - geholt) / 60 )) Minuten her (Frist $((frist / 60))). Erst holen und ansehen, was andere Sitzungen gepusht haben:" >&2
echo "  git -C $klon fetch origin && $(cd "$(dirname "$0")" && pwd)/zweig-stand.sh $klon" >&2
echo "Diese Erinnerung kommt je Klon einmal in $((frist / 60)) Minuten; der nächste Schreibversuch geht durch (L#152)." >&2
exit 2
