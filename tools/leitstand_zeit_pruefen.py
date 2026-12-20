#!/usr/bin/env python3
"""Prüfung zu tools/leitstand-zeit-pruefen.sh (L#85): Eingabe des Werkzeugs auf stdin, gemerkte Zeiten in argv[1]."""
import json, re, sys
eingabe = json.load(sys.stdin)
text = json.dumps(eingabe.get("tool_input") or {})
if "dda78f8f-75e0-42d5-8e80-601b6d9f75fa" not in text and "UNWXg1fbSdzGRgb3VueAWV" not in text:
    sys.exit(0)
try:
    zeilen = open(sys.argv[1]).read().split()
except OSError:
    zeilen = []
gemerkt = set(zeilen)
falsch = []
def gehe(x):
    if isinstance(x, dict):
        for k, v in x.items():
            gehe(k); gehe(v)
    elif isinstance(x, list):
        for v in x:
            gehe(v)
    elif isinstance(x, str):
        if re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", x) and x not in gemerkt:
            falsch.append(x)
        m = re.match(r"verlauf/(\d{8}-\d{4})", x)
        if m and m.group(1) not in gemerkt:
            falsch.append(x)
gehe(eingabe.get("tool_input") or {})
if falsch:
    print("leitstand-zeit-pruefen: nicht von tools/leitstand-zeit.sh ausgegeben: " + ", ".join(sorted(set(falsch))), file=sys.stderr)
    print("Erst tools/leitstand-zeit.sh [kurz] aufrufen, die Ausgabe abwarten und deren Zeit und Schlüssel verwenden (L#23, L#85).", file=sys.stderr)
    sys.exit(2)
