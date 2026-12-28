#!/usr/bin/env bash
# Probe der Tore von a6-acht mit Ersatzskripten: kein Modell, kein Netz, kein Geld.
#   knowledge/o71/plan-a-flows/tor-probe.sh
# Die Ersatzskripte schreiben nur ihren Namen in ein Protokoll. Geprüft wird, was danach im Protokoll steht:
#   a  ohne die Marke von a5-lesen läuft nichts
#   b  bei „nein“ auf die Frage nach der Probe startet der Lauf nicht
#   c  bei „ja“ läuft die Probe; bei „ja, aber nicht heute“ auf die Frage nach der Serie startet die Serie nicht
#   d  ein zweiter Start fragt nicht noch einmal nach der Probe; bei „Ja“ läuft die Serie bis zur Marke
#   e  ein dritter Start endet sofort und ruft nichts auf
# Exit 1 mit „tor-probe: …“, wenn ein Fall anders ausgeht.
set -u
hier="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$hier/../../.." && pwd)"; cd "$repo" || exit 1
export LC_ALL=C.UTF-8
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
w="$tmp/w"; f="$w/agents/firma"; mkdir -p "$f/stand"
printf '#!/usr/bin/env bash\necho "$(basename "$0") $*" >> "$(dirname "$0")/log.txt"\necho "$(basename "$0") $*: ok"\n' > "$f/bereit.sh"
chmod +x "$f/bereit.sh"
for s in probe-pruefen vollstaendig warten; do cp -p "$f/bereit.sh" "$f/$s.sh"; done
for s in betrag lauf; do
  printf 'import sys, pathlib\npathlib.Path(__file__).with_name("log.txt").open("a").write("%s.py " + sys.argv[1] + "\\n")\nprint("Ersatz:", sys.argv[1])\n' "$s" > "$f/$s.py"
done
bin/ase plan --flow "$hier/a6-acht.flow.json" --envelope "$hier/a6-acht.envelope.json" --config "$hier/config-netz.json" --workspace "$w" --out "$tmp/plan.json" > "$tmp/plan.aus" 2>&1 \
  || { cat "$tmp/plan.aus"; echo "tor-probe: ase plan besteht nicht"; exit 1; }
hash="$(grep -m1 '^hash' "$tmp/plan.aus" | awk '{print $2}')"
lauf() {  # Aufzeichnung, dann nichts oder --answer TEXT; immer mit --no-ask, damit die nächste Frage den Lauf beendet statt auf eine Eingabe zu warten
  local r="$1"; shift
  bin/ase run --plan "$tmp/plan.json" --envelope "$hier/a6-acht.envelope.json" --config "$hier/config-netz.json" --workspace "$w" --approve "$hash" --record "$tmp/$r.jsonl" --no-ask "$@" > "$tmp/$r.aus" 2>&1 < /dev/null
}
log() { [ -f "$f/log.txt" ] && tr '\n' ';' < "$f/log.txt"; }
soll() {  # Fall, erwarteter Exit, tatsächlicher Exit, erwartetes Protokoll
  if [ "$2" != "$3" ] || [ "$(log)" != "$4" ]; then
    echo "tor-probe: Fall $1: Exit $3 statt $2, oder das Protokoll ist anders"; echo "  erwartet: $4"; echo "  gefunden: $(log)"; exit 1
  fi
  echo "ok    Fall $1"
}
p="agents/firma/wege/acht"
lauf a; soll "a (ohne Marke läuft nichts)" 3 $? ""
echo gelesen > "$f/stand/a5-lesen"
lauf b; lauf b --answer "nein"; soll "b (nein: die Probe startet nicht)" 3 $? "bereit.sh ;betrag.py $p/probe;"
: > "$f/log.txt"
lauf c; lauf c --answer "ja"; soll "c1 (ja: die Probe läuft, dann die Frage nach der Serie)" 2 $? "bereit.sh ;betrag.py $p/probe;lauf.py $p/probe;probe-pruefen.sh $p/probe;betrag.py $p/serie;"
lauf c --answer "ja, aber nicht heute"; soll "c2 (ja, aber nicht heute: die Serie startet nicht)" 3 $? "bereit.sh ;betrag.py $p/probe;lauf.py $p/probe;probe-pruefen.sh $p/probe;betrag.py $p/serie;"
: > "$f/log.txt"
lauf d; soll "d1 (zweiter Start: keine zweite Probe)" 2 $? "bereit.sh ;betrag.py $p/serie;"
lauf d --answer "Ja"; soll "d2 (Ja: die Serie läuft bis zur Marke)" 0 $? "bereit.sh ;betrag.py $p/serie;lauf.py $p/serie;warten.sh $p/serie;vollstaendig.sh $p/serie;"
[ -f "$f/stand/a6-acht" ] || { echo "tor-probe: die Marke a6-acht fehlt nach der Serie"; exit 1; }
: > "$f/log.txt"
lauf e; soll "e (dritter Start: endet sofort)" 0 $? ""
echo "tor-probe: alle Fälle wie erwartet"
