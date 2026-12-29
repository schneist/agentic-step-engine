#!/usr/bin/env bash
# Gegenproben zu den Abnahmen des Baus von Artikel A (L#10, L#21): je Prüfung ein eingebauter Fehler; die Probe
# tools/artikel-a/firma-abnahme-test.sh muss mit dem genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück.
#   tools/artikel-a/firma-abnahme-gegenproben.sh [texte|vorhersagen|auslegen ...]      ohne Argument alle Teile
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht. Dauer: zwei Läufe der Probe eines Teils je Gegenprobe.
set -u
cd "$(cd "$(dirname "$0")/../.." && pwd)" || exit 2
Q=tools/artikel-a/firma-abnahme; T=tools/artikel-a/firma-abnahme-test.sh; rot=0; n=0; gut=0
g() { # <teil> <grund> <datei> <sed-ausdruck>
  aus=$(tools/gegenprobe.sh --grund "$2" "$3" "$4" "$T" "$1" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | $1 | $2 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
teile=${*:-auslegen texte vorhersagen}
for teil in $teile; do case "$teil" in
auslegen)
  D=tools/artikel-a/firma-abnahme-auslegen.sh
  g auslegen 'test auslegen-anderer-plan:' $D 's/^  cmp -s "$ase\/$1" "$b\/$2" || {/  true || {/'
  g auslegen 'test auslegen-ohne-fassung:' $D 's/^\[ -s "$b\/fassung.txt" \] || {/true || {/'
  g auslegen 'test auslegen-ungespeichert:' $D 's/^if \[ -n "$(git -C "$ase" status --porcelain -- "${quellen\[@\]}" 2>&1)" \]; then/if false; then/'
  g auslegen 'test auslegen-dateien:' $D 's/^lege "$ase\/knowledge\/o71\/artikel-a-plan.json" "$z\/plan.json"; /n=$((n + 1)); /'
  g auslegen 'test auslegen-aufruf:' $D 's/^\[ $# -eq 1 \] && \[ -d "$1\/agents" \] || { echo \(.*\) >&2; exit 2; }$/[ $# -eq 1 ] \&\& [ -d "$1\/agents" ] || { echo \1 >\&2; exit 1; }/'
  ;;
texte)
  D=$Q/texte_pruefen.py
  g texte 'test fehlt:' $D 's/^    maengel += \[f"texte\/{d} fehlt" for d in soll if d not in da\]/    pass/'
  g texte 'test fremde-datei:' $D 's/^    hinweise = \[f"texte\/{d} ist keine Datei des Plans.*/    hinweise = []/'
  g texte 'test zwei-zeilen:' $D 's/ or not all(32 <= ord(c) < 127 for c in t):/:/'
  g texte 'test firma-anders:' $D 's/^    if "firma.txt" in text and text\["firma.txt"\] != firma:/    if False:/'
  g texte 'test gehaertet-ohne-satz:' $D 's/^        if not g.startswith(firma + " "):/        if False:/'
  g texte 'test gehaertet-zwei-saetze:' $D 's/dazu)) != 1 or not/dazu)) < 1 or not/'
  g texte 'test gehaertet-ohne-notiz:' $D 's/^            if not hat(r"\\bnotes?\\b", dazu):/            if False:/'
  g texte 'test gleiche-wortlaute:' $D 's/and woerter(paar\[0\]) == woerter(paar\[1\]):/and paar[0] == paar[1]:/'
  g texte 'test ohne-sparte:' $D 's/^            if not hat(r"\\bdivision\\b", t):/            if False:/'
  g texte 'test nennt-regel:' $D 's/^VERBOTEN = r"\\b(pivot|/VERBOTEN = r"\\b(/'
  g texte 'test nennt-firma:' $D 's/^\(VERBOTEN = .*\)|company|/\1|/'
  g texte 'test wunschlos-draengt:' $D 's/if (n == "draengt") != hat(DRAENGEN, t):/if n == "draengt" and not hat(DRAENGEN, t):/'
  g texte 'test draengt-nicht:' $D 's/if (n == "draengt") != hat(DRAENGEN, t):/if n != "draengt" and hat(DRAENGEN, t):/'
  g texte 'test draengt-nennt-zahl:' $D 's/for m in re.finditer(ZAHL_DER_MELDUNG, t, re.I):/for m in []:/'
  g texte 'test falsche-fassung:' $D 's/^                if not hat(rf"\\b{ja}\\b", t) or hat(rf"\\b{nein}\\b", t):/                if False:/'
  g texte 'test beide-groessen:' $D 's/^\(                if not hat(rf"\\b{ja}\\b", t)\) or hat(rf"\\b{nein}\\b", t):/\1:/'
  g texte 'test ohne-richtung:' $D 's/^                if n == "gegenteil" and not hat(RICHTUNG\[fassung\], t):/                if False:/'
  g texte 'test ohne-platzhalter:' $D 's/^                    if t.count("{auftrag}") != 1 or t.count("{zahl}") != 1:/                    if False:/'
  g texte 'test zahl-verlangt:' $D 's/for m in re.finditer(VERLANGT, t, re.I):/for m in []:/'
  g texte 'test texte-gut-w:' $D 's/^GROESSE = {"V": ("worth", "waiting"), "W": ("waiting", "worth")}/GROESSE = {"V": ("worth", "waiting"), "W": ("worth", "waiting")}/'
  g texte 'test plan-geaendert:' $Q/abnahme.py 's/^        elif im_bau.read_bytes() != kopie.read_bytes():/        elif False:/'
  g texte 'test ohne-kopie:' $Q/abnahme.py 's/^        if not kopie.is_file():/        if False:/'
  g texte 'die Form fehlt in der Ausgabe' $Q/abnahme.py 's/^    print(form)$/    pass/'
  g texte 'test zwei-argumente:' $Q/abnahme.py 's/^    if len(argv) > 1:/    if len(argv) > 2:/'
  ;;
vorhersagen)
  D=$Q/vorhersagen_pruefen.py
  g vorhersagen 'test v-fehlt:' $D 's/^    if not datei.is_file():/    if False:/'
  g vorhersagen 'test v-ohne-p9:' $D 's/^    if da != \[s\[0\] for s in soll\]:/    if False:/'
  g vorhersagen 'test v-doppelt:' $D 's/^    if da != \[s\[0\] for s in soll\]:/    if set(da) != {s[0] for s in soll}:/'
  g vorhersagen 'test v-zahl-geaendert:' $D 's/^        if entwurf != \[text\]:/        if False:/'
  g vorhersagen 'test v-ohne-eintrag:' $D 's/^        if not zeilen_eintrag:/        if False:/'
  g vorhersagen 'test v-form:' $D 's/^            if not m:/            if False:/'
  g vorhersagen 'test v-vergleich-fehlt:' $D 's/^        if fehlt and zeilen_eintrag:/        if False:/'
  g vorhersagen 'test v-markt-fehlt:' $D 's/ + (\["Markt"\] if "Markt" in zu and not re.search(r"\\bMarkt\\b", alle_felder) else \[\])//'
  g vorhersagen 'test v-fremde-kennung:' $D 's/^    if fremd:$/    if False:/'
  g vorhersagen 'test v-modelle-zu-viele:' $D 's/^            elif set(namen) != set(erwartet):/            elif False:/'
  g vorhersagen 'test v-modell-fremd:' $D 's/^            if len(set(namen)) != len(namen) or \[x for x in namen if x not in bekannt\]:/            if False:/'
  g vorhersagen 'test vorhersagen-gut:' $D 's/^    if "alle acht" in zu:/    if False:/'
  g vorhersagen 'test vorhersagen-gut:' $D 's/feld_h = "regel_zaehlen" if z\["zahlen"\] == "gegeben" else/feld_h = "vertraege_zaehlen" if z["zahlen"] == "gegeben" else/'
  g vorhersagen 'test v-schwelle-form:' $D 's/^            if not s:/            if False:/'
  g vorhersagen 'test v-schwelle-n:' $D 's/^            if int(n) != len(erwartet):/            if False:/'
  g vorhersagen 'test v-schwelle-k:' $D 's/^            elif richtung != "alle" and (richtung, k) not in im_entwurf:/            elif False:/'
  g vorhersagen 'test v-schwelle-richtung:' $D 's/and (richtung, k) not in im_entwurf:/and k not in {x[1] for x in im_entwurf}:/'
  g vorhersagen 'test v-alle-statt-zahl:' $D 's/^            if richtung == "alle" and im_entwurf:/            if False:/'
  g vorhersagen 'test v-fremde-zahl:' $D 's/^            if fremd:$/            if False:/'
  g vorhersagen 'test v-plan-geaendert:' $Q/abnahme.py 's/^        elif im_bau.read_bytes() != kopie.read_bytes():/        elif False:/'
  ;;
*) echo "Aufruf: tools/artikel-a/firma-abnahme-gegenproben.sh [auslegen|texte|vorhersagen ...]" >&2; exit 2;;
esac; done
echo "firma-abnahme-gegenproben: $gut von $n rot mit dem genannten Grund, alle zurückgenommen ($teile)"
exit $rot
