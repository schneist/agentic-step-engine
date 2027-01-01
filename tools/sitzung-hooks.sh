#!/usr/bin/env bash
# Trägt die Hooks von ase in die Einstellungen des Projekts der Sitzung ein (L#85): In der Cloud-Sitzung ist das Projekt
# der Ordner über den Klonen (/home/user), nicht ase; dessen .claude/settings.json gilt dort nicht, also griffen weder
# die Schreibsperre während eines Laufs (L#75) noch die Prüfung der Leitstand-Zeiten (L#85). Auch die Erinnerung ans Holen (L#152) kommt so dorthin.
#   tools/sitzung-hooks.sh [projektordner]     Vorgabe: der Ordner, in dem der Klon von ase liegt
# Übernimmt alle Hooks (PreToolUse; Stop für die Zahlen im Chat, L#101) aus .claude/settings.json dieses Klons, mit festen Pfaden statt $CLAUDE_PROJECT_DIR,
# in <projektordner>/.claude/settings.json; andere Einstellungen dort bleiben, ein Hook steht danach genau einmal.
#   tools/sitzung-hooks.sh --pruefe [projektordner]     ändert nichts; nennt jeden Hook, der dort fehlt, Exit 1 (L#141:
# der Stop-Hook vom 22.12. fehlte bis zum 26.12., weil dieses Skript nur zu Beginn einer Sitzung lief). tools/zweig-stand.sh ruft es.
# Idempotent. Läuft zu Beginn jeder Sitzung und aus tools/cloud-setup.sh. Exit 0, wenn alle Hooks danach eingetragen
# sind; 1 sonst; 2 bei falschem Aufruf.
set -euo pipefail
pruefe=0; [ "${1:-}" != --pruefe ] || { pruefe=1; shift; }
[ $# -le 1 ] || { echo "Aufruf: $0 [projektordner]" >&2; exit 2; }
ase=$(cd "$(dirname "$0")/.." && pwd)
projekt=$(cd "${1:-$ase/..}" && pwd)
[ "$projekt" != "$ase" ] || { echo "sitzung-hooks: Projekt ist ase selbst, dort gelten die Hooks schon"; exit 0; }
if [ "$pruefe" -eq 1 ]; then
  exec python3 - "$ase" "$projekt/.claude/settings.json" <<'PY'
import json, os, sys
ase, ziel = sys.argv[1:]
befehle = lambda d: {(e, h["command"].replace('"$CLAUDE_PROJECT_DIR"', ase)) for e, l in d.get("hooks", {}).items() for x in l for h in x["hooks"]}
da = befehle(json.load(open(ziel))) if os.path.exists(ziel) else set()
fehlt = sorted(befehle(json.load(open(os.path.join(ase, ".claude", "settings.json")))) - da)
for e, b in fehlt:
    print(f"sitzung-hooks: {e}-Hook {os.path.basename(b)} fehlt in {ziel}; eintragen mit tools/sitzung-hooks.sh")
sys.exit(1 if fehlt else 0)
PY
fi
mkdir -p "$projekt/.claude"
python3 - "$ase" "$projekt/.claude/settings.json" <<'PY'
import json, os, sys
ase, ziel = sys.argv[1], sys.argv[2]
quelle = json.load(open(os.path.join(ase, ".claude", "settings.json")))
try:
    d = json.load(open(ziel))
except FileNotFoundError:
    d = {}
for ereignis, eintraege in quelle["hooks"].items():
    liste = d.setdefault("hooks", {}).setdefault(ereignis, [])
    for eintrag in eintraege:
        for h in eintrag["hooks"]:
            befehl = h["command"].replace('"$CLAUDE_PROJECT_DIR"', ase)
            if not any(x.get("command") == befehl for e in liste for x in e.get("hooks", [])):
                liste.append({**{k: v for k, v in eintrag.items() if k != "hooks"}, "hooks": [{**h, "command": befehl}]})
tmp = ziel + ".neu"
open(tmp, "w").write(json.dumps(d, indent=2) + "\n")
os.replace(tmp, ziel)
PY
for skript in lauf-sperre-schreiben.sh holen-erinnern.sh leitstand-zeit-pruefen.sh chat-zahlenprobe.py; do
  grep -q "$ase/tools/$skript" "$projekt/.claude/settings.json" || { echo "sitzung-hooks: $skript fehlt in $projekt/.claude/settings.json" >&2; exit 1; }
  [ -x "$ase/tools/$skript" ] || { echo "sitzung-hooks: $ase/tools/$skript nicht ausführbar" >&2; exit 1; }
done
echo "sitzung-hooks: $projekt/.claude/settings.json (Schreibsperre L#75, Erinnerung ans Holen L#152, Leitstand-Zeiten L#85, Zahlen im Chat L#101)"
