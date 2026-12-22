#!/usr/bin/env python3
"""Stop-Hook: jede Zahl der letzten Antwort im Chat steht in einer Ausgabe der Sitzung (L#101, davor L#24 und L#86).

    tools/chat-zahlenprobe.py < <Eingabe des Stop-Hooks als JSON: transcript_path, last_assistant_message, stop_hook_active>
    tools/chat-zahlenprobe.py --pruefe <antwort.md> <transkript.jsonl>     von Hand, vor dem Absenden

Quellen sind die Ergebnisse der Werkzeuge im Transkript, die Texte des Nutzers, geladene Skills und Berichte von Helfern.
Keine Quelle ist, was das Modell selbst schrieb: seine Antworten, die Zusammenfassung nach einem Kompaktieren, die
Ergebnisse von Write und Edit, und eine Zahl des Nutzers, die vorher schon in einer Antwort stand (er zitiert sie dann).

Zwei Regeln:
- Verhältnis (2.7 times, 2.83×, 2,7-mal, 40 %): muss in einer Zeile stehen, die von einem Verhältnis handelt (Verhältnis,
  ratio, Faktor, mal, times, ×, %, Anteil) oder höchstens 40 Zeichen lang ist (Ausgabe einer Rechnung). Anlass: „about 2.7
  times“ war im Kopf gerechnet, und „2.7“ stand im selben Transkript als Version eines Modells (MiniMax M2 bis M2.7);
  gegen das ganze Transkript allein wäre die Zahl durchgegangen.
- Jede andere Zahl mit Nachkommastelle oder über 20: muss irgendwo in den Quellen stehen.
Gerundet gilt (0.590 zu 0.5904, 35 800 zu 35 769). Nicht geprüft: Text in Code, Links und kurzen Zitaten (bis 60 Zeichen in Anführungszeichen), Daten, Uhrzeiten, Nummern wie
L#101, Versionen hinter einem Namen (Opus 5.5), Zahlwörter. Grenze: Das Transkript ist groß; eine falsche kleine Zahl steht
meist irgendwo darin. Eine Zahl, die das Modell selbst in eine Datei schrieb und dann las, gilt als belegt.

Als Hook: Exit 0 lässt die Antwort zu; Exit 2 verweigert das Ende und nennt die Zahlen auf stderr. Je Zug höchstens einmal
(stop_hook_active), damit keine Schleife entsteht. Bei einem Fehler der Probe selbst Exit 0 mit Meldung: Sie darf die
Sitzung nicht festhalten. Aus mit ASE_CHAT_ZAHLENPROBE=aus; Aufrufe über claude --print (sdk-…) prüft sie nie, damit sie in
keiner Messung mitläuft. Mit --pruefe: Exit 0 alle belegt, 1 mindestens eine nicht, 2 falscher Aufruf.
"""
import json
import os
import re
import sys
from pathlib import Path

TAUSEND = "\u202f\u00a0\u2009 "
ZAHL = re.compile(r"(?<![\w.,#§/:-])(?:\d{1,3}(?:[,%s]\d{3})+(?:\.\d+)?|\d+(?:[.,]\d+)?)(?!\w|[.,:/]\d|-\d)" % TAUSEND)
WORT = r"(?:times\b|mal\b|fold\b|fach|Prozent|percent\b)"
IST_VERHAELTNIS = re.compile(r"\s?(?:×|%|x\b)|[\s-]?" + WORT)
VERHAELTNIS_ZEILE = re.compile(r"(?i)verh(?:ä|ae)lt|\bratio|faktor|\bfactor|\btimes\b|\bmal\b|\dfach|×|\d ?x\b|%|prozent|percent|anteil|\bshare\b|[A-Z]/[A-Z]\b")
IN_QUELLE = re.compile(r"(?<![\w.])\d+(?:[.,]\d+)?(?![.,]\d|\w*\.\w)")
WEG = re.compile(r"```.*?```|`[^`\n]*`|„[^“\n]{1,60}“|“[^”\n]{1,60}”|\"[^\"\n]{1,60}\"|https?://\S+|\b\d{4}-\d\d-\d\d\b|\b[0-3]\d\.[01]\d\.(?:\d{4})?|(?<![\d.])[0-3]?\d\.(?:0\d|1[0-2])(?=\.\s|\.$|\s+(?:um|at)\b)|\b(?:Opus|Sonnet|Haiku|Fable|Claude|Scala|Python|Version|M)\s?\d+(?:\.\d+)*", re.S)
KURZ = 40
EIGENE = ("Write", "Edit", "NotebookEdit")


def ohne_tausender(s):
    return re.sub(r"(?<![\d.,])\d{1,3}(?:[,%s]\d{3})+(?![\d,])" % TAUSEND, lambda m: re.sub(r"\D", "", m.group(0)), s)


def norm(z):
    return ohne_tausender(z).replace(",", ".")


def stellen(z):
    return len(z.split(".")[1]) if "." in z else 0


def gerundet(z):
    """Alles, was eine Antwort statt der Zahl z einer Quelle schreiben darf: sie selbst und ihre Rundungen."""
    aus = {z, z.rstrip("0").rstrip(".") if "." in z else z}
    if len(z) > 25:
        return aus
    wert = float(z)
    aus |= {f"{wert:.{d}f}" for d in range(stellen(z))}
    ganz = int(round(wert))
    # ganze Zahlen auf volle Zehner, Hunderter, …, aber mindestens zwei geltende Ziffern
    aus |= {str(int(round(ganz / 10 ** e) * 10 ** e)) for e in range(1, len(str(ganz)) - 1)}
    return aus


def texte(inhalt):
    if isinstance(inhalt, str):
        return [inhalt]
    return [x.get("text") or "" for x in inhalt or [] if isinstance(x, dict) and x.get("type") == "text"]


def lies(transkript):
    """(Quelltexte, letzte Antwort)"""
    quellen, gesagt, namen, letzte = [], set(), {}, ""
    with open(transkript, encoding="utf-8", errors="replace") as f:
        for zeile in f:
            try:
                d = json.loads(zeile)
            except ValueError:
                continue  # letzte Zeile halb geschrieben
            m = d.get("message") if isinstance(d.get("message"), dict) else {}
            inhalt = m.get("content")
            if d.get("isSidechain") or d.get("isCompactSummary"):
                continue
            if d.get("type") == "assistant":
                for x in inhalt or []:
                    if x.get("type") == "tool_use":
                        namen[x.get("id")] = x.get("name")
                    elif x.get("type") == "text":
                        letzte = x.get("text") or ""
                        gesagt |= {norm(z) for z in ZAHL.findall(letzte)}
            elif d.get("type") == "user":
                ergebnisse = [x for x in inhalt if x.get("type") == "tool_result"] if isinstance(inhalt, list) else []
                for x in ergebnisse:
                    if namen.get(x.get("tool_use_id")) not in EIGENE:
                        quellen += texte(x.get("content"))
                if ergebnisse:
                    continue
                art = (d.get("origin") or {}).get("kind")
                for t in texte(inhalt):
                    if d.get("isMeta") and art != "peer" and not t.startswith("Base directory for this skill"):
                        continue  # Hinweise des Gerüsts, auch die Ablehnung dieses Hooks
                    if art == "peer" or d.get("isMeta"):
                        quellen.append(t)
                    else:
                        quellen.append(ZAHL.sub(lambda z: " " if norm(z.group(0)) in gesagt else z.group(0), t))
    return quellen, letzte


def ohne_quelle(antwort, quellen):
    alle, verhaeltnisse = set(), set()
    for text in quellen:
        for zeile in text.split("\n"):
            if "nicht in den Quellen" in zeile or "chat-zahlenprobe" in zeile:
                continue  # die Klage über eine Zahl belegt sie nicht
            zahlen = {z.replace(",", ".") for z in IN_QUELLE.findall(ohne_tausender(zeile))}
            alle |= zahlen
            if len(zeile) <= KURZ or VERHAELTNIS_ZEILE.search(zeile):
                verhaeltnisse |= zahlen
    alle = set().union(*map(gerundet, alle)) if alle else set()
    verhaeltnisse = set().union(*map(gerundet, verhaeltnisse)) if verhaeltnisse else set()
    fehlt = []
    text = WEG.sub(" ", antwort)
    for m in ZAHL.finditer(text):
        z = norm(m.group(0))
        if IST_VERHAELTNIS.match(text, m.end()):
            if z not in ("0", "100") and z not in verhaeltnisse:
                fehlt.append(m.group(0) + " (Verhältnis)")
        elif ("." in z or int(z) > 20) and z not in alle:
            fehlt.append(m.group(0))
    return list(dict.fromkeys(fehlt))


def main(argv):
    if argv:
        if len(argv) != 3 or argv[0] != "--pruefe" or not all(Path(a).is_file() for a in argv[1:]):
            print(__doc__, file=sys.stderr)
            return 2
        fehlt = ohne_quelle(Path(argv[1]).read_text(), lies(argv[2])[0])
        print("chat-zahlenprobe: ohne Quelle: " + (", ".join(fehlt) or "keine"))
        return 1 if fehlt else 0
    if os.environ.get("ASE_CHAT_ZAHLENPROBE") == "aus" or os.environ.get("CLAUDE_CODE_ENTRYPOINT", "").startswith("sdk"):
        return 0
    try:
        eingabe = json.load(sys.stdin)
        if eingabe.get("stop_hook_active"):
            return 0
        quellen, letzte = lies(eingabe["transcript_path"])
        fehlt = ohne_quelle(eingabe.get("last_assistant_message") or letzte, quellen)
    except Exception as e:  # noqa: BLE001  die Probe darf die Sitzung nicht festhalten
        print(f"chat-zahlenprobe: nicht geprüft ({type(e).__name__}: {e})", file=sys.stderr)
        return 0
    if fehlt:
        print("chat-zahlenprobe (L#101): Zahlen der Antwort ohne Quelle in den Ausgaben der Sitzung: " + ", ".join(fehlt), file=sys.stderr)
        print("Jede mit einem Skript rechnen oder in der Quelle nachsehen. Stimmt sie, das mit einem Satz und der Quelle sagen; "
              "stimmt sie nicht, die richtige nennen. Nur die Zahlen klären, die Antwort nicht wiederholen.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
