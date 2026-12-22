# je_anfrage.py <stream.jsonl>: Kontext (Eingabe+Cache schreiben+Cache lesen) je Modellanfrage, aus usage je message.id
import json, sys
ev = [json.loads(l) for l in open(sys.argv[1]) if l.strip()]
seen = {}
for e in ev:
    if e.get("type") == "assistant":
        m = e["message"]; u = m.get("usage", {})
        seen[m["id"]] = (u.get("input_tokens", 0), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0))
rows = list(seen.values())
for n, (i, w, r) in enumerate(rows, 1):
    print(f"Anfrage {n}: Kontext {i + w + r} (Eingabe {i}, schreiben {w}, lesen {r})")
erste = sum(rows[0]); summe = sum(sum(x) for x in rows)
print(f"Anfragen {len(rows)}; Kontext erste Anfrage {erste}; Summe Kontext {summe}; Anteil 'erste Anfrage x Anfragen' an der Summe {erste * len(rows) / summe:.2f}")
