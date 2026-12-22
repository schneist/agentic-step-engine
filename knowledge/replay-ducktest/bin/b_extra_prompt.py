#!/usr/bin/env python3
"""Aufgabe fuer die Zusatzarme. b_extra_prompt.py <arm K|T> <flow> <v> <vorher> <prev> <kurz.py> <ausgabe-dir>
K: wie B, aber jeder Befehl nur ueber kurz.py (Ausgaben auf 16 kB gekuerzt wie in ase).
T: wie B, aber wenige Runden: alle Befehle in einem Bash-Aufruf in Dateien, dann in einer Runde lesen (--max-turns setzt b_extra_lauf.sh).
Die Schritte und das Ziel kommen wie in b_prompt.py aus dem Flow."""
import json, sys
arm, flow, v, vor, p, kurz, aus = sys.argv[1:8]
f = json.load(open(flow)); steps, goals = [], []
def walk(n):
    if isinstance(n, dict):
        if n.get("type") == "Shell":
            c = " ".join([n["cmd"]] + n["args"]).replace("${prev}", p).replace("${v}", v)
            if c not in steps: steps.append(c)
        if "goal" in n and "Schreibe PRUEFUNG" in n["goal"] and not goals: goals.append(n["goal"])
        for x in n.values(): walk(x)
    elif isinstance(n, list):
        for x in n: walk(x)
walk(f)
goal = goals[0].replace("${v}", v).replace("${vorher}", vor)
regel = "Scheitert gen_heck.py (Exit-Code ungleich 0), laufen die übrigen Schritte nicht; scheitert stueckliste.py, laufen die Module danach nicht."
schluss = f"""Ändere keine andere Datei als PRUEFUNG_V{v}.md, committe nichts, rufe kein Netz auf.
Prüfe den Bericht am Ende mit: ./ase/bericht_pruefen.sh PRUEFUNG_V{v}.md und berichtige ihn, bis die Prüfung besteht, höchstens zweimal."""
if arm == "K":
    print(f"""Du arbeitest im ducktest-Repository in deinem Arbeitsverzeichnis. Lies zuerst PRUEFUNG_V{vor}.md.
Führe dann diese Befehle der Reihe nach aus dem Arbeitsverzeichnis aus, jeden über den Kürzer (python3 ist das der venv im PATH):
""" + "\n".join(f"- python3 {kurz} {s}" for s in steps) + f"""
{regel}
Jeder Bash-Aufruf in dieser Aufgabe beginnt mit „python3 {kurz}“, auch Suchen (etwa python3 {kurz} grep -n …). Lies mit Read nur PRUEFUNG_V{vor}.md und PRUEFUNG_V{v}.md.
Danach die Aufgabe:
{goal}
{schluss}""")
elif arm == "T":
    print(f"""Du arbeitest im ducktest-Repository in deinem Arbeitsverzeichnis. Du hast nur wenige Runden. Gehe so vor:
1. Ein einziger Bash-Aufruf führt alle diese Befehle der Reihe nach aus dem Arbeitsverzeichnis aus und schreibt die Ausgabe jedes Befehls (stdout und stderr) mit Exit-Code in {aus}/<nummer>.txt (python3 ist das der venv im PATH):
""" + "\n".join(f"   {i:02d}. {s}" for i, s in enumerate(steps, 1)) + f"""
   {regel}
2. Eine Runde: lies PRUEFUNG_V{vor}.md und alle Dateien in {aus} mit Read, alle Aufrufe in derselben Antwort.
3. Danach die Aufgabe:
{goal}
{schluss}""")
else:
    sys.exit("arm K oder T")
