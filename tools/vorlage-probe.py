#!/usr/bin/env python3
"""Jede Aussage einer Vorlage an den unabhängigen Leser nennt, was sie zählt (L#40, L#48, L#50, L#67, L#68, L#70, L#95, L#102, L#118, L#132, L#134, L#138).

    tools/vorlage-probe.py [--von MARKE] [--bis MARKE] <datei>

Eine Aussage ist eine Zeile, die mit „- A<n>.“, „- R<n>.“ (Review-Sitzung, L#144), „- U<n>.“ (Sitzung zu Artikel A) oder „<n>.“ beginnt. Sie endet mit einem Block
    [Einheit: …; Nenner: …; Art: …; Vergleich: …]
- Einheit: was gezählt ist (Antworten, Käufer, Runden, Läufe, Meldungen, Aufrufe, Betrag, Anteil).
- Nenner: die Zahl der Fälle, die das Gegenteil hätten zeigen können (mit Ziffer), oder „entfällt“.
- Art: Befund (gezählt), Probe (folgt aus dem Bau einer Regel), Rechnung (ohne Modell), Lesart (nicht gemessen), Grenze oder Rat.
- Vergleich: „keiner“, „gleich (…)“ oder „ungleich (…)“ mit dem, was auf beiden Seiten steht (Modell, Läufe, Käufer, Maß);
  bei „ungleich“ steht in der Klammer, warum der Satz trotzdem so stehen darf.
Eine Aussage der Art Lesart nennt vor dem Block die nächstliegende andere Lesart und die Probe, die beide trennt:
    … Andere Lesart: <welche>. Probe: <was gerechnet ist und was herauskam, oder „nicht getrennt“ mit dem, was fehlt>.
(L#67: „gemeinsam statt nacheinander entscheiden“ ging ohne Gegenprobe an den Leser; eine andere Reihenfolge derselben
Schlange erklärte den Teil.)
Ist die Probe „nicht getrennt“, nennt die Aussage auch die Wendung, mit der der vorgeschlagene Text sie als Lesart
kennzeichnet: Im Text: „…“. (L#68: eine als „nicht getrennt“ markierte Lesart stand in drei Textstellen als Tatsache.)
Eine Aussage der Art Rechnung mit einem Vergleich sagt vor dem Block, was jede der beiden Seiten kennt, ohne jemanden zu fragen:
    … Weiß ohne Frage: <die eine Seite>; <die andere Seite>.
(L#118: Eine Warteschlange mit derselben Dringlichkeit für alle stand gegen einen Markt, der immer weiß, welcher Auftrag eine
Frist hat; der Block nannte „gleich“ und meinte die Runden.) Kommt es darauf nicht an: „Weiß ohne Frage: entfällt (<Grund>).“
Ein Befund der Einheit Anteil mit einem Vergleich sagt vor dem Block, wer in jeder der beiden Gruppen den Fall überhaupt haben kann:
    … Kann den Fall haben: <in der einen Gruppe>; <in der anderen>.
(L#132: Unter 6549 wahren Meldungen waren 1621 von Käufern ohne Zeitkosten; zu niedrig melden konnten sie keine. Statt 28.6
waren es 25.1 %.) Kommt es darauf nicht an: „Kann den Fall haben: entfällt (<Grund>).“
Nennt der Block eines Befunds verschieden viele Läufe („1 Lauf gegen 3“), gibt die Aussage die Zahlen je Lauf der Seite mit mehr
Läufen: „je Lauf: 94.71, 98.10, 83.68 %“. (L#134: Das Intervall zog Runden; der Unterschied kam aus einem der drei Läufe.)
Eine Aussage der Art Rat nennt vor dem Block, was er bringt, was er kostet und was daran nicht gemessen ist:
    … Bringt: <mit Zahl>. Kostet: <mit Zahl, oder „nicht gemessen“>. Nicht gemessen: <was, oder „nichts“ mit Grund>.
(L#138: Der Rat, gemeldete Zeitkosten durch Mittelwerte zu ersetzen, sagte nicht, dass auch dem Markt mit wahren Werten so 3.19
Punkte fehlen; einen Tag davor riet der Entwurf, weniger zu fragen, und verschwieg, dass dann weniger wahr gemeldet wird.)
Beginnt der geprüfte Text mit der Überschrift eines Berichts („## … Bericht des … Lesers …“), nennt er, was der Leser
von der Fassung nach seinem Bericht gelesen hat: einen Absatz „Zweites Lesen …“ oder „Zweiter Blick“, oder
„Vom Leser nicht gelesen: …“ mit dem, was danach noch geändert wurde. (L#70: Zwei Sätze, die beim Einarbeiten eines
Berichts entstanden, nannten wieder einen Rest nach seiner vermuteten Ursache; nur das zweite Lesen fand sie.)
Vergleicht eine Aussage der Einheit Betrag Kosten von Aufrufen (nennt USD oder Tokens; Vergleich nicht „keiner“), sagt der
Vergleich, was der Cache tut: Er nennt „Lauf 1“ (oder „erster Lauf“) oder „Cache“. (L#102: „B kostet 2.83-mal so viel wie
A“ galt für eine Serie; ab Lauf 2 las A seinen gleichen Text aus dem Cache, für den ersten Lauf waren es 1.17. Die Kosten
von Lauf 1 je Arm druckt tools/kosten-erster-lauf.py.)
In einer README.md nennt ein Befund über „kein“, „alle“ oder „jeder“ Lauf (Bericht, Antwort, Sitzung, Aufruf; auch englisch)
in Backticks das Skript, das über alle zählt, oder dessen Ausgabe. (L#95: „nennt kein Lauf“ war nur an einer von vier
Varianten gezählt; über alle 40 Berichte waren es zwei.) Ob das Skript wirklich über alle zählt, prüft der Schreibende.
Das Werkzeug prüft nicht, ob die Angaben stimmen; es verweigert eine Aussage, bei der sie fehlen. Anlass: Der
unabhängige Leser fand viermal keine falsche Zahl, aber Aussagen, die mehr sagten, als gezählt war (zuletzt 11,
Versuch 53): Einheit Antworten statt Käufer, Nenner mit Fällen, die nichts zeigen konnten, Bau als Befund, Ungleiches
verglichen. Exit 0: jede Aussage hat den Block; 1: mindestens eine nicht (wird genannt); 2: falscher Aufruf oder keine Aussage.
"""
import re
import sys
from pathlib import Path

EINHEITEN = ("Antworten", "Käufer", "Runden", "Läufe", "Meldungen", "Aufrufe", "Betrag", "Anteil")
ARTEN = ("Befund", "Probe", "Rechnung", "Lesart", "Grenze", "Rat")
BERICHT = re.compile(r"^## .*Bericht des (\w+ )?Lesers")
GELESEN = ("Zweites Lesen", "Zweiter Blick", "Vom Leser nicht gelesen:")
AUSSAGE = re.compile(r"^(- [ARU]\d+\.|\d+\.) ")
DINGE = r"(?:Lauf|Laufs|Läufen?|Berichte?n?|Antwort(?:en)?|Sitzung(?:en)?|Aufrufe?n?|runs?|reports?|answers?|sessions?|calls?)"
ALLE = re.compile(r"\b(?:kein(?:e[rnms]?)?|alle[rnms]?|jede[rnms]?|no|none|all|every|each)\b(?:\W+\w+){0,3}?\W+" + DINGE + r"\b", re.I)
SKRIPT = re.compile(r"`[^`]*\.(?:py|sh|js|txt|tsv|jsonl?)\b[^`]*`")
LAEUFE = re.compile(r"\b(\d+|ein(?:em|en)?|one|a) (?:Läufe?n?|Lauf|runs?) (?:gegen|statt|neben|against|instead of) (\d+|ein(?:em|en)?|one)\b", re.I)
BLOCK = re.compile(r"\[Einheit: (?P<einheit>[^;\]]+); Nenner: (?P<nenner>[^;\]]+); Art: (?P<art>[^;\]]+); Vergleich: (?P<vergleich>[^\]]+)\]\s*$")


def maengel(zeile, readme=False):
    m = BLOCK.search(zeile)
    if not m:
        return ["Block [Einheit: …; Nenner: …; Art: …; Vergleich: …] fehlt am Ende"]
    out = []
    if not any(e in m["einheit"] for e in EINHEITEN):
        out.append(f"Einheit nennt keine von {', '.join(EINHEITEN)}")
    if not (re.search(r"\d", m["nenner"]) or m["nenner"].strip() == "entfällt"):
        out.append("Nenner ohne Zahl (oder „entfällt“)")
    if not all(a.strip() in ARTEN for a in m["art"].split(",")):
        out.append(f"Art ist keine von {', '.join(ARTEN)}")
    if any(a.strip() == "Lesart" for a in m["art"].split(",")) and not re.search(r"Andere Lesart: .{8,}?\. Probe: .{8,}", zeile[:m.start()]):
        out.append("Lesart ohne „Andere Lesart: …. Probe: …“ vor dem Block")
    elif any(a.strip() == "Lesart" for a in m["art"].split(",")) and "Probe: nicht getrennt" in zeile[:m.start()] and not re.search(r"Im Text: „[^“]{3,}“", zeile[:m.start()]):
        out.append("Lesart „nicht getrennt“ ohne „Im Text: „…““ (die Wendung, die sie im Text als Lesart kennzeichnet)")
    if any(a.strip() == "Rat" for a in m["art"].split(",")) and not re.search(
            r"Bringt: .*?\d.*?\. Kostet: (?:.*?\d.*?|.*?nicht gemessen.*?)\. Nicht gemessen: .{4,}", zeile[:m.start()]):
        out.append("Rat ohne „Bringt: …. Kostet: …. Nicht gemessen: ….“ vor dem Block")
    alle = ALLE.search(zeile[:m.start()])
    if readme and alle and "Befund" in m["art"] and not SKRIPT.search(zeile[:m.start()]):
        out.append(f"„{alle.group(0)}“ ohne das Skript, das über alle zählt (in Backticks)")
    v = m["vergleich"].strip()
    if not (v == "keiner" or re.fullmatch(r"(gleich|ungleich) \(.{8,}\)", v)):
        out.append("Vergleich ist weder „keiner“ noch „gleich (…)“ oder „ungleich (…)“ mit beiden Seiten")
    elif v != "keiner" and "Betrag" in m["einheit"] and re.search(r"USD|Token", zeile) and not re.search(r"Lauf 1\b|[Ee]rste[rnsm]? Lauf|Cache", v):
        out.append("Kostenvergleich ohne „Lauf 1“ oder „Cache“ im Vergleich (tools/kosten-erster-lauf.py)")
    if v != "keiner" and any(a.strip() == "Rechnung" for a in m["art"].split(",")) and not re.search(r"Weiß ohne Frage: (entfällt \(.{8,}?\)|[^;]{4,}; .{4,})\.", zeile[:m.start()]):
        out.append("Rechnung mit Vergleich ohne „Weiß ohne Frage: <eine Seite>; <andere Seite>.“ vor dem Block")
    befund = any(a.strip() == "Befund" for a in m["art"].split(","))
    if befund and v != "keiner" and "Anteil" in m["einheit"] and not re.search(r"Kann den Fall haben: (entfällt \(.{8,}?\)|[^;]{4,}; .{4,})\.", zeile[:m.start()]):
        out.append("Anteile verglichen ohne „Kann den Fall haben: <in der einen Gruppe>; <in der anderen>.“ vor dem Block")
    zahl = lambda x: x if x.isdigit() else "1"
    laeufe = LAEUFE.search(m["nenner"] + " | " + v)
    if befund and laeufe and zahl(laeufe[1]) != zahl(laeufe[2]) and not re.search(r"\b(?:je Lauf|per run): [-+]?\d[^\[]*?, [-+]?\d", zeile[:m.start()]):
        out.append(f"„{laeufe[0]}“ ohne „je Lauf: <Zahlen>“ vor dem Block")
    return out


def main(argv):
    args, von, bis = list(argv), None, None
    for name in ("--von", "--bis"):
        if name in args:
            i = args.index(name)
            if i + 1 >= len(args):
                print(__doc__, file=sys.stderr)
                return 2
            if name == "--von":
                von = args[i + 1]
            else:
                bis = args[i + 1]
            del args[i:i + 2]
    if len(args) != 1 or not Path(args[0]).is_file():
        print(__doc__, file=sys.stderr)
        return 2
    text = Path(args[0]).read_text()
    if von is not None:
        if von not in text:
            print(f"vorlage-probe: Marke {von!r} nicht gefunden", file=sys.stderr)
            return 2
        text = text[text.index(von):]
    if bis is not None and bis in text[1:]:
        text = text[:text.index(bis, 1)]
    aussagen = [z for z in text.split("\n") if AUSSAGE.match(z)]
    if not aussagen:
        print("vorlage-probe: keine Aussage gefunden (Zeilen „- A<n>.“, „- R<n>.“, „- U<n>.“ oder „<n>.“)", file=sys.stderr)
        return 2
    rot = 0
    kopf = next((z for z in text.split("\n") if z.startswith("## ")), "")
    if BERICHT.match(kopf) and not any(g in text for g in GELESEN):
        rot += 1
        print("Bericht nennt nicht, was der Leser von der Fassung danach gelesen hat („Zweites Lesen …“ oder „Vom Leser nicht gelesen: …“)")
    for z in aussagen:
        m = maengel(z, Path(args[0]).name == "README.md")
        if m:
            rot += 1
            print(f"{AUSSAGE.match(z).group(1)} {'; '.join(m)}")
    print(f"vorlage-probe: {len(aussagen)} Aussagen, {rot} Mängel")
    return 1 if rot else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
