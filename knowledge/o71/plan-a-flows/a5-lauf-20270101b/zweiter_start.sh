#!/usr/bin/env bash
# Trifft Einwand 4 aus dem zweiten Lauf von a5-lesen zu? Kein Modell, kein Netz: das Ersatzmodell des Baus antwortet.
#   zweiter_start.sh <auction-klon>
# Die Probe der acht bekommt einen Betrag; er wird auf ein Viertel gesetzt, damit der Wächter anhält. Dann startet lauf.py mit
# demselben betrag.json neu, wie jemand es von Hand täte, bis der Wächter nicht mehr anhält. Druckt je Start Exit und Ausgabe und am Ende die Summe gegen den Betrag.
set -euo pipefail
cd "$1"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export PYTHONDONTWRITEBYTECODE=1 BEDROCK_FAKE="$PWD/agents/firma/ersatz.py" FIRMA_RUNDEN=2 FIRMA_ABLAGE="$T/ablage" FIRMA_ERSATZ=wahr
mkdir "$T/ablage"; O=$T/wege/acht/probe
python3 agents/firma/betrag.py "$O" > /dev/null
python3 - "$O/betrag.json" <<'PY'
import json, sys
b = json.load(open(sys.argv[1])); b["usd"] /= 4; json.dump(b, open(sys.argv[1], "w"))
PY
for i in 1 2 3 4 5 6 7 8; do
  python3 agents/firma/lauf.py "$O" > "$T/log" 2>&1 && rc=0 || rc=$?
  echo "Start $i: Exit $rc"; grep -E "answers;|^guard|no start" "$T/log" | cut -c1-200
  [ "$rc" = 3 ] || break
done
python3 - "$O" <<'PY'
import json, sys
from pathlib import Path
o = Path(sys.argv[1]); b = json.loads(min(o.glob("betrag*.json"), key=lambda f: f.stat().st_mtime).read_text())["usd"]   # ab auction 087c3f1 heißt er nach dem Start betrag-<Zeit>.json
s = sum(json.loads(f.read_text()).get("total_cost_usd") or 0 for n in ("result.json", "fehler.json") for f in o.rglob(n))
print(f"Summe {s:.4f} USD gegen den Betrag {b:.4f} USD: {'darüber' if s > b * 1.0005 else 'nicht darüber'}")
PY
