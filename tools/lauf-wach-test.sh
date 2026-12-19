#!/usr/bin/env bash
# Probe für L#83: Ein Lauf aus tools/lauf.sh hält den Rechner wach, solange er läuft, und nennt die Schlafzeit.
# systemd-inhibit und python3 (nur für die Schlafzeit benutzt) sind Attrappen im PATH; der Rechner schläft nicht.
set -u
here=$(cd "$(dirname "$0")" && pwd); t=$(mktemp -d); trap 'rm -rf "$t"' EXIT; cd "$t" || exit 1
mkdir bin ohne
cat > bin/systemd-inhibit <<'A'
#!/usr/bin/env bash
echo "$*" >> "$T/inhibit"; while [[ ${1:-} == --* ]]; do shift; done; echo $$ > "$T/halter"; exec "$@"
A
printf '#!/usr/bin/env bash\nn=$(cat "$T/n" 2>/dev/null || echo 100); echo "$n"; echo $((n+60)) > "$T/n"\n' > bin/python3
printf '#!/usr/bin/env bash\nexit 1\n' > ohne/systemd-inhibit; cp ohne/systemd-inhibit ohne/python3; chmod +x bin/* ohne/*
export T=$t; alt=$PATH; rot() { echo "test: $1"; exit 1; }
weg() { for _ in $(seq 30); do kill -0 "$1" 2> /dev/null || return 0; sleep 0.1; done; kill "$1"; return 1; }
bis() { for _ in $(seq 50); do [ -s "$1" ] && return 0; sleep 0.1; done; return 1; }
PATH=$t/bin:$alt
"$here/lauf.sh" a "$t/l" bash -c 'sleep 1; exit 7' > /dev/null || rot "lauf.sh startet nicht"
bis halter || rot "systemd-inhibit wurde nicht gerufen"
halter=$(cat halter)
kill -0 "$halter" 2> /dev/null || rot "der Halter muss während des Laufs leben"
grep -q -- '--what=idle:sleep --mode=block .*--why=Lauf a' inhibit || rot "falsche Sperre: $(cat inhibit)"
out=$("$here/lauf-warten.sh" a "$t/l" 20); [ $? -eq 7 ] || rot "der Exit-Code 7 muss ankommen: $out"
[ "$(cat l/a.schlaf)" = 60 ] || rot "Schlafzeit 60 erwartet, $(cat l/a.schlaf)"
case "$out" in *"davon 60 s Ruhezustand"*) ;; *) rot "lauf-warten muss die Schlafzeit nennen: $out";; esac
weg "$halter" || rot "der Halter muss mit dem Lauf enden"
rm -f halter; "$here/lauf.sh" b "$t/l" sleep 60 > /dev/null; bis halter || rot "kein Halter für b"; halter=$(cat halter)
[ ! -e "/proc/$halter/fd/9" ] || rot "der Halter darf die Sperre des Laufs (fd 9) nicht halten"
"$here/lauf-abbrechen.sh" b "$t/l" > /dev/null || rot "Abbruch scheitert"
weg "$halter" || rot "der Halter muss nach einem Abbruch enden"
PATH=$t/ohne:$alt
"$here/lauf.sh" c "$t/l" true > /dev/null; "$here/lauf-warten.sh" c "$t/l" 20 > /dev/null || rot "ohne systemd-inhibit muss ein Lauf gehen"
[ "$(cat l/c.schlaf)" = "?" ] || rot "nicht messbare Schlafzeit muss ? sein"
echo "lauf-wach: 12 Proben grün"
