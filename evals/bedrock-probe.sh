#!/usr/bin/env bash
# Probe zu D#117: Jedes Modell plant Eval 1 einmal über provider bedrock (nur ase plan, nichts wird ausgeführt).
#   ASE_KOSTEN=<USD> tools/lauf.sh bedrock-probe <ausgabe-dir> python3 tools/aws/bedrock-zugang.py \
#     evals/bedrock-probe.sh <konfigurationen-dir> <ausgabe-dir> <modell> …
# <konfigurationen-dir>: je Modell eine <modell>.json mit modelId, region, serviceTier, maxTokens, preisIn, preisOut
# (auction, agents/configs/bedrock). Startet nur über tools/lauf.sh und nur, wenn die Obergrenze unter ASE_KOSTEN
# liegt (L#19, L#29): je Modell 3 Runden zu 8000 Tokens Eingabe und maxTokens Ausgabe.
# Schreibt je Modell <modell>.json (Konfiguration), .txt, .plan.json, .summary.json, .exit und am Ende tabelle.md.
# Kosten in der Tabelle: Summe der Tokens zum Preis der Ausgabe, also eine Obergrenze (der Plan trennt sie nicht).
set -uo pipefail
[ $# -ge 3 ] || { sed -n 2,10p "$0" >&2; exit 2; }
cfg=$1; out=$2; shift 2
repo=$(cd "$(dirname "$0")/.." && pwd)
[ -e "$out/bedrock-probe.lock" ] || { echo "nur über tools/lauf.sh bedrock-probe $out …" >&2; exit 2; }
python3 - "$cfg" "$out" "${ASE_KOSTEN:-0}" "$@" <<'PY' || exit 2
import json, sys
cfg, out, betrag, modelle = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4:]
summe = 0
for m in modelle:
    c = json.load(open(f"{cfg}/{m}.json"))
    summe += 3 * (8000 * c["preisIn"] + c["maxTokens"] * c["preisOut"]) / 1e6
    json.dump({"model": {"provider": "bedrock", "model": c["modelId"], "serviceTier": c["serviceTier"], "maxTokens": c["maxTokens"],
                         "endpoint": f"https://bedrock-runtime.{c['region']}.amazonaws.com"}, "nestingLimit": 3}, open(f"{out}/{m}.json", "w"))
print(f"Obergrenze {summe:.3f} USD, genannt {betrag} USD")
sys.exit(summe > betrag)
PY
eins() {
  local d=$out/$1
  timeout 900 "$repo/bin/ase" plan --task "$repo/evals/1-todos/task.md" --envelope "$repo/evals/1-todos/envelope.json" \
    --config "$d.json" --out "$d.plan.json" --summary "$d.summary.json" > "$d.txt" 2>&1
  echo $? > "$d.exit"
}
i=0
for m in "$@"; do eins "$m" & i=$((i+1)); [ $((i % 4)) = 0 ] && wait; done
wait
python3 - "$cfg" "$out" "$@" <<'PY' | tee "$out/tabelle.md"
import json, os, sys
cfg, out, modelle = sys.argv[1], sys.argv[2], sys.argv[3:]
print("| Modell | Exit | Aufrufe | Ablehnungen Tor 1 | unbrauchbar | Tokens | USD höchstens |\n|---|---|---|---|---|---|---|")
summe = 0
for m in modelle:
    e = open(f"{out}/{m}.exit").read().strip()
    p = f"{out}/{m}.summary.json"
    s = json.load(open(p)) if os.path.exists(p) else {}
    usd = s.get("tokens", 0) * json.load(open(f"{cfg}/{m}.json"))["preisOut"] / 1e6; summe += usd
    print(f"| {m} | {e} | {s.get('planCalls', '–')} | {s.get('gate1Rejections', '–')} | {s.get('unusableAnswers', '–')} | {s.get('tokens', '–')} | {usd:.4f} |")
print(f"\nSumme höchstens {summe:.4f} USD")
PY
