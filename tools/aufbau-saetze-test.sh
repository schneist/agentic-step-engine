#!/usr/bin/env bash
# Probe für tools/aufbau-saetze.py (L#146) an einem kleinen Text und an den Fassungen vor und nach Versuch 76 (aus git).
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
probe() { # <Name> <Exit> <erwartet> [Argumente …]
  local name=$1 soll=$2 will=$3 out rc; shift 3; out=$("$here/aufbau-saetze.py" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
zusatz() { printf '# Z\n\n**Table S4.** The series.\n\n| series | models | calls |\n|---|---|---|\n| Room (S1) | the eight | 5 |\n%b| **sum** | | 5 |\n\nThe eight had three runs in every trial. haiku was asked on one day. %b\n' "$1" "$2"; }
zusatz "" "" > "$d/alt.md"; zusatz "| Wordings | the eight | 7 |\n" "Every trial ran in the cloud." > "$d/neu.md"; zusatz "" "" | sed 's/Room (S1)/Room (Table 9)/; s/| 5 |/| 6 |/' > "$d/verweis.md"
printf '# E\n\nThe price of trust is not measured. Arm T has room.\n' > "$d/e.md"; echo > "$d/b.md"
probe keine 0 "0 neue Reihen" "$d/alt.md" "$d/verweis.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
probe neu 1 "1 neue Reihen in Tabelle S4, 2 alte Sätze über deren Aufbau, 2 ohne Antwort" "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
probe satz 1 "The eight had three runs in every trial." "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
k=$("$here/aufbau-saetze.py" "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md" | grep -o 'K-[0-9a-f]*' | tr '\n' ' ')
echo "- neue Reihe „Room“: $k gilt weiter: ja." > "$d/b.md"; probe andere-reihe 1 "2 ohne Antwort" "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
echo "- neue Reihe „Wordings“: $k geprüft." > "$d/b.md"; probe ohne-wort 1 "2 ohne Antwort" "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
echo "- neue Reihe „Wordings“: $k gilt weiter: zwei Läufe hat dort keiner." > "$d/b.md"; probe ja 0 "0 ohne Antwort" "$d/alt.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
probe tabelle 2 "Tabelle S4 nicht gefunden" "$d/e.md" "$d/neu.md" "$d/e.md" "$d/e.md" --bericht "$d/b.md"
probe aufruf 2 "tools/aufbau-saetze.py" "$d/alt.md"
g() { git -C "$here/.." show "6c593e8:knowledge/o71/$1" > "$d/$2" 2> /dev/null; }
if g zusatz-paper1.md za.md && g entwurf-paper1.md ea.md; then
  sed '0,/^| Room to reason | the eight/s//| Three wordings of the question, large rounds | the eight | 28560 | 9.50 |\n&/' "$d/za.md" > "$d/zn.md"
  probe echt-laeufe 1 "The eight had three runs in every trial but the last arm" "$d/za.md" "$d/zn.md" "$d/ea.md" "$d/ea.md" --bericht "$d/b.md"
  probe echt-tage 1 "the trial of Section 6.3 were asked within one day each" "$d/za.md" "$d/zn.md" "$d/ea.md" "$d/ea.md" --bericht "$d/b.md"
else echo "aufbau-saetze: Fassung 6c593e8 nicht in diesem Klon, 2 Proben ausgelassen"; fi
echo "aufbau-saetze: $n Proben grün"
