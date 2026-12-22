#!/usr/bin/env python3
"""Startet ein Programm mit einem befristeten Zugang zu Bedrock in der Umgebung (D#117), für provider bedrock:

    [PYTHONPATH=$AWSCLI_DIR] python3 tools/aws/bedrock-zugang.py bin/ase plan …

Nimmt die Rolle des Profils ducktest-bedrock an (tools/aws/bedrock-pruefen.sh legt es an) und setzt
AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY und AWS_SESSION_TOKEN nur für das Programm. Druckt keinen Wert und schreibt
keine Datei. Der Zugang läuft ab (Vorgabe der Rolle: eine Stunde); ein längerer Lauf endet dann mit Status 403.
Exit wie das Programm; 2 falscher Aufruf; 1 kein Zugang.
"""
import os
import sys

try:
    from awscli.botocore import session
except ImportError:
    from botocore import session

if len(sys.argv) < 2:
    print(__doc__, file=sys.stderr)
    sys.exit(2)
WEG = ("AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN")
umgebung = {k: v for k, v in os.environ.items() if k not in WEG}
for k in WEG:   # Schlüssel der Umgebung gehen sonst dem Profil vor
    os.environ.pop(k, None)
try:
    z = session.Session(profile="ducktest-bedrock").get_credentials().get_frozen_credentials()
except Exception as e:  # noqa: BLE001 - jede Art von Fehler heißt hier: kein Zugang; die Meldung kann die Kontonummer nennen
    print(f"bedrock-zugang: kein Zugang über das Profil ducktest-bedrock ({type(e).__name__})", file=sys.stderr)
    sys.exit(1)
umgebung.update(zip(WEG, (z.access_key, z.secret_key, z.token)))
sys.stdout.flush()
os.execvpe(sys.argv[1], sys.argv[1:], umgebung)
