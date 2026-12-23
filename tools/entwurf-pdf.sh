#!/usr/bin/env bash
# PDF eines Entwurfs zum Gegenlesen (L#87: das PDF vom 20.12. trug im Seitenkopf noch „draft of 19 December … after two
# independent readings“, aus einer Vorlage im Scratchpad mit fest eingetragenem Datum).
#   tools/entwurf-pdf.sh <entwurf.md> <ziel.pdf> "<lesestand>" [anhang.md …]
# Von jedem Anhang kommt der englische Teil dazu: ab „## Appendix“ oder „## Supplementary“ bis zur nächsten Zeile „---“;
# in Zitaten (den Fragen in Anhang B) bleibt jeder Zeilenumbruch und jedes „<…>“ (pandoc liest „<one sentence>“ sonst als
# HTML und lässt es weg, am 23.12. in S6 und dreimal in Anhang B); gezählt wird es im HTML, ein Verlust ist Exit 1.
# Der Kopf (erste Zeile des PDF und Seitenkopf) kommt aus git und der Uhr: Datum von heute, Zweig und Commit, dazu der
# Lesestand in Worten (etwa "Section 6.5 read twice by an independent reader"). Verweigert einen Entwurf mit nicht
# committeten Änderungen, damit der Commit im Kopf stimmt. Titel aus dem Abschnitt "## Title", Text ab "## Abstract";
# Bilder aus dem Ordner des Entwurfs. Braucht pandoc und node mit playwright.
# Exit 0 mit dem PDF; 1, wenn ein Schritt scheitert; 2 bei falschem Aufruf.
set -uo pipefail
[ $# -ge 3 ] && [ -n "$3" ] || { echo "Aufruf: $0 <entwurf.md> <ziel.pdf> \"<lesestand>\" [anhang.md …]" >&2; exit 2; }
hier=$(cd "$(dirname "$0")" && pwd); md=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); ziel=$2; lesestand=$3
[ -f "$md" ] || { echo "entwurf-pdf: keine Datei: $1" >&2; exit 2; }
shift 3
anhaenge=(); for a in "$@"; do [ -f "$a" ] && anhaenge+=("$(realpath "$a")") || { echo "entwurf-pdf: keine Datei: $a" >&2; exit 2; }; done
cd "$(dirname "$md")" || exit 1
git diff --quiet HEAD -- "$md" "${anhaenge[@]}" || { echo "entwurf-pdf: der Entwurf oder ein Anhang hat nicht committete Änderungen; erst committen (der Kopf nennt den Commit)" >&2; exit 1; }
sha=$(git rev-parse --short HEAD) && zweig=$(git symbolic-ref --short -q HEAD || echo detached) || exit 1
titel=$(awk '/^## Title/{f=1;next} f&&NF{gsub(/^\*|\*$/,"");print;exit}' "$md")
[ -n "$titel" ] || { echo "entwurf-pdf: kein Abschnitt '## Title' mit Titel" >&2; exit 1; }
grep -q '^## Abstract' "$md" || { echo "entwurf-pdf: kein Abschnitt '## Abstract'" >&2; exit 1; }
datum=$(LC_ALL=C date -u +"%-d %B %Y")
kurz=${titel%%:*}
kopf="$kurz: draft of $datum ($zweig $sha)"
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
cp -r "$(dirname "$md")"/*.svg "$(dirname "$md")"/*.png "$tmp"/ 2> /dev/null
{ echo "# $titel"; echo; echo "*Draft of $datum ($zweig $sha). $lesestand. Open points are marked TODO.*"; echo
  sed -n '/^## Abstract/,$p' "$md" | sed -E 's/^!\[[^]]*\]\(([^)]+)\)/![](\1)/'; } > "$tmp/paper.md"
for a in "${anhaenge[@]}"; do
  awk '/^## (Appendix|Supplementary)/{f=1} f&&/^---$/{exit} f&&/^>/{gsub(/</,"\\&lt;"); $0=$0"  "} f' "$a" > "$tmp/anhang.md"
  [ -s "$tmp/anhang.md" ] || { echo "entwurf-pdf: kein Abschnitt '## Appendix' oder '## Supplementary' in $a" >&2; exit 1; }
  { echo; cat "$tmp/anhang.md"; } >> "$tmp/paper.md"
done
# Tiefgestelltes (v_b, W_−b, Σ_{a≠b}) außerhalb von Code: pandoc liest zwei „_“ einer Formelzeile sonst als Kursivschrift.
python3 - "$tmp/paper.md" <<'PY' || exit 1
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
s = re.sub("(`[^`\n]*`)|(?<=[vpWScΣ\u0302])_(−?[a-z]\\b|\\{[^}\n]+\\})", lambda m: m[1] or f"<sub>{m[2].strip('{}')}</sub>", s)
open(p, "w", encoding="utf-8").write(s)
PY
cp "$hier/entwurf-pdf.css" "$tmp/style.css"
(cd "$tmp" && pandoc paper.md -s --css style.css --embed-resources --metadata title="$kurz" -o paper.html) || { echo "entwurf-pdf: pandoc gescheitert" >&2; exit 1; }
soll=$(grep '^>' "$tmp/paper.md" | grep -o '&lt;' | wc -l); ist=$(grep -o '&lt;' "$tmp/paper.html" | wc -l)
[ "$ist" -ge "$soll" ] || { echo "entwurf-pdf: $soll „<“ in Zitaten, im HTML nur $ist" >&2; exit 1; }
node "$hier/entwurf-pdf.js" "$tmp/paper.html" "$tmp/out.pdf" "$kopf" || { echo "entwurf-pdf: Druck gescheitert" >&2; exit 1; }
mkdir -p "$(dirname "$ziel")" && cp "$tmp/out.pdf" "$ziel" || exit 1
echo "entwurf-pdf: $ziel ($kopf)"
