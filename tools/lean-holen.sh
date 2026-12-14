#!/usr/bin/env bash
# Holt Lean in der Fassung, mit der die Texte in knowledge/o71/lean/ geprüft sind, als Release-Archiv des Projekts
# (github.com/leanprover/lean4, L#36) und nennt den Pfad des Programms. `elan` geht in der Cloud-Session nicht
# (Host von lean-lang.org nicht freigegeben).
#   tools/lean-holen.sh <verzeichnis>     danach: tools/lean-probe.sh <verzeichnis>/lean/bin/lean
# Ist dort schon ein Lean dieser Fassung, wird nichts geladen. Das Archiv hat etwa 610 MB, entpackt etwa 3 GB.
# Exit 0 nur, wenn `lean --version` am Ende die erwartete Fassung nennt.
set -euo pipefail
[ $# -eq 1 ] || { echo "Aufruf: $0 <verzeichnis>" >&2; exit 2; }
fassung=4.36.0
ziel=$1
lean=$ziel/lean/bin/lean
passt() { [ -x "$lean" ] && "$lean" --version 2>/dev/null | grep -q "version $fassung,"; }
if passt; then echo "lean-holen: schon da: $lean"; exit 0; fi
command -v zstd > /dev/null || { echo "lean-holen: zstd fehlt (Paket der Distribution: zstd)" >&2; exit 3; }
[ ! -e "$ziel/lean" ] || { echo "lean-holen: $ziel/lean gibt es, ist aber nicht Lean $fassung; nichts überschrieben" >&2; exit 3; }
mkdir -p "$ziel/lean-archiv"
archiv=$ziel/lean-archiv/lean-$fassung-linux.tar.zst
curl -fsSL --retry 3 -o "$archiv" "https://github.com/leanprover/lean4/releases/download/v$fassung/lean-$fassung-linux.tar.zst"
mkdir "$ziel/lean"
tar --zstd -xf "$archiv" -C "$ziel/lean" --strip-components=1
rm -f "$archiv"; rmdir "$ziel/lean-archiv" 2>/dev/null || true
passt || { echo "lean-holen: $lean nennt nicht Fassung $fassung" >&2; exit 1; }
echo "lean-holen: $lean"
"$lean" --version
