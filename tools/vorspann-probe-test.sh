#!/usr/bin/env bash
# Probe für tools/vorspann-probe.py (L#125) an kleinen Ergebnissen.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
leg() { mkdir -p "$d/$1/teil/$2/fall/run-1"; printf '{"usage": {"input_tokens": 2, "cache_creation_input_tokens": %s, "cache_read_input_tokens": %s}}\n' "$3" "${4:-0}" > "$d/$1/teil/$2/fall/run-1/result.json"; }
probe() { # <Name> <Exit> <erwartet> [Argumente …]
  local name=$1 soll=$2 will=$3 out rc; shift 3; out=$("$here/vorspann-probe.py" "$@" "$d/p" "$d/v" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
mkdir -p "$d/p" "$d/v"; probe leer 2 'keine result.json'
leg v haiku 5000; leg v opus 4000; leg p haiku 1400 640; leg p opus 1440
A='haiku=3600,opus=2600'
probe mehr 1 '1 von 2 Aufrufen mit anderem Vorspann' --abzug "$A"
probe gelesen 1 'teil/haiku/fall/run-1/result.json: 2042 Tokens, erwartet 1402 (+640)' --abzug "$A"
leg p haiku 1440; probe gleich 0 '0 von 2' --abzug "$A"
leg p haiku 1000; probe weniger 1 '(-400)' --abzug "$A"
leg p haiku 1500; probe grenze 1 '(+100)' --abzug "$A"
leg p haiku 1499; probe unter-der-grenze 0 '+99' --abzug "$A"
probe engere-grenze 1 '1 von 2' --grenze 50 --abzug "$A"
probe ohne-abzug 1 '2 von 2'
probe modell-fehlt 2 'kein Abzug' --abzug haiku=3600
leg p sonnet 1400; probe kein-gegenstueck 2 'kein Gegenstück' --abzug "$A,sonnet=1"
leg v sonnet 0; printf '{"usage": {}}' > "$d/v/teil/sonnet/fall/run-1/result.json"; probe ohne-tokens 2 'nicht lesbar' --abzug "$A,sonnet=1"
echo "vorspann-probe-test: $n Fälle grün"
