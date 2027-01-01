#!/usr/bin/env python3
"""Jeder Pfad in Backticks einer Anfrage oder Antwort liegt auf dem genannten Commit (L#90).

    tools/pfadprobe.py [--erlaubt PFAD,PFAD,…] <datei> <repo> <commit> [<repo> <commit> …]

Prüft gegen `git ls-tree` der Commits, nie gegen den Arbeitsbaum; ein Pfad darf in jedem der genannten Repositories liegen.
Als Pfad gilt ein Wort in Backticks (ohne Leerzeichen) mit „/“ oder mit einer Dateiendung, die es im Baum gibt:
- `a/b.py`, `a/b/`: Datei oder Verzeichnis, vom Wurzelverzeichnis aus; sonst als Ende eines Pfads (`bin/x.py` für
  knowledge/v/bin/x.py), mit Hinweis, wenn mehrere passen. `b.py` allein: eine Datei dieses Namens.
- `a/b.py:12`, `a/b.py:12-16`: die Datei muss so viele Zeilen haben. Ob dort das Behauptete steht, prüft es nicht.
- `a/*_x.txt`, `a/**/x`: mindestens ein Treffer.
- mit „…“ oder „...“: gekürzt, also immer ein Mangel; den ganzen Pfad nachsehen. `a/…` am Ende gilt als Verzeichnis a.
Nicht geprüft und mit Zahl genannt: Pfade außerhalb der Repositories (/…, ~/…, s3://…, https://…), Platzhalter (<…>, $…),
Namen von Zweigen, Schlüssel des Leitstands (streams/, laeufe/ase-…, entscheidungen/, anfragen/, ziele/, verlauf/, flows/).
Ein Pfad, den der Text absichtlich falsch zitiert oder erst vorschlägt, kommt in --erlaubt und wird genannt.
„Gibt es nicht“ (L#153): Ein Absatz oder Listenpunkt, der gegenüber HEAD neu ist und „gibt es kein“, „gibt es keine“, „gibt es keinen“,
„gibt es nicht“ oder „es gibt kein(e/en)“ sagt, nennt im selben Absatz „gesucht in“ mit dem Verzeichnis oder dem Befehl in Backticks;
sonst ist es ein Mangel. Ein Zitat in „…“ zählt nicht. Neu heißt: steht so nicht in der Fassung der Datei auf HEAD ihres Klons; liegt
die Datei in keinem Klon oder dort nicht auf HEAD, ist jeder Absatz neu. Anlass: „für die kleinen Runden gibt es keine informierte
Warteschlange“ stand im Plan und beim Nutzer, angesehen waren zwei Dateien; es gibt sie seit Versuch 39.
Anlass: ANFRAGE_METHODIK.md nannte `cfd_plan/langsam_vt_g82fein/durchsicht_unabhaengig.md`; richtig war `cfd_diagnose/…`.
`git show --stat` hatte den Anfang als „.../“ gekürzt, und er war geraten.
Exit 0: alle gefunden oder erlaubt, und kein neues „gibt es nicht“ ohne „gesucht in“; 1: mindestens ein Mangel (wird genannt);
2: falscher Aufruf oder kein Pfad im Text.
"""
import difflib
import re
import subprocess
import sys
from fnmatch import fnmatchcase
from pathlib import Path

LEITSTAND = re.compile(r"(streams|entscheidungen|anfragen|ziele|verlauf|flows)/|laeufe/(ase|ducktest)-")
AUSSEN = re.compile(r"[/~$]|[a-z0-9]+://|\.\./")
GIBT_NICHT = re.compile(r"\bgibt es (?:kein|keine|keinen|nicht)\b|\bes gibt (?:kein|keine|keinen)\b", re.I)
GESUCHT = re.compile(r"\bgesucht in\b[^`]{0,80}`[^`]+`", re.I)


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


class Baum:
    def __init__(self, repo, commit):
        self.repo, self.commit = repo, commit
        aus = git(repo, "ls-tree", "-r", "-z", "--name-only", commit)
        if aus is None:
            raise SystemExit(f"pfadprobe: Commit {commit} nicht in {repo}")
        self.dateien = [d for d in aus.split("\0") if d]
        self.ordner = {"/".join(d.split("/")[:i]) for d in self.dateien for i in range(1, d.count("/") + 1)}
        self.alle = set(self.dateien) | self.ordner
        self.endungen = {Path(d).suffix for d in self.dateien} - {""}
        self.zweige = set()
        for z in (git(repo, "for-each-ref", "--format=%(refname:lstrip=2)", "refs/heads", "refs/remotes") or "").split():
            self.zweige |= {z, z.partition("/")[2]}

    def finde(self, pfad):
        if "*" in pfad:
            # „**/“ heißt auch „kein Verzeichnis dazwischen“
            formen = {pfad, pfad.replace("**/", "")}
            return [d for d in self.alle if any(fnmatchcase(d, f) or fnmatchcase(d, "*/" + f) for f in formen)]
        if pfad in self.alle:
            return [pfad]
        return sorted(d for d in self.alle if d.endswith("/" + pfad))

    def zeilen(self, datei):
        return len((git(self.repo, "show", f"{self.commit}:{datei}") or "").splitlines())


def absaetze(text):
    """Die Absätze und Listenpunkte eines Texts, Leerraum vereinheitlicht."""
    teile = re.split(r"\n\s*\n|\n(?=\s*(?:[-*] |\d+\. |#|\|))", text)
    return [" ".join(t.split()) for t in teile if t.strip()]


def gibt_es_nicht(datei, text):
    """(Zahl der gegenüber HEAD neuen Absätze, Mängel): neue Absätze mit „gibt es nicht“ ohne „gesucht in `…`“ (L#153)."""
    datei = Path(datei).resolve()
    oben = git(str(datei.parent), "rev-parse", "--show-toplevel")
    alt = git(oben.strip(), "show", "HEAD:" + datei.relative_to(Path(oben.strip()).resolve()).as_posix()) if oben else None
    alt = set(absaetze(re.sub(r"^```.*?^```", "", alt, flags=re.S | re.M))) if alt else set()
    neu = [a for a in absaetze(text) if a not in alt]
    mangel = []
    for a in neu:
        ohne_zitat = re.sub(r"„[^“]*“|`[^`]*`", "", a)
        m = GIBT_NICHT.search(ohne_zitat)
        if m and not GESUCHT.search(a):
            stelle = ohne_zitat[max(0, m.start() - 60):m.end() + 30].strip()
            mangel.append(f"„… {stelle} …“: sagt „{m.group(0)}“ ohne „gesucht in `<Verzeichnis oder Befehl>`“ im selben Absatz (L#153)")
    return len(neu), mangel


def main(argv):
    args, erlaubt = list(argv), set()
    if "--erlaubt" in args:
        i = args.index("--erlaubt")
        if i + 1 >= len(args):
            print(__doc__, file=sys.stderr)
            return 2
        erlaubt = set(args[i + 1].split(","))
        del args[i:i + 2]
    if len(args) < 3 or len(args) % 2 == 0 or not Path(args[0]).is_file():
        print(__doc__, file=sys.stderr)
        return 2
    baeume = [Baum(args[i], args[i + 1]) for i in range(1, len(args), 2)]
    endungen = set().union(*(b.endungen for b in baeume))
    text = re.sub(r"^```.*?^```", "", Path(args[0]).read_text(), flags=re.S | re.M)
    mangel, frei, aussen, gut = [], [], [], 0
    for wort in dict.fromkeys(re.findall(r"`([^`\s]+)`", text)):
        m = re.fullmatch(r"(.+?)(?::(\d+)(?:[-–](\d+))?)?", wort)
        pfad, zeile = m[1], int(m[3] or m[2] or 0)
        if "/" not in pfad and Path(pfad).suffix not in endungen:
            continue
        if wort in erlaubt or pfad in erlaubt:
            frei.append(wort)
        elif AUSSEN.match(pfad) or re.search(r"[<>${}()=]", pfad) or LEITSTAND.match(pfad) or any(pfad in b.zweige for b in baeume):
            aussen.append(wort)
        else:
            pfad = re.sub(r"/(…|\.\.\.)$", "", pfad)
            if "…" in pfad or "..." in pfad:
                mangel.append(f"{wort}: gekürzt, den ganzen Pfad nachsehen")
                continue
            pfad = pfad.rstrip("/")
            treffer = [(b, t) for b in baeume for t in b.finde(pfad)]
            if not treffer:
                name = pfad.split("/")[-1]
                nah = [d for b in baeume for d in b.dateien if d.split("/")[-1] == name] if "/" in pfad else []
                nah = difflib.get_close_matches(pfad, nah, 3, 0) or nah[:3]
                mangel.append(f"{wort}: nicht auf dem Commit" + (f"; gemeint {' oder '.join(nah)}?" if nah else ""))
            elif zeile and max(b.zeilen(t) for b, t in treffer) < zeile:
                mangel.append(f"{wort}: die Datei hat nur {max(b.zeilen(t) for b, t in treffer)} Zeilen")
            else:
                gut += 1
                if "*" not in pfad and "/" in pfad and len(treffer) > 1:
                    print(f"pfadprobe: {wort} ist mehrdeutig: {', '.join(t for _, t in treffer[:3])}")
    neue, ohne_suche = gibt_es_nicht(args[0], text)
    for z in mangel + ohne_suche:
        print("pfadprobe: " + z)
    print(f"pfadprobe: {gut} Pfade gefunden, {len(mangel)} Mängel; erlaubt: {', '.join(frei) or 'keine'}; "
          f"nicht geprüft {len(aussen)}: {', '.join(aussen) or 'keine'}")
    print(f"pfadprobe: {neue} Absätze neu gegenüber HEAD, {len(ohne_suche)} davon mit „gibt es nicht“ ohne „gesucht in“")
    if not (gut or mangel or frei or ohne_suche):
        print("pfadprobe: kein Pfad in Backticks", file=sys.stderr)
        return 2
    return 1 if mangel or ohne_suche else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
