#!/usr/bin/env bash
# Probe für die zwei Tore vor dem PDF in tools/entwurf-pdf.sh (L#116, L#117), in kleinen Repositories, ohne pandoc und Browser:
# Ist kein Tor zu, endet der Aufruf hier an der fehlenden Überschrift „## Title“, die erst danach geprüft wird.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
export GIT_CONFIG_GLOBAL="$d/git"; git config --global user.email probe@example.invalid; git config --global user.name probe
git init -q --bare -b main "$d/origin"; git clone -q "$d/origin" "$d/a" 2> /dev/null; mkdir "$d/a/o71"; cd "$d/a" || exit 2
printf '## Abstract\nPrices are posted.\n' > o71/e.md; echo x > andere.txt; git add -A; git commit -qm erster; git push -q origin HEAD:main
git clone -q "$d/origin" "$d/b"
probe() { # <Name> <Exit> <erwarteter Text> [ASE_GESEHEN]
  local out rc; out=$(ASE_GESEHEN=${4:-} "$here/entwurf-pdf.sh" "$d/a/o71/e.md" "$d/x.pdf" "ungelesen" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: erwartet „$3“: $out"; exit 1;; esac
}
fremd() { (cd "$d/b" && echo "$2" >> "$1" && git add -A && git commit -qm "$2" && git push -q origin HEAD:review && git rev-parse HEAD); }
probe frei 1 "kein Abschnitt '## Title'"
fremd andere.txt "nicht am Entwurf" > /dev/null; probe anderer-ordner 1 "kein Abschnitt '## Title'"
c=$(fremd o71/hinweis.md "Satz in 6.4 ist falsch"); probe hinweis 1 "Satz in 6.4 ist falsch"
probe kein-commit 2 "nennt keinen Commit" gibtsnicht
probe gesehen 1 "kein Abschnitt '## Title'" "$c"; probe bleibt-gesehen 1 "kein Abschnitt '## Title'"
fremd o71/hinweis.md "noch ein Hinweis" > /dev/null; probe neuer-hinweis 1 "noch ein Hinweis"
git -C "$d/a" fetch -q; git -C "$d/a" merge -q --no-edit origin/review; probe eingemischt 1 "kein Abschnitt '## Title'"
printf '## Abstract\nThe five never ran without reasoning.\n' > o71/e.md; git commit -qam never
probe satz 1 "The five never ran without reasoning."
echo "- $("$here/kuerzungsprobe.py" --ganz o71/e.md | grep -o 'K-[0-9a-f]*'): gezählt. Umfang: ein Satz." > o71/allaussagen-e.md; git add -A; git commit -qm antwort
probe satz-beantwortet 1 "kein Abschnitt '## Title'"
# L#139: eine Zahl des Anfangs fehlt in den Ergebnissen
printf '## Abstract\nEight reach 20.7 to 68.9 %% [arXiv 2507.09083].\n\n## 1 Introduction\nA case.\n\n## 2 Work\nIt is 68.9.\n\n## 6 Results\nThe lowest is 20.7 %%.\n' > o71/e.md; git commit -qam zahlen
probe anfang 1 "1 nicht in den Ergebnissen: 68.9"
sed -i 's/lowest is/range is 68.9 to/' o71/e.md; git commit -qam zahlen2; probe anfang-da 1 "kein Abschnitt '## Title'"
echo "entwurf-pdf: $n Proben grün"
