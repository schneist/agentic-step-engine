#!/usr/bin/env bash
# Prüfdaten für tools/artikel-a/firma-abnahme-test.sh, kein Teil des Baus von Artikel A: druckt je Vorhersage „<Nummer>: <Ausgang>“
# aus <ziel>/auswertung.json.
[ $# -eq 1 ] || { echo "Aufruf: vorhersagen.sh <ziel>" >&2; exit 2; }
exec python3 -B -c 'import json, sys
for v in json.load(open(sys.argv[1] + "/auswertung.json"))["vorhersagen"]:
    print(v["nr"] + ": " + v["ausgang"])' "$1"
