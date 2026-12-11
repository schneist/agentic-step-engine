#!/usr/bin/env bash
# Probe für tools/anhang-einsetzen.py (L#55): ersetzt nur den erzeugten Teil und verweigert eine Datei ohne Aufbau.
set -u
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
printf -- '---\ntitle: x\n---\n\n# Anhang\n\nErzeugt mit auction abc1234.\n\n---\n\n## Appendix C: alt\n\nalter Text\n\n---\n\n## Prüfvermerk\n\n- geprüft\n' > "$t/a.md"
printf -- '## Appendix C: neu\n\nneuer Text\n' > "$t/n.md"
"$here/anhang-einsetzen.py" "$t/a.md" "$t/n.md" --stand abc1234 def5678 > /dev/null || { echo "test: Exit ungleich 0"; exit 1; }
grep -q "^title: x" "$t/a.md" && grep -q "auction def5678" "$t/a.md" || { echo "test: Kopf fehlt oder Stand nicht ersetzt"; exit 1; }
grep -q "neuer Text" "$t/a.md" && ! grep -q "alter Text" "$t/a.md" || { echo "test: erzeugter Teil nicht ersetzt"; exit 1; }
grep -q "^- geprüft" "$t/a.md" || { echo "test: Prüfvermerk fehlt"; exit 1; }
cp "$t/n.md" "$t/kahl.md"; "$here/anhang-einsetzen.py" "$t/kahl.md" "$t/n.md" > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: eine Datei ohne Kopf und Prüfvermerk muss Exit 1 geben"; exit 1; }
cmp -s "$t/kahl.md" "$t/n.md" || { echo "test: bei Exit 1 darf nichts geschrieben sein"; exit 1; }
"$here/anhang-einsetzen.py" "$t/a.md" "$t/n.md" --stand gibtsnicht neu > /dev/null 2>&1; [ $? -eq 1 ] || { echo "test: ein Stand, der nicht im Kopf steht, muss Exit 1 geben"; exit 1; }
echo "anhang-einsetzen: 5 Proben grün"
