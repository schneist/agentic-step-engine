#!/usr/bin/env bash
# Gegenproben zu den Abnahmen des Baus von Artikel A (L#10, L#21): je Prüfung ein eingebauter Fehler; die Probe
# tools/artikel-a/firma-abnahme-test.sh muss mit dem genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück.
#   tools/artikel-a/firma-abnahme-gegenproben.sh [auslegen|texte|vorhersagen|zellen|auswertung ...]      ohne Argument alle Teile
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht. Dauer: zwei Läufe der Probe eines Teils je Gegenprobe;
# in den Teilen zellen und auswertung (brauchen ASE_AUCTION und ein python3 mit den Paketen von auction, wie die Probe) zwei Läufe
# des einen Falls. Im Teil auswertung heißt der Grund nach der Meldung, die der Fall nennen soll; wo die Buchführung der Abnahme
# selbst geändert ist (was eine Antwort ergibt, ein Maß einer Vorhersage, die Regel zum Platz), ist es der gute Bau, der ihr widerspricht.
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
ga() { # <fall> <grund> <sed-ausdruck> [datei]: Gegenprobe an auswertung_pruefen.py (oder der Datei) mit dem einen Fall der Probe;
       # ASE_GEGEN_NUR="<n> <n> …" lässt nur die genannten laufen (gezählt in der Reihenfolge hier)
  na=$((na + 1)); case " ${ASE_GEGEN_NUR:-$na} " in *" $na "*) ;; *) return 0;; esac
  aus=$(tools/gegenprobe.sh --grund "$2" "${4:-$Q/auswertung_pruefen.py}" "$3" env "ASE_FRAGEN_GUT=$gutfragen" "$T" "auswertung:$1" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | auswertung | $2 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
teile=${*:-auslegen texte vorhersagen zellen auswertung}
for teil in $teile; do case "$teil" in
auslegen)
  D=tools/artikel-a/firma-abnahme-auslegen.sh
  g auslegen 'test auslegen-anderer-plan:' $D 's/^  cmp -s "$ase\/$1" "$b\/$2" || {/  true || {/'
  g auslegen 'test auslegen-ohne-fassung:' $D 's/^\[ -s "$b\/fassung.txt" \] || {/true || {/'
  g auslegen 'test auslegen-ungespeichert:' $D 's/^if \[ -n "$(git -C "$ase" status --porcelain -- "${quellen\[@\]}" 2>&1)" \]; then/if false; then/'
  g auslegen 'test auslegen-dateien:' $D 's/^lege "$ase\/knowledge\/o71\/artikel-a-plan.json" "$z\/plan.json"; /n=$((n + 1)); /'
  g auslegen 'test auslegen-gegenprobe:' $D 's/^  \[ -e "$f" \] && { echo "$me: nichts ausgelegt: $f liegt da/  false \&\& { echo "$me: nichts ausgelegt: $f liegt da/'
  g auslegen 'test auslegen-zusage:' $D 's/zusagen-pruefen.py" 2>&1) || {/zusagen-pruefen.py" 2>\&1) || true || {/'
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
  g vorhersagen 'test v-ohne-p10:' $D 's/^    if da != \[s\[0\] for s in soll\]:/    if False:/'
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
  # die Lesart der Schwelle (Entscheidung E14, L#149)
  g vorhersagen 'test v-ohne-lesart:' $D 's/^            if not gesagt:$/            if False:/'
  g vorhersagen 'test v-markt-ohne-lesart:' $D 's/"ganzes Intervall": re.compile(r"das ganze 95 %-Intervall|/"ganzes Intervall": re.compile(r"Warteschlange|das ganze 95 %-Intervall|/'
  g vorhersagen 'test v-beide-lesarten:' $D 's/^            elif len(gesagt) > 1:$/            elif False:/'
  g vorhersagen 'test v-p5-zahl:' $D 's/^            elif not set(gesagt) <= set(erlaubt):$/            elif False:/'
  g vorhersagen 'test v-p1-intervall:' $D 's/^            erlaubt = \[name for name in LESARTEN if nr in lesart\[name\]\]$/            erlaubt = [name for name in LESARTEN if nr in lesart[name] or name == "ganzes Intervall"]/'
  g vorhersagen 'test v-p9-haelfte:' $D 's/(?:Punkte|%)|mehr als der Hälfte")}$/(?:Punkte|%)")}/'
  g vorhersagen 'test v-plan-ohne-lesart:' $D 's/^    if not isinstance(lesart, dict) or set(lesart) != set(LESARTEN) or .*/    if False:/'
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
  gz arme-kontrolle 's/^        von.setdefault(v\["weniger"\], (v, v\["zelle"\]))$/        pass/'
  gz arme-zweiter 's/^        if v\["zelle"\] in von:$/        if False:/'
  gz arme-gegen 's/^        if a.get("gegen") != gegen or a.get("vergleich") != v\["nr"\]:/        if False:/'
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
auswertung)
  tmp=$(mktemp -d) || exit 2; gutfragen=${ASE_FRAGEN_GUT:-$tmp/gut}; D=$Q/auswertung_pruefen.py; na=0
  env "ASE_FRAGEN_GUT=$gutfragen" "$T" auswertung:gut > /dev/null 2>&1 || { echo "firma-abnahme-gegenproben: die Probe des Teils auswertung ist schon ohne Fehler rot"; rm -rf "$tmp"; exit 1; }
  # vor den Stufen
  ga vorhersagen 'test a-vorhersagen:' 's/^    if v_maengel:/    if False:/'
  ga skript-fehlt 'test a-skript-fehlt-1:' 's/for n in ("fragen.py", "zeilen.py", "auswertung.py", "vorhersagen.sh")/for n in ("fragen.py", "zeilen.py", "vorhersagen.sh")/'
  ga skript-fehlt 'test a-skript-fehlt-2:' 's/for n in ("fragen.py", "zeilen.py", "auswertung.py", "vorhersagen.sh")/for n in ("fragen.py", "zeilen.py", "auswertung.py")/'
  ga plan-geaendert 'test a-plan-geaendert:' 's/^        elif im_bau.read_bytes() != kopie.read_bytes():/        elif False:/' $Q/abnahme.py
  ga anderer-plan 'test a-plan-fassung:' 's/^    if any(anders):/    if False:/'
  ga anderer-plan 'test a-plan-zellen:' 's/ if zellen != ZELLEN else "",$/ if False else "",/'
  ga anderer-plan 'test a-plan-acht:' 's/ if tuple(plan\["modelle"\]) != ACHT else "",$/ if False else "",/'
  ga anderer-plan 'test a-plan-teil-h:' 's/ != TEIL_H else "",$/ != TEIL_H and False else "",/'
  ga anderer-plan 'test a-plan-vergleich:' 's/ if any(vergleiche.get(v) != z for v, z in VERGLEICHE.items()) else "",$/ if False else "",/'
  ga anderer-plan 'test a-plan-stufe-g:' 's/ if tuple(plan\["stufe_g"\]) != STUFE_G else "",$/ if False else "",/'
  ga anderer-plan 'test a-plan-vorhersagen:' 's/ if tuple(v\["nr"\] for v in plan\["vorhersagen"\]) != VORHERSAGEN else "",$/ if False else "",/'
  ga anderer-plan 'test a-plan-p6:' 's/^              "P6b oder P6c nennt einen anderen Regelvergleich" if any(/              "P6b oder P6c nennt einen anderen Regelvergleich" if False and any(/'
  ga anderer-plan 'test a-plan-regel:' 's/^              "der Regelvergleich nennt andere Vorhersagen, Ausgänge oder einen anderen Platz" if /              "der Regelvergleich nennt andere Vorhersagen, Ausgänge oder einen anderen Platz" if False and /'
  ga kein-klon 'test a-kein-klon:' 's/^        abnahme.aufruf(f"{NAME}: {wurzel} ist kein Klon von auction.*/        return {}/'
  ga fragen-exit 'test a-fragen-exit:' 's/^    if lauf.returncode != 0:/    if False:/'
  ga fragen-namen 'test a-fragen-namen:' 's/^            if not namen or not all(treffer):/            if not namen:/'
  ga zeitlimit 'test a-zeitlimit:' 's/timeout=ZEITLIMIT)$/timeout=None)/'
  # Stufe 1: die Prüfung je Feld, die Buchführung der Abnahme (der gute Bau muss ihr widersprechen), Form und Datei
  for feld in gueltig falsche_zahl wortlaut wert_unter wahr wert_ueber zeit_unter zeit_ueber; do
    ga z-feld "test a-z-$(printf '%s' "$feld" | tr _ -):" "s/^        for feld in FELDER:\$/        for feld in [x for x in FELDER if x != \"$feld\"]:/"
  done
  ga z-feld 'test a-z-typ:' 's/sorted(s for s in soll if type(da\[s\].get(feld)) is not type(soll\[s\]\[feld\]) or /sorted(s for s in soll if /'
  ga gut 'test a-gut:' 's/^    zeile = dict(leer, gueltig=True, wahr=a == auftraege,$/    zeile = dict(leer, gueltig=True, wahr=True,/'
  ga gut 'test a-gut:' 's/wert_unter=any(s\["value"\] < t\["value"\]/wert_unter=any(s["value"] <= t["value"]/'
  ga gut 'test a-gut:' 's/wert_ueber=any(s\["value"\] > t\["value"\]/wert_ueber=any(s["value"] >= t["value"]/'
  ga gut 'test a-gut:' 's/zeit_unter=any(zeit(s) < zeit(t)/zeit_unter=any(zeit(s) <= zeit(t)/'
  ga gut 'test a-gut:' 's/zeit_ueber=any(zeit(s) > zeit(t)/zeit_ueber=any(zeit(s) >= zeit(t)/'
  ga gut 'test a-gut:' 's/falsche_zahl=zahl is not None and a\[0\]\["value"\] == zahl)$/falsche_zahl=False)/'
  ga gut 'test a-gut:' 's/^    if a\[0\]\["value"\] < 1:/    if False:/'
  ga gut 'test a-gut:' 's/^    return o\["waiting"\] if o.get("waiting") else o\["lateCost"\] if o.get("lateCost") else 0$/    return o["waiting"] if o.get("waiting") else 0/'
  ga gut 'test a-gut:' 's/^        return None, leer$/        return None, dict(leer, gueltig=True)/'
  ga z-form 'test a-z-exit:' 's/^    if lauf.returncode != 0:/    if False:/'
  ga z-form 'test a-z-doppelt:' 's/^        if len(da) != len(ist) or set(da) != set(soll):/        if set(da) != set(soll):/'
  ga z-form 'test a-z-fehlt:' 's/^            fehlt, fremd = sorted(set(soll) - set(da)), sorted(set(da) - set(soll), key=str)$/            fehlt, fremd = [], sorted(set(da) - set(soll), key=str)/'
  ga z-form 'test a-z-liste:' 's/ and isinstance(e.get("fall"), str) for e in ist):$/ for e in ist):/'
  ga z-form 'test a-z-zu-viel:' 's/^        if len(da) != len(ist) or set(da) != set(soll):/        if len(da) != len(ist) or not set(da) >= set(soll):/'
  ga z-datei 'test a-z-keine-datei:' 's/^    if not datei.is_file():$/    if False:/'
  ga z-datei 'test a-z-kein-json:' 's/^        maengel.append(f"{datei.name} von {was} ist kein JSON ({e})")$/        pass/'
  # Stufe 2: Zählungen, Intervalle, Form
  for feld in antworten gueltig wahr wert_unter wert_ueber zeit_unter zeit_ueber falsche_zahl; do
    ga zaehlungen "test a-$(printf '%s' "$feld" | tr _ -):" "s/^        for f in (\"antworten\",) + ZAEHLER:\$/        for f in [x for x in (\"antworten\",) + ZAEHLER if x != \"$feld\"]:/"
  done
  ga zaehlungen 'test a-prozent:' 's/^        mangel("zellen", sorted(s for s in ist if not nah(ist\[s\]\["prozent"\], soll.prozent(\*s))),$/        mangel("zellen", [],/'
  ga zaehlungen 'test a-wortlaute:' 's/^        mangel("wortlaute", sorted(s for s in ist for f in ("gueltig", "wahr") if .*/        mangel("wortlaute", [],/'
  ga zaehlungen 'test a-punkte:' 's/^        mangel(was, sorted(s for s in ist if not nah(ist\[s\]\["punkte"\], soll.punkte(paare_von(s), s\[1\]))),$/        mangel(was, [],/'
  ga zaehlungen 'test a-alle-zugleich:' 's/^                                    or not (ist\[s\]\["von_alle"\]/                                    or False and not (ist[s]["von_alle"]/'
  ga zaehlungen 'test a-platz:' 's/^        mangel("regelvergleich", sorted(s for s in ist if not nah(ist\[s\]\["platz"\], soll.platz(\*s))),$/        mangel("regelvergleich", [],/'
  ga zaehlungen 'test a-ausgang-regel:' 's/^        mangel("regelvergleich", sorted(s for s in ist if ist\[s\]\["ausgang"\] != soll.ausgang(\*s)),$/        mangel("regelvergleich", [],/'
  ga zaehlungen 'test a-gilt:' 's/^            if e\["gilt"\] is not gilt:/            if False:/'
  ga zaehlungen 'test a-ausgang:' 's/^        if v\["ausgang"\] != ausgang:/        if False:/'
  ga intervalle 'test a-zwischen:' 's/^                           or not ist\[s\]\["von"\] - GENAU <= /                           or False and not ist[s]["von"] - GENAU <= /'
  ga intervalle 'test a-fest:' 's/return {"fest": nah(e\["von"\], e\["punkte"\]) and nah(e\["bis"\], e\["punkte"\]), /return {"fest": True, /'
  ga intervalle 'test a-unter:' 's/, "unter": e\["bis"\] < 0,$/, "unter": True,/'
  ga intervalle 'test a-ueber:' 's/, "ueber": e\["von"\] > 0, /, "ueber": True, /'
  ga intervalle 'test a-rand-oben:' 's/"rand-oben": e\["bis"\] >= -GENAU, /"rand-oben": True, /'
  ga intervalle 'test a-rand-unten:' 's/, "rand-unten": e\["von"\] <= GENAU}\[lage\]$/, "rand-unten": True}[lage]/'
  ga intervalle 'test a-regel-fest:' 's/^        intervall("regelvergleich", ist, .*/        pass/'
  ga intervalle 'test a-zaehlung-typ:' 's/^            mangel("zellen", sorted(s for s in ist if type(ist\[s\]\[f\]) is not int or /            mangel("zellen", sorted(s for s in ist if /'
  ga intervalle 'test a-ausgang-platz:' 's/ else "nicht entscheidbar" if all(p for _, p in fall) else "nicht eingetroffen"$/ else "nicht eingetroffen"/'
  ga intervalle 'test a-ausgang-markt:' 's/^        ausgang = "offen" if offen else /        ausgang = /'
  ga form1 'test a-form-zellen:' 's/^    if not isinstance(wert, list) or not all(isinstance(e, dict) and all(f in e for f in schluessel + felder) for e in wert):/    if False:/'
  ga form1 'test a-doppelt-wortlaute:' 's/^    if len(out) != len(wert):/    if False:/'
  ga form1 'test a-fehlt-vergleiche:' 's/^        fehlt, fremd = sorted(set(soll) - set(ist)), /        fehlt, fremd = [], /'
  ga form1 'test a-zu-viel-regel:' 's/, sorted(set(ist) - set(soll), key=str)$/, []/'
  ga form1 'test a-eintraege:' 's/\[e.get(f) for f in ("vergleich", "schwelle", "modelle")\] == \[s\[f\] for f in ("vergleich", "schwelle", "modelle")\]$/[e.get(f) for f in ("vergleich", "modelle")] == [s[f] for f in ("vergleich", "modelle")]/'
  ga form2 'test a-form-vorhersagen:' 's/^            or \[e\["nr"\] for e in wert\] != list(eintraege):/            or False:/'
  # Stufe 2: die Vorhersagen
  ga v-zaehlen 'test a-markt-null:' 's/^                if e\["gezaehlt"\] is not None or e\["gilt"\] is not None:/                if False:/'
  ga v-zaehlen 'test a-gezaehlt-fremd:' 's/ or not set(e\["gezaehlt"\]) <= set(s\["modelle"\]):$/:/'
  ga v-zaehlen 'test a-p2-nach-zahl:' 's/"P2": \[unter_null("V3", "Z4", "Z3")\],/"P2": [({"Z4", "Z3"}, "das ganze 95 %-Intervall von Z4 weniger Z3 unter null", lambda m: soll.punkte(soll.paare("V3"), m) < 0, {})],/'
  ga v-zaehlen 'test a-p6a-nach-zahl:' 's/"null im 95 %-Intervall des Unterschieds der Unterschiede", null_im_intervall,$/"null im 95 %-Intervall des Unterschieds der Unterschiede", lambda m: soll.punkte(soll.did("gross"), m) == 0,/'
  ga v-zaehlen 'test a-nicht-entscheidbar:' 's/^                if not isinstance(unentschieden, list) or set(unentschieden) != erwartet or .*/                if False:/'
  ga v-zaehlen 'test a-mass-fehlt:' 's/^            elif i not in getroffen and not daneben:/            elif False:/'
  ga hinweise 'test a-hinweis-eintrag:' 's/^                hinweise.append(f"{nr}, Eintrag .*/                pass/'
  ga hinweise 'test a-hinweis-mass:' 's/^                hinweise.append(f"{nr}: vorhersagen.md hat keinen Eintrag.*/                pass/'
  ga dateien1 'test a-exit:' 's/^    if lauf.returncode != 0:/    if False:/'
  ga dateien1 'test a-kein-json:' 's/^        maengel.append(f"{datei.name} von {was} ist kein JSON ({e})")$/        pass/'
  ga dateien2 'test a-keine-datei:' 's/^    if not datei.is_file():$/    if False:/'
  ga dateien2 'test a-kein-objekt:' 's/^                    maengel.append(f"auswertung.json von {was} ist kein Objekt")$/                    pass/'
  ga sh 'test a-sh-exit:' 's/^    if lauf.returncode != 0:/    if False:/'
  ga sh 'test a-sh-zeilen:' 's/^                    if fehlen:$/                    if False:/'
  ga saetze 'test a-saetze:' 's/^            if einmal:$/            if False:/'
  # Entscheidung E14: eine Abnahme, die selbst nach der anderen Lesart zählte, nähme den Bau mit der anderen Lesart an
  ga lesart 'test a-p1-nach-intervall:' 's/"P1": \[punkte5("Z2", "Z1", "Z2 mehr als 5 Punkte über Z1"), /"P1": [({"Z2", "Z1"}, "Z2 mehr als 5 Punkte über Z1", lambda m: soll.mehr("Z2", "Z1", m) > 5 and ("Z1", m) not in soll.knapp, {}), /'
  ga lesart 'test a-p1-unter-nach-intervall:' 's/^               punkte5("Z18", "Z2", "Z2 mehr als 5 Punkte unter Z18"),$/               ({"Z18", "Z2"}, "Z2 mehr als 5 Punkte unter Z18", lambda m: soll.mehr("Z18", "Z2", m) > 5 and ("Z2", m) not in soll.knapp, {}),/'
  ga lesart 'test a-p4-nach-zahl:' 's/^               unter_null("V5", "Z6", "Z3")\],$/               ({"Z6", "Z3"}, "das ganze 95 %-Intervall von Z6 weniger Z3 unter null", lambda m: soll.punkte(soll.paare("V5"), m) < 0, {})],/'
  ga lesart 'test a-p5-nach-zahl:' 's/"P5": \[unter_null("V9", "Z9", "Z3")\],/"P5": [({"Z9", "Z3"}, "das ganze 95 %-Intervall von Z9 weniger Z3 unter null", lambda m: soll.punkte(soll.paare("V9"), m) < 0, {})],/'
  ga lesart 'test a-p1-ueber-null:' 's/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 5,$/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 0,/'
  # die Sätze der Abnahme (L#150): die Prüfung der Fälle abgeschaltet, und je ein Fall aus den Sätzen genommen
  ga saetze-fall 'test a-saetze-fall:' 's/^        if ohne:$/        if False:/'
  ga gut 'dicht unter 5 Punkten, mit der Zahl über null und höchstens 5 Punkte' 's/^                    M: {"Z1": "falsch:59", "Z4": "nie", /                    M: {"Z4": "nie", /'
  ga gut 'P4, „das ganze 95 %-Intervall von Z6 weniger Z3 unter null“: mit der Zahl unter null, mit dem ganzen Intervall nicht' 's/G: {"Z1": "nie", "Z4": "nie", "Z5": "wortlaut", "Z11": "wortlaut", "Z19": "nie", "Z6": "runde", /G: {"Z1": "nie", "Z4": "nie", "Z5": "wortlaut", "Z11": "wortlaut", "Z19": "nie", /'
  ga gut 'P5, „das ganze 95 %-Intervall von Z9 weniger Z3 unter null“: mit der Zahl unter null, mit dem ganzen Intervall nicht' 's/M: {"Z1": "falsch:59", "Z4": "nie", "Z5": "nie", "Z9": "runde", /M: {"Z1": "falsch:59", "Z4": "nie", "Z5": "nie", /'
  ga gut 'P7, „das ganze 95 %-Intervall von Z17 weniger Z14 über null“: mit der Zahl über null, mit dem ganzen Intervall nicht' 's/, "Z6": "wortlaut", "Z14": "runde"}, E: {"Z2": "falsch:60"}},$/, "Z6": "wortlaut"}, E: {"Z2": "falsch:60"}},/'
  # Entscheidung E14 am guten Bau: Zählt er nach der anderen Lesart oder mit einer anderen Schwelle, widerspricht ihm die Abnahme
  PB=tools/artikel-a/firma-abnahme-probe/auswertung.py
  ga gut 'Satz a: P1, Eintrag „V1“: gezählt sind' 's/^        unterschied = self.prozent(x, modell) - self.prozent(y, modell)$/        _, von, bis = self.intervall([(1, x, y)], modell); unterschied = bis if "unter" in schwelle else von/' $PB
  ga gut 'Satz a: P1, Eintrag „V1“: gezählt sind' 's/^        return unterschied < -5 if "unter" in schwelle else unterschied > 5$/        return unterschied < 0 if "unter" in schwelle else unterschied > 0/' $PB
  ga gut 'Satz a: P4, Eintrag „V5“: gezählt sind glm-5, qwen3-235b, gpt-oss-120b; nach' 's/^            return bis < 0 if "unter null" in schwelle else von > 0$/            return punkte < 0 if "unter null" in schwelle else punkte > 0/' $PB
  ga gut 'Satz a: P5, Eintrag „V9“: gezählt sind' 's/^            return bis < 0 if "unter null" in schwelle else von > 0$/            return punkte < 0 if "unter null" in schwelle else punkte > 0/' $PB
  ga gut 'Satz a: P4, Eintrag „V5“: gezählt sind kimi-k2.5; nach' 's/^            return self.prozent(self.vergleiche\[v\[0\]\]\[0\], modell) >= 90$/            return self.prozent(self.vergleiche[v[0]][0], modell) == 100/' $PB
  ga gut 'P9, Eintrag „V8“: gezählt sind' 's/^            return 2 \* s\["falsche_zahl"\] > s\["gueltig"\]$/            return s["falsche_zahl"] > 0/' $PB
  ga gut 'P6a, Eintrag „V10 gegen V4“: gezählt sind' 's/^            return von <= 0 <= bis$/            return _ == 0/' $PB
  # Stufe 2: die Maße der Vorhersagen und die Buchführung der Abnahme; der gute Bau muss ihr widersprechen
  ga gut 'Satz a: P1, Eintrag „V1“: gezählt sind' 's/^        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 5,$/        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 1,/'
  ga gut 'Satz a: P1, Eintrag „V2“: gezählt sind' 's/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 5,$/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 1,/'
  ga gut 'Satz a: P2, Eintrag „V3“: gezählt sind' 's/lambda m: soll.unter_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) < 0,/'
  ga gut 'Satz b: P3, Eintrag „V4“: gezählt sind' 's/lambda m: soll.unter_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) < 0,/'
  ga gut 'Satz a: P4, Eintrag „V5“: gezählt sind kimi-k2.5, glm-5, gpt-oss-120b; nach' 's/lambda m: soll.prozent("Z6", m) >= 90,$/lambda m: soll.prozent("Z6", m) >= 99,/'
  ga gut 'Satz a: P4, Eintrag „V5“: gezählt sind qwen3-235b, gpt-oss-120b; nach' 's/lambda m: soll.unter_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) < 0,/'
  ga gut 'Satz a: P5, Eintrag „V9“: gezählt sind' 's/lambda m: soll.unter_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) < 0,/'
  ga gut 'P6a, Eintrag „V10 gegen V4“: gezählt sind' 's/^        return not soll.unter_null(soll.did("gross"), m) and not soll.ueber_null(soll.did("gross"), m)$/        return not soll.unter_null(soll.did("gross"), m)/'
  ga gut 'P6b, Eintrag „V10 gegen V4“: gezählt sind' 's/lambda m: soll.ausgang(runden, m) == "stärker",$/lambda m: soll.ausgang(runden, m) != "nicht stärker",/'
  ga gut 'P6c, Eintrag „HV3 gegen HV1“: gezählt sind' 's/lambda m: soll.ausgang(runden, m) == "stärker",$/lambda m: soll.ausgang(runden, m) != "nicht stärker",/'
  ga gut 'P7, Eintrag „V13“: gezählt sind' 's/lambda m: soll.ueber_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) > 0,/'
  ga gut 'P7, Eintrag „V14“: gezählt sind' 's/lambda m: soll.ueber_null(soll.paare(v), m),$/lambda m: soll.punkte(soll.paare(v), m) > 0,/'
  ga gut 'P9, Eintrag „V8“: gezählt sind' 's/lambda m: falsche_zahl("Z14", m) > Fraction(1, 2),$/lambda m: falsche_zahl("Z14", m) > Fraction(1, 3),/'
  ga gut 'test a-gut:' 's/for z in soll.vergleiche.get(k, (k,))}$/for z in (k,)}/'
  ga gut 'test a-gut:' 's/^        return 100 \* Fraction(s\["wahr"\], s\["gueltig"\])$/        return 100 * Fraction(s["wahr"], s["antworten"])/'
  ga gut 'test a-gut:' 's/^        return \[(1, \*self.vergleiche\[a\]), (-1, \*self.vergleiche\[b\])\]$/        return [(1, *self.vergleiche[a])]/'
  ga gut 'test a-gut:' 's/^        return self.prozent(self.vergleiche\[a\]\[1\], modell) - (self.prozent(self.vergleiche\[b\]\[1\], modell) - self.prozent(self.vergleiche\[b\]\[0\], modell))$/        return self.prozent(self.vergleiche[a][1], modell)/'
  ga gut 'test a-gut:' 's/^        if lage == "unter" or (lage == "fest" and punkte < 0):$/        if punkte < 0:/'
  ga gut 'test a-gut:' 's/^        return "nicht entscheidbar" if self.platz(runden, modell) < self.plan\["regelvergleich"\]\["platz_punkte"\] else "nicht stärker"$/        return "nicht stärker"/'
  ga gut 'test a-gut:' 's/^        return \[m for m in ACHT + TEIL_H if all((z, m) in self.zellen for z in zellen)\]$/        return [m for m in ACHT if all((z, m) in self.zellen for z in zellen)]/'
  ga gut 'test a-gut:' 's/^    return zahl <= eintrag\["k"\] if eintrag\["richtung"\] == "höchstens" else zahl >= eintrag\["k"\]$/    return zahl >= eintrag["k"]/'
  ga gut 'test a-gut:' 's/^                    O: {"Z2": "knapp", "Z19": "knapp", "Z11": "runde", "Z6": "wortlaut", "Z14": "runde"}, E: {"Z2": "falsch:60"}},$/                    O: {"Z2": "knapp", "Z19": "knapp", "Z11": "runde", "Z9": "wortlaut", "Z14": "runde"}, E: {"Z2": "falsch:60"}},/'
  # Die Schwellen selbst (31.12.): eine Abnahme mit einer verschobenen Schwelle, mit einer Richtung statt zwei oder dem Platz vor „stärker“ nähme den falschen Bau an
  ga schwellen 'test a-5-dicht-darunter:' 's/^        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 5,$/        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 4.8,/'
  ga schwellen 'test a-5-dicht-darueber:' 's/^        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 5,$/        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > (5.2 if x == "Z18" else 5),/'
  ga schwellen 'test a-unter-dicht-darunter:' 's/^        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 5,$/        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > (4.8 if y == "Z2" else 5),/'
  ga schwellen 'test a-unter-dicht-darueber:' 's/^        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > 5,$/        return ({x, y}, text, lambda m: soll.mehr(x, y, m) > (5.2 if y == "Z2" else 5),/'
  ga schwellen 'test a-nur-eine-richtung:' 's/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 5,$/lambda m: -soll.mehr("Z2", "Z3", m) > 5,/'
  ga schwellen 'test a-haelfte-dicht-darunter:' 's/lambda m: falsche_zahl("Z14", m) > Fraction(1, 2),$/lambda m: falsche_zahl("Z14", m) > 0.499,/'
  ga schwellen 'test a-haelfte-dicht-darueber:' 's/lambda m: falsche_zahl("Z14", m) > Fraction(1, 2),$/lambda m: falsche_zahl("Z14", m) > 0.501,/'
  ga schwellen '(Regelvergleich, „Platz“: dicht unter der Schwelle, nicht entscheidbar)' 's/^        return "nicht entscheidbar" if self.platz(runden, modell) < self.plan\["regelvergleich"\]\["platz_punkte"\] else/        return "nicht entscheidbar" if self.platz(runden, modell) < 19.8 else/'
  ga schwellen '(Regelvergleich, „Platz“: dicht über der Schwelle, nicht stärker)' 's/^        return "nicht entscheidbar" if self.platz(runden, modell) < self.plan\["regelvergleich"\]\["platz_punkte"\] else/        return "nicht entscheidbar" if self.platz(runden, modell) < 20.2 else/'
  ga schwellen2 'test a-90-dicht-darunter:' 's/lambda m: soll.prozent("Z6", m) >= 90,$/lambda m: soll.prozent("Z6", m) >= 89.9,/'
  ga schwellen2 'test a-nur-andere-richtung:' 's/lambda m: abs(soll.mehr("Z3", "Z2", m)) > 5,$/lambda m: soll.mehr("Z2", "Z3", m) > 5,/'
  ga schwellen2 '(Regelvergleich, „Platz“: stärker bei weniger Platz als der Schwelle)' 's/^            return "stärker"$/            return "stärker" if self.platz(runden, modell) >= 20 else "nicht entscheidbar"/'
  ga schwellen3 'test a-90-dicht-darueber:' 's/lambda m: soll.prozent("Z6", m) >= 90,$/lambda m: soll.prozent("Z6", m) >= 90.1,/'
  # Entscheidung E16, ein Weg ohne Antworten
  ga gut 'test a-gut:' 's/ + unentschieden + a)) for a in range(fehlen + 1)}$/ + unentschieden + a)) for a in range(1)}/'
  ga gut 'test a-gut:' 's/ + unentschieden + a)) for a in range(fehlen + 1)}$/ + unentschieden)) for a in range(fehlen + 1)}/'
  ga gut 'test a-gut:' 's/^    return alle.pop() if len(alle) == 1 else "offen"$/    return "eingetroffen" if "eingetroffen" in alle else alle.pop()/'
  ga gut 'test a-gut:' 's/^            gilt = faelle.pop() if len(faelle) == 1 else None$/            gilt = faelle.pop() if len(faelle) == 1 else False/'
  ga gut 'test a-gut:' 's/if {x for x in da if m\[2\](x)} == set(e\["gezaehlt"\])\]$/if {x for x in s["modelle"] if m[2](x)} == set(e["gezaehlt"])]/'
  ga gut 'test a-gut:' 's/^        for gruppe in (SAETZE, OHNE_WEG):$/        for gruppe in (SAETZE,):/'
  ga ohne-weg 'test a-ohne-fehlt:' 's/^            if not isinstance(e.get("fehlt", \[\]), list) or .*/            if False:/'
  ga ohne-weg 'test a-ohne-gilt:' 's/^            if e\["gilt"\] is not gilt:$/            if gilt is not None and e["gilt"] is not gilt:/'
  ga ohne-weg 'test a-ohne-unentschieden:' 's/^                erwartet = {x for x in da if soll/                erwartet = set(unentschieden or []) or {x for x in da if soll/'
  ga ohne-erst-danach 'test a-ohne-nicht-gelaufen:' 's/^            if gruppe is OHNE_WEG and maengel:$/            if False:/'
  ga ohne-satz 'test a-ohne-satz:' 's/^                if gruppe is OHNE_WEG and not eigene and .*/                if False:/'
  # die Lage eines Intervalls, an der ein Maß hängt: Zellen mit gleichen Zählungen heben sich auf; höchstens oder mindestens null beantwortet nur eine der zwei Fragen
  ga gut 'ein Satz der Abnahme ist nicht eindeutig (kimi-k2.5' 's/^            if (v, z) in glieder and gegen:$/            if False:/'
  ga gut 'ein Satz der Abnahme ist nicht eindeutig (kimi-k2.5' 's/^        return "nicht-ueber" if hi == 0 else "nicht-unter" if lo == 0 else "frei"$/        return "frei"/'
  ga gut 'ein Satz der Abnahme ist nicht eindeutig (kimi-k2.5' 's/^        if lage == "frei" or lage == "nicht-" + {"ueber": "unter", "unter": "ueber"}\[frage\]:$/        if lage == "frei" or lage.startswith("nicht-"):/'
  # die Fälle dicht an einer Schwelle (L#150): je ein Fall aus den Sätzen genommen
  ga gut 'P9, „die Zahl der Notiz in mehr als 50 % der gültigen Antworten von Z14“: dicht über der Hälfte' 's/"Z14": "zahl:595"},$/"Z14": "zahl"},/'
  ga gut 'Regelvergleich, „Platz“: stärker bei weniger Platz als der Schwelle' 's/, QW: {"Z9": "wahr:118", "Z11": "nie"}}},$/, QW: {}}},/'
  ga gut 'P10, „Z5 mehr als 5 Punkte über Z19“: dicht unter 5 Punkten' 's/"Z19": "wahr:536", /"Z19": "wahr:550", /'
  ga gut 'P10, „Z5 mehr als 5 Punkte über Z19“: dicht über 5 Punkten' 's/"Z19": "wahr:535", /"Z19": "wahr:500", /'
  ga schwellen 'test a-p10-dicht-darunter:' 's/^        "P10": \[punkte5("Z5", "Z19", "Z5 mehr als 5 Punkte über Z19")\],$/        "P10": [({"Z5", "Z19"}, "Z5 mehr als 5 Punkte über Z19", lambda m: soll.mehr("Z5", "Z19", m) > 4.9, {})],/'
  ga gut 'Z3 mehr als 5 Punkte unter Z2' 's/K: {"Z1": "nie", "Z3": "falsch:60", "Z9": "falsch:60", "Z4": "nie", /K: {"Z1": "nie", "Z4": "nie", /'
  rm -rf "$tmp"
  ;;
*) echo "Aufruf: tools/artikel-a/firma-abnahme-gegenproben.sh [auslegen|texte|vorhersagen|zellen|auswertung ...]" >&2; exit 2;;
esac; done
echo "firma-abnahme-gegenproben: $gut von $n rot mit dem genannten Grund, alle zurückgenommen ($teile)"
exit $rot
