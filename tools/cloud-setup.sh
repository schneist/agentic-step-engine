#!/usr/bin/env bash
# Richtet eine frische Cloud-Session für sbt ein (L#14, verstärkt L#12). Idempotent; jeder Schritt wird geprüft.
#   tools/cloud-setup.sh <verzeichnis-für-sbt>
# 1. bubblewrap, wenn bwrap fehlt (apt-get; die Sandbox-Tests brauchen es)
# 2. ~/.sbt/repositories mit Spiegeln von Maven Central, wenn die Datei fehlt (repo.scala-sbt.org ist gesperrt)
# 3. sbt 1.10.7 als Release-Archiv nach <verzeichnis>/sbt, wenn dort keines liegt
# 4. die Hooks von ase im Projekt der Sitzung (tools/sitzung-hooks.sh, L#85)
# Danach: ASE_SBT=<verzeichnis>/sbt/bin/sbt tools/sbt-cloud.sh … (sbt-cloud.sh nutzt die Spiegel, wenn die Datei da ist).
# Exit 1, sobald ein Schritt scheitert.
set -euo pipefail
[ $# -eq 1 ] || { echo "Aufruf: $0 <verzeichnis-für-sbt>" >&2; exit 2; }
mkdir -p "$1"; ziel=$(cd "$1" && pwd)
if ! command -v bwrap > /dev/null 2>&1; then
  apt-get update -qq && apt-get install -y -qq bubblewrap
  command -v bwrap > /dev/null 2>&1 || { echo "cloud-setup: bwrap fehlt weiter" >&2; exit 1; }
fi
echo "bwrap: $(command -v bwrap)"
if [ ! -f "$HOME/.sbt/repositories" ]; then
  mkdir -p "$HOME/.sbt"
  printf '%s\n' '[repositories]' '  local' \
    '  google-central: https://maven-central.storage-download.googleapis.com/maven2/' \
    '  apache-central: https://repo.maven.apache.org/maven2/' > "$HOME/.sbt/repositories"
fi
echo "Spiegel: $HOME/.sbt/repositories"
if [ ! -x "$ziel/sbt/bin/sbt" ]; then
  curl -fsSL -o "$ziel/sbt.tgz" https://github.com/sbt/sbt/releases/download/v1.10.7/sbt-1.10.7.tgz
  tar -xzf "$ziel/sbt.tgz" -C "$ziel" && rm -f "$ziel/sbt.tgz"
fi
[ -x "$ziel/sbt/bin/sbt" ] || { echo "cloud-setup: kein sbt unter $ziel/sbt" >&2; exit 1; }
echo "sbt: $ziel/sbt/bin/sbt"
"$(cd "$(dirname "$0")" && pwd)/sitzung-hooks.sh"
