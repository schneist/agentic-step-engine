#!/usr/bin/env bash
# Proben für tools/antwort-anhaengen.py (L#80). Exit 0: alle grün; 1: eine rot (genannt).
set -u
here=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
rc=0
ok() { echo "ok   $1"; }
rot() { echo "rot  $1" >&2; rc=1; }
cat > "$T/anfrage.md" <<'EOS'
# Anfrage

2. ase-Cloud-Sitzung, wenn sie mag: unter „## Antwort“ schreiben, welche Fragensätze nützen.

## Antwort

(von der ase-Cloud-Sitzung)
EOS
printf 'Danke, gelesen.\n\nZweiter Absatz.\n' > "$T/abschnitt.md"
cp "$T/anfrage.md" "$T/a1.md"
python3 "$here/antwort-anhaengen.py" "$T/a1.md" "$T/abschnitt.md" --platzhalter "(von der ase-Cloud-Sitzung)" > /dev/null
if grep -q '^2\. ase-Cloud-Sitzung, wenn sie mag: unter „## Antwort“ schreiben, welche Fragensätze nützen\.$' "$T/a1.md" \
   && grep -q '^## Antwort$' "$T/a1.md" && grep -q '^Danke, gelesen\.$' "$T/a1.md" && ! grep -q '(von der ase' "$T/a1.md"; then
  ok "Platzhalter ersetzt, fremder Satz mit „## Antwort“ unverändert"
else rot "Platzhalter: $(cat "$T/a1.md" | tr '\n' '|')"; fi
cp "$T/anfrage.md" "$T/a2.md"
python3 "$here/antwort-anhaengen.py" "$T/a2.md" "$T/abschnitt.md" > /dev/null
if [ "$(head -7 "$T/a2.md")" = "$(cat "$T/anfrage.md")" ] && tail -1 "$T/a2.md" | grep -q 'Zweiter Absatz'; then
  ok "ans Ende gehängt, bisheriger Text unverändert davor"
else rot "anhängen: $(cat "$T/a2.md" | tr '\n' '|')"; fi
cp "$T/anfrage.md" "$T/a3.md"
if python3 "$here/antwort-anhaengen.py" "$T/a3.md" "$T/abschnitt.md" --platzhalter "## Antwort“ schreiben" 2> "$T/err3"; then
  rot "ein Platzhalter, der keine ganze Zeile ist, wurde angenommen"
elif cmp -s "$T/a3.md" "$T/anfrage.md" && grep -q 'nicht genau einmal' "$T/err3"; then
  ok "Platzhalter, der keine ganze Zeile ist: abgelehnt, nichts geschrieben"
else rot "abgelehnt, aber Datei geändert oder anderer Grund: $(cat "$T/err3")"; fi
printf 'x\n(von der ase-Cloud-Sitzung)\n' >> "$T/anfrage.md"; cp "$T/anfrage.md" "$T/a4.md"
if python3 "$here/antwort-anhaengen.py" "$T/a4.md" "$T/abschnitt.md" --platzhalter "(von der ase-Cloud-Sitzung)" 2> /dev/null; then
  rot "doppelter Platzhalter wurde angenommen"
else ok "doppelter Platzhalter: abgelehnt"; fi
if python3 -B - "$here/antwort-anhaengen.py" <<'EOP'
import importlib.util, sys
spec = importlib.util.spec_from_file_location("a", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
alt = "Satz mit „## Antwort“ darin.\n\n## Antwort\n\n(von der ase-Cloud-Sitzung)\n"
kaputt = "Satz mit „## Antwort\n\nDanke.\n"
sys.exit(0 if m.unveraendert(alt, kaputt, "(von der ase-Cloud-Sitzung)") else 1)
EOP
then ok "die Prüfung erkennt einen verlorenen Satz und eine verlorene Überschrift (der Fehler vom 17.12.)"
else rot "die Prüfung meldet den Fehler vom 17.12. nicht"; fi
exit $rc
