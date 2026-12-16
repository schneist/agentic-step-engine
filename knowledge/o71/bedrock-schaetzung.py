# Kosten der vorgeschlagenen Bedrock-Serien: Preise us-east-1 standard on-demand (AWS Price List, 11./15.12.2026),
# Tokens je Aufruf: Eingabe 1000 (Fragen 2100 bis 2600 Zeichen, gemessen), Ausgabe aus den Läufen der Versuche 42, 45, 61
# für die drei Claude-Modelle, für die anderen eine Spanne 1000 bis 3000.
E1 = 3 * 595            # Tabelle 1: drei Regeln, 80 große Runden, ein Lauf
E2 = 7 * 74 * 3         # Kontrollen + Trennprobe: 7 Arme, 30 kleine Runden, drei Läufe
IN = 1000
claude = [  # name, in $/M, out $/M, Ausgabe E1 (Mittel der drei Regeln), Ausgabe E2 (Mittel der Arme, geschätzt)
 ("Claude Haiku 5.5", 0.11, 0.55, (614+3366+1579)/3, 1500),
 ("Claude Sonnet 5.5", 2.2, 11.0, (295+1041+819)/3, 700),
 ("Claude Opus 5.5", 4.4, 22.0, (229+995+737)/3, 600),
]
andere = [
 ("OpenAI GPT-6 Sol", 2.2, 11.0), ("OpenAI GPT-6 Luna", 0.11, 0.55),
 ("Amazon Nova Pro", 0.8, 3.2), ("Amazon Nova 2.0 Lite", 0.33, 2.75),   # Nova 2 Pro nicht in der Modellliste (16.12.)
 ("Meta Llama 4 Maverick", 0.24, 0.97), ("DeepSeek v3.2", 0.62, 1.85),
 ("Qwen3 235B A22B", 0.22, 0.88), ("Mistral Large 3", 0.5, 1.5),
 ("OpenAI gpt-oss-120b", 0.15, 0.6), ("Google Gemma 3 27B", 0.23, 0.38),   # Gemma 4 nicht in der Modellliste
]
def kosten(n, pin, pout, out): return n * (IN * pin + out * pout) / 1e6
tot_lo = tot_hi = 0
print(f"{'model':24} {'E1 calls':>8} {'E2 calls':>8} {'USD low':>8} {'USD high':>9}")
for n, pin, pout, o1, o2 in claude:
    c = kosten(E1, pin, pout, o1) + kosten(E2, pin, pout, o2)
    lo, hi = c, c * 1.5
    tot_lo += lo; tot_hi += hi
    print(f"{n:24} {E1:8} {E2:8} {lo:8.2f} {hi:9.2f}")
for n, pin, pout in andere:
    lo = kosten(E1 + E2, pin, pout, 1000); hi = kosten(E1 + E2, pin, pout, 3000)
    tot_lo += lo; tot_hi += hi
    print(f"{n:24} {E1:8} {E2:8} {lo:8.2f} {hi:9.2f}")
n = len(claude) + len(andere)
print(f"{'total ('+str(n)+' models)':24} {E1*n:8} {E2*n:8} {tot_lo:8.2f} {tot_hi:9.2f}")
# Gegenprobe von Hand (L#27): Opus E1 = 1785 * (1000*4.4 + 654.33*22)/1e6
print("hand check opus E1:", round(1785 * (0.0044 + 654.333 * 22e-6), 2))
# Varianten: B ohne E1 für die drei Claude-Modelle (Tabelle 1 liegt für sie schon vor); C nur E2 für alle 13
b_lo=b_hi=c_lo=c_hi=0
for n, pin, pout, o1, o2 in claude:
    e2=kosten(E2,pin,pout,o2); b_lo+=e2; b_hi+=e2*1.5; c_lo+=e2; c_hi+=e2*1.5
for n, pin, pout in andere:
    b_lo+=kosten(E1+E2,pin,pout,1000); b_hi+=kosten(E1+E2,pin,pout,3000)
    c_lo+=kosten(E2,pin,pout,1000); c_hi+=kosten(E2,pin,pout,3000)
print(f"B: {3*E2+10*(E1+E2)} calls, {b_lo:.2f} to {b_hi:.2f} USD")
print(f"C: {13*E2} calls, {c_lo:.2f} to {c_hi:.2f} USD")

# Günstigste Stufe je Modell (Preisliste 11./15.12.2026): Claude 5.5 und GPT-6 ohne Batch- und Flex-Preis, global 10 % unter
# regional; offene Modelle Flex = Batch = halber Preis; Llama 4 Maverick nur Batch (nicht Flex), hier Standard.
beste = {  # name: (in, out, Stufe)
 "Claude Haiku 5.5": (0.10, 0.50, "global"), "Claude Sonnet 5.5": (2.0, 10.0, "global"), "Claude Opus 5.5": (4.0, 20.0, "global"),
 "OpenAI GPT-6 Sol": (2.0, 10.0, "global"), "OpenAI GPT-6 Luna": (0.10, 0.50, "global"),
 "Amazon Nova Pro": (0.4, 1.6, "flex"), "Amazon Nova 2.0 Lite": (0.15, 1.25, "flex global"),
 "Meta Llama 4 Maverick": (0.24, 0.97, "standard"), "DeepSeek v3.2": (0.31, 0.925, "flex"),
 "Qwen3 235B A22B": (0.11, 0.44, "flex"), "Mistral Large 3": (0.25, 0.75, "flex"),
 "OpenAI gpt-oss-120b": (0.075, 0.30, "flex"), "Google Gemma 3 27B": (0.12, 0.19, "flex"),
}
print("\ncheapest tier per model:")
res = {"A": [0, 0], "B": [0, 0], "C": [0, 0]}
for n, pin, pout, o1, o2 in claude:
    bi, bo, stufe = beste[n]
    e1 = kosten(E1, bi, bo, o1); e2 = kosten(E2, bi, bo, o2)
    print(f"{n:24} {stufe:12} {e1+e2:8.2f} {1.5*(e1+e2):9.2f}")
    for k, lo, hi in (("A", e1+e2, 1.5*(e1+e2)), ("B", e2, 1.5*e2), ("C", e2, 1.5*e2)):
        res[k][0] += lo; res[k][1] += hi
for n, pin, pout in andere:
    bi, bo, stufe = beste[n]
    lo, hi = kosten(E1+E2, bi, bo, 1000), kosten(E1+E2, bi, bo, 3000)
    c_lo, c_hi = kosten(E2, bi, bo, 1000), kosten(E2, bi, bo, 3000)
    print(f"{n:24} {stufe:12} {lo:8.2f} {hi:9.2f}")
    for k, a, b in (("A", lo, hi), ("B", lo, hi), ("C", c_lo, c_hi)):
        res[k][0] += a; res[k][1] += b
for k, (lo, hi) in res.items():
    print(f"package {k}: {lo:.2f} to {hi:.2f} USD")
