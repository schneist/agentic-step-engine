#!/usr/bin/env bash
# Probe für tools/quellen-probe.py (L#38, L#114).
set -u
here=$(cd "$(dirname "$0")" && pwd); d=$(mktemp -d) || exit 2; trap 'rm -rf "$d"' EXIT; n=0
probe() { # <Name> <Exit> <erwartet> <Text> [Argumente …]
  local name=$1 soll=$2 will=$3 out rc; printf '%s\n' "$4" > "$d/t.md"; shift 4; out=$("$here/quellen-probe.py" "$d/t.md" "$@" 2>&1); rc=$?; n=$((n+1))
  [ "$rc" -eq "$soll" ] || { echo "test $name: Exit $rc statt $soll: $out"; exit 1; }
  case "$out" in *"$will"*) ;; *) echo "test $name: erwartet „$will“: $out"; exit 1;; esac
}
printf '# B\n\n## Li 2017\n\ndoi x\n\n> a strategy is obviously dominant if and only if\n\n## Alt 1999\n\n> ein Satz ohne Angabe im Text, der übrig ist\n' > "$d/b.md"
printf '# B\n\n## Li 2017\n\n> dominant\n' > "$d/kurz.md"
probe klammer 0 "ABS  Groves 1973" "As shown [Groves 1973 (ABS); Clarke 1971 (META)]."
probe davor 0 "ABS  Li 2017; R. Zhou et al. 2017; Scheffel, Ziegler and Bichler 2012" \
  "In one of two models. Li [2017 (ABS)] says so. Closest, R. Zhou et al. [2017 (ABS)] bid. In auctions, Scheffel, Ziegler and Bichler [2012 (ABS)] test."
probe ohne-marke 1 "ohne Marke: Li 2017" "Li [2017] says so."
probe beleg 0 "Belege: 1 von 1 Angaben mit ABS; ohne Angabe im Text: Alt 1999" "Li [2017 (ABS)] says so." --belege "$d/b.md"
probe fehlt 1 "ABS ohne Satz der Zusammenfassung in den Belegen: Qi et al. 2026" "Li [2017 (ABS)] and Qi et al. [2026 (ABS)] say so." --belege "$d/b.md"
probe zu-kurz 1 "in den Belegen: Li 2017" "Li [2017 (ABS)] says so." --belege "$d/kurz.md"
probe volltext 0 "Belege: 0 von 0" "Li [2017 (FT)] says so." --belege "$d/kurz.md"
echo "quellen-probe: $n Proben grün"
