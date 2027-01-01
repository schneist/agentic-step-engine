#!/usr/bin/env bash
# Gegenprobe (L#10, L#21, L#108): baut ein Fehlverhalten in eine Datei ein, lässt die Tests laufen und nimmt es zurück.
#   tools/gegenprobe.sh --grund <text> <datei> <sed-ausdruck> <programm> [argumente …]
# <text> steht wörtlich in der Ausgabe, wenn der Test das Fehlverhalten erkennt (Name des Tests, Meldung); ohne ihn wäre
# auch ein Absturz oder ein falscher Aufruf rot (L#25). Er darf nicht schon ohne Fehlverhalten in der Ausgabe stehen:
# Vor dem Einbau laufen die Tests einmal unverändert und müssen grün sein.
# Exit 0, wenn die Tests mit dem Fehlverhalten rot werden und <text> ausgeben; 1, wenn sie grün bleiben (der Test prüft es
# nicht); 3, wenn der Ausdruck die Datei nicht ändert; 4, wenn sie rot sind, aber ohne <text>; 5, wenn sie schon vorher rot
# sind oder <text> schon vorher ausgeben; 2 bei falschem Aufruf. Die Datei ist danach in jedem Fall wie vorher.
# Die Sicherung liegt während der Gegenprobe als <datei>.gegenprobe neben der Datei (L#151): Endet das Skript nicht selbst
# (Neustart des Workers), bleibt sie liegen und zeigt, dass der Fehler noch in der Datei stehen kann. Liegt eine da, startet
# nichts (Exit 6), und .githooks/pre-commit lehnt den Commit ab.
# Kein sh -c: Programm und Argumente gehen als Liste weiter.
set -uo pipefail
export PYTHONDONTWRITEBYTECODE=1  # Python erkennt eine gleich große Änderung in derselben Sekunde sonst nicht
[ $# -ge 5 ] && [ "$1" = --grund ] && [ -n "$2" ] && [ -f "$3" ] || { echo "Aufruf: $0 --grund <text> <datei> <sed-ausdruck> <programm> [argumente …]" >&2; exit 2; }
grund=$2; datei=$3; ausdruck=$4; shift 4
sicher="$datei.gegenprobe"
if [ -e "$sicher" ]; then
  echo "gegenprobe: $sicher liegt da, nichts gestartet: Eine frühere Gegenprobe hat ihren Fehler vielleicht nicht zurückgenommen (L#151)." >&2
  echo "Vergleichen (cmp $sicher $datei); weicht die Datei ab, die Sicherung zurückkopieren; dann die Sicherung entfernen." >&2
  exit 6
fi
aus=$(mktemp) || exit 2
cp -p "$datei" "$sicher" || exit 2
trap 'cp -p "$sicher" "$datei"; rm -f "$sicher" "$aus"' EXIT
sed -i -e "$ausdruck" "$datei" || exit 2
if cmp -s "$sicher" "$datei"; then echo "gegenprobe: der Ausdruck ändert $datei nicht" >&2; exit 3; fi
cp -p "$sicher" "$datei"
if ! "$@" > "$aus" 2>&1; then cat "$aus"; echo "gegenprobe: schon ohne Fehlverhalten rot" >&2; exit 5; fi
if grep -qF -- "$grund" "$aus"; then echo "gegenprobe: „$grund“ steht schon ohne Fehlverhalten in der Ausgabe, kein Grund" >&2; exit 5; fi
sed -i -e "$ausdruck" "$datei" || exit 2
if "$@" > "$aus" 2>&1; then cat "$aus"; echo "gegenprobe: GRÜN trotz Fehlverhalten in $datei, der Test prüft es nicht" >&2; exit 1; fi
cat "$aus"
if ! grep -qF -- "$grund" "$aus"; then echo "gegenprobe: rot, aber nicht aus dem genannten Grund („$grund“ fehlt in der Ausgabe)" >&2; exit 4; fi
echo "gegenprobe: rot mit Fehlverhalten in $datei, Grund „$grund“ gefunden, zurückgenommen"
