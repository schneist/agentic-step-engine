#!/usr/bin/env bash
# Probe für tools/ersatzmodell.py (L#105) an einem kleinen Flow mit einem Agentenschritt, durch bin/ase. Ohne Kosten.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
H='"allowedOps":["ReadFile","WriteFile","Hole"],"pathPrefix":".","maxSteps":8,"maxDepth":1,"shellAllowlist":[]'
printf '{%s}\n' "$H" > "$d/huelle.json"; echo '{"nestingLimit": 2, "limits": {"maxModelCalls": 4}}' > "$d/konfig.json"
cat > "$d/flow.json" <<J
{"description":"Probe","params":{},"envelope":{$H},"term":{"type":"Seq","origin":"Human","steps":[
 {"type":"Hole","origin":"Human","goal":"Schreibe antwort/a.txt.","envelope":{"allowedOps":["WriteFile"],"pathPrefix":"antwort/","maxSteps":2,"maxDepth":0,"shellAllowlist":[]}},
 {"type":"If","origin":"Human","pred":{"type":"FileExists","path":"antwort/a.txt"},"thenT":{"type":"Done","summary":"da","origin":"Human"},"elseT":{"type":"Abort","reason":"keine Antwort","origin":"Human"}}]}}
J
gut='{"type":"Seq","steps":[{"type":"WriteFile","path":"antwort/a.txt","content":"x"},{"type":"Done","summary":"ok"}]}'
probe() { # <Name> <Exit> <Ordner da: ja|nein> <Antworten> <erwarteter Text>
  local ws="$d/ws$n" out rc; n=$((n+1)); mkdir -p "$ws"; [ "$3" = ja ] && mkdir "$ws/antwort"
  printf '%s\n' "$4" > "$d/a.json"
  out=$("$here/ersatzmodell.py" "$d/a.json" "$d/flow.json" "$d/huelle.json" "$d/konfig.json" "$ws" 2>&1); rc=$?
  [ -z "$(ls -A "$ws/antwort" 2> /dev/null)" ] || { echo "test $1: schrieb in den Workspace statt in die Kopie"; exit 1; }
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$5"*) ;; *) echo "test $1: erwartet „$5“: $out"; exit 1;; esac
}
probe gut 0 ja "[$gut]" '1 Aufrufe, 1 Antworten'
probe fliesstext 0 ja "[\"Ich schreibe die Datei.\", $gut]" 'Kein gültiges JSON'
probe ordner-fehlt 3 nein "[$gut]" 'Das Verzeichnis für'
probe antwort-uebrig 5 ja "[$gut, $gut]" '1 Aufrufe, 2 Antworten'
# Ein Flow, der den Nutzer fragt: ohne Antwort des Nutzers endet der Lauf an der Frage (Exit 2); mit „ja“ läuft er durch, mit „nein“ bricht er ab
HF='"allowedOps":["ReadFile","WriteFile","Hole","Ask"],"pathPrefix":".","maxSteps":8,"maxDepth":1,"shellAllowlist":[]'
printf '{%s}\n' "$HF" > "$d/huelle-frage.json"
cat > "$d/flow-frage.json" <<J
{"description":"Probe mit Frage","params":{},"envelope":{$HF},"term":{"type":"Seq","origin":"Human","steps":[
 {"type":"Hole","origin":"Human","goal":"Schreibe antwort/a.txt.","envelope":{"allowedOps":["WriteFile"],"pathPrefix":"antwort/","maxSteps":2,"maxDepth":0,"shellAllowlist":[]}},
 {"type":"Ask","origin":"Human","question":"Weiter? Antwort: ja oder nein."},
 {"type":"If","origin":"Human","pred":{"type":"LastOutputContains","text":"ja"},"thenT":{"type":"Done","summary":"bestätigt","origin":"Human"},"elseT":{"type":"Abort","reason":"nicht bestätigt","origin":"Human"}}]}}
J
frage() { # <Name> <Exit> <Antworten> <erwarteter Text>
  local ws="$d/ws$n" out rc; n=$((n+1)); mkdir -p "$ws/antwort"
  printf '%s\n' "$3" > "$d/a.json"
  out=$("$here/ersatzmodell.py" "$d/a.json" "$d/flow-frage.json" "$d/huelle-frage.json" "$d/konfig.json" "$ws" 2>&1); rc=$?
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$4"*) ;; *) echo "test $1: erwartet „$4“: $out"; exit 1;; esac
}
frage frage-ohne-antwort 2 "[$gut]" '1 Aufrufe, 1 Antworten vorgegeben, ase run Exit 2'
frage frage-ja 0 "{\"modell\": [$gut], \"nutzer\": [\"ja\"]}" '1 von 1 Antworten des Nutzers gegeben, ase run Exit 0'
frage frage-nein 3 "{\"modell\": [$gut], \"nutzer\": [\"nein\"]}" 'nicht bestätigt'
frage frage-form 2 "{\"modell\": [$gut], \"nutzer\": [1]}" 'antworten.json ist eine Liste'
frage frage-antwort-uebrig 5 "{\"modell\": [$gut], \"nutzer\": [\"ja\", \"ja\"]}" '1 von 2 Antworten des Nutzers gegeben'
"$here/ersatzmodell.py" "$d/a.json" "$d/flow.json" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: zu wenige Argumente müssen Exit 2 geben"; exit 1; }
"$here/ersatzmodell.py" "$d/a.json" "$d/huelle.json" "$d/huelle.json" "$d/konfig.json" "$d/ws0" > /dev/null 2>&1; [ $? -eq 6 ] || { echo "test: ohne Plan muss Exit 6 kommen"; exit 1; }
# --mit-git nimmt die Geschichte mit in die Kopie, ohne den Schalter fehlt sie; ein Ersatz für ase sagt, was in der Kopie liegt
printf '#!/bin/sh\n[ "$1" = plan ] && echo "hash %064d" && exit 0\n[ -d .git ] && echo git-da || echo git-fehlt\n' 0 > "$d/ase"; chmod +x "$d/ase"; mkdir -p "$d/wsgit/.git"; echo '[]' > "$d/a.json"
for fall in "git-da --mit-git" "git-fehlt"; do set -- $fall; soll=$1; shift; n=$((n+1))
  out=$(ASE="$d/ase" "$here/ersatzmodell.py" "$@" "$d/a.json" "$d/flow.json" "$d/huelle.json" "$d/konfig.json" "$d/wsgit" 2>&1)
  case "$out" in *"$soll"*) ;; *) echo "test mit-git: erwartet $soll: $out"; exit 1;; esac; done
echo "ersatzmodell: $((n+2)) Proben grün"
