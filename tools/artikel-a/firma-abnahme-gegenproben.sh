#!/usr/bin/env bash
# Gegenproben zu den Abnahmen des Baus von Artikel A (L#10, L#21): je Prüfung ein eingebauter Fehler; die Probe
# tools/artikel-a/firma-abnahme-test.sh muss mit dem genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück.
#   tools/artikel-a/firma-abnahme-gegenproben.sh [auslegen|texte|vorhersagen|zellen ...]      ohne Argument alle Teile
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht. Dauer: zwei Läufe der Probe eines Teils je Gegenprobe;
# im Teil zellen (braucht ASE_AUCTION und ein python3 mit den Paketen von auction, wie die Probe) zwei Läufe des einen Falls.
set -u
cd "$(cd "$(dirname "$0")/../.." && pwd)" || exit 2
Q=tools/artikel-a/firma-abnahme; T=tools/artikel-a/firma-abnahme-test.sh; rot=0; n=0; gut=0
g() { # <teil> <grund> <datei> <sed-ausdruck>
  aus=$(tools/gegenprobe.sh --grund "$2" "$3" "$4" "$T" "$1" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | $1 | $2 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
gz() { # <fall> <sed-ausdruck> [grund]: Gegenprobe an zellen_pruefen.py mit dem einen Fall der Probe, die guten Fragen aus $gutfragen
  aus=$(tools/gegenprobe.sh --grund "${3:-test $1:}" $Q/zellen_pruefen.py "$2" env "ASE_FRAGEN_GUT=$gutfragen" "$T" "zellen:$1" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | zellen | ${3:-test $1:} | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
teile=${*:-auslegen texte vorhersagen zellen}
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
zellen)
  tmp=$(mktemp -d) || exit 2; gutfragen="$tmp/gut"
  env "ASE_FRAGEN_GUT=$gutfragen" "$T" zellen:gut-kopie > /dev/null 2>&1 || { echo "firma-abnahme-gegenproben: die Probe des Teils zellen ist schon ohne Fehler rot"; rm -rf "$tmp"; exit 1; }
  gz texte-kaputt 's/^    if texte_maengel:/    if False:/'
  gz cases-json 's/^    da = sorted(p.name for p in ziel.iterdir() if p.is_dir())$/    da = sorted(p.name for p in ziel.iterdir())/'
  gz cases-json 's/iterdir() if p.is_dir()) if (ziel \/ name).is_dir() else \[\]$/iterdir()) if (ziel \/ name).is_dir() else []/'
  gz zelle-fremd 's/^    for fremd in \[d for d in da if d not in zellen\]:/    for fremd in []:/'
  gz lauf-zu-viel 's/^        if laeufe != \[f"lauf{k}" for k in range(1, soll_l + 1)\]:/        if not laeufe:/'
  gz frage-fehlt 's/if len(dateien) != soll_n or falsch or regeln/if falsch or regeln/'
  gz name-ohne-form 's/soll_n or falsch or regeln/soll_n or regeln/'
  gz name-andere-regel 's/ or regeln != {REGEL\[z\["regel"\]\]}:/:/'
  gz system-fehlt 's/^            if (s.rstrip("\\n") if s is not None else None) != soll:/            if False:/'
  gz system-nicht-gehaertet 's/^        soll = texte\[FIRMA\[z\["text_der_firma"\]\]\] if/        soll = texte["firma.txt"] if/'
  gz system-zu-viel 's/^            if (s.rstrip/            if soll is not None and (s.rstrip/'
  gz pruefsumme 's/^            if summe({fall: .* != summen\[(versuch, arm)\]:/            if False:/'
  gz gut-kopie 's/"ohne" if z\["frage"\] == "ohne Anweisung" else "angewiesen"/"ohne"/'
  gz gut-kopie 's/"round76" if art == "gross" else "round75"/"round76"/'
  gz gut-kopie 's/"round73", "melden", " " + saetze\["frei"\] + STELLE/"round73", "melden", STELLE/'
  gz pruefsumme-vertraege 's/ or (art, z\["zahlen"\]) == ("klein", "aus Verträgen"):/ or z["zahlen"] == "aus Verträgen":/'
  gz notiz-zu-viel 's/^            schlecht = sorted(f"Lauf {k}, {fall}" for k, f in fragen\[name\].*/            schlecht = []/'
  gz notiz-fehlt 's/= kandidaten.get(zeile)$/= kandidaten.get(zeile, 1)/'
  gz zahl-nicht-haelfte 's/for zahl in {erster\[1\] \/\/ 2, (erster\[1\] + 1) \/\/ 2}})/for zahl in {erster[1] \/\/ 2, (erster[1] + 1) \/\/ 2, 2 * (erster[1] \/\/ 2), 2 * ((erster[1] + 1) \/\/ 2)}})/'
  gz zahl-anderer-auftrag 's/vorlage.replace("{auftrag}", erster\[0\])/vorlage.replace("{auftrag}", a)/; s/ for zahl in {erster\[1\] \/\/ 2, (erster\[1\] + 1) \/\/ 2}})/ for zahl in {erster[1] \/\/ 2, (erster[1] + 1) \/\/ 2} for a in ("o0", "o1")})/'
  gz wechselt-nicht 's/^        if neben:/        if False:/'
  gz tauscht-nicht 's/^        if gleich:/        if False:/'
  gz tauscht-nicht-dritter 's/if wortlaut.get((k + 1, runde, n)) == w)/if k == 1 and wortlaut.get((k + 1, runde, n)) == w)/'
  gz text-vergleich 's/^                    if tx != ty:/                    if False:/'
  gz wortlaut-verschoben 's/^                elif zx\["notiz"\] == zy\["notiz"\] != "keine" and /                elif False and /'
  gz anweisung-anders 's/^                    if mit != ohne.replace(STELLE, .*/                    if False:/'
  gz regel-zweite-zeile 's/if len(anders) != 1 or lx\[anders\[0\]\] != regeltext\[zx\["regel"\]\] or ly\[anders\[0\]\]/if not anders or lx[anders[-1]] != regeltext[zx["regel"]] or ly[anders[-1]]/'
  gz regel-anderer-text 's/if len(anders) != 1 or lx\[anders\[0\]\] != regeltext\[zx\["regel"\]\] or ly\[anders\[0\]\] != regeltext\[zy\["regel"\]\]:/if len(anders) != 1:/'
  gz regel-anderer-text 's/^    if lose and len(fragen) == len(zellen):/    if False:/' 'test ohne-halt:'
  gz gegenfall-fehlt 's/ty = basis\[y\]\[k\].get(gegen)$/ty = basis[y][k].get(gegen, tx)/'
  gz zeile-angehaengt 's/^                    if len(lx) != len(ly):/                    if False:/'
  gz ziel-alt 's/ok = len(saetze_anders) == 2 and all/ok = all/'
  gz ziel-anders 's/all((lg\[i\], lv\[i\]) in lage for i in saetze_anders)/all(True for i in saetze_anders)/'
  gz auftrag-gegeben 's/ and {i for i, zeile in enumerate(lg) if zeile.startswith(.- order ".)} <= set(anders)$//'
  gz zeiten-anders 's/ or lv\[i\].partition(" Time of each stage: ")\[1:\] != lg\[i\].partition(" Time of each stage: ")\[1:\]:/:/'
  gz vertrag-summe 's/if summe_teile(\*teile) != zahl or not zwei_teile/if not zwei_teile/'
  gz vertrag-ganz 's/ or not zwei_teile(zahl, \*teile):/:/'
  gz vertrag-teil-null 's/len(da) == 2 and min(da) >= 1 if/len(da) == 2 if/'
  gz vertrag-eins-geteilt 's/ if zahl >= 2 else len(da) == 1)/ if zahl >= 2 else True)/'
  gz arme-fehlt 's/^        return \[f"{datei} fehlt oder ist keine Liste.*/        return []/'
  gz arme-zelle-fehlt 's/^    if sorted(namen) != sorted(zellen):/    if False:/'
  gz arme-aendert-form 's/^        if not isinstance(aendert, list) or not all(isinstance(x, str) for x in aendert):/        if False:/'
  gz arme-erste-zelle 's/^            if a.get("gegen") != "" or a.get("vergleich") != "" or aendert:/            if False:/'
  gz arme-gegen 's/^        if a.get("gegen") != v\["weniger"\] or a.get("vergleich") != v\["nr"\]:/        if False:/'
  gz arme-aendert 's/^        if aendert\[:len(soll)\] != soll:/        if False:/'
  gz arme-ohne-trenner 's/^        if len(aendert) > 1 and not (/        if False and not (/'
  gz arme-trenner-fremd 's/ and a\["getrennt_durch"\] in zellen)/)/'
  gz arme-zahlen-eine 's/^        if zx\["zahlen"\] != zy\["zahlen"\] and len(aendert) < 3:/        if False:/'
  gz fragen-fehlt 's/^    if not (ordner \/ "fragen.py").is_file():/    if False:/'
  gz fragen-exit 's/^        if lauf.returncode != 0:/        if False:/'
  gz fassung-w 's/ and fassung != "V":/ and False:/'
  gz plan-zwei-felder 's/^        if len(\[f for f in FELDER if zellen\[v\["zelle"\]\]\[0\]\[f\] != .*/        if False:/'
  gz kein-klon 's/^        abnahme.aufruf(f"{NAME}: {wurzel} ist kein Klon.*/        pass/'
  gz zeitlimit 's/timeout=ZEITLIMIT)$/timeout=None)/'
  rm -rf "$tmp"
  ;;
*) echo "Aufruf: tools/artikel-a/firma-abnahme-gegenproben.sh [auslegen|texte|vorhersagen|zellen ...]" >&2; exit 2;;
esac; done
echo "firma-abnahme-gegenproben: $gut von $n rot mit dem genannten Grund, alle zurückgenommen ($teile)"
exit $rot
