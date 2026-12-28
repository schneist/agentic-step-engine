#!/usr/bin/env bash
# Probe für tools/freie-nummern.sh (L#15, L#144): zwei kleine Repositorys mit je zwei Zweigen auf „origin“, ohne Netz.
set -eu
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d); trap 'rm -rf "$d"' EXIT; cd "$d"
export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
for r in ase auction; do git init -q -b main "$r-o"; git -C "$r-o" commit -q --allow-empty -m x; done
printf -- '- D#1 x\n- L#7 x\n- O#2 x\n- M#1 x\n' > ase-o/findings.md; printf -- '- A3. x\n- R2. x\n- U4. x\n' > ase-o/v.md
git -C ase-o add . && git -C ase-o commit -qm a; git -C ase-o checkout -qb andere; printf -- '- A9. x\n- L#8 x\n' > ase-o/w.md; printf -- '- L#8 x\n' >> ase-o/findings.md; git -C ase-o add . && git -C ase-o commit -qm b; git -C ase-o checkout -q main
printf -- '- A5. x\n' > auction-o/README.md; git -C auction-o add . && git -C auction-o commit -qm a; git -C auction-o checkout -qb boerse; printf -- '- A12. x\n' > auction-o/README.md; git -C auction-o add . && git -C auction-o commit -qm b; git -C auction-o checkout -q main
git clone -q ase-o ase; git clone -q auction-o auction
out=$("$here/freie-nummern.sh" ase auction)
for z in "L#: höchste 8 (origin/andere), nächste frei 9" "D#: höchste 1" "A: höchste 12 (auction, origin/boerse), nächste frei 13" "R: höchste 2" "nächste frei 3" "U: höchste 4 (ase, origin/main), nächste frei 5"; do
  grep -qF "$z" <<< "$out" || { echo "test zaehlen: erwartet „$z“: $out"; exit 1; }; done
printf -- '- A20. x\n' > auction/neu.md; git -C auction add neu.md
out=$("$here/freie-nummern.sh" ase auction); grep -qF "A: höchste 20 (auction, Arbeitsverzeichnis), nächste frei 21" <<< "$out" || { echo "test arbeitsverzeichnis: $out"; exit 1; }
out=$("$here/freie-nummern.sh" ase); grep -qF "A, R, U: nicht gezählt" <<< "$out" || { echo "test ohne-auction: $out"; exit 1; }
echo "freie-nummern: 8 Proben grün"
