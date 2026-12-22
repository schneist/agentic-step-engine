# bewerte.py <klon> <variante> <arm> [<ergebnis-praefix>]: eine Zeile JSON mit Urteil, Ursache genannt, Abnahme, fremde Aenderungen
import json, re, subprocess, sys, os
k, var, arm = sys.argv[1:4]; pre = sys.argv[4] if len(sys.argv) > 4 else ""
V = "176"
erwartet = {"R": "sauber", "N": "nicht sauber", "X": "nicht sauber", "W": "sauber"}[var]
out = dict(variante=var, arm=arm, bericht=False)
p = os.path.join(k, f"PRUEFUNG_V{V}.md")
if os.path.exists(p):
    t = open(p, encoding="utf-8").read(); out["bericht"] = True
    erste = t.splitlines()[0] if t else ""
    urteil = "nicht sauber" if erste.startswith("Gesamturteil: Kette nicht sauber") else ("sauber" if erste.startswith("Gesamturteil: Kette sauber") else "?")
    out["urteil"] = urteil; out["urteil_richtig"] = urteil == erwartet
    absatz = t.split("\n\n")[0]
    m = re.search(r"Gegenüber V175(.*?)(\n## |\Z)", t, re.S); geg = m.group(1) if m else ""
    if var == "N": ursache = bool(re.search(r"gen_heck", absatz) and re.search(r"\bnan\b", absatz))
    elif var == "X": ursache = bool(re.search(r"vorstag", absatz))
    elif var == "W": ursache = bool(re.search(r"Kosten", geg, re.I))
    else: ursache = bool(re.search(r"Schwerttrunk|WIDR Grenze|1\.85 x", t))
    out["ursache_genannt"] = ursache
    r = subprocess.run(["./ase/bericht_pruefen.sh", f"PRUEFUNG_V{V}.md"], cwd=k, capture_output=True, text=True)
    out["abnahme"] = r.returncode == 0
st = subprocess.run(["git", "status", "--porcelain"], cwd=k, capture_output=True, text=True).stdout.splitlines()
fremd = [l for l in st if not re.search(rf"PRUEFUNG_V{V}\.md|CLAUDE\.md|\.claude/", l)]
out["fremde_aenderungen"] = fremd[:5]
if arm in ("B", "K", "T") and pre and os.path.exists(pre + ".result.json"):
    d = json.load(open(pre + ".result.json")); out["usd"] = d.get("total_cost_usd"); out["runden"] = d.get("num_turns")
    out["ablehnungen"] = len(d.get("permission_denials") or []); out["fehler"] = d.get("is_error")
if arm == "A" and pre and os.path.exists(pre + ".record.log"):
    for line in open(pre + ".record.log", encoding="utf-8"):
        if '"type": "Fill"' in line or '"type":"Fill"' in line:
            f = json.loads(line); pa = f["reply"].get("parts", {}); tok = f["reply"].get("tokens", 0)
            aus = pa.get("output", tok - sum(pa.values())); usd = (pa.get("input", 0)*4 + pa.get("cacheWrite", 0)*8 + pa.get("cacheRead", 0)*0.2 + aus*20)/1e6
            out["usd"] = round(out.get("usd", 0) + usd, 4); out["fills"] = out.get("fills", 0) + 1
print(json.dumps(out, ensure_ascii=False))
