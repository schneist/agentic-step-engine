#!/usr/bin/env bash
# Probe für tools/artikel-a/entscheidungen-pruefen.sh: eine vollständige Datei besteht, jede Art von Mangel wird genannt.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
printf '# Plan\n\n## 4 Entscheidungen des Nutzers\n\nText.\n\n- **E1, die Reihenfolge:** A zuerst. Vorschlag: ja.\n- **E2, die Zellen** (3.2): Vorschlag: der dritte Weg.\n- **E3, wer zählt** (3.14): entschieden am 28.12., „Ja“.\n\n## 5 Artikel B\n\n- **E9, gehört nicht dazu:** x\n' > "$d/plan.md"
gut='E1: ja | folgt dem Vorschlag: ja
E2: Die zwei Zellen fallen ganz weg. | folgt dem Vorschlag: nein
E3: entschieden | folgt dem Vorschlag: ja'
printf '%s\n' "$gut" > "$d/gut.md"
out=$("$here/entscheidungen-pruefen.sh" "$d/gut.md" "$d/plan.md" 2>&1) || { echo "test gut: abgelehnt: $out"; exit 1; }
case "$out" in *"3 Entscheidungen, jede einmal, 0 Mängel"*) ;; *) echo "test gut: Meldung fehlt: $out"; exit 1;; esac
pruefe() { # <name> <inhalt> <erwarteter Text>
  printf '%s\n' "$2" > "$d/$1.md"; out=$("$here/entscheidungen-pruefen.sh" "$d/$1.md" "$d/plan.md" 2>&1); rc=$?
  [ "$rc" -eq 1 ] || { echo "test $1: Exit $rc statt 1: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: Meldung fehlt: $out"; exit 1;; esac
}
pruefe fehlt "$(printf '%s\n' "$gut" | grep -v '^E2')" 'E2 fehlt'
pruefe doppelt "$(printf '%s\nE1: ja | folgt dem Vorschlag: ja\n' "$gut")" 'E1 steht mehr als einmal da'
pruefe fremd "$(printf '%s\nE9: ja | folgt dem Vorschlag: ja\n' "$gut")" 'E9 steht nicht in Abschnitt 4'
pruefe form "$(printf '%s\n' "$gut" | sed 's/^E2: .*/E2: Die zwei Zellen fallen weg./')" 'Zeile ohne die Form'
pruefe prosa "$(printf 'Hier die Entscheidungen:\n%s\n' "$gut")" 'Zeile ohne die Form'
pruefe fest "$(printf '%s\n' "$gut" | sed 's/^E3: .*/E3: nein, anders | folgt dem Vorschlag: nein/')" 'E3 ist im Plan schon entschieden'
pruefe offen-entschieden "$(printf '%s\n' "$gut" | sed 's/^E1: .*/E1: entschieden | folgt dem Vorschlag: ja/')" 'E1 ist im Plan offen'
pruefe ja-als-nein "$(printf '%s\n' "$gut" | sed 's/^E1: .*/E1: Ja. | folgt dem Vorschlag: nein/')" 'E1: Die Antwort ist „ja“'
pruefe nein-als-ja "$(printf '%s\n' "$gut" | sed 's/^E2: .*/E2: Nein, sie bleiben. | folgt dem Vorschlag: ja/')" 'E2: Die Antwort enthält „nein“ oder „nicht“'
pruefe nicht-als-ja "$(printf '%s\n' "$gut" | sed 's/^E2: .*/E2: ja, aber nicht in Teil H | folgt dem Vorschlag: ja/')" 'E2: Die Antwort enthält „nein“ oder „nicht“'
printf '%s\n' "$gut" | sed 's/^E2: .*/E2: ja, aber nicht in Teil H | folgt dem Vorschlag: unklar/' > "$d/unklar.md"
"$here/entscheidungen-pruefen.sh" "$d/unklar.md" "$d/plan.md" > /dev/null || { echo "test unklar: abgelehnt"; exit 1; }
"$here/entscheidungen-pruefen.sh" "$d/gibt-es-nicht.md" "$d/plan.md" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test ohne-datei: nicht Exit 2"; exit 1; }
printf '# Plan ohne Abschnitt\n' > "$d/leer.md"; "$here/entscheidungen-pruefen.sh" "$d/gut.md" "$d/leer.md" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test ohne-abschnitt: nicht Exit 2"; exit 1; }
echo "entscheidungen-pruefen: 14 Proben grün"
