#!/usr/bin/env bash
# Alle Prüfungen des Artikels „The Price of Asking“ in einem Befehl, zugleich (L#140: PR 246 ging ohne zwei geplante Prüfungen
# nach main, weil die Liste nur im Gedächtnis der Sitzung stand).
#   tools/entwurf-pruefen.sh <auction-klon> <alter commit>
# <alter commit>: die Fassung, gegen die gekürzt oder geändert wurde (meist origin/main). Gelesen wird knowledge/o71/ im Arbeitsstand.
# ASE_ROH=<ordner>   fragen/ und serie/ aus v62.tgz (Zweig rohdaten von auction); fehlt er, packt das Skript sie selbst aus.
# ASE_QUELLEN=<datei> Ausgaben von Skripten, die hier nicht laufen, aneinandergehängt, als Quelle für die Zahlen: gegenproben.py zeitkosten
#                    (braucht v61.tgz). eingabe_zaehlen.py läuft hier selbst und braucht origin/rohdaten im Klon von auction.
# ASE_ERLAUBT=Z,Z    im neuen Text gerechnete Zahlen, für tools/zahlenprobe.py; die Rechnung steht im Bericht.
# Druckt je Prüfung „ok“ oder „ROT“ mit dem Ende ihrer Ausgabe. Sind alle ok, merkt es sich den Stand der geprüften Dateien
# (.git/entwurf-pruefen.gruen); tools/entwurf-pdf.sh macht ohne diesen Stand kein PDF dieses Entwurfs. --stand druckt ihn nur.
# Nicht dabei: Anhang B gegen die Fragen der Serien (knowledge/o71/anhang-b-paper1.py, nur nach Änderungen an den Fragen), die Tests
# von auction (tools/auction-commit.sh) und das Lesen durch einen Leser.
# Exit 0: alle ok. 1: mindestens eine rot. 2: falscher Aufruf.
set -uo pipefail
ase=$(cd "$(dirname "$0")/.." && pwd); k=$ase/knowledge/o71
stand() { cat "$k"/{entwurf,zusatz,anhang-a,anhang-b,anhang-c}-paper1.md "$k"/allaussagen-paper1.md "$k"/gegenpruefung-jaamas*.md | sha256sum | cut -d' ' -f1; }
[ "${1:-}" != --stand ] || { stand; exit 0; }
[ $# -eq 2 ] && [ -f "$1/agents/saetze_artikel.py" ] && git -C "$ase" rev-parse -q --verify "$2^{commit}" > /dev/null || { sed -n '2,15p' "$0" >&2; exit 2; }
auction=$(cd "$1" && pwd); alt=$2; d=$(mktemp -d) || exit 1; trap 'rm -rf "$d"' EXIT
vorher=$(stand)
for f in entwurf zusatz allaussagen; do git -C "$ase" show "$alt:knowledge/o71/$f-paper1.md" > "$d/$f.md" || exit 1; done
e=$k/entwurf-paper1.md; z=$k/zusatz-paper1.md; t=$ase/tools
berichte=(); for b in "$k"/gegenpruefung-jaamas*.md; do berichte+=(--bericht "$b"); done
neu() { git diff --no-index --word-diff=porcelain "$1" "$2" | grep '^+' | grep -v '^+++' | cut -c2-; }
neu "$d/entwurf.md" "$e" > "$d/neu.md"; neu "$d/zusatz.md" "$z" >> "$d/neu.md"
roh() {
  [ -n "${ASE_ROH:-}" ] || { mkdir "$d/roh" && git -C "$auction" show origin/rohdaten:agents/rohdaten/v62.tgz | tar -xz -C "$d/roh" fragen serie || return 1; }
  python3 "$k/begruendungen/artikel.py" "$auction" "${ASE_ROH:-$d/roh}"
}
fehler73() { mkdir "$d/roh73" && git -C "$auction" show origin/rohdaten:agents/rohdaten/v73.tgz | tar -xz -C "$d/roh73" && python3 "$auction/agents/round73/fehler73.py" "$d/roh73/v73"; }
zahlen() { [ ! -s "$d/neu.md" ] || python3 "$t/zahlenprobe.py" ${ASE_ERLAUBT:+--erlaubt "$ASE_ERLAUBT"} "$d/neu.md" "$d/entwurf.md" "$d/zusatz.md" "$k/anhang-c-paper1.md" "$d"/{ungueltig,knappheit,runden,zwanzig,s3c,ausrechnen,rabattsatz,eingabe,versuch73,ungueltig73,fehler73,kosten,beispiele,versuch74,generator,abstand,tab5,tab5b,versuch76}.aus ${ASE_QUELLEN:+"$ASE_QUELLEN"}; }
tabelle() { (cd "$auction" && python3 agents/tabellen_artikel.py "$@"); }
namen=(); pids=()
start() { local n=$1; shift; namen+=("$n"); "$@" > "$d/$n.aus" 2>&1 & pids+=($!); }
start gekuerzt     python3 "$t/kuerzungsprobe.py" "$d/entwurf.md" "$e" "$z" --alle "${berichte[@]}"
start neue-saetze  python3 "$t/kuerzungsprobe.py" --neu "$d/entwurf.md" "$e" --bericht "$k/allaussagen-paper1.md" --bericht-alt "$d/allaussagen.md"
start alle-saetze  python3 "$t/kuerzungsprobe.py" --ganz "$e" --bericht "$k/allaussagen-paper1.md"
start aufbau       python3 "$t/aufbau-saetze.py" "$d/zusatz.md" "$z" "$d/entwurf.md" "$e" --bericht "$k/allaussagen-paper1.md"
start anfang       python3 "$t/anfang-zahlen.py" "$e"
start quellen      python3 "$t/quellen-probe.py" "$e" --belege "$k/quellen-belege.md"
start namen        python3 "$k/begriffe-paper1.py" --verboten "readable,without zero,separated from zero,exclude zero,follow the rule,twenty answers,fourteen" "$e"
start saetze       python3 "$auction/agents/saetze_artikel.py" "$e" "$k/infoblatt-jaamas.md" "$z"
start begruendungen roh
start tab2         tabelle tab2 "$z"
start tab3         tabelle tab3 "$z"
start tab4         tabelle tab4 "$e" "$z"
start tab5         tabelle tab5 "$e"
start tab5b        tabelle tab5b "$z"
start versuch76    python3 "$auction/agents/round76/auswertung76.py"
start ungueltig76  python3 "$auction/agents/round76/ungueltig76.py" tabelle "$k/anhang-c-paper1.md"
start tab3b        tabelle tab3b "$z"
start ungueltig    python3 "$auction/agents/gegenprobe_ungueltig.py" tabelle "$z" "$e" "$k/anhang-c-paper1.md"
start knappheit    python3 "$auction/agents/gegenproben.py" knappheit "$z"
start zwanzig      python3 "$auction/agents/gegenproben.py" zwanzig
start ausrechnen   python3 "$auction/agents/gegenproben.py" ausrechnen "$z"
start rabattsatz   python3 "$auction/agents/gegenproben.py" rabattsatz "$z"
start s3c          python3 "$auction/agents/frage_ueberschuss.py" "$z"
start kosten       python3 "$auction/agents/kosten_artikel.py" --check "$z"
start generator    python3 "$auction/agents/generator_artikel.py" "$z"
start abstand      python3 "$auction/agents/abstand_qwen4.py" "$z"
wait "${pids[@]}"   # die zwei langen danach, damit nicht mehr Prozesse laufen als nötig
start versuch73    python3 "$auction/agents/round73/auswertung73.py" --steht-in "$z"
start ungueltig73  python3 "$auction/agents/round73/ungueltig73.py" tabelle "$z"
start fehler73     fehler73
start runden       python3 "$auction/agents/gegenproben.py" runden "$z"
start eingabe      python3 "$auction/agents/eingabe_zaehlen.py" --artikel "$z"
start beispiele    python3 "$k/begruendungen/beispiele.py" "$auction" --steht-in "$z" "$e"
start versuch74    python3 "$auction/agents/round74/artikel74.py" "$z"
start anhang-c     python3 "$k/anhang-c-paper1.py" "$auction" --entwurf "$e" "$z"
start intervalle   bash -c 'cd "$1" && python3 agents/intervalle.py agents/README.md' _ "$auction"
wait "${pids[@]}"   # die Zahlen zuletzt: Ihre Quellen sind auch die Ausgaben oben
start zahlen       zahlen
rot=0
for i in "${!namen[@]}"; do
  if wait "${pids[$i]}"; then echo "ok   ${namen[$i]}: $(grep -v '^$' "$d/${namen[$i]}.aus" | tail -1 | cut -c1-160)"
  else rot=$((rot+1)); echo "ROT  ${namen[$i]}:"; tail -"${ASE_ZEILEN:-12}" "$d/${namen[$i]}.aus" | cut -c1-400 | sed 's/^/     /'; fi
done
[ "$rot" -eq 0 ] || { echo "entwurf-pruefen: $rot von ${#namen[@]} Prüfungen rot"; exit 1; }
[ "$(stand)" = "$vorher" ] || { echo "entwurf-pruefen: die Dateien haben sich während der Prüfung geändert; noch einmal laufen lassen"; exit 1; }
echo "$vorher" >> "$(git -C "$ase" rev-parse --path-format=absolute --git-common-dir)/entwurf-pruefen.gruen"
echo "entwurf-pruefen: ${#namen[@]} Prüfungen ok, gegen $(git -C "$ase" rev-parse --short "$alt"), auction $(git -C "$auction" rev-parse --short HEAD)"
