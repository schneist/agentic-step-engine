E1, E2, IN = 3 * 595, 7 * 74 * 3, 1000
# Modelle, die es weder hier (Claude) noch auf Harrysole (Gemini, OpenAI über Codex ungeprüft) gibt; günstigste gelistete Stufe
M = [("xAI Grok 4.7", 2.2, 6.6, "standard", "closed"), ("Moonshot Kimi K2.5", 0.6, 3.0, "standard", "open"),
     ("Z.AI GLM 5", 1.0, 3.2, "standard", "open"), ("DeepSeek V3.2", 0.31, 0.925, "flex", "open"),
     ("Qwen3 235B A22B 2507", 0.11, 0.44, "flex", "open"), ("Amazon Nova Pro", 0.4, 1.6, "flex", "closed"),
     ("Mistral Large 3", 0.25, 0.75, "flex", "open"), ("Meta Llama 4 Maverick", 0.24, 0.97, "standard", "open"),
     ("OpenAI gpt-oss-120b", 0.075, 0.30, "flex", "open"), ("Google Gemma 3 27B", 0.12, 0.19, "flex", "open")]
k = lambda n, i, o, out: n * (IN * i + out * o) / 1e6
tl = th = cl = ch = 0
for n, i, o, s, w in M:
    lo, hi = k(E1 + E2, i, o, 1000), k(E1 + E2, i, o, 3000); tl += lo; th += hi
    cl += k(E2, i, o, 1000); ch += k(E2, i, o, 3000)
    print(f"{n:24} {s:9} {w:7} {lo:7.2f} {hi:8.2f}")
print(f"10 models, E1+E2: {10*(E1+E2)} calls, {tl:.2f} to {th:.2f} USD; E2 only: {10*E2} calls, {cl:.2f} to {ch:.2f} USD")
