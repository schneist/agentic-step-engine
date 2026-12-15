#!/usr/bin/env bash
# PreToolUse-Hook für Write, Edit und NotebookEdit (.claude/settings.json, L#75): lehnt das Schreiben in einen Klon
# ab, solange ein Lauf aus tools/lauf.sh ihn benutzt. Liest die Eingabe des Werkzeugs als JSON von stdin.
# Exit 0: erlaubt; 2: abgelehnt (der Grund geht auf stderr an das Modell).
set -uo pipefail
pfad=$(python3 -c 'import json,sys; e=json.load(sys.stdin).get("tool_input") or {}; print(e.get("file_path") or e.get("notebook_path") or "")' 2>/dev/null) || exit 0
[ -n "$pfad" ] || exit 0
laeufe=$("$(cd "$(dirname "$0")" && pwd)/lauf-aktiv.sh" "$pfad") && exit 0
echo "lauf-sperre: $pfad liegt in einem Klon, den ein laufender Lauf benutzt: $laeufe" >&2
echo "Während des Laufs nur in den Scratchpad schreiben, danach übernehmen (L#75)." >&2
exit 2
