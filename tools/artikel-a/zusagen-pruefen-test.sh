#!/usr/bin/env bash
# Probe für tools/artikel-a/zusagen-pruefen.py an einem erfundenen Plan: Eine vollständige Liste besteht, jede Lücke wird genannt.
#   tools/artikel-a/zusagen-pruefen-test.sh      Exit 0: alle Proben grün; 1: eine rot (die Zeile nennt sie)
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0; export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$d/klon/agents/firma"; printf 't = tabelle("Zahl A je Modell", [])\nfür ("x", "Zahl B"):\n' > "$d/klon/agents/firma/tabellen.py"
cat > "$d/plan" <<'P'
### 3.1 Vorher
Hier sagt der Artikel nichts.
### 3.2 Zellen
Ein Satz ohne Zusage. Die Hälfte steht im Zusatzmaterial. Noch ein Satz.
### 3.4 Maße
- **Erstes Maß:** eine Zahl. Daneben steht der Unterschied.
- ohne Fettdruck
### 3.14 Modelle
- **Zählen.** Die anderen stehen daneben, gekennzeichnet.
### 3.15 Nachher
Hier nennt der Artikel nichts.
## 4 Entscheidungen
Der Artikel sagt das.
P
cat > "$d/gut" <<'L'
| Satz beginnt mit | Stelle |
|---|---|
| Die Hälfte steht | Tabelle „Zahl A“ (alle) |
| - **Erstes Maß:** | Tabelle „Zahl A“, Tabelle „Zahl B“ |
| Daneben steht | Text: 5.1 |
| Die anderen stehen | nicht: Probe |
L
probe() { # <name> <exit> <text> [<weitere Argumente>]
  local name=$1 soll=$2 text=$3; shift 3; n=$((n + 1)); aus=$(python3 "$here/zusagen-pruefen.py" --plan "$d/plan" --liste "$d/liste" "$@" 2>&1); rc=$?
  [ $rc -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $aus"; exit 1; }
  case "$aus" in *"$text"*) ;; *) echo "test $name: Meldung fehlt ($text): $aus"; exit 1;; esac; }
cp "$d/gut" "$d/liste"; probe gut 0 '4 Sätze des Plans, 4 Zeilen, 2 Tabellen (nicht gegen den Bau geprüft), 0 Mängel'; probe gut-klon 0 '2 Tabellen, 0 Mängel' "$d/klon"
sed '/^| Die Hälfte/d' "$d/gut" > "$d/liste"; probe satz-fehlt 1 '„Die Hälfte steht im Zusatzmaterial.“ hat 0 Zeilen'
sed '/Erstes Maß/d' "$d/gut" > "$d/liste"; probe mass-fehlt 1 '„- **Erstes Maß:** eine Zahl.“ hat 0 Zeilen'
{ cat "$d/gut"; echo '| Die Hälfte | Text: 5 |'; } > "$d/liste"; probe doppelt 1 'hat 2 Zeilen'
{ cat "$d/gut"; echo '| Der Artikel sagt das. | Text: 5 |'; } > "$d/liste"; probe fremd 1 'Zeile „Der Artikel sagt das.“: kein Satz des Plans beginnt so'
sed 's/Text: 5.1/irgendwo/' "$d/gut" > "$d/liste"; probe stelle 1 'die Stelle ist weder Tabelle noch Text'
sed 's/„Zahl B“/„Zahl C“/' "$d/gut" > "$d/liste"; probe tabelle-ohne-klon 0 '0 Mängel'; probe tabelle 1 'Tabelle „Zahl C“ steht nicht in agents/firma/tabellen.py' "$d/klon"
probe aufruf 2 'zusagen-pruefen.py [--plan' "$d/nirgends"
echo "zusagen-pruefen: $n Proben grün"
