#!/bin/bash
# ase aus dem Klon $ASE_KLON, sonst genau wie ~/bin/ase aus ase/cloud/einrichten.sh von ducktest (dort ~/ase-stable).
exec env LANG=C.UTF-8 LC_ALL=C.UTF-8 \
  JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} -Dfile.encoding=UTF-8 -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8" \
  PATH="$HOME/bin:$HOME/ducktest-venv/bin:/opt/node22/bin:/usr/local/bin:/usr/bin:/bin" "${ASE_KLON:?}/bin/ase" "$@"
