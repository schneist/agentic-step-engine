#!/usr/bin/env python3
"""extra_anfragen.py <laeufe-dir>: je Lauf der Zusatzarme Anfragen ans Modell (verschiedene message.id), Kontext je Anfrage,
groesstes Werkzeugergebnis in Bytes (ohne Read der Berichte PRUEFUNG_V*, die K lesen darf) (Befolgung K: jede Ausgabe ueber kurz.py, also hoechstens 16 kB plus Hinweis)
und Zahl der gekuerzten Ausgaben. Danach Mittel je Arm."""
import glob, json, os, statistics as st, sys
rows = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], "*-[KT]-*.erg.stream.jsonl"))):
    ev = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
    req = {}; groesst = 0; gekuerzt = 0; werkzeug = {}
    for e in ev:
        if e.get("type") == "assistant":
            m = e["message"]; u = m.get("usage", {})
            req[m["id"]] = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
            for c in m.get("content", []):
                if c.get("type") == "tool_use": werkzeug[c["id"]] = (c["name"], c["input"].get("file_path", ""))
        if e.get("type") == "user":
            for c in e["message"].get("content", []) if isinstance(e["message"].get("content"), list) else []:
                if c.get("type") == "tool_result":
                    t = c.get("content"); t = t if isinstance(t, str) else "".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                    w = werkzeug.get(c.get("tool_use_id"), ("?", ""))
                    if not (w[0] == "Read" and "PRUEFUNG_V" in w[1]): groesst = max(groesst, len(t.encode("utf-8"))); gekuerzt += t.count("… gekürzt: ")
    res = [e for e in ev if e.get("type") == "result"]
    name = os.path.basename(f).split(".")[0]
    rows.append(dict(lauf=name, arm=name.split("-")[1], anfragen=len(req), kontext=sum(req.values()),
                     groesst=groesst, gekuerzt=gekuerzt, usd=res[-1]["total_cost_usd"] if res else None))
    r = rows[-1]
    print(f"{name}\tAnfragen {r['anfragen']}\tKontext {r['kontext']}\tgroesstes Ergebnis {groesst} B\tgekuerzt {gekuerzt}\tUSD {r['usd']}")
for a in ("K", "T"):
    z = [r for r in rows if r["arm"] == a]
    if not z: continue
    print(f"Arm {a}: {len(z)} Laeufe; Anfragen {min(r['anfragen'] for r in z)} bis {max(r['anfragen'] for r in z)} (Mittel {st.mean(r['anfragen'] for r in z):.1f}); "
          f"Kontext je Anfrage Mittel {st.mean(r['kontext'] / r['anfragen'] for r in z):.0f}; groesstes Ergebnis max {max(r['groesst'] for r in z)} B; "
          f"Laeufe mit Ergebnis ueber 17000 B: {sum(1 for r in z if r['groesst'] > 17000)}/{len(z)}; USD Mittel {st.mean(r['usd'] for r in z if r['usd']):.3f}")
