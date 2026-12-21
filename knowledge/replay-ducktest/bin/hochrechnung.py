# Hochrechnung aus den Proben probe-a (a-probe.record.log: parts) und probe-b (b-probe.result.json: total_cost_usd)
import json
R="/tmp/claude-0/s/874921274273/scratchpad/replay/"
a=dict(input=2,cacheWrite=54431,cacheRead=8137,tokens=69740)   # aus a-probe.record.log
aus=a["tokens"]-a["input"]-a["cacheWrite"]-a["cacheRead"]
b=json.load(open(R+"b-probe.result.json"))
usd_b=b["total_cost_usd"]
def usd_a(cw):  # cw: Preis Cache schreiben USD/MTok (Annahme, nicht im Tarif der Skill-Tabelle)
    return (a["input"]*4+a["cacheWrite"]*cw+a["cacheRead"]*0.2+aus*20)/1e6
lo,hi=usd_a(5.0),usd_a(8.0)
print(f"A Probe: Ausgabe {aus} Tokens; {lo:.3f} USD (Cache schreiben 5) bis {hi:.3f} USD (8) je Lauf; 442 s")
print(f"B Probe: {usd_b:.4f} USD gemessen (total_cost_usd), {b['num_turns']} Runden, 477 s")
var, arme, n = 4, 2, 5
je = var*n
print(f"Serie: {var} Varianten x {arme} Arme x n={n} = {var*arme*n} Laeufe")
s_lo, s_hi = je*lo + je*usd_b, je*hi + je*usd_b
print(f"Hochrechnung: {s_lo:.2f} bis {s_hi:.2f} USD; Deckel mit 1.5 x Reserve: {1.5*s_hi:.2f} USD")
wellen = var*arme*n//5
print(f"Dauer: {wellen} Wellen zu 5 parallel x rund 477 s = {wellen*477/60:.0f} min ohne Verlangsamung durch Parallelitaet")
