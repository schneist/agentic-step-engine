#!/usr/bin/env bash
# L#58 und L#135: Zusammenfassung und Einleitung ändern sich nur mit einem Lesebericht und einer neuen Zeile
# „Ohne Vorwissen gelesen: …“. In einem frischen Repository mit dem Haken dieses Klons.
set -u
here=$(cd "$(dirname "$0")/.." && pwd); d=$(mktemp -d); trap 'rm -r "$d"' EXIT
n=0; cd "$d" || exit 1; git init -q .; git config user.name test; git config user.email test@example.invalid
mkdir -p knowledge/o71; e=knowledge/o71/entwurf-paper1.md; b=knowledge/o71/gegenpruefung-jaamas-v4.md
text() { printf '# T\n\n## Abstract\n\n%s\n\n## 1 Introduction\n\n%s\n\n## 2 Related work\n\n%s\n' "$1" "$2" "$3" > "$e"; }
text a b c; printf '# B\n\nOhne Vorwissen gelesen: eine ältere Fassung, nichts unklar.\n' > "$b"; git add .; git commit -q -m start
probe() {  # Name, Exit, Meldung
  git add .; out=$("$here/.githooks/pre-commit" 2>&1); rc=$?
  [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: Meldung fehlt: $out"; exit 1;; esac
  n=$((n+1)); git commit -q --no-verify -m "$1"
}
text a b c2; probe anderer-teil 0 ""
text a2 b c2; probe ohne-bericht 1 "keine Vorlage und kein Leserbericht"
text a3 b c2; echo "Elftes Lesen: alles gut." >> "$b"; probe ohne-frisches-lesen 1 "Ohne Vorwissen gelesen"
text a3 b2 c2; echo "Ohne Vorwissen gelesen:" >> "$b"; probe leere-zeile 1 "Ohne Vorwissen gelesen"
text a3 b3 c2; echo "Ohne Vorwissen gelesen: Arbeitsstand, ein frischer Agent; „queue“ unerklärt." >> "$b"; probe frisch 0 ""
echo "pre-commit, Artikel: $n Proben grün"
