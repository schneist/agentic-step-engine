#!/usr/bin/env bash
# Gegenproben zu einwaende_offen.py (L#10, L#21): je Prüfung ein eingebauter Fehler; tools/artikel-a/einwaende-offen-test.sh muss mit dem
# genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück.   tools/artikel-a/einwaende-offen-gegenproben.sh
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht.
set -u
cd "$(cd "$(dirname "$0")/../.." && pwd)" || exit 2
D=tools/artikel-a/firma-abnahme/einwaende_offen.py; T=tools/artikel-a/einwaende-offen-test.sh; rot=0; n=0; gut=0
g() { # <grund> <sed-ausdruck>
  aus=$(tools/gegenprobe.sh --grund "$1" "$D" "$2" "$T" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | $1 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
g 'test ohne-datei:' 's/^    if not datei.is_file() or .*/    if False:/'
g 'test offen:' 's/^        if not antworten:/        if False:/;s/^        elif not antworten\[-1\]\[1\]:/        elif antworten and not antworten[-1][1]:/;s/^        elif git("merge-base"/        elif antworten and git("merge-base"/'
g 'test ohne-text:' 's/^        elif not antworten\[-1\]\[1\]:/        elif False:/'
g 'test kein-commit:' 's/^        elif git("merge-base".*/        elif False:/'
g 'test fremder-commit:' 's/git("merge-base", "--is-ancestor", antworten\[-1\]\[0\], "HEAD")/git("cat-file", "-e", antworten[-1][0])/'
g 'test letzte-antwort:' 's/antworten\[-1\]/antworten[0]/g'
g 'test antwort-ohne-commit:' 's/ and not text.startswith("Antwort"))/)/;s/zeile\[0\] in " \\t"/True/'
g 'test andere-form:' 's/^        if not text or zeile.startswith("#"):/        if not text or zeile[0] in "#-":/'
g 'test nummern:' 's/^    if \[n for n, _ in einwaende\] != .*/    if False:/'
g 'test beides:' 's/^    if keine and einwaende:/    if False:/'
g 'test nichts:' 's/^    if not keine and not einwaende:/    if False:/'
g 'test geloescht:' 's/ and alt not in rest:/ and False:/'
g 'test geloescht-ordner:' 's/os.path.relpath(datei)/datei/'
g 'test nach-keine:' 's/^        if alt.strip() not in ("", KEINE)/        if alt.strip() not in ("",)/'
g 'test kein-klon:' 's/^    if git("rev-parse".*/    if False:/'
echo "einwaende-offen-gegenproben: $gut von $n rot mit ihrem Grund"; exit $rot
