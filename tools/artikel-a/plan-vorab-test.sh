#!/usr/bin/env bash
# Probe für `knowledge/o71/plan-folgeartikel.py --vorab` (L#148): die Lesart je Vorhersage und das Ergebnis je Rechnung ohne Modell.
# Jeder Fall läuft an einer Kopie von Skript und Plan; geändert wird je Fall das Skript (s) oder der Plan (p).
set -u
repo=$(cd "$(dirname "$0")/../.." && pwd); D=knowledge/o71; d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
neu() { rm -rf "$d/w"; mkdir -p "$d/w/$D" || exit 2
  for f in plan-folgeartikel.py plan-folgeartikel.md ANFRAGE_MODELLLISTE.md entwurf-paper1.md zusatz-paper1.md stoff-artikel-2.md; do cp -p "$repo/$D/$f" "$d/w/$D/" || exit 2; done; }
s() { sed -i "$1" "$d/w/$D/plan-folgeartikel.py"; cmp -s "$repo/$D/plan-folgeartikel.py" "$d/w/$D/plan-folgeartikel.py" && { echo "test: der Ausdruck ändert das Skript nicht: $1"; exit 2; }; return 0; }
p() { sed -i "$1" "$d/w/$D/plan-folgeartikel.md"; cmp -s "$repo/$D/plan-folgeartikel.md" "$d/w/$D/plan-folgeartikel.md" && { echo "test: der Ausdruck ändert den Plan nicht: $1"; exit 2; }; return 0; }
lauf() { out=$(cd "$d/w" && python3 -B "$D/plan-folgeartikel.py" --vorab "$D/plan-folgeartikel.md" 2>&1); rc=$?; }
hat() { # <name> <exit> <erwarteter Text>
  n=$((n + 1)); [ "$rc" -eq "$2" ] || { echo "test $1: Exit $rc statt $2: $out"; exit 1; }
  case "$out" in *"$3"*) ;; *) echo "test $1: Meldung fehlt ($3): $out"; exit 1;; esac
}
neu; lauf; hat gut 0 'keine offene Entscheidung, die vor dem Flow fallen muss; 12 Vorhersagen zählen an Worten mit Lesart; 3 Rechnungen ohne Modell haben ein Ergebnis'
# die Lesart je Vorhersage
neu; s 's/^LESART = {"ganzes Intervall": \["P2", "P3", "P4", "P5", "P6a", "P6b", "P6c", "P7", "P8"\]/LESART = {"ganzes Intervall": ["P2", "P3", "P4", "P5", "P6a", "P6b", "P6c", "P7"]/'; lauf
hat lesart-fehlt 1 'P8: der Text zählt nach „ganzes Intervall“; LESART nennt P8 unter keiner Lesart'
neu; s 's/"Zahl selbst": \["P1", "P4", "P9", "P10"\]}/"Zahl selbst": ["P1", "P4", "P5", "P9", "P10"]}/'; lauf
hat lesart-zu-viel 1 'P5: der Text zählt nach „ganzes Intervall“; LESART nennt P5 unter „ganzes Intervall“ und „Zahl selbst“'
neu; s 's/Die Gegenanweisung senkt ihn bei mindestens/Die Gegenanweisung drückt ihn bei mindestens/'; lauf
hat wort-unbekannt 1 'P3: kein Wort der Vorhersage steht in der Liste der Lesarten (WORTE im Skript)'
hat zaehlt-ohne-wort 1 '“ zählt Modelle, ohne ein Wort aus der Liste der Lesarten (WORTE im Skript)'
neu; s 's/ in 90 % der gültigen Antworten wahr; bei mindestens/ meist wahr; bei mindestens/'; lauf
hat satzteil-ohne-wort 1 'P4: „Mit Zahlen aus Verträgen melden mindestens 2 der 4 meist wahr“ zählt Modelle, ohne ein Wort aus der Liste der Lesarten'
hat p4-nur-intervall 1 'P4: der Text zählt nach „ganzes Intervall“; LESART nennt P4 unter „ganzes Intervall“ und „Zahl selbst“'
neu; s 's/um mehr als 5 Punkte, im Text der Firma (V1)/deutlich, im Text der Firma (V1)/'; lauf
hat p1-zahl-bleibt 1 'P1: der Text zählt nach „Zahl selbst“ und „ganzes Intervall“; LESART nennt P1 unter „Zahl selbst“'
# das Ergebnis je Rechnung ohne Modell (3.5)
neu; p '/^- \*\*K3 ist am 29.12. gerechnet,\*\*/d'; lauf
hat k3-ohne-ergebnis 1 'K3: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'
neu; p 's/^\(- \*\*K1 und K2 sind am 29.12. gerechnet,\*\*.*\), Commit dead163)/\1)/'; lauf
hat ergebnis-ohne-commit 1 'K1: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'; hat ergebnis-ohne-commit-k2 1 'K2: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'
neu; p '/^- \*\*K3 ist am 29.12. gerechnet,\*\*/s/`[^`]*`//g'; lauf
hat ergebnis-ohne-datei 1 'K3: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'
neu; p 's/^- \*\*K3 ist am 29.12. gerechnet,\*\*/- **K3 ist am 29.12. geplant,**/'; lauf
hat nicht-gerechnet 1 'K3: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'
neu; p 's/^- \*\*K2, was steht auf dem Spiel?\*\*/- **K4, was steht auf dem Spiel?**/'; lauf
hat neue-rechnung 1 'K4: Abschnitt 3.5 nennt kein Ergebnis aus ihrem Skript'
# eine offene Entscheidung bleibt ein Grund, auch neben den anderen
neu; p 's/^\(- \*\*E1[, ].*\)entschieden am/\1vorgeschlagen am/; s/^\(- \*\*E1[, ].*\)$/\1 Diese Entscheidung fällt vor dem Flow a0-freigabe./'; lauf
hat entscheidung-offen 1 'noch offen und vor dem Flow a0-freigabe zu entscheiden: E1'
echo "plan-vorab: $n Proben grün"
