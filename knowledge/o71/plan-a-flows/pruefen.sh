#!/usr/bin/env bash
# Prüft die Flows für Artikel A ohne Modell: bauen.py --pruefen, dann ase plan für jeden Flow und für die Folge.
#   knowledge/o71/plan-a-flows/pruefen.sh [--schreiben]
# Mit --schreiben legt es den Explain jedes Flows nach explain/<flow>.txt; ohne prüft es, dass er dort so steht.
# Exit 1, wenn ein Flow DryRun nicht besteht, ein Explain anders dasteht oder bauen.py --pruefen anschlägt.
set -u
hier="$(cd "$(dirname "$0")" && pwd)"; repo="$(cd "$hier/../../.." && pwd)"; cd "$repo" || exit 1
export LC_ALL=C.UTF-8
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
rot=0; schreiben=0
[ "${1:-}" = "--schreiben" ] && schreiben=1
python3 "$hier/bauen.py" --pruefen || rot=1
mkdir -p "$hier/explain"
pruefe() {  # Name, dann die Argumente für ase plan
  local name="$1"; shift
  bin/ase plan "$@" --out "$tmp/$name.plan.json" > "$tmp/$name.roh" 2>&1; local code=$?
  grep -v -e '^Picked up ' -e '^ase: baue' "$tmp/$name.roh" > "$tmp/$name.txt"
  if [ $code -ne 0 ]; then echo "ROT   $name (Exit $code)"; head -6 "$tmp/$name.txt"; rot=1; return; fi
  if [ $schreiben = 1 ]; then cp "$tmp/$name.txt" "$hier/explain/$name.txt"
  elif ! cmp -s "$tmp/$name.txt" "$hier/explain/$name.txt"; then echo "ROT   $name: der Explain steht nicht so in explain/$name.txt"; rot=1; return; fi
  echo "ok    $name  $(grep -m1 '^dryrun' "$tmp/$name.txt" | sed 's/^dryrun *ok *//')"
}
while IFS=$'\t' read -r name config werte; do
  # shellcheck disable=SC2086
  pruefe "$name" --flow "$hier/$name.flow.json" --envelope "$hier/$name.envelope.json" --config "$hier/config-$config.json" $werte
done < <(python3 - "$hier/flows.json" <<'PY'
import json, sys
for f in json.load(open(sys.argv[1])):
    print(f["flow"], f["config"], " ".join(f"{k}=lokal" for k in f["params"]), sep="\t")
PY
)
for folge in "$hier"/*.folge.json; do pruefe "$(basename "$folge" .json)" --folge "$folge"; done
exit $rot
