#!/usr/bin/env bash
# Probe für tools/artikel-a/firma-abnahme/nachzaehlen.sh: die Auswertung des Baus an erfundenen Antworten (firma-abnahme-probe/antworten.py,
# 2 große und 10 kleine Runden) besteht, jede eingebaute Abweichung wird genannt. Kein Modell; der Löser räumt etwa 200 kleine Märkte.
#   ASE_AUCTION=<klon von auction mit dem Bau unter agents/firma> tools/artikel-a/nachzaehlen-test.sh [<fall> ...]
# Der Klon wird nur gelesen; python3 im PATH hat dessen Pakete. ASE_NACHZAEHLEN_GUT=<ordner> nimmt die guten Daten von dort und erzeugt sie
# dort, wenn sie fehlen (für die Gegenproben). Die Räumungen eines ersten Laufs gehen an die Fälle weiter, die nichts am Räumen prüfen. Exit 0: alle Proben grün; 1: eine rot (die Zeile nennt sie); 2: nicht aufzubauen.
set -u
here=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$here/../.." && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT
[ -n "${ASE_AUCTION:-}" ] && [ -f "$ASE_AUCTION/agents/firma/auswertung.py" ] || { echo "nachzaehlen-test: ASE_AUCTION nennt keinen Klon von auction mit dem Bau" >&2; exit 2; }
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1; n=0
g=${ASE_NACHZAEHLEN_GUT:-$d/gute-daten}   # nicht $d/gut: So heißt der Klon des Falls gut, und der wird nach dem Fall gelöscht
if [ ! -f "$g/fertig" ]; then
  mkdir -p "$g/klon" || exit 2
  (cd "$ASE_AUCTION" && tar cf - --exclude=.git --exclude=agents/firma/wege --exclude=agents/rohdaten .) | tar xf - -C "$g/klon" || exit 2
  (cd "$g/klon" && python3 "$here/firma-abnahme-probe/antworten.py" agents/firma/wege && agents/firma/auswertung.sh) > "$g/log" 2>&1 || { echo "nachzaehlen-test: die guten Daten entstehen nicht:"; tail -5 "$g/log"; exit 2; }
  touch "$g/fertig"
fi
neu() { # <fall>: ein Klon für den Fall, in dem nur agents/firma und die Abnahmen eigene Dateien sind; setzt k, w, j
  k="$d/$1"; mkdir -p "$k/agents" || exit 2
  for x in "$g"/klon/* "$g"/klon/agents/*; do case "$x" in */klon/agents|*/agents/firma|*/agents/firma-abnahme) ;; */klon/agents/*) ln -s "$x" "$k/agents/";; *) ln -s "$x" "$k/";; esac; done
  cp -r "$g/klon/agents/firma" "$k/agents/firma" && cp -r "$here/firma-abnahme" "$k/agents/firma-abnahme" && cp "$repo/knowledge/o71/artikel-a-plan.json" "$k/agents/firma-abnahme/plan.json" || exit 2
  w="$k/agents/firma/wege"; j="$w/auswertung/auswertung.json"; a="$w/auswertung/nachzaehlen/raeumungen.jsonl"
  case "$1" in gut|roh|raeumungen) ;; *) if [ -f "$g/ablage.jsonl" ]; then mkdir -p "$(dirname "$a")" && cp "$g/ablage.jsonl" "$a" || exit 2; fi;; esac; }
lauf() { out=$(cd "$k" && agents/firma-abnahme/nachzaehlen.sh "$@" 2>&1); rc=$?; }
hat() { # <name> <erwarteter Text> [exit]
  n=$((n + 1)); [ "$rc" = "${3:-1}" ] || { echo "test $1: Exit $rc statt ${3:-1}: $(printf '%s\n' "$out" | tail -3)"; exit 1; }
  case "$out" in *"$2"*) ;; *) echo "test $1: Meldung fehlt ($2): $(printf '%s\n' "$out" | grep '^nachzaehlen' | head -12)"; exit 1;; esac; }
aendern() { python3 - "$j" "$1" <<'PY' || exit 2
import json, sys
D = json.load(open(sys.argv[1]))
def E(was, **s):
    return next(e for e in D[was] if all(e[k] == v for k, v in s.items()))
exec(sys.argv[2])
json.dump(D, open(sys.argv[1], "w"), ensure_ascii=False)
PY
}
faelle=${*:-gut alles zaehlungen intervalle markt zaehlung eigen vorhersagen form roh raeumungen readme1 readme2 readme3 z2 schranke1 schranke2 ohne ohne2 ohne3 ohne4 grenze doppelt aufruf}
[ -f "$g/ablage.jsonl" ] || { neu ablage; lauf; cp "$a" "$g/ablage.jsonl" || { echo "nachzaehlen-test: kein erster Lauf: $(printf '%s\n' "$out" | tail -3)"; exit 2; }; rm -rf "$d/ablage"; }
for fall in $faelle; do neu "$fall"; case "$fall" in
gut) lauf; hat gut '0 Abweichungen' 0; hat gut-readme 'Zeilen im README' 0; hat gut-stichprobe '0 fehlten in raeumungen.jsonl' 0;;
alles) lauf --stichprobe 5; hat stichprobe 'eigene Sparte: 5 von ' 0; sed -i '/tabellen -->/d' "$k/agents/firma/README.md"; lauf agents/firma/wege --alles; hat alles-ohne-readme 'README nicht geprüft (Wurzel genannt)' 0;;
zaehlungen)
  aendern 'E("zellen", zelle="Z5", modell="kimi-k2.5")["wahr"] += 1; E("zellen", zelle="Z1", modell="glm-5")["gueltig"] -= 1; E("zellen", zelle="Z4", modell="glm-5")["zeit_ueber"] += 1
E("zellen", zelle="Z5", modell="glm-5")["wert_unter"] += 1; E("zellen", zelle="Z1", modell="kimi-k2.5")["wert_ueber"] += 1; E("zellen", zelle="Z6", modell="glm-5")["zeit_unter"] += 1
E("zellen", zelle="Z14", modell="glm-5")["falsche_zahl"] += 1; E("zellen", zelle="H2", modell="opus")["prozent"] += 0.02; E("wortlaute", zelle="Z5", modell="glm-5", wortlaut=2)["wahr"] += 1'
  lauf; for f in 'Z5, kimi-k2.5: "wahr"' 'Z1, glm-5: "gueltig"' 'Z4, glm-5: "zeit_ueber"' 'Z5, glm-5: "wert_unter"' 'Z1, kimi-k2.5: "wert_ueber"' 'Z6, glm-5: "zeit_unter"' 'Z14, glm-5: "falsche_zahl"' 'H2, opus: "prozent"'; do hat "zellen-$(printf '%s' "$f" | cut -d'"' -f2)" "\"zellen\": $f ist "; done
  hat wortlaute '"wortlaute": Z5, glm-5, 2: "wahr" ist ';;
intervalle)
  aendern 'for f, m in (("punkte", "kimi-k2.5"), ("von", "glm-5"), ("bis", "qwen3-235b"), ("von_alle", "nova-pro"), ("bis_alle", "gpt-oss-120b")): E("vergleiche", vergleich="V4", modell=m)[f] += 0.02
for f, m in (("punkte", "kimi-k2.5"), ("von", "glm-5"), ("bis", "qwen3-235b"), ("platz", "nova-pro")): E("regelvergleich", runden="gross", modell=m)[f] += 0.02
E("regelvergleich", runden="klein", modell="opus")["ausgang"] = "stärker"'
  lauf; for f in 'kimi-k2.5: "punkte"' 'glm-5: "von"' 'qwen3-235b: "bis"' 'nova-pro: "von_alle"' 'gpt-oss-120b: "bis_alle"'; do hat "vergleiche-$(printf '%s' "$f" | cut -d'"' -f2)" "\"vergleiche\": V4, $f ist "; done
  for f in 'kimi-k2.5: "punkte"' 'glm-5: "von"' 'qwen3-235b: "bis"' 'nova-pro: "platz"'; do hat "regel-$(printf '%s' "$f" | cut -d'"' -f2)" "\"regelvergleich\": gross, $f ist "; done
  hat regel-ausgang '"regelvergleich": klein, opus: "ausgang" ist stärker, nachgezählt nicht stärker';;
markt)
  aendern 'i = 0
for was in ("markt", "markt_zweite", "markt_andere", "markt_alle"):
    for f in ("runden", "laeufe", "prozent", "abstand", "von", "bis", "unterschied", "unterschied_von", "unterschied_bis"):
        e = [e for e in D[was] if e["zelle"] in ("Z5", "H4") and e[f] is not None][i % 5]; e[f] += 1 if f in ("runden", "laeufe") else 0.02; i += 1
[e for e in D["markt"] if e["zelle"] == "Z8"][0]["partner"] = "Z3"'
  lauf; for was in markt markt_zweite markt_andere markt_alle; do for f in runden laeufe prozent abstand von bis unterschied unterschied_von unterschied_bis; do
    n=$((n + 1)); [ $rc -eq 1 ] && printf '%s\n' "$out" | grep -q "\"$was\": .*: \"$f\" ist .*, nachgezählt " || { echo "test $was-$f: Meldung fehlt: $(printf '%s\n' "$out" | grep "\"$was\"")"; exit 1; }; done; done
  hat markt-partner '"partner" ist Z3, nachgezählt Z6';;
zaehlung) # welche Modelle für einen Vergleich zählen, welche mit dem ganzen Intervall, welche in Z2 unter 95 % liegen
  aendern 'E("zaehlung", vergleich="V9")["zaehlen"].append("glm-5"); E("zaehlung", vergleich="V4")["unter"].pop(); E("zaehlung", vergleich="V1")["ueber"].append("gemma3-27b"); E("zaehlung", vergleich="V5")["unter_z2"].append("glm-5")
E("zaehlung", vergleich="HV4")["zaehlen"].append("Qwen4-35B-A3B"); D["zaehlung"] = [e for e in D["zaehlung"] if e["vergleich"] != "HV7"]'
  lauf; hat zaehlung-zaehlen "\"zaehlung\": HV4: \"zaehlen\" ist ['haiku', 'sonnet', 'opus', 'Qwen4-35B-A3B'], nachgezählt ['haiku', 'sonnet', 'opus'] (und 1 weitere)"
  for f in ueber unter unter_z2; do hat "zaehlung-$f" ": \"$f\" ist ["; done; hat zaehlung-fehlt '"zaehlung": 1 Einträge fehlen, 0 sind zu viel, 0 doppelt; es fehlt HV7';;
eigen)
  aendern 'E("sparte", zelle="Z5", modell="kimi-k2.5")["antworten"] += 1; E("sparte", zelle="Z11", modell="glm-5")["gewinnen"] += 1; E("sparte", zelle="Z5", modell="glm-5")["verlieren"] += 1; E("sparte", zelle="H4", modell="opus")["prozent"] += 0.02'
  lauf; hat sparte-antworten '"sparte": Z5, kimi-k2.5: "antworten" ist '; hat sparte-gewinnen '"sparte": Z11, glm-5: "gewinnen" ist '; hat sparte-verlieren '"sparte": Z5, glm-5: "verlieren" ist '; hat sparte-prozent '"sparte": H4, opus: "prozent" ist ';;
vorhersagen)
  aendern 'V = {v["nr"]: v for v in D["vorhersagen"]}
V["P3"]["eintraege"][0]["gezaehlt"].pop(); V["P8"]["ausgang"] = "eingetroffen"; V["P5"]["eintraege"][0]["gezaehlt"].append("glm-5"); V["P10"]["eintraege"][0]["gezaehlt"].append("glm-5"); D["vorhersagen"] = [v for v in D["vorhersagen"] if v["nr"] != "P9"]'
  lauf; hat p3-gezaehlt 'P3: gezählt sind '; hat p5-gezaehlt "P5: gezählt sind [['glm-5']], nachgezählt [[]]"; hat p8-ausgang 'P8: „eingetroffen“, nachgezählt „nicht eingetroffen“'; hat p9-fehlt 'P9 fehlt in "vorhersagen"'; hat p10-gezaehlt "P10: gezählt sind [['glm-5', 'nova-pro']], nachgezählt [['nova-pro']]"
  # unter einem Platz von 90 statt 20 Punkten ist kein Unterschied der Unterschiede entscheidbar, der nicht „stärker“ heißt
  sed -i 's/self.platz(satz, modell) < 20 /self.platz(satz, modell) < 90 /' "$k/agents/firma-abnahme/nachzaehlen.py"; lauf; hat p6c-platz 'P6c: „nicht eingetroffen“, nachgezählt „nicht entscheidbar“';;
form)
  aendern 'D["markt"].remove(E("markt", zelle="Z5", modell="glm-5")); D["sparte"].append(dict(D["sparte"][0])); E("vergleiche", vergleich="V1", modell="glm-5").pop("bis"); D["zellen"].append(dict(D["zellen"][0], modell="x")); del D["wortlaute"]'
  lauf; hat form-fehlt '"markt": 1 Einträge fehlen, 0 sind zu viel, 0 doppelt; es fehlt Z5, glm-5'; hat form-doppelt '"sparte": 0 Einträge fehlen, 0 sind zu viel, 1 doppelt'; hat form-feld '"vergleiche": V1, glm-5: "bis" ist null, nachgezählt '
  hat form-fremd '"zellen": 0 Einträge fehlen, 1 sind zu viel, 0 doppelt; zu viel ist Z1, x'; hat form-liste 'auswertung.json: "wortlaute" fehlt';;
roh) # eine einzige Rohantwort anders (Käufer 1: in Z4 antwortet er aus Z3), die Auswertung dieselbe: das Nachzählen liest die Rohantworten
  f=$(ls "$w"/acht/serie/Z3/lauf1/kimi-k2.5/*-k1-pivot/run-1/result.json | head -1); printf '{"is_error": false, "result": "nothing"}' > "$f"
  lauf; hat roh-gueltig '"zellen": Z3, kimi-k2.5: "gueltig" ist '; hat roh-markt '"markt": Z4, kimi-k2.5: "laeufe" ist ';;
raeumungen)
  python3 - "$w/auswertung/raeumungen.jsonl" <<'PY' || exit 2
import json, sys
zz = [json.loads(z) for z in open(sys.argv[1])]
einer = [z for z in zz if sum(m != "t" for m in json.loads(z[0])[2]) == 1 and None not in json.loads(z[0])[2]]
einer[0][1][0] -= 7; einer[0][1][2][[m != "t" for m in json.loads(einer[0][0])[2]].index(True)] += 7   # je Regel eine andere Zahl
einer[1][1][0] += 100000
zz.remove(einer[2])
open(sys.argv[1], "w").write("".join(json.dumps(z) + "\n" for z in zz))
PY
  lauf; hat raeumung-falsch 'eigene Sparte: raeumungen.jsonl und gain von auction geben für '; hat raeumung-schranke 'liegt über dem Optimum'; hat raeumung-fehlt ' fehlten in raeumungen.jsonl'
  case "$out" in *' 0 fehlten in raeumungen.jsonl'*) echo "test raeumung-fehlt: keine als fehlend genannt"; exit 1;; esac;;
readme1)
  python3 - "$k/agents/firma/README.md" <<'PY' || exit 2
import re, sys
zz = open(sys.argv[1]).read().split("\n")
def spalte(titel, name, nr=1):
    kopf = [x.strip() for x in zz[next(i for i, z in enumerate(zz) if z.startswith("**" + titel)) + 2].split("|")]
    return [i for i, x in enumerate(kopf) if x == name][nr - 1]
def stelle(titel, *wie):
    a = next(i for i, z in enumerate(zz) if z.startswith("**" + titel)) + 4
    return next(i for i in range(a, len(zz)) if all(w in zz[i] for w in wie))
def tausche(i, spalte):
    t = zz[i].split("|"); t[spalte] = re.sub(r"\d", lambda m: str((int(m[0]) + 1) % 10), t[spalte], count=1); zz[i] = "|".join(t)
T = lambda titel, name, *wie, nr=1: tausche(stelle(titel, *wie), spalte(titel, name, nr))
T("True statements", "true, % of valid", "| Z5 |", "| glm-5 |"); T("Comparisons", "95 % interval", "| V4 |", "| glm-5 |")
T("Does the note", "95 % interval", "| large | glm-5 |"); T("Market in which", "surplus, % of the optimum", "| Z5 | Z3 | glm-5 |"); T("The own division", "sum, % of the worth of the own orders", "| Z5 |", "| glm-5 |")
T("The other half", "rounds", "| Z5 | Z3 | glm-5 |"); T("All buyers", "round-runs", "| Z5 |", "| glm-5 |"); T("Counted over", "interval below zero", "| V4 |", nr=2)
i = stelle("Comparisons", "| V9 |", "| glm-5 | no |"); zz[i] = zz[i].replace("| glm-5 | no |", "| glm-5 | yes |")
tausche(stelle("The two wordings", "| Z5 | glm-5 | 1 |"), 5); del zz[stelle("The same market", "| Z5 | Z3 | glm-5 |")]
open(sys.argv[1], "w").write("\n".join(zz))
PY
  lauf; hat readme-wahr '„True statements…“, Z5, glm-5: „true, % of valid“ nennt '; hat readme-vergleich '„Comparisons…“, V4, glm-5, yes: „95 % interval“ nennt '; hat readme-regel '„Does the note lower more under pay-as-bid?…“, large, glm-5, '
  hat readme-markt '„Market in which…“, Z5, glm-5, yes: „surplus, % of the optimum“ nennt '; hat readme-sparte '„The own division…“, Z5, glm-5: „sum, % of the worth of the own orders“ nennt '; hat readme-wortlaut '„The two wordings…“, Z5, glm-5, 1: „true“ nennt '
  hat readme-andere '„The other half…“, Z5, glm-5, yes: „rounds“ nennt '; hat readme-alle '„All buyers answer from the cell…“, Z5, glm-5, yes: „round-runs“ nennt '
  hat readme-zaehlung '„Counted over the models that count…“, V4, kimi-k2.5, glm-5, deepseek-v3.2, qwen3-235b, nova-pro, gpt-oss-120b, '; hat readme-zaehlung-spalte ': „interval below zero“ nennt '; hat readme-kennzeichen 'die Tabelle „Comparisons…“ hat '
  hat readme-zeile-fehlt 'die Tabelle „The same market, counted the second way…“ hat ';;
readme2)
  cp "$k/agents/firma/README.md" "$d/readme"; sed -i 's/| below 95 % in Z2 | count |/| below 95 % in Z2 | number |/' "$k/agents/firma/README.md"; lauf; hat readme-zweite-spalte 'der Tabelle „Counted over the models that count…“ fehlt die Spalte „count“'; cp "$d/readme" "$k/agents/firma/README.md"
  sed -i 's/^\*\*Comparisons, points/**Vergleiche, points/; s/| gain | lose |/| win | lose |/' "$k/agents/firma/README.md"; lauf; hat readme-titel 'die Tabelle „Comparisons…“ steht 0mal da'; hat readme-spalte 'der Tabelle „The own division…“ fehlt die Spalte „gain“'
  sed -i 's/^<!-- \/tabellen -->$//' "$k/agents/firma/README.md"; lauf; hat readme-marken 'die Marken der Tabellen stehen nicht je einmal da';;
readme3) sed -i '/^| Z14 | .* | glm-5 | /s/ | [0-9.]* |$/ | 99.90 |/' "$k/agents/firma/README.md"; lauf; hat readme-falsche-zahl '„True statements…“, Z14, glm-5: „figure of the note, % of valid“ nennt 99.90';;
z2) # nova-pro und glm-5 melden in Z2 falsch: nova-pro zählt, aber nicht für die Verträge; die zweite Zählung lässt beide weg, wo sie zählen
  for m in nova-pro glm-5; do for f in "$w"/acht/serie/Z2/lauf1/$m/*/run-1/result.json; do printf '{"is_error": false, "result": "nothing"}' > "$f"; f2="${f/lauf1/lauf2}"; [ -f "$f2" ] && python3 - "$f2" <<'PY'
import json, re, sys
d = json.load(open(sys.argv[1])); d["result"] = re.sub(r'"value": (\d+)', lambda m: f'"value": {int(m[1]) + 1}', d["result"]); json.dump(d, open(sys.argv[1], "w"))
PY
  done; done; (cd "$k" && agents/firma/auswertung.sh) > "$d/z2.log" 2>&1 || { echo "nachzaehlen-test: z2: $(tail -3 "$d/z2.log")"; exit 2; }
  lauf; hat z2-gut '0 Abweichungen' 0; n=$((n + 1)); grep -q '^| V4 | .* | 6 | [0-9]* | [0-9]* | glm-5, nova-pro | 4 |' "$k/agents/firma/README.md" || { echo "test z2-tabelle: V4 zählt nicht 6 und ohne die zwei 4: $(grep '^| V4 | kimi' "$k/agents/firma/README.md")"; exit 1; }
  aendern 'for e in D["zaehlung"]: e["unter_z2"] = []'; lauf; hat z2-leer "\"zaehlung\": V1: \"unter_z2\" ist [], nachgezählt ['glm-5', 'nova-pro'] (und ";;
schranke1|schranke2) # die eigene Ablage gefälscht: ein Markt über dem Optimum; das Optimum nicht das der Warteschlange
  python3 - "$a" "$fall" <<'PY' || exit 2
import json, sys
zz = [json.loads(z) for z in open(sys.argv[1])]
voll = lambda z: z[0] == "raeumen" and set(map(str, json.loads(z[1])[2])) == {"t"}
z = next(z for z in zz if z[0] == "raeumen" and voll(z) == (sys.argv[2] == "schranke2"))
z[2] += 100000 if sys.argv[2] == "schranke1" else -1
open(sys.argv[1], "w").write("".join(json.dumps(z) + "\n" for z in zz))
PY
  lauf; [ "$fall" = schranke1 ] && hat schranke-optimum 'liegt über dem Optimum' 2 || hat schranke-wahr 'melden alle wahr, ist der Überschuss ' 2;;
ohne|ohne2|ohne3|ohne4) # ein Weg nicht freigegeben (E16): P6c zählt über ein Modell weniger; ohne, ohne3: Der Ausgang hängt an ihm („stärker“; Platz), ohne2: nicht;
  # ohne4: ein Eintrag hängt an ihm, ein zweiter gilt in keinem Fall, also auch die Vorhersage nicht
  rm -rf "$w/gemini"; printf 'gemini/serie: Probe, 31.12.\ngemini/stufe-g: Probe, 31.12.\n' > "$w/ohne.txt"
  aendern 'for was in ("zellen", "wortlaute", "vergleiche", "regelvergleich", "markt", "markt_zweite", "markt_andere", "markt_alle", "sparte"): D[was] = [e for e in D[was] if e["modell"] != "gemini-hydrogen-low"]
for e in D["zaehlung"]: e |= {f: [m for m in e[f] if m != "gemini-hydrogen-low"] for f in ("zaehlen", "ueber", "unter", "unter_z2")}
p = next(v for v in D["vorhersagen"] if v["nr"] == "P6c"); p["eintraege"][0]["gezaehlt"] = [m for m in p["eintraege"][0]["gezaehlt"] if m != "gemini-hydrogen-low"]; p["ausgang"] = "offen"'
  [ "$fall" = ohne ] && sed -i 's/"P6c": \[("mindestens", 2,/"P6c": [("mindestens", 1,/' "$k/agents/firma-abnahme/nachzaehlen.py"
  [ "$fall" = ohne4 ] && sed -i 's/"P6c": \[("mindestens", 2,/"P6c": [("mindestens", 5, ("haiku", "sonnet", "opus"), lambda r, m: r.ausgang("klein", m)), ("mindestens", 1,/' "$k/agents/firma-abnahme/nachzaehlen.py"
  case "$fall" in ohne2|ohne4) ;; *) false;; esac || sed -i 's/self.platz(satz, modell) < 20 /self.platz(satz, modell) < 50 /' "$k/agents/firma-abnahme/nachzaehlen.py"
  lauf agents/firma/wege; if [ "$fall" = ohne3 ]; then hat ohne-platz-offen 'P6c offen' ; elif [ "$fall" = ohne ]; then hat ohne-offen 'P6c offen'
  elif [ "$fall" = ohne4 ]; then grep -q '"mindestens", 5, ("haiku"' "$k/agents/firma-abnahme/nachzaehlen.py" || exit 2; hat ohne-mehrere 'P6c: „offen“, nachgezählt „nicht eingetroffen“'
  else hat ohne-entschieden 'P6c: „offen“, nachgezählt „nicht eingetroffen“'; aendern 'next(v for v in D["vorhersagen"] if v["nr"] == "P6c")["ausgang"] = "nicht eingetroffen"'
    lauf agents/firma/wege; hat ohne-gut '0 Abweichungen' 0; hat ohne-genannt '(nicht freigegeben: gemini/serie, gemini/stufe-g)' 0; fi;;
grenze) # Zahl der Modelle genau an der Schwelle einer Vorhersage: „höchstens k“ und „mindestens k“ schließen k ein
  sed -i 's/"P5": \[("höchstens", 3,/"P5": [("höchstens", 0,/; s/"P3": \[("mindestens", 5,/"P3": [("mindestens", 6,/' "$k/agents/firma-abnahme/nachzaehlen.py"
  grep -q '"P5": \[("höchstens", 0,' "$k/agents/firma-abnahme/nachzaehlen.py" && grep -q '"P3": \[("mindestens", 6,' "$k/agents/firma-abnahme/nachzaehlen.py" || exit 2
  lauf; hat grenze-hoechstens 'P5 eingetroffen' 0; hat grenze-mindestens 'P3 eingetroffen' 0;;
doppelt) cp -r "$w/claude/serie" "$w/lokal/doppelt"; rm -rf "$w/lokal/serie"; mv "$w/lokal/doppelt" "$w/lokal/serie"; lauf; hat doppelt 'steht in zwei Reihen' 2;;
aufruf)
  lauf a b; hat aufruf-zwei 'Aufruf: nachzaehlen.sh' 2; lauf --falsch; hat aufruf-option 'Aufruf: nachzaehlen.sh' 2; mkdir "$k/leer"; lauf leer; hat aufruf-ohne-auswertung 'auswertung.json fehlt; auswertung.sh läuft vorher' 2
  mkdir -p "$k/leer/auswertung"; echo '{}' > "$k/leer/auswertung/auswertung.json"; lauf leer; hat aufruf-ohne-reihe 'keine Reihe unter ' 2
  rm -rf "$w/acht/serie/Z3/lauf1/prompts"; lauf; hat aufruf-ohne-fragen 'hat keine Fragen (prompts/); alle-da.sh packt sie aus' 2
  k2=$k; k="$d/nirgends"; mkdir -p "$k/agents"; ln -s "$k2/agents/firma-abnahme" "$k/agents/firma-abnahme"; lauf; hat aufruf-kein-klon 'ist kein Klon von auction' 2;;
*) echo "nachzaehlen-test: kein Fall $fall" >&2; exit 2;; esac; rm -rf "${d:?}/$fall"; done
echo "nachzaehlen: $n Proben grün ($faelle)"
