# probe_extra.py <praefix> <kurz-pfad>: Kosten, Runden, Tokens und Befolgung eines Zusatzarm-Laufs aus stream.jsonl
import json, sys
O, KURZ = sys.argv[1], sys.argv[2]
ev = [json.loads(l) for l in open(O + ".stream.jsonl") if l.strip()]
res = [e for e in ev if e.get("type") == "result"][-1]; u = res["usage"]
bash, reads, andere = [], [], []
for e in ev:
    if e.get("type") == "assistant":
        for c in e["message"].get("content", []):
            if c.get("type") == "tool_use":
                n, i = c["name"], c["input"]
                if n == "Bash": bash.append(i.get("command", ""))
                elif n == "Read": reads.append(i.get("file_path", ""))
                else: andere.append(n)
print(f"{O.split('/')[-1]}: {res.get('subtype')}, {res['total_cost_usd']:.4f} USD, Runden {res['num_turns']}, "
      f"cacheWrite {u.get('cache_creation_input_tokens')}, cacheRead {u.get('cache_read_input_tokens')}, output {u.get('output_tokens')}")
ohne = [b for b in bash if not b.strip().startswith("python3 " + KURZ)]
print(f"  Bash-Aufrufe {len(bash)}, davon ohne Kuerzer {len(ohne)}; Read {len(reads)}; andere Werkzeuge {andere}")
for b in ohne[:6]: print("   ohne Kuerzer:", b[:160].replace("\n", " | "))
for r in reads[:30]: print("   Read:", r)
