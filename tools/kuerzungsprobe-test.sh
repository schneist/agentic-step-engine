#!/usr/bin/env bash
# Probe für tools/kuerzungsprobe.py (L#110, L#112, L#117) an einem kleinen Text und an der Kürzung von 6.2 vom 22.12. (aus git).
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
probe() { # <Name> <Exit> <erwartet> [Argumente …]
  local name=$1 soll=$2 will=$3 out rc; shift 3; out=$("$here/kuerzungsprobe.py" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
cat > "$d/alt.md" <<'E'
# T
## 1 Eins
Room to reason lowers the count of the small model. The interval of the larger model includes zero, so its fall is not shown.
The local series reaches 64.91 % and the remote one 67.78 %. Prices are posted.
## 2 Zwei
The guarantee does not cover coalitions of buyers.
E
printf '# T\n## 1 Eins\nRoom to reason lowers the count of the small model. Prices are posted.\n' > "$d/kurz.md"
printf '# Z\nThe interval of the larger model includes zero, so its fall is not shown.\n' > "$d/zusatz.md"
printf '# T\n## 1 Eins\nOnly the small model falls. Prices are posted.\n' > "$d/neu.md"
probe verloren 1 "2 Einschränkungen der alten Fassung" "$d/alt.md" "$d/kurz.md"
probe abschnitt 1 "1 Einschränkungen der alten Fassung" "$d/alt.md" "$d/kurz.md" --abschnitt "1 Eins"
probe zusatz 1 "steht in zusatz.md): The interval" "$d/alt.md" "$d/kurz.md" "$d/zusatz.md" --abschnitt "1 Eins"
probe alle 1 "The local series reaches 64.91 %" "$d/alt.md" "$d/kurz.md" --alle --abschnitt "1 Eins"
probe gleich 0 "0 Einschränkungen" "$d/alt.md" "$d/alt.md"
probe only 1 "(only): Only the small model falls." --neu "$d/alt.md" "$d/neu.md"
probe titel 2 "nicht genau einmal" "$d/alt.md" "$d/kurz.md" --abschnitt "9 Neun"
probe aufruf 2 "tools/kuerzungsprobe.py" "$d/alt.md"
k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/neu.md" | grep -o 'K-[0-9a-f]*'); echo "- $k: counted by x.py, both arms." > "$d/bericht.md"
probe bericht 0 "1 neue Sätze" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/bericht.md"
probe bericht-fremd 1 "1 ohne Antwort" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/kurz.md"
probe ganz-alt 1 "1 Sätze mit only" --ganz "$d/neu.md"
probe ganz-zwei-berichte 0 "0 ohne Antwort" --ganz "$d/neu.md" --bericht "$d/kurz.md" --bericht "$d/bericht.md"
probe ganz-aufruf 2 "tools/kuerzungsprobe.py" --ganz "$d/neu.md" "$d/alt.md"
g() { git -C "$here/.." show "$1:knowledge/o71/$2" > "$d/$3" 2> /dev/null; }
if g 7d2dbe7^ entwurf-paper1.md a.md && g 7d2dbe7 entwurf-paper1.md b.md && g 7d2dbe7 zusatz-paper1.md c.md; then
  probe echt-ausgabe 1 "median 485 to 6717 output tokens" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-beide 1 "lower than with room to reason alone for seven" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-denkt 1 "gpt-oss-120b reasons and still departs" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-ueberschuss 1 "64.91 % of the optimum locally" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2" --alle
  probe echt-vorhersage 1 "held, downward" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2" --alle
  probe echt-only 1 "opus only without its tool's text" --neu "$d/a.md" "$d/b.md"
else echo "kuerzungsprobe: Fassungen vom 22.12. nicht in diesem Klon, 6 Proben ausgelassen"; fi
echo "kuerzungsprobe: $n Proben grün"
