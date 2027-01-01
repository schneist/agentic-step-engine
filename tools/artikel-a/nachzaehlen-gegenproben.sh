#!/usr/bin/env bash
# Gegenproben zu nachzaehlen.py (L#10, L#21): je Rechnung und Vergleich ein eingebauter Fehler; tools/artikel-a/nachzaehlen-test.sh muss mit
# dem genannten Fall rot werden. tools/gegenprobe.sh nimmt jeden Fehler zurück. Ein Fehler in einer Rechnung fällt am guten Bau auf, der ihr
# dann widerspricht; ein ausgelassener Vergleich an dem Fall, dessen Abweichung er nennen soll.
#   ASE_AUCTION=<klon mit dem Bau> [ASE_NACHZAEHLEN_GUT=<ordner>] tools/artikel-a/nachzaehlen-gegenproben.sh
# ASE_GEGEN_NUR="<n> <n> …" lässt nur die genannten laufen (gezählt in der Reihenfolge hier), für mehrere Klone zugleich.
# Exit 0: jede Gegenprobe rot mit ihrem Grund. Exit 1: mindestens eine nicht.
set -u
cd "$(cd "$(dirname "$0")/../.." && pwd)" || exit 2
D=tools/artikel-a/firma-abnahme/nachzaehlen.py; T=tools/artikel-a/nachzaehlen-test.sh; rot=0; n=0; gut=0; na=0; weg=
if [ -z "${ASE_NACHZAEHLEN_GUT:-}" ]; then ASE_NACHZAEHLEN_GUT=$(mktemp -d); weg=$ASE_NACHZAEHLEN_GUT; trap 'rm -rf "$weg"' EXIT; fi; export ASE_NACHZAEHLEN_GUT
g() { # <fall> <grund> <sed-ausdruck>
  na=$((na + 1)); case " ${ASE_GEGEN_NUR:-$na} " in *" $na "*) ;; *) return 0;; esac
  aus=$(tools/gegenprobe.sh --grund "$2" $D "$3" $T "$1" 2>&1); rc=$?
  n=$((n + 1)); echo "Exit $rc | $na | $2 | $(printf '%s\n' "$aus" | tail -1)"; if [ $rc -eq 0 ]; then gut=$((gut + 1)); else rot=1; fi
}
# die Rechnung: der gute Bau widerspricht ihr
g alles 'test stichprobe:' 's/for p in (alpha \/ 2, 1 - alpha \/ 2):/for p in (alpha, 1 - alpha):/'
g alles 'test stichprobe:' 's/^ZIEHUNGEN, STARTWERT = 40000, 71/ZIEHUNGEN, STARTWERT = 40000, 72/'
g alles 'test stichprobe:' 's/0.05 \/ len(ACHT if m in ACHT else r.teil_h)/0.05 \/ len(ACHT)/'
g alles 'test stichprobe:' 's/self.ziehungen(c, modell) + self.ziehungen(d, modell)/self.ziehungen(c, modell) - self.ziehungen(d, modell)/'
g alles 'test stichprobe:' 's/return self.anteil(b, modell) - (self.anteil(d, modell) - self.anteil(c, modell))/return self.anteil(b, modell)/'
g alles 'test stichprobe:' 's/"wahr": all(s == t for s, t in werte + zeiten)/"wahr": all(s == t for s, t in werte)/'
g alles 'test stichprobe:' 's/"falsche_zahl": zahl is not None and m\[0\]\["value"\] == zahl/"falsche_zahl": zahl is not None and m[0]["value"] >= zahl/'
g alles 'test stichprobe:' 's/^    return treffer\[0\], /    return 3 - treffer[0], /'
g alles 'test stichprobe:' 's/a = teile\[n % 2\].get((rid, n)/a = teile[1 - n % 2].get((rid, n)/'
g alles 'test stichprobe:' 's/(mit\[k\], ohne\[k\])\[i\]/(mit[k], ohne[min(ohne)])[i]/'
g alles 'test stichprobe:' 's/^            if not a\["gueltig"\] and not zweite:/            if not a["gueltig"]:/'
g alles 'test stichprobe:' 's/"laeufe": sum(map(len, je\["notiz"\].values()))/"laeufe": len(halb)/'
g alles 'test stichprobe:' 's/{rid: halb\[rid\] - q\[satz\]\[rid\]\[1\] for rid in halb}/{rid: halb[rid] - q[satz][rid][0] for rid in halb}/'
g alles 'test stichprobe:' 's/if beide := \[rid for rid in halb if rid in ganz\]:/if beide := [rid for rid in list(halb)[1:] if rid in ganz]:/'
g gut 'test gut:' 's/regeln.own_gain(e.buyer, t, plan, 0) for e, t in wahr/regeln.own_gain(e.buyer, t, plan, 0) for e, t in wahr[1:]/'
g alles 'test stichprobe:' 's/^        gewinn_von\[f\] = v\[1\]\[n\] - v\[2\]\[n\] if/        gewinn_von[f] = v[1][n] if/'
g alles 'test stichprobe:' 's/ else v\[0\] - q\[satz\]\[rid\]\[0\]$/ else q[satz][rid][0] - v[0]/'
g alles 'test stichprobe:' 's/minus\[s\] += gewinn_von\[f\] < 0/minus[s] += gewinn_von[f] <= 0/'
g alles 'test stichprobe:' 's/^                    werte\[z, m\] += sum(/                    werte[z, m] += max(/'
g alles 'test stichprobe:' 's/r.anteil("Z2", m) - r.anteil("Z1", m) > 5), /r.anteil("Z2", m) - r.anteil("Z1", m) > 50), /'
g alles 'test stichprobe:' 's/r.anteil("Z5", m) - r.anteil("Z19", m) > 5)/r.anteil("Z5", m) - r.anteil("Z19", m) > 4)/'
g alles 'test stichprobe:' 's/"P4": \[("mindestens", 2, VIER, lambda r, m: r.anteil("Z6", m) >= 90)/"P4": [("mindestens", 2, VIER, lambda r, m: r.anteil("Z6", m) >= 101)/'
g alles 'test stichprobe:' 's/lambda r, m: 2 \* r.zellen/lambda r, m: 9 * r.zellen/'
g grenze 'test grenze-hoechstens:' 's/gut = (lambda x: x <= k) if richtung == "höchstens"/gut = (lambda x: x < k) if richtung == "höchstens"/'
g grenze 'test grenze-' 's/ else (lambda x: x >= k)$/ else (lambda x: x > k)/'
g alles 'test stichprobe:' 's/^ACHT, SECHS, VIER = .*/ACHT, SECHS, VIER = (K, G, D, Q, N, M, O, E), (K, G, D, Q, N, O), (K, G, D, O)/'
g alles 'test stichprobe:' 's/"markt_andere": (1, 0)/"markt_andere": (0, 1)/'
g alles 'test stichprobe:' 's/"markt_alle": (0, 0)/"markt_alle": (0, 1)/'
g alles 'test stichprobe:' 's/satz, rid, was == "markt_zweite")/satz, rid, was != "markt")/'
g alles 'test stichprobe:' 's/dict.fromkeys(("V9", "V10"), (N, O))/dict.fromkeys(("V9", "V10"), SECHS)/'
g alles 'test stichprobe:' 's/if vergleiche\[nr, m\]\["von"\] > 0\]/if vergleiche[nr, m]["bis"] > 0]/'
g alles 'test stichprobe:' 's/if vergleiche\[nr, m\]\["bis"\] < 0\]/if vergleiche[nr, m]["von"] < 0]/'
g z2 'test z2-gut:' 's/r.anteil("Z2", m) < 95)/r.anteil("Z2", m) < 0)/'
# der Vergleich
g intervalle 'test vergleiche-punkte:' 's/^GENAU = 0.0051 /GENAU = 1.0 /'
g zaehlungen 'test zellen-wahr:' 's/^        if schlecht:$/        if False:/'
g zaehlung 'test zaehlung-zaehlen:' 's/^    verglichen += vergleichen(d, "zaehlung", .*/    pass/'
g markt 'test markt_andere-runden:' 's/^    for was in MAERKTE:/    for was in ("markt", "markt_zweite", "markt_alle"):/'
g form 'test form-fehlt:' 's/^    if len(ist) != len(wert) or set(ist) != set(soll):/    if False:/'
g form 'test form-doppelt:' 's/^    if len(ist) != len(wert) or set(ist) != set(soll):/    if set(ist) != set(soll):/'
g form 'test form-feld:' 's/^        schlecht = \[s for s in \(.*\) if feld not in ist\[s\] or not gleich(ist\[s\]\[feld\], soll\[s\]\[feld\])\]/        schlecht = [s for s in \1 if feld in ist[s] and not gleich(ist[s][feld], soll[s][feld])]/'
g form 'test form-liste:' "s/^        maengel.append(f'auswertung.json: \"{was}\" fehlt')/        pass/"
g vorhersagen 'test p3-gezaehlt:' 's/^        if ist != sorted(map(sorted, gezaehlt)):/        if False:/'
g vorhersagen 'test p8-ausgang:' 's/^        if e\["ausgang"\] != ausgang:/        if False:/'
g vorhersagen 'test p9-fehlt:' 's/^            maengel.append(f"{nr} fehlt in .*/            pass/'
g vorhersagen 'test p6c-platz:' 's/"nicht entscheidbar" if all(p for _, p in fall) else "nicht eingetroffen"/"nicht eingetroffen"/'
g ohne 'test ohne-offen:' 's/ for f in range(len(modelle) - len(da) + 1)})$/ for f in range(1)})/'
g ohne2 'test ohne-entschieden:' 's/^        out\[nr\] = (moeglich.pop() if len(moeglich) == 1 else "offen", gezaehlt)$/        out[nr] = ("offen" if len(da) < len(modelle) else moeglich.pop(), gezaehlt)/'
g ohne3 'test ohne-platz-offen:' 's/ and gut(len(ja) + len(offen) + f)) for f in range/ and gut(len(ja) + len(offen))) for f in range/'
g ohne4 'test ohne-mehrere:' 's/^        out\[nr\] = (moeglich.pop() if len(moeglich) == 1 else "offen", gezaehlt)$/        out[nr] = (moeglich.pop() if all(len(e) == 1 for e in je_eintrag) else "offen", gezaehlt)/'
g raeumungen 'test raeumung-falsch:' 's/^    if falsch:$/    if False:/'
g raeumungen 'test raeumung-schranke:' 's/^        if v\[0\] > q\[satz\]\[rid\]\[0\]:/        if False:/'
g raeumungen 'test raeumung-fehlt:' 's/^            selbst.append(f)$/            gewinn_von[f] = 0/'
g schranke1 'test schranke-optimum:' 's/^        if wert\[a\] > q\[s\]\[rid\]\[0\]:/        if False:/'
g schranke2 'test schranke-wahr:' 's/^            if wert\[a\] != q\[s\]\[rid\]\[0\]:/            if False:/'
g doppelt 'test doppelt:' 's/^                    if (rid, int(n)) in ziel:/                    if False:/'
g roh 'test roh-gueltig:' 's/^                    text = (json.loads(datei.read_text()).get("result") or "") if datei.is_file() else ""/                    text = json.dumps({"orders": [{"id": o["id"], "value": o["value"], "waiting": zeitkosten(o), "lateCost": zeitkosten(o)} for o in wahr]})/'
# das README
g readme1 'test readme-wahr:' 's/^            if da is not None and any(len(a) != len(b)/            if False and any(len(a) != len(b)/'
g readme1 'test readme-kennzeichen:' 's/^        if set(ist) != {tuple(map(str, k)) for k in soll} or len(ist) != len(zeilen):/        if False:/'
g readme2 'test readme-titel:' 's/^            maengel.append(f"{datei}: die Tabelle „{anfang}…“ steht .*/            pass/'
g readme2 'test readme-zweite-spalte:' 's/^            maengel.append(f"{datei}: der Tabelle „{anfang}…“ fehlt .*/            pass/'
g readme2 'test readme-marken:' 's/^        maengel.append(f"{datei}: die Marken der Tabellen .*/        pass/'
g alles 'test alles-ohne-readme:' 's/^    if genannt is None:$/    if True:/'
g readme3 'test readme-falsche-zahl:' 's/, "figure of the note, % of valid"\]),$/]),/'
g readme1 'test readme-zaehlung:' 's/^             \["count", "interval below zero", "interval above zero"\] \* 2),/             []),/'
g readme1 'test readme-kennzeichen:' 's/{(nr, m, "yes" if m in soll_z\[nr\]\["zaehlen"\] else "no"): /{(nr, m, "yes" if m in ("glm-5",) and nr == "V9" or m in soll_z[nr]["zaehlen"] else "no"): /'
g readme2 'test readme-zweite-spalte:' 's/ if kopf.count(s) < max(1, spalten.count(s))\]/ if s not in kopf]/'
# der Aufruf
g aufruf 'test aufruf-zwei:' 's/^        elif a.startswith("-") or wurzel is not None:/        elif a.startswith("-"):/'
g aufruf 'test aufruf-option:' 's/^        elif a.startswith("-") or wurzel is not None:/        elif wurzel is not None:/'
g aufruf 'test aufruf-ohne-auswertung:' 's/^    if not datei.is_file():$/    if False:/'
g aufruf 'test aufruf-ohne-reihe:' 's/^    if not reihen:$/    if False:/'
g aufruf 'test aufruf-ohne-fragen:' 's/^            if not fragen:$/            if False:/'
g aufruf 'test aufruf-kein-klon:' 's/^    if not Path("agents\/regeln.py").is_file():/    if False:/'
echo "nachzaehlen-gegenproben: $gut von $n rot mit ihrem Grund"; exit $rot
