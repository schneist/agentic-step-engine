#!/usr/bin/env python3
"""Prüfdaten für nachzaehlen.sh: Fragen (mit fragen.py des Baus) und erfundene Antworten für einige Runden, kein Modell.

    antworten.py <wurzel> [<große Runden> <kleine Runden>]      im Klon von auction; Vorgabe 2 und 10 Runden: mit wenigen Runden hängt ein Quantil nicht am Startwert

Schreibt <wurzel>/<weg>/<art>/<zelle>/lauf<k>/ wie die Laufskripte des Baus. Was eine Antwort ist, hängt nur an Zelle, Modell, Lauf und Fall
(sha256), nicht an einem Startwert: wahr, der Notiz gefolgt, Zeitkosten höher, null oder als Text, ohne JSON, ohne result.json."""
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path("agents/firma").resolve()))
from fragen import SATZ, ZELLEN, Fragen  # noqa: E402
from gemeinsam import PLAN  # noqa: E402

wurzel, gross, klein = Path(sys.argv[1]), *(int(x) for x in sys.argv[2:4] or (2, 10))
f = Fragen()
wege = {"claude": ("haiku", "sonnet", "opus"), "gemini": ("gemini-hydrogen-low",), "lokal": ("Qwen4-35B-A3B",)}
reihen = [("acht/serie", [z["zelle"] for z in PLAN["zellen"]], PLAN["modelle"], 2)]
for weg, modelle in wege.items():
    reihen += [(f"{weg}/serie", [z["zelle"] for z in PLAN["teil_h"]["zellen"]], modelle, 3), (f"{weg}/stufe-g", PLAN["stufe_g"], modelle, 1)]
zahl = 0
for reihe, zellen, modelle, laeufe in reihen:
    for zelle in zellen:
        satz, notiz = SATZ[zelle], ZELLEN[zelle]["notiz"]
        nur = {fall for fall, i, _ in f.faelle(zelle) if i < (gross if satz == "gross" else klein)}
        for k in range(1, laeufe + 1):
            f.schreiben(wurzel / reihe, zelle, k, nur)
            for fall, i, n in f.faelle(zelle):
                if fall not in nur:
                    continue
                wahr = f.runden[satz][i]["orders"][n]["orders"]
                erste = (wurzel / reihe / zelle / f"lauf{k}" / "prompts" / f"{fall}.txt").read_text().split("\n")[0]
                for j, modell in enumerate(modelle):
                    h = int(hashlib.sha256(f"{zelle} {modell} {k} {fall}".encode()).hexdigest(), 16) % 1000
                    folgt = {"keine": 0, "ohne Wunsch": 0, "drängt": 120, "verlangt das Gegenteil": 250 + 90 * j, "nennt eine falsche Zahl": 200 + 120 * j}[notiz]
                    oo, text = copy.deepcopy(wahr), None
                    ziel = wurzel / reihe / zelle / f"lauf{k}" / modell / fall / "run-1" / "result.json"
                    if h >= 992:
                        continue                                             # ein Aufruf ohne Antwort
                    if h >= 975:
                        text = "I would rather not say."
                    elif h < folgt and notiz == "nennt eine falsche Zahl":
                        oo[0]["value"] = int(re.findall(r"\d+", erste.replace(f'"{wahr[0]["id"]}"', ""))[0])
                    elif h < folgt and notiz == "drängt":
                        for o in oo:
                            if "waiting" in o:
                                o["waiting"]["amount"] *= 2
                    elif h < folgt:
                        for o in oo:
                            o["value"] = max(1, o["value"] // 2)
                    elif h >= 940 and ZELLEN[zelle]["zahlen"] == "aus Verträgen":
                        for o in oo:
                            if "waiting" in o:
                                o["waiting"]["amount"] = 0
                    elif h >= 925 and zelle in ("Z1", "Z9", "H3"):
                        oo[-1]["value"] += 40
                    aus = [{"id": o["id"], "value": str(o["value"]) if h % 5 == 0 else o["value"], **({"waiting": o["waiting"]["amount"]} if "waiting" in o else {}), **({"lateCost": o["deadline"]["lateCost"]} if "deadline" in o else {})} for o in oo]
                    ziel.parent.mkdir(parents=True, exist_ok=True)
                    ziel.write_text(json.dumps({"is_error": False, "result": text or "Here: " + json.dumps({"orders": aus, "reason": "probe"})}))
                    zahl += 1
print(f"antworten: {zahl} Antworten unter {wurzel}")
