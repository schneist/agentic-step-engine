#!/usr/bin/env bash
# Probe für tools/vorlage-probe.py (L#50, L#67, L#68, L#70, L#95, L#102, L#118): eine vollständige Vorlage besteht, jede Art von Lücke wird genannt.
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
pruefe ohne-R '- R1. Opus gewinnt in 399 von 667.' 'Block'
pruefe ohne-U '- U1. Opus gewinnt in 399 von 667.' 'Block'
pruefe einheit '- A1. x [Einheit: Fälle; Nenner: 667; Art: Befund; Vergleich: keiner]' 'Einheit nennt keine'
pruefe nenner '- A1. x [Einheit: Antworten; Nenner: alle; Art: Befund; Vergleich: keiner]' 'Nenner ohne Zahl'
pruefe art '- A1. x [Einheit: Antworten; Nenner: 667; Art: Ergebnis; Vergleich: keiner]' 'Art ist keine'
pruefe vergleich '- A1. x [Einheit: Antworten; Nenner: 667; Art: Befund; Vergleich: ungleich]' 'Vergleich ist weder'
pruefe lesart '- A1. Der Gewinn kommt aus dem gemeinsamen Entscheiden. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' 'Lesart ohne'
pruefe getrennt '- A1. Der Gewinn kommt aus der Folge. Andere Lesart: aus der Auswahl der Aufträge. Probe: nicht getrennt, es fehlen die Runden ohne Plätze. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' 'ohne „Im Text'
pruefe weiss '- A1. Die Schlange erreicht 66.64 %, der Markt 96.24 %. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden)]' 'ohne „Weiß ohne Frage'
pruefe weiss-halb '- A1. Die Schlange erreicht 66.64 %. Weiß ohne Frage: der Markt die Fristen. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden)]' 'ohne „Weiß ohne Frage'
printf '%s\n' '- A1. Die Schlange erreicht 93.29 %, der Markt 96.81 %. Weiß ohne Frage: der Markt, welcher Auftrag eine Frist hat; die Schlange dasselbe. [Einheit: Anteil; Nenner: 80 Runden; Art: Rechnung; Vergleich: gleich (dieselben Runden)]' '- A2. CBC und HiGHS erreichen dieselbe Summe. Weiß ohne Frage: entfällt (zwei Löser an derselben Aufgabe). [Einheit: Runden; Nenner: 80; Art: Rechnung; Vergleich: gleich (dieselben Runden)]' > "$d/weiss-gut.md"
"$here/vorlage-probe.py" "$d/weiss-gut.md" > /dev/null || { echo "test: Rechnung mit Angabe des Wissens abgelehnt"; exit 1; }
mkdir -p "$d/v" "$d/w"; block='[Einheit: Läufe; Nenner: 40; Art: Befund; Vergleich: keiner]'
printf '%s\n' "1. Den Widerspruch nennt kein einziger Lauf. $block" > "$d/v/README.md"; out=$("$here/vorlage-probe.py" "$d/v/README.md" 2>&1); rc=$?
[ "$rc" -eq 1 ] || { echo "test alle: Exit $rc statt 1: $out"; exit 1; }
case "$out" in *"„kein einziger Lauf“ ohne das Skript"*) ;; *) echo "test alle: Meldung fehlt: $out"; exit 1;; esac
printf '%s\n' "1. Den Widerspruch nennt kein Lauf (\`c1_alle.py\`). $block" "2. B nennt ihn in 2 von 40 Läufen. $block" > "$d/w/README.md"
"$here/vorlage-probe.py" "$d/w/README.md" > /dev/null || { echo "test: Aussage über alle Läufe mit Skript abgelehnt"; exit 1; }
pruefe cache '- A1. B kostet 0.733 USD je Lauf, A 0.259 USD. [Einheit: Betrag; Nenner: 20 Läufe je Arm; Art: Befund; Vergleich: gleich (dieselben Varianten, je 5 Läufe)]' 'Kostenvergleich ohne'
printf '%s\n' '- A1. B kostet in Lauf 1 0.688 USD, A 0.590 USD. [Einheit: Betrag; Nenner: 4 Läufe je Arm; Art: Befund; Vergleich: gleich (dieselben Varianten, je Lauf 1)]' '- A2. A zahlt 12 mehr. [Einheit: Betrag; Nenner: 58; Art: Befund; Vergleich: gleich (dieselben Runden unter beiden Regeln)]' > "$d/cache-gut.md"
"$here/vorlage-probe.py" "$d/cache-gut.md" > /dev/null || { echo "test: Kostenvergleich mit Lauf 1 oder Betrag ohne Kosten abgelehnt"; exit 1; }
printf '%s\n' '- A1. Der Gewinn kommt aus der Folge. Andere Lesart: aus der Auswahl der Aufträge. Probe: nicht getrennt, es fehlen die Runden ohne Plätze. Im Text: „chiefly one of sequence“. [Einheit: Runden; Nenner: 80; Art: Lesart; Vergleich: keiner]' > "$d/lesart-gut.md"
"$here/vorlage-probe.py" "$d/lesart-gut.md" > /dev/null || { echo "test: Lesart mit anderer Lesart und Probe abgelehnt"; exit 1; }
printf '## Teil 2: Bericht des Lesers zu Teil 1\n\n%s\n' "$gut" > "$d/bericht.md"; out=$("$here/vorlage-probe.py" "$d/bericht.md" 2>&1); rc=$?
[ "$rc" -eq 1 ] || { echo "test bericht: Exit $rc statt 1"; exit 1; }
case "$out" in *"Bericht nennt nicht"*) ;; *) echo "test bericht: Meldung fehlt: $out"; exit 1;; esac
printf '## Teil 2: Bericht des unabhängigen Lesers zu Teil 1\n\nVom Leser nicht gelesen: der letzte Satz.\n\n%s\n' "$gut" > "$d/bericht-gut.md"
"$here/vorlage-probe.py" "$d/bericht-gut.md" > /dev/null || { echo "test: Bericht mit Angabe abgelehnt"; exit 1; }
printf 'kein Satz\n' > "$d/leer.md"; "$here/vorlage-probe.py" "$d/leer.md" > /dev/null 2>&1; [ $? -eq 2 ] || { echo "test: ohne Aussage muss Exit 2 kommen"; exit 1; }
# L#132: Anteile zweier Gruppen, L#134: verschieden viele Läufe
A5='- A5. Vom Senken der Zahlung spricht auch der Grund wahrer Meldungen, in 1872 von 6549 (28.6 %).'
B5='[Einheit: Anteil der Antworten; Nenner: 6549 wahre Meldungen und 4609 mit zu niedrigen Kosten der Zeit; Art: Befund; Vergleich: ungleich (verschiedene Antworten desselben Modells)]'
pruefe faelle "$A5 $B5" 'Anteile verglichen ohne „Kann den Fall haben'
pruefe faelle-halb "$A5 Kann den Fall haben: alle. $B5" 'Anteile verglichen ohne „Kann den Fall haben'
A119='- A119. The surplus is higher with the reasoning on, 98.61 against 92.17 %.'
F='Kann den Fall haben: every round; every round.'
B119='[Einheit: Anteil am besten Überschuss; Nenner: 28 und 30 Runden; Art: Befund; Vergleich: gleich (dieselben Käufer und Texte; andere Tage, 1 Lauf gegen 3)]'
pruefe laeufe "$A119 $F $B119" '„1 Lauf gegen 3“ ohne „je Lauf'
printf '%s\n' "$A119 $F per run: 94.71, 98.10, 83.68 %. $B119" "$A5 Kann den Fall haben: Käufer mit Zeitkosten; dieselben. $B5" "${B119/1 Lauf gegen 3/3 Läufe gegen 3}" > "$d/laeufe-gut.md"
sed -i "3s/^/- A3. x. Kann den Fall haben: entfällt (dieselben Runden). /" "$d/laeufe-gut.md"
out=$("$here/vorlage-probe.py" "$d/laeufe-gut.md") || { echo "test laeufe-gut: abgelehnt: $out"; exit 1; }
# L#138: ein Rat nennt, was er bringt, kostet und was nicht gemessen ist
R='- A1. Setze Mittelwerte an die Stelle der gemeldeten Zeitkosten.'; BR='[Einheit: Anteil am besten Überschuss; Nenner: 80 Runden; Art: Rat; Vergleich: keiner]'
pruefe rat "$R $BR" 'Rat ohne „Bringt'
pruefe rat-ohne-preis "$R Bringt: 6 der acht mehr Überschuss. Nicht gemessen: andere Generatoren. $BR" 'Rat ohne „Bringt'
printf '%s\n' "$R Bringt: 6 der acht mehr Überschuss. Kostet: mit wahren Werten 3.19 Punkte. Nicht gemessen: andere Generatoren. $BR" > "$d/rat-gut.md"
"$here/vorlage-probe.py" "$d/rat-gut.md" > /dev/null || { echo "test: Rat mit Preis abgelehnt"; exit 1; }
echo "vorlage-probe: 28 Proben grün"
