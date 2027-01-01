#!/usr/bin/env bash
# Probe für tools/artikel-a/firma-abnahme/einwaende-offen.sh in einem erfundenen Klon: eine beantwortete Datei besteht, jeder offene
# Einwand und jede andere Form wird genannt. Kein Modell, kein Netz.   tools/artikel-a/einwaende-offen-test.sh
# Exit 0: alle Proben grün; 1: eine rot (die Zeile nennt sie); 2: nicht aufzubauen.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
export PYTHONDONTWRITEBYTECODE=1 GIT_CONFIG_GLOBAL=/dev/null GIT_AUTHOR_NAME=x GIT_AUTHOR_EMAIL=x@example.org GIT_COMMITTER_NAME=x GIT_COMMITTER_EMAIL=x@example.org
k="$d/klon"; mkdir -p "$k/agents/firma" "$k/agents/firma-abnahme" && cp "$here"/firma-abnahme/{einwaende-offen.sh,einwaende_offen.py,abnahme.py} "$k/agents/firma-abnahme/" || exit 2
cd "$k" && git init -q . && git add -A && git commit -qm eins && c=$(git rev-parse --short HEAD) || exit 2
fremd=$(git commit-tree -m fremd "$(git write-tree)") || exit 2   # ein Commit im Klon, aber nicht auf dem Weg zum HEAD
f=agents/firma/einwaende.md
probe() { # <name> <exit> <text> [<ordner>]: liest $f
  local name=$1 soll=$2 text=$3; shift 3; n=$((n + 1)); aus=$(agents/firma-abnahme/einwaende-offen.sh "$@" 2>&1); rc=$?
  [ $rc -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $aus"; exit 1; }
  case "$aus" in *"$text"*) ;; *) echo "test $name: Meldung fehlt ($text): $aus"; exit 1;; esac; }
probe ohne-datei 1 'einwaende.md fehlt oder ist leer'
printf 'keine Einwände\n' > $f; probe keine 0 'keine Einwände, 0 Mängel'
printf '# Einwände\n\n1. auswertung.py:146: „die andere Hälfte steht im Zusatzmaterial“\n   Sie fehlt.\n\n   Antwort (%s): steht jetzt da\n   und in den Tabellen.\n2. tabellen.py:44: „gekennzeichnet“\nAntwort (%s): abgelehnt, weil …\n' "$c" "$c" > "$d/gut"
cp "$d/gut" $f; probe gut 0 '2 Einwände, jeder beantwortet, 0 Mängel'; probe gut-ordner 0 '2 Einwände, jeder beantwortet' agents/firma
sed '/^Antwort/d' "$d/gut" > $f; probe offen 1 'Einwand 2 hat keine Antwort'
sed "s/^Antwort ($c): .*/Antwort ($c):/" "$d/gut" > $f; probe ohne-text 1 'Einwand 2: die Antwort hat keinen Text'
sed "s/^Antwort ($c)/Antwort (0123abc)/" "$d/gut" > $f; probe kein-commit 1 'Einwand 2: 0123abc ist kein Commit auf dem Weg zum HEAD'
sed "s/^Antwort ($c)/Antwort ($fremd)/" "$d/gut" > $f; probe fremder-commit 1 "Einwand 2: $fremd ist kein Commit auf dem Weg zum HEAD"
{ cat "$d/gut"; echo "Antwort ($fremd): neu"; } > $f; probe letzte-antwort 1 "Einwand 2: $fremd ist kein Commit"
sed 's/^Antwort (.*): /Antwort: /' "$d/gut" > $f; probe antwort-ohne-commit 1 'Zeile 9 ist weder Einwand noch Antwort: Antwort: abgelehnt'
sed 's/^2\. /- /' "$d/gut" > $f; probe andere-form 1 'Zeile 8 ist weder Einwand noch Antwort: - tabellen.py:44'
sed 's/^2\. /3. /' "$d/gut" > $f; probe nummern 1 'nicht fortlaufend ab 1 nummeriert: 1, 3'
{ cat "$d/gut"; echo 'keine Einwände'; } > $f; probe beides 1 '„keine Einwände“ steht neben 2 Einwänden'
printf '# Einwände\n' > $f; probe nichts 1 'weder ein Einwand noch „keine Einwände“'
cp "$d/gut" $f; git add $f; git commit -qm zwei || exit 2
{ cat "$d/gut"; printf '3. lauf.py:9: „…“\nAntwort (%s): behoben\n' "$c"; } > $f; probe ergaenzt 0 '3 Einwände, jeder beantwortet'
sed '8,$d' "$d/gut" > $f; probe geloescht 1 'committet, aber nicht mehr da oder an anderer Stelle: 2. tabellen.py:44'
probe geloescht-ordner 1 'committet, aber nicht mehr da oder an anderer Stelle' "$PWD/agents/firma"
sed 's/Sie fehlt/Sie steht da/' "$d/gut" > $f; probe geaendert 1 'committet, aber nicht mehr da oder an anderer Stelle: Sie fehlt.'
printf 'keine Einwände\n' > $f; git commit -qam drei; cp "$d/gut" $f; probe nach-keine 0 '2 Einwände, jeder beantwortet'
probe aufruf 2 'ist kein Ordner' nirgends
rm -rf .git; probe kein-klon 2 'ist kein git-Klon mit einem Commit'
echo "einwaende-offen: $n Proben grün"
