#!/usr/bin/env bash
# Probe für tools/vorlage-probe.py (L#50, L#67, L#68, L#70): eine vollständige Vorlage besteht, jede Art von Lücke wird genannt.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
gut='- A1. Opus gewinnt in 154 von 254 Antworten. [Einheit: Antworten; Nenner: 254; Art: Befund; Vergleich: gleich (opus, drei Läufe, dieselben 85 Käufer, Maß gewinnt)]'
printf '## Teil\n\n%s\n- A2. Unter der gedeckten Regel verliert keiner. [Einheit: Käufer; Nenner: entfällt; Art: Probe; Vergleich: keiner]\n' "$gut" > "$d/gut.md"
"$here/vorlage-probe.py" "$d/gut.md" > /dev/null || { echo "test: vollständige Vorlage abgelehnt"; exit 1; }
pruefe() { # <name> <zeile> <erwarteter Text>
  printf '%s\n' "$2" > "$d/$1.md"; out=$("$here/vorlage-probe.py" "$d/$1.md" 2>&1); rc=$?
  [ "$rc" -eq 1 ] || { echo "test $1: Exit $rc statt 1"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: Meldung fehlt: $out"; exit 1;; esac
}
pruefe ohne '- A1. Opus gewinnt in 399 von 667.' 'Block'
pruefe einheit '- A1. x [Einheit: Fälle; Nenner: 667; Art: Befund; Vergleich: keiner]' 'Einheit nennt keine'
pruefe nenner '- A1. x [Einheit: Antworten; Nenner: alle; Art: Befund; Vergleich: keiner]' 'Nenner ohne Zahl'
pruefe art '- A1. x [Einheit: Antworten; Nenner: 667; Art: Ergebnis; Vergleich: keiner]' 'Art ist keine'
pruefe vergleich '- A1. x [Einheit: Antworten; Nenner: 667; Art: Befund; Vergleich: ungleich]' 'Vergleich ist weder'
pruefe lesart '- A1. Der Gewinn kommt aus dem gemeinsamen Entscheiden. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' 'Lesart ohne'
pruefe getrennt '- A1. Der Gewinn kommt aus der Folge. Andere Lesart: aus der Auswahl der Aufträge. Probe: nicht getrennt, es fehlen die Runden ohne Plätze. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' 'ohne „Im Text'
printf '%s\n' '- A1. Der Gewinn kommt aus der Folge. Andere Lesart: aus der Auswahl der Aufträge. Probe: nicht getrennt, es fehlen die Runden ohne Plätze. Im Text: „chiefly one of sequence“. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' > "$d/lesart-gut.md"
"$here/vorlage-probe.py" "$d/lesart-gut.md" > /dev/null || { echo "test: Lesart mit anderer Lesart und Probe abgelehnt"; exit 1; }
printf '## Teil 2: Bericht des Lesers zu Teil 1\n\n%s\n' "$gut" > "$d/bericht.md"; out=$("$here/vorlage-probe.py" "$d/bericht.md" 2>&1); rc=$?
[ "$rc" -eq 1 ] || { echo "test bericht: Exit $rc statt 1"; exit 1; }
case "$out" in *"Bericht nennt nicht"*) ;; *) echo "test bericht: Meldung fehlt: $out"; exit 1;; esac
printf '## Teil 2: Bericht des unabhängigen Lesers zu Teil 1\n\nVom Leser nicht gelesen: der letzte Satz.\n\n%s\n' "$gut" > "$d/bericht-gut.md"
"$here/vorlage-probe.py" "$d/bericht-gut.md" > /dev/null || { echo "test: Bericht mit Angabe abgelehnt"; exit 1; }
printf 'kein Satz\n' > "$d/leer.md"; "$here/vorlage-probe.py" "$d/leer.md" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: ohne Aussage muss Exit 2 kommen"; exit 1; }
echo "vorlage-probe: 12 Proben grün"
