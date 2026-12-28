#!/usr/bin/env python3
"""Alte Sätze über den Aufbau, die ein neuer Versuch überholt haben kann (L#146: Nach Versuch 76 sagten S1 und S10 weiter, die acht
hätten überall drei Läufe).

  tools/aufbau-saetze.py <alter zusatz.md> <neuer zusatz.md> <alter entwurf.md> <neuer entwurf.md> --bericht <datei>

Kommt in Tabelle S4 des Zusatzmaterials (Aufrufe und Kosten je Serie) eine Reihe dazu, die es in der alten Fassung nicht gab, listet es
jeden Satz von Entwurf und Zusatzmaterial, der schon in der alten Fassung stand und etwas Allgemeines vom Aufbau sagt: „had three runs in
every trial“, „asked within one day each“, „only on the small rounds“, „not measured“. Verglichen werden Serie und Modelle der Reihe, ohne
Verweise in Klammern und ohne Beträge. Was nur eine Serie beschreibt („Arm T: two runs“), kann eine neue nicht überholen; ein Satz, der nur
andere Modelle nennt als die neue Reihe, zählt auch nicht.
Jeder Treffer braucht im Bericht eine Zeile „neue Reihe „<Serie, wie das Werkzeug sie druckt>“: K-xxxxxx … gilt weiter: <Grund>“; eine
Zeile darf viele Kennungen tragen. Ist der Satz nicht mehr richtig, wird er geändert; dann ist er neu, und tools/kuerzungsprobe.py sieht ihn.
Exit 0: keine neue Reihe, oder jeder Satz beantwortet. 1: Sätze ohne Antwort. 2: falscher Aufruf oder Tabelle S4 nicht gefunden.
Grenze: Ein Satz ohne eines der Wörter fällt nicht auf, und Tabellen und Überschriften liest es nicht.
"""
import re
import sys
from importlib.machinery import SourceFileLoader
from pathlib import Path

kp = SourceFileLoader("kuerzungsprobe", str(Path(__file__).with_name("kuerzungsprobe.py"))).load_module()
AUFBAU = (r"\bevery (?:other )?(?:trial|arm|question|series|wording)\b|\bin all (?:trials|arms)\b|\b(?:have|had|has) (?:one|two|three) (?:runs?|on all)\b"
          r"|\b(?:asked|ran)\b[^.]* one day\b|\bone day each\b|\bother days\b|\bdifferent days\b"
          r"|\bon the (?:small|large) (?:rounds|ones) only\b|\bonly on the (?:small|large)\b"
          r"|\b(?:not|never) (?:yet |been )*(?:measured|asked|tried|tested|run)\b|\bnot tried yet\b|\bdid not (?:measure|ask|try|test|run)\b")
MODELLE = {"haiku": "drei", "sonnet": "drei", "opus": "drei", "Qwen4": "qwen4", "Gemini": "gemini", "gemini-": "gemini", "the eight": "acht", "kimi-k2.5": "acht",
           "glm-5": "acht", "deepseek-v3.2": "acht", "qwen3-235b": "acht", "nova-pro": "acht", "mistral-large-3": "acht", "gpt-oss-120b": "acht", "gemma3-27b": "acht"}
GRUPPEN = lambda text: {g for n, g in MODELLE.items() if n in text}  # noqa: E731


def reihen(text):
    """Serie und Modelle jeder Reihe von Tabelle S4, oder None."""
    m = re.search(r"\*\*Table S4\.\*\*.*?\n\n(\|.*?)(?:\n\n|\Z)", text, re.S)
    zeilen = [[z.strip() for z in r.strip().strip("|").split("|")] for r in m[1].splitlines()[2:]] if m else []
    return [f"{re.sub(r' ?[(](?:Tables?|Sections?|S[0-9])[^)]*[)]', '', r[0])} | {r[1]}" for r in zeilen if len(r) > 1 and not r[0].startswith("**")] or None


def main(argv):
    if len(argv) != 6 or argv[4] != "--bericht" or not all(Path(p).is_file() for p in argv[:4] + argv[5:]):
        print(__doc__, file=sys.stderr)
        return 2
    za, zn, ea, en = (Path(p).read_text() for p in argv[:4])
    alt, neu = reihen(za), reihen(zn)
    if not alt or not neu:
        print("aufbau-saetze: Tabelle S4 nicht gefunden", file=sys.stderr)
        return 2
    dazu = [r for r in neu if r not in alt]
    bekannt = set(kp.saetze(za)) | set(kp.saetze(ea))
    saetze = [s for s in dict.fromkeys(kp.saetze(en) + kp.saetze(zn)) if s in bekannt and re.search(AUFBAU, s, re.I)] if dazu else []
    zeilen = Path(argv[5]).read_text().splitlines()
    offen = zahl = 0
    for r in dazu:
        serie = r.split(" | ")[0]
        da = {k for z in zeilen if f"neue Reihe „{serie}“" in z and "gilt weiter: " in z for k in re.findall(r"K-[0-9a-f]{6}", z)}
        treffer = [s for s in saetze if not GRUPPEN(s) or GRUPPEN(s) & GRUPPEN(r)]
        zahl += len(treffer)
        rest = [s for s in treffer if kp.kennung(s) not in da]
        offen += len(rest)
        for s in rest:
            print(f"  {kp.kennung(s)} (neue Reihe „{serie}“): {s}")
    print(f"aufbau-saetze: {len(dazu)} neue Reihen in Tabelle S4, {zahl} alte Sätze über deren Aufbau, {offen} ohne Antwort")
    return 1 if offen else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
