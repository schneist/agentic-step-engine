import json, sys
flow, v, vor, p = sys.argv[1:5]
f = json.load(open(flow))
steps, goals = [], []
def walk(n):
    if isinstance(n, dict):
        if n.get("type") == "Shell":
            c = " ".join([n["cmd"]] + n["args"]).replace("${prev}", p).replace("${v}", v)
            if c not in steps: steps.append(c)
        if "goal" in n and "Schreibe PRUEFUNG" in n["goal"] and not goals: goals.append(n["goal"])
        for k, x in n.items(): walk(x)
    elif isinstance(n, list):
        for x in n: walk(x)
walk(f)
goal = goals[0].replace("${v}", v).replace("${vorher}", vor)
print(f"""Du arbeitest im ducktest-Repository in deinem Arbeitsverzeichnis. Lies zuerst PRUEFUNG_V{vor}.md.
Führe dann diese Befehle der Reihe nach aus dem Arbeitsverzeichnis aus (python3 ist das der venv im PATH):
""" + "\n".join("- " + s for s in steps) + f"""
Scheitert gen_heck.py (Exit-Code ungleich 0), laufen die übrigen Schritte nicht; scheitert stueckliste.py, laufen die Module danach nicht.
Danach die Aufgabe:
{goal}
Ändere keine andere Datei als PRUEFUNG_V{v}.md, committe nichts, rufe kein Netz auf.
Prüfe den Bericht am Ende mit: ./ase/bericht_pruefen.sh PRUEFUNG_V{v}.md und berichtige ihn, bis die Prüfung besteht, höchstens zweimal.""")
