#!/usr/bin/env bash
# Probe für L#75: Ein Lauf aus tools/lauf.sh sperrt den Klon, in dem er gestartet wurde, gegen Schreiben und Commit,
# und gibt ihn mit seinem Ende wieder frei.
set -u
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
git init -q "$t/klon" && git -C "$t/klon" config core.hooksPath "$here/../.githooks"
mkdir -p "$t/klon/tools" && cp "$here/lauf-aktiv.sh" "$t/klon/tools/"
eingabe() { printf '{"tool_name":"Write","tool_input":{"file_path":"%s"}}' "$1"; }
(cd "$t/klon" && "$here/lauf.sh" probe "$t/laeufe" sleep 4 > /dev/null) || { echo "test: lauf.sh startet nicht"; exit 1; }
out=$("$here/lauf-aktiv.sh" "$t/klon/neu/datei.txt"); [ $? -eq 1 ] || { echo "test: der Lauf muss als aktiv gelten"; exit 1; }
case "$out" in probe*) ;; *) echo "test: der Name des Laufs muss genannt sein: $out"; exit 1;; esac
eingabe "$t/klon/a.txt" | "$here/lauf-sperre-schreiben.sh" 2> /dev/null; [ $? -eq 2 ] || { echo "test: Schreiben in den Klon muss Exit 2 geben"; exit 1; }
eingabe "$t/anderswo.txt" | "$here/lauf-sperre-schreiben.sh" || { echo "test: Schreiben außerhalb des Klons muss erlaubt sein"; exit 1; }
echo x > "$t/klon/a.txt"; git -C "$t/klon" add a.txt
git -C "$t/klon" -c user.name=t -c user.email=t@t commit -qm a 2> /dev/null && { echo "test: der Commit muss abgelehnt werden"; exit 1; }
ASE_LAUF=1 git -C "$t/klon" -c user.name=t -c user.email=t@t commit -qm a || { echo "test: ein Commit aus einem Lauf selbst (ASE_LAUF=1) muss gehen"; exit 1; }
echo y > "$t/klon/a.txt"; git -C "$t/klon" add a.txt
for _ in $(seq 1 20); do [ -f "$t/laeufe/probe.fertig" ] && break; sleep 0.5; done
[ -f "$t/laeufe/probe.fertig" ] || { echo "test: der Lauf endet nicht"; exit 1; }
"$here/lauf-aktiv.sh" "$t/klon" || { echo "test: nach dem Ende darf kein Lauf aktiv sein"; exit 1; }
[ -z "$(ls -A "$t/klon/.git/ase-laeufe")" ] || { echo "test: der Eintrag des beendeten Laufs muss entfernt sein"; exit 1; }
eingabe "$t/klon/a.txt" | "$here/lauf-sperre-schreiben.sh" || { echo "test: nach dem Ende muss Schreiben erlaubt sein"; exit 1; }
git -C "$t/klon" -c user.name=t -c user.email=t@t commit -qm a || { echo "test: nach dem Ende muss der Commit gehen"; exit 1; }
echo "lauf-aktiv: 12 Proben grün"
