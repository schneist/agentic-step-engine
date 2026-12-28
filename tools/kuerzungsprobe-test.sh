#!/usr/bin/env bash
# Probe für tools/kuerzungsprobe.py (L#110, L#112, L#117, L#122 bis L#124) an einem kleinen Text und an der Kürzung von 6.2 vom 22.12. (aus git).
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
probe() { # <Name> <Exit> <erwartet> [Argumente …]
  local name=$1 soll=$2 will=$3 out rc; shift 3; out=$("$here/kuerzungsprobe.py" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
cat > "$d/alt.md" <<'E'
# T
## 1 Eins
Room to reason lowers the count of the small model. The interval of the larger model includes zero, so its fall is not shown.
The local series reaches 64.91 % and the remote one 67.78 %. Prices are posted.
## 2 Zwei
The guarantee does not cover coalitions of buyers.
E
printf '# T\n## 1 Eins\nRoom to reason lowers the count of the small model. Prices are posted.\n' > "$d/kurz.md"
printf '# Z\nThe interval of the larger model includes zero, so its fall is not shown.\n' > "$d/zusatz.md"
printf '# T\n## 1 Eins\nOnly the small model falls. Prices are posted.\n' > "$d/neu.md"
probe verloren 1 "2 Einschränkungen der alten Fassung" "$d/alt.md" "$d/kurz.md"
probe abschnitt 1 "1 Einschränkungen der alten Fassung" "$d/alt.md" "$d/kurz.md" --abschnitt "1 Eins"
probe zusatz 1 "steht in zusatz.md): The interval" "$d/alt.md" "$d/kurz.md" "$d/zusatz.md" --abschnitt "1 Eins"
probe alle 1 "The local series reaches 64.91 %" "$d/alt.md" "$d/kurz.md" --alle --abschnitt "1 Eins"
probe gleich 0 "0 Einschränkungen" "$d/alt.md" "$d/alt.md"
probe only 1 "(only): Only the small model falls." --neu "$d/alt.md" "$d/neu.md"
probe titel 2 "nicht genau einmal" "$d/alt.md" "$d/kurz.md" --abschnitt "9 Neun"
probe aufruf 2 "tools/kuerzungsprobe.py" "$d/alt.md"
k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/neu.md" | grep -o 'K-[0-9a-f]*'); echo "- $k: x.py. Umfang: beide Arme, beide gezählt." > "$d/bericht.md"
probe bericht 0 "1 neue Sätze" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/bericht.md"
probe bericht-fremd 1 "1 ohne Antwort" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/kurz.md"
probe ganz-alt 1 "1 Sätze mit only" --ganz "$d/neu.md"
probe ganz-zwei-berichte 0 "0 ohne Antwort" --ganz "$d/neu.md" --bericht "$d/kurz.md" --bericht "$d/bericht.md"
probe ganz-aufruf 2 "tools/kuerzungsprobe.py" --ganz "$d/neu.md" "$d/alt.md"
# L#122: Sammelantwort und „steht im Zusatzmaterial“ reichen für eine Einschränkung nicht
A=("$d/alt.md" "$d/kurz.md" "$d/zusatz.md" --abschnitt "1 Eins"); k=$("$here/kuerzungsprobe.py" "${A[@]}" | grep -o 'K-[0-9a-f]*')
echo "- Wörtlich im Zusatzmaterial: $k, K-000001, K-000002, K-000003, K-000004, K-000005. trägt: 6.2" > "$d/sammel.md"
probe sammel 1 "nur Sammelantwort für mehr als 5" "${A[@]}" --bericht "$d/sammel.md"
echo "- $k: steht im Zusatzmaterial." > "$d/z.md"; probe nur-zusatz 1 "ohne „trägt: oder entbehrlich:“" "${A[@]}" --bericht "$d/z.md"
echo "- $k: trägt: Satz 1, „of the small model“." > "$d/z.md"; probe traegt 0 "0 ohne Antwort" "${A[@]}" --bericht "$d/z.md"
echo "- $k: entbehrlich: Der Artikel nennt den Rückgang nicht." > "$d/z.md"; probe entbehrlich 0 "0 ohne Antwort" "${A[@]}" --bericht "$d/z.md"
a=$("$here/kuerzungsprobe.py" "$d/alt.md" "$d/kurz.md" --alle | grep -o 'K-[0-9a-f]*' | tr '\n' ' ')
echo "- $a K-000001 K-000002 K-000003 K-000004 K-000005 weg" > "$d/z.md"; probe alle-sammel 1 "3 Sätze der alten Fassung ohne ähnlichen Satz in der neuen, 2 ohne" "$d/alt.md" "$d/kurz.md" --alle --bericht "$d/z.md"
# L#123: „unverändert“ ohne Umfang
k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/neu.md" | grep -o 'K-[0-9a-f]*'); echo "- $k: unverändert, nur Nummern." > "$d/z.md"
probe unveraendert 1 "Antwort ohne „Umfang:“" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/z.md"
# L#124: Zahl von Modellen ohne only, never …
printf '# T\nRoom lowers the loss for six of the eight and raises it for two.\n' > "$d/m.md"
k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/m.md" | grep -o 'K-[0-9a-f]*'); probe modelle 1 "(six of the eight)" --neu "$d/alt.md" "$d/m.md"
echo "- $k: x.py. Umfang: acht." > "$d/z.md"; probe modelle-umfang 1 "Antwort ohne „Zählweise:“" --neu "$d/alt.md" "$d/m.md" --bericht "$d/z.md"
echo "- $k: x.py. Zählweise: Intervall ohne null." > "$d/z.md"; probe modelle-ja 0 "0 ohne Antwort" --neu "$d/alt.md" "$d/m.md" --bericht "$d/z.md"
printf '# T\nNo arm helps six of the eight.\n' > "$d/b.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/b.md" | grep -o 'K-[0-9a-f]*')
echo "- $k: Zählweise: Punkte." > "$d/z.md"; probe beides 1 "Antwort ohne „Umfang:“" --ganz "$d/b.md" --bericht "$d/z.md"
# L#131: Umfang nennt eine Zahl von Modellen, der Satz nicht
printf '# T\nOther models state the truth in almost every answer, and many false statements cost their owner nothing.\n' > "$d/o.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/o.md" | grep -o 'K-[0-9a-f]*')
echo "- $k: Tabellen 2 und 8. Umfang: fünf Modelle unter der Pivot-Regel." > "$d/z.md"; probe andere 1 "der Umfang nennt eine Zahl von Modellen, der Satz nicht" --ganz "$d/o.md" --bericht "$d/z.md"
echo "- $k: Tabellen 2 und 8. Umfang: fünf Modelle. Zahl im Satz entbehrlich: sie steht davor." > "$d/z.md"; probe andere-ja 0 "0 ohne Antwort" --ganz "$d/o.md" --bericht "$d/z.md"
printf '# T\nFive of our thirteen models state the truth in almost every answer.\n' > "$d/o.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/o.md" | grep -o 'K-[0-9a-f]*')
echo "- $k: Tabelle 2. Umfang: fünf von dreizehn Modellen." > "$d/z.md"; probe fuenf 0 "0 ohne Antwort" --ganz "$d/o.md" --bericht "$d/z.md"
# L#137: Größenwort ohne Zahl, nur bei neuen Sätzen
printf '# T\nWith averages the market would lose little here: they reach 96.81 %%. On the small rounds the count is 5 of 9.\n' > "$d/w.md"; k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/w.md" | grep -o 'K-[0-9a-f]*')
probe groesse 1 "1 neue Sätze" --neu "$d/alt.md" "$d/w.md"; probe groesse-ganz 0 "0 Sätze" --ganz "$d/w.md"
echo "- $k: Tabelle 5." > "$d/z.md"; probe groesse-ohne 1 "Antwort ohne „Maß: oder kein Maß nötig:“" --neu "$d/alt.md" "$d/w.md" --bericht "$d/z.md"
echo "- $k: Maß: wenig." > "$d/z.md"; probe groesse-wort 1 "„Maß:“ ohne Zahl" --neu "$d/alt.md" "$d/w.md" --bericht "$d/z.md"
echo "- $k: Maß: 3.19 Punkte, Tabelle 5." > "$d/z.md"; probe groesse-ja 0 "0 ohne Antwort" --neu "$d/alt.md" "$d/w.md" --bericht "$d/z.md"
# L#136: wortgleiche Antwort der alten Fassung bei einem geänderten Satz
k=$("$here/kuerzungsprobe.py" --neu "$d/alt.md" "$d/neu.md" | grep -o 'K-[0-9a-f]*'); echo "- $k („Only the small …“): x.py. Umfang: zwei Arme." > "$d/z.md"
echo "- K-0123ab („No arm falls …“); K-0123ac („All …“): x.py. Umfang: zwei Arme." > "$d/alt-r.md"
probe uebernommen 1 "„neu geprüft: …“ fehlt; sie lautet: x.py. Umfang: zwei Arme." --neu "$d/alt.md" "$d/neu.md" --bericht "$d/z.md" --bericht-alt "$d/alt-r.md"
sed -i 's/$/ neu geprüft: beide Arme gezählt./' "$d/z.md"; probe neu-geprueft 0 "0 ohne Antwort" --neu "$d/alt.md" "$d/neu.md" --bericht "$d/z.md" --bericht-alt "$d/alt-r.md"
probe alt-ganz 2 "tools/kuerzungsprobe.py" --ganz "$d/neu.md" --bericht-alt "$d/alt-r.md"
# L#142: any, whatever und cannot zählen, und ein Satz über eine Regel braucht die Suche nach einem Gegenbeispiel
printf '# T\nUnder list prices such a buyer gains by any statement that gets it served.\n' > "$d/r.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/r.md" | grep -o 'K-[0-9a-f]*'); probe any 1 "(any): Under list prices" --ganz "$d/r.md"
echo "- $k: Umfang: jede Meldung." > "$d/z.md"; probe any-ohne 1 "Antwort ohne „Gegenbeispiel gesucht: oder keine Regel:“" --ganz "$d/r.md" --bericht "$d/z.md"
echo "- $k: Umfang: jede Meldung. Gegenbeispiel gesucht: gegenbeispiele.py, 0 von 15." > "$d/z.md"; probe any-ja 0 "0 ohne Antwort" --ganz "$d/r.md" --bericht "$d/z.md"
printf '# T\nWhatever the arm, the time is counted. The agent cannot see it.\n' > "$d/r.md"; probe whatever-cannot 1 "2 Sätze mit only" --ganz "$d/r.md"
# L#147: zwei gleiche Zahlen von Modellen
printf '# T\nWithout it, six of the eight stated the truth more often, but with six the market stayed below.\n' > "$d/s.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/s.md" | grep -o 'K-[0-9a-f]*')
echo "- $k: Zählweise: Intervalle." > "$d/z.md"; probe sechs 1 "Antwort ohne „dieselben: oder keine Modelle:“" --ganz "$d/s.md" --bericht "$d/z.md"
echo "- $k: Zählweise: Intervalle. nicht dieselben: x.py." > "$d/z.md"; probe sechs-verschwiegen 1 "nicht dieselben Modelle, und der Satz sagt es nicht" --ganz "$d/s.md" --bericht "$d/z.md"
echo "- $k: Zählweise: Intervalle. dieselben: x.py." > "$d/z.md"; probe sechs-gleich 0 "0 ohne Antwort" --ganz "$d/s.md" --bericht "$d/z.md"
printf '# T\nWithout it, six of the eight stated the truth more often, but with six (not the same six) the market stayed below.\n' > "$d/s.md"; k=$("$here/kuerzungsprobe.py" --ganz "$d/s.md" | grep -o 'K-[0-9a-f]*')
echo "- $k: Zählweise: Intervalle. nicht dieselben: x.py." > "$d/z.md"; probe sechs-gesagt 0 "0 ohne Antwort" --ganz "$d/s.md" --bericht "$d/z.md"
printf '# T\nTwo of our models gain under two rules, and Section 6.2 and 6.2 say so.\n' > "$d/s.md"; probe sechs-regeln 0 "0 Sätze" --ganz "$d/s.md"
g() { git -C "$here/.." show "$1:knowledge/o71/$2" > "$d/$3" 2> /dev/null; }
if g 7d2dbe7^ entwurf-paper1.md a.md && g 7d2dbe7 entwurf-paper1.md b.md && g 7d2dbe7 zusatz-paper1.md c.md; then
  probe echt-ausgabe 1 "median 485 to 6717 output tokens" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-beide 1 "lower than with room to reason alone for seven" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-denkt 1 "gpt-oss-120b reasons and still departs" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2"
  probe echt-ueberschuss 1 "64.91 % of the optimum locally" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2" --alle
  probe echt-vorhersage 1 "held, downward" "$d/a.md" "$d/b.md" "$d/c.md" --abschnitt "### 6.2" --alle
  probe echt-only 1 "opus only without its tool's text" --neu "$d/a.md" "$d/b.md"
  g aa22799^ entwurf-paper1.md a.md; g aa22799 entwurf-paper1.md b.md; g aa22799 zusatz-paper1.md c.md; g aa22799 gegenpruefung-jaamas-v4.md r.md
  probe echt-sammel 1 "K-78edd5 (höchstens 50 % seiner Wörter in einem neuen Satz, steht in c.md; nur Sammelantwort" "$d/a.md" "$d/b.md" "$d/c.md" --alle --bericht "$d/r.md"
  probe echt-unveraendert 1 "K-863518 (any, no; Antwort ohne „Umfang:“)" --ganz "$d/a.md" --bericht "$d/r.md"
  probe echt-modelle 1 "lowered the surplus lost for six of the eight" --neu "$d/a.md" "$d/b.md"
else echo "kuerzungsprobe: Fassungen vom 22.12. nicht in diesem Klon, 6 Proben ausgelassen"; fi
echo "kuerzungsprobe: $n Proben grün"
