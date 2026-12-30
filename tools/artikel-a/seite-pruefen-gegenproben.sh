#!/usr/bin/env bash
# Gegenproben zu tools/artikel-a/seite-pruefen.sh (L#10, L#21): je Prüfung ein eingebauter Fehler; die Probe
# tools/artikel-a/seite-pruefen-test.sh muss mit dem genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück.
#   tools/artikel-a/seite-pruefen-gegenproben.sh
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht.
set -u
cd "$(cd "$(dirname "$0")/../.." && pwd)" || exit 2
D=tools/artikel-a/seite-pruefen.sh; T=tools/artikel-a/seite-pruefen-test.sh; rot=0; n=0; gut=0
g() { # <grund> <sed-ausdruck>
  aus=$(tools/gegenprobe.sh --grund "$1" "$D" "$2" "$T" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | $1 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
g 'test ohne-titel' 's/^if len(titel) != 1:/if False:/'
g 'test ohne-block' 's/^    if p.returncode != 0:/    if False:/'
g 'test ohne-kennung' 's/^    if not any(k in kennungen for k in KENNUNG.findall(z)):/    if False:/'
g 'test nur-vorhersage' 's/^    if not any(k in kennungen for k in KENNUNG.findall(z)):/    if not any(k in kennungen | vorhersagen for k in KENNUNG.findall(z)):/'
g 'test fremde-kennung' 's/^if fremd:/if False:/'
g 'test fremde-vorhersage' 's/ and k not in vorhersagen})/ and not k.startswith("P")})/'
g 'test fremd-im-text' 's/for k in KENNUNG.findall(text) if/for k in KENNUNG.findall("\\n".join(aussagen)) if/'
g 'test zu-wenig' 's/^if aussagen and len(aussagen) < len(ausgaenge):/if False:/'
g 'test fremde-zahl' 's/^if p.returncode == 1:/if False:/'
g 'test nummer-keine-zahl' 's/str(tools \/ "zahlenprobe.py"), str(ohne), /str(tools \/ "zahlenprobe.py"), str(seite), /'
g 'test zahl-nach-nummer' 's/re.sub(r"^\\d+\\. ", "", z) if AUSSAGE.match(z)/re.sub(r"^\\d+\\. \\d*", "", z) if AUSSAGE.match(z)/'
g 'test rat-form' 's/je nach Art: Rat „Bringt: <mit Zahl>\./je nach Art: Rat „Bringt: ….\./'
g 'test keine-aussage' 's/^    maengel.append("keine Aussage gefunden")/    pass/'
g 'die Form einer Aussage fehlt in der Ausgabe' 's/^if maengel:$/if False:/'
g 'test ohne-seite' 's/^    print(f"seite-pruefen: {seite}, {fassung} oder Abschnitt 3.7 von {auszug} nicht lesbar ({type(e).__name__})", file=sys.stderr); sys.exit(2)/    sys.exit(1)/'
echo "seite-pruefen-gegenproben: $gut von $n rot mit dem genannten Grund, alle zurückgenommen"
exit $rot
