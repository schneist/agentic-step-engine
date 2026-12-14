#!/usr/bin/env bash
# Prüft die Lean-Texte zu O#71 und ihre Gegenproben (L#10, L#25).
#   tools/lean-probe.sh <lean>      <lean> ist der Pfad des Programms `lean` (Lean 4.36.0, ohne Mathlib)
# 1. Jede Datei in knowledge/o71/lean/ wird angenommen, und kein Satz hängt an `sorryAx`.
# 2. Jede Gegenprobe baut in eine Kopie von Proposition2.lean einen Fehler ein; Lean muss die Kopie ablehnen, und
#    der genannte Satz muss danach an `sorryAx` hängen (rot mit dem erwarteten Grund).
# Exit 0 nur, wenn beides für alle gilt. Die Dateien im Repository werden nicht verändert.
set -uo pipefail
[ $# -eq 1 ] && [ -x "$1" ] || { echo "Aufruf: $0 <lean>" >&2; exit 2; }
lean=$1
wurzel=$(cd "$(dirname "$0")/.." && pwd)
dir=$wurzel/knowledge/o71/lean
tmp=$(mktemp -d) || exit 2
trap 'rm -rf "$tmp"' EXIT
fehler=0

for f in Boerse Fehlbetrag Periode Proposition2; do
  if ! "$lean" "$dir/$f.lean" > "$tmp/$f.out" 2>&1; then
    echo "ROT   $f.lean wird nicht angenommen"; sed -n 1,5p "$tmp/$f.out"; fehler=1
  elif grep -q sorryAx "$tmp/$f.out"; then
    echo "ROT   $f.lean hängt an sorryAx"; fehler=1
  else
    echo "grün  $f.lean ($(grep -c 'depends on axioms\|does not depend on any axioms' "$tmp/$f.out") Sätze)"
  fi
done

# Gegenprobe: <name> <satz, der danach an sorryAx hängen muss> <sed-ausdruck>
gegenprobe() {
  local name=$1 satz=$2 ausdruck=$3
  sed -e "$ausdruck" "$dir/Proposition2.lean" > "$tmp/G.lean" || { echo "ROT   $name: sed scheitert"; fehler=1; return; }
  if cmp -s "$dir/Proposition2.lean" "$tmp/G.lean"; then echo "ROT   $name: der Ausdruck ändert nichts"; fehler=1; return; fi
  if "$lean" "$tmp/G.lean" > "$tmp/G.out" 2>&1; then echo "ROT   $name: trotz Fehler angenommen"; fehler=1; return; fi
  if grep -q "'Proposition2.$satz' depends on axioms: .*sorryAx" "$tmp/G.out"; then
    echo "grün  Gegenprobe $name: abgelehnt in $satz"
  else
    echo "ROT   $name: abgelehnt, aber nicht in $satz"; grep -m 3 error "$tmp/G.out"; fehler=1
  fi
}

gegenprobe "Schluss um 1 schärfer" proposition2 \
  's/p (ray 1) ≤ Wm - S (x (ray 1)) := by/p (ray 1) ≤ Wm - S (x (ray 1)) - 1 := by/'
gegenprobe "(iii) um 1 abgeschwächt" proposition2 \
  's/(hIR : ∀ s, 0 ≤ val s (x s) - p s)/(hIR : ∀ s, -1 ≤ val s (x s) - p s)/'
gegenprobe "Wartekosten zu klein" zoegernd \
  's/(hw : W0 - Wm < w)/(hw : W0 - Wm < w + 1)/'
gegenprobe "Schritt 1 mit falscher Gleichung" strahl \
  's/= (1 \* v (xr 1) + S (xr 1)) - (0 \* v (xr 0) + S (xr 0)) := by/= (1 * v (xr 1) + S (xr 1)) - (0 * v (xr 0) + S (xr 0)) + 1 := by/'
gegenprobe "(ii) im Strahl um 1 abgeschwächt" strahl \
  's/0 ≤ m → m ≤ 1 → l \* v (xr m) - pr m ≤ l \* v (xr l) - pr l)/0 ≤ m → m ≤ 1 → l * v (xr m) - pr m ≤ l * v (xr l) - pr l + 1)/'
gegenprobe "(i) im Strahl um 1 abgeschwächt" strahl \
  's/(hOpt : ∀ l, 0 ≤ l → l ≤ 1 → ∀ y, l \* v y + S y ≤ l \* v (xr l) + S (xr l)) :/(hOpt : ∀ l, 0 ≤ l → l ≤ 1 → ∀ y, l * v y + S y ≤ l * v (xr l) + S (xr l) + 1) :/'
gegenprobe "Beispiel: die Regel verlangt 101" beispiel \
  's/def bp : Bool × Rat → Rat := fun s => if bx s then 100 else 0/def bp : Bool × Rat → Rat := fun s => if bx s then 101 else 0/'

[ $fehler -eq 0 ] && echo "lean-probe: alles grün" || echo "lean-probe: ROT"
exit $fehler
