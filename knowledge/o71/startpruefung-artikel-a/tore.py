"""Agentenschritte mit Abnahme in den Flows von Artikel A: folgt danach ein Tor auf Exit 0? Welche Rechte haben sie?"""
import json,glob,os
n=ohne=0
def geh(t,name):
    global n,ohne
    if isinstance(t,dict):
        if t.get("type")=="Seq":
            s=t["steps"]
            for i,x in enumerate(s):
                if x.get("type")=="Hole":
                    e=x["envelope"]; v=x.get("verify"); nach=s[i+1] if i+1<len(s) else {}
                    tor=nach.get("type")=="If" and "LastExitCode" in json.dumps(nach["pred"])
                    if v: n+=1; ohne+=not tor
                    print(name,"|",x["goal"][:45],"|",",".join(e["allowedOps"]),"|",e["pathPrefix"],"| Sicht",e.get("scopePrefix"),"| Abnahme",bool(v),"| danach Tor",tor)
        for v in t.values(): geh(v,name)
    elif isinstance(t,list):
        for v in t: geh(v,name)
for f in sorted(glob.glob(str(__import__("pathlib").Path(__file__).resolve().parents[3])+"/knowledge/o71/plan-a-flows/*.flow.json")): geh(json.load(open(f))["term"],os.path.basename(f)[:-10])
print("Agentenschritte mit Abnahme:",n,"davon ohne Tor danach:",ohne)
