#!/usr/bin/env bash
# PreToolUse-Hook für Schreiben in die Datenbank des Leitstands (.claude/settings.json, L#85): lehnt einen Zeitstempel
# (JJJJ-MM-TTTHH:MM:SSZ) oder einen Verlauf-Schlüssel (verlauf/JJJJMMTT-HHMM…) ab, den tools/leitstand-zeit.sh nicht
# ausgegeben hat (gemerkt in ASE_LEITSTAND_ZEITEN, Vorgabe ~/.ase-leitstand-zeiten). Anlass: am 19.12. zweimal eine Zeit
# von Hand geschrieben, bevor die Ausgabe des Werkzeugs da war (19:52 statt 19:14, 19:41 statt 19:18), obwohl L#23 das
# Werkzeug schon vorschrieb. Prüft nur Aufrufe, die den Leitstand nennen; liest die Eingabe des Werkzeugs als JSON von stdin.
# Exit 0: erlaubt; 2: abgelehnt (der Grund geht auf stderr an das Modell).
set -uo pipefail
datei="${ASE_LEITSTAND_ZEITEN:-$HOME/.ase-leitstand-zeiten}"
exec python3 "$(cd "$(dirname "$0")" && pwd)/leitstand_zeit_pruefen.py" "$datei"
