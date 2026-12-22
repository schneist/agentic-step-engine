# d118_probe_auswerten.py <verzeichnis>: die zwei Proben zu D#118 (d118_probe.sh) und die Hochrechnung der Serie
import json, re, sys
D = sys.argv[1]; usd = {}
for a in ("alt", "neu"):
    t = open(f"{D}/probe-{a}/PRUEFUNG_V174.md", encoding="utf-8").read(); u = 0; fills = 0; hinweis = []
    for l in open(f"{D}/probe-{a}.erg.record.log", encoding="utf-8"):
        e = json.loads(l)
        if e.get("type") == "Fill":
            p = e["reply"]["parts"]; fills += 1
            u += (p["input"] * 4 + p["cacheWrite"] * 8 + p["cacheRead"] * .2 + p["output"] * 20) / 1e6
        elif e.get("type") == "Step" and "gen_heck" in json.dumps(e.get("call")):
            hinweis += re.findall(r"gekürzt: (.*?); suche", l)
    usd[a] = u
    print(f"{a}: {t.splitlines()[0][:29]} Fills {fills}, {u:.4f} USD nach Tarif, {open(f'{D}/probe-{a}.erg.sekunden').read().strip()} s; Zeilen mit Schwerttrunk {sum('Schwerttrunk' in z for z in t.splitlines())}")
    for h in hinweis: print("   gen_heck:", h)
s = sum(usd.values()); spaet = 0.2074  # teuerster Lauf 2 bis 5 in Arm A der ersten Serie (kosten.tsv)
serie = 4 * s + 32 * spaet
print(f"Proben zusammen {s:.2f} USD")
print(f"Serie 40 Laeufe: {serie:.2f} USD; Deckel mit Reserve 1.5: {1.5 * serie:.2f} USD; ganz ohne Cache {40 * max(usd.values()):.2f} USD")
