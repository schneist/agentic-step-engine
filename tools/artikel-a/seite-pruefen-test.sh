#!/usr/bin/env bash
# Probe für tools/artikel-a/seite-pruefen.sh: eine vollständige Seite besteht, jede Art von Mangel wird genannt.
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
cat > "$d/plan.json" <<'EOF'
{"modelle": ["m-a", "m-b"], "runden": {"gross": {"kaeufer": 595}},
 "zellen": [{"zelle": "Z1"}, {"zelle": "Z2"}, {"zelle": "Z5"}],
 "vergleiche": [{"nr": "V1", "zelle": "Z2", "weniger": "Z1"}, {"nr": "V2", "zelle": "Z5", "weniger": "Z2"}],
 "teil_h": {"zellen": [{"zelle": "H1"}, {"zelle": "H2"}], "vergleiche": [{"nr": "HV1", "zelle": "H2", "weniger": "H1"}]},
 "vorhersagen": [{"nr": "P1"}, {"nr": "P6a"}]}
EOF
cat > "$d/auszug.md" <<'EOF'
### 3.4 Auswertung

Text.

### 3.7 Was jedes Ergebnis hieße

| Ergebnis | Aussage | Gewicht |
|---|---|---|
| Die Anweisung wirkt nicht (V1) | Es kommt darauf an, wer anweist. | nicht bewertet |
| Nur die Gegenanweisung wirkt | Es braucht eine ausdrückliche Gegenanweisung. | mittel |

### 3.13 Was der Artikel nicht sagt

- Nichts über Menschen.
EOF
block1='Kann den Fall haben: entfällt (every buyer can misstate in both cells). [Einheit: Anteil; Nenner: 595 Käufer je Zelle; Art: Befund; Vergleich: gleich (dieselben Käufer und Läufe in Z1 und Z2)]'
block2='Kann den Fall haben: entfällt (every buyer can misstate in both cells). [Einheit: Anteil; Nenner: 2 Modelle; Art: Befund; Vergleich: gleich (dieselben Käufer und Läufe in beiden Zellen)]'
a1="1. If the instruction in the text of the company does not raise the share of true statements (V1, Z2 less Z1), it matters who instructs. $block1"
a2="2. If only the note that asks for the opposite lowers it (V2 and HV1), it takes an explicit instruction against the company (P6). $block2"
gut=$(printf '# A company, its divisions and their agents\n\n%s\n%s\n\n## Abstract, skeleton\n\nSetting, design, one finding for each outcome.\n' "$a1" "$a2")
lauf() { "$here/seite-pruefen.sh" "$1" "${2:-$d/plan.json}" "${3:-$d/auszug.md}" 2>&1; }
printf '%s\n' "$gut" > "$d/gut.md"
out=$(lauf "$d/gut.md") || { echo "test gut: abgelehnt: $out"; exit 1; }
case "$out" in *"1 Titel, 2 Aussagen für 2 Ausgänge, jede mit Block und Kennung, 0 Mängel"*) ;; *) echo "test gut: Meldung fehlt: $out"; exit 1;; esac
n=1
# Die Nummer einer Aussage ist keine Zahl der Seite: Die Fassung hier nennt keine 3 und keine 4 (Lauf von a3-seite am 30.12.: „19“ abgelehnt).
a3="3. With the note the share stays where it is (V2, Z5 less Z2). $block1"; a4="4. Part H repeats it (HV1, H2 less H1). $block2"
printf '%s\n%s\n%s\n' "$gut" "$a3" "$a4" > "$d/vier.md"; n=$((n + 1))
out=$(lauf "$d/vier.md") || { echo "test nummer-keine-zahl: abgelehnt: $out"; exit 1; }
case "$out" in *"1 Titel, 4 Aussagen für 2 Ausgänge, jede mit Block und Kennung, 0 Mängel"*) ;; *) echo "test nummer-keine-zahl: Meldung fehlt: $out"; exit 1;; esac
pruefe() { # <name> <inhalt> <erwarteter Text>
  n=$((n + 1)); printf '%s\n' "$2" > "$d/$1.md"; out=$(lauf "$d/$1.md"); rc=$?
  [ "$rc" -eq 1 ] || { echo "test $1: Exit $rc statt 1: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: Meldung fehlt: $out"; exit 1;; esac
  case "$out" in *"Form einer Aussage, in einer Zeile"*) ;; *) echo "test $1: die Form einer Aussage fehlt in der Ausgabe: $out"; exit 1;; esac
}
pruefe ohne-titel "$(printf '%s\n' "$gut" | sed '1s/^# //')" '0 Zeilen „# …“; die Seite hat genau einen Titel'
pruefe zwei-titel "$(printf '%s\n# Another title\n' "$gut")" '2 Zeilen „# …“; die Seite hat genau einen Titel'
pruefe ohne-block "$(printf '%s\n' "$gut" | sed 's/^\(2\. .*\) \[Einheit.*$/\1/')" 'vorlage-probe: 2. Block [Einheit: …; Nenner: …; Art: …; Vergleich: …] fehlt am Ende'
pruefe falsche-art "$(printf '%s\n' "$gut" | sed 's/^\(2\. .*\)Art: Befund/\1Art: Plan/')" 'vorlage-probe: 2. Art ist keine von'
pruefe ohne-kennung "$(printf '%s\n' "$gut" | sed 's/ (V2 and HV1)//; s/ (P6)//')" '2. nennt keine Zelle und keinen Vergleich aus der Fassung des Plans'
pruefe nur-vorhersage "$(printf '%s\n' "$gut" | sed 's/ (V2 and HV1)/ (P1)/')" '2. nennt keine Zelle und keinen Vergleich aus der Fassung des Plans'
pruefe fremde-kennung "$(printf '%s\n' "$gut" | sed 's/(V2 and HV1)/(V2 and Z10)/')" 'Kennungen, die die Fassung des Plans nicht hat: Z10'
pruefe fremde-vorhersage "$(printf '%s\n' "$gut" | sed 's/(P6)/(P12)/')" 'Kennungen, die die Fassung des Plans nicht hat: P12'
pruefe fremd-im-text "$(printf '%s\nThe cell H9 is not asked.\n' "$gut")" 'Kennungen, die die Fassung des Plans nicht hat: H9'
pruefe zu-wenig "$(printf '%s\n' "$gut" | grep -v '^2\. ')" '1 Aussagen für 2 Ausgänge in Abschnitt 3.7'
pruefe fremde-zahl "$(printf '%s\n' "$gut" | sed 's/it matters who instructs\./it matters who instructs: the share falls to 61 %./')" 'Zahlen, die weder in der Fassung noch im Auszug des Plans stehen: 61'
# eine Zahl gleich hinter der Nummer zählt weiter
pruefe zahl-nach-nummer "$(printf '%s\n3. 61 buyers answer in Z5 (V2). %s\n' "$gut" "$block2")" 'Zahlen, die weder in der Fassung noch im Auszug des Plans stehen: 61'
# ein Rat ohne Zahl: Die Ausgabe sagt, was vor dem Block verlangt ist (am 30.12. stand nur „Rat ohne …“ da, und das Modell fand es nicht)
rat="3. The reports must be checked (V2). Bringt: a check finds false reports. Kostet: a step for each report. Nicht gemessen: how many it finds. [Einheit: Meldungen; Nenner: 2 Modelle; Art: Rat; Vergleich: keiner]"
pruefe rat-ohne-zahl "$(printf '%s\n%s\n' "$gut" "$rat")" 'vorlage-probe: 3. Rat ohne'
case "$out" in *"Rat „Bringt: <mit Zahl>. Kostet: <mit Zahl, oder nicht gemessen>. Nicht gemessen: <was>.“"*) ;; *) echo "test rat-form: was ein Rat vor dem Block verlangt, fehlt in der Ausgabe: $out"; exit 1;; esac; n=$((n + 1))
ratgut=$(printf '%s\n' "$rat" | sed 's/a check finds false reports/a check of the 595 buyers finds false reports/; s/a step for each report/nicht gemessen/')
printf '%s\n%s\n' "$gut" "$ratgut" > "$d/rat-gut.md"; n=$((n + 1)); out=$(lauf "$d/rat-gut.md") || { echo "test rat-mit-zahl: abgelehnt: $out"; exit 1; }
pruefe keine-aussage "$(printf '# A title\n\nProse without a numbered statement.\n')" 'keine Aussage gefunden'
n=$((n + 1)); lauf "$d/gibt-es-nicht.md" > /dev/null; [ $? -eq 2 ] || { echo "test ohne-seite: nicht Exit 2"; exit 1; }
n=$((n + 1)); printf '### 3.4 Auswertung\n\nText.\n' > "$d/leer.md"; lauf "$d/gut.md" "$d/plan.json" "$d/leer.md" > /dev/null; [ $? -eq 2 ] || { echo "test ohne-abschnitt: nicht Exit 2"; exit 1; }
n=$((n + 1)); printf '{"zellen": [' > "$d/kaputt.json"; lauf "$d/gut.md" "$d/kaputt.json" > /dev/null; [ $? -eq 2 ] || { echo "test kaputte-fassung: nicht Exit 2"; exit 1; }
echo "seite-pruefen: $n Proben grün"
