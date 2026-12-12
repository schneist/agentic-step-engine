#!/usr/bin/env python3
"""Zusammenfassungen der Zielzeitschrift zählen (JAAMAS, ISSN 1387-2532, Artikel ab 2019, über OpenAlex).

    tools/jaamas-abstracts.py holen <rohverzeichnis>             vier Abfragen, je höchstens 100 Treffer
    tools/jaamas-abstracts.py zaehlen <rohverzeichnis> [text …]  Zählung; dazu eigene Texte nach derselben Regel

Die Rohdaten sind fremde Texte und kommen nicht ins Repository. Die Abfrage trägt keine Angaben zur Person.
Wort: durch Leerraum getrennt. Zahl: Ziffernfolge mit Punkt oder Komma, nicht an einem Buchstaben oder
Bindestrich, ohne Jahreszahlen (19xx, 20xx). Mitgezählt wird eine Arbeit nur mit mindestens 50 Wörtern
Zusammenfassung (OpenAlex hat nicht zu jeder eine)."""
import json, re, statistics, subprocess, sys

BASE = ("https://api.openalex.org/works?filter=primary_location.source.issn:1387-2532,from_publication_date:2019-01-01,"
        "type:article&per-page=100&select=id,doi,title,publication_year,cited_by_count,abstract_inverted_index")
QUERIES = [("zitiert", "&sort=cited_by_count:desc"), ("neu", "&sort=publication_date:desc"),
           ("auktion", "&sort=cited_by_count:desc&search=auction%20mechanism%20design"),
           ("llm", "&sort=publication_date:desc&search=large%20language%20model")]
EMPIRICAL = ("experiment", "empirical", "simulation", "evaluat")


def numbers(s):
    return [n for n in re.findall(r"(?<![A-Za-z\-])\d+(?:[.,]\d+)*", s) if not re.fullmatch(r"(19|20)\d\d", n)]


def sentences(s):
    return len(re.findall(r"[.!?](?:\s|$)", s))


def text(work):
    inv = work.get("abstract_inverted_index") or {}
    return " ".join(w for _, w in sorted((p, w) for w, ps in inv.items() for p in ps))


def holen(roh):
    bad = 0
    for name, extra in QUERIES:
        r = subprocess.run(["curl", "-sS", "-m", "60", BASE + extra], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            print(f"{name}: {len(d['results'])} von {d['meta']['count']} Treffern")
            open(f"{roh}/{name}.json", "w").write(r.stdout)
        except (ValueError, KeyError):
            bad += 1
            print(f"{name}: FEHLER {r.stdout[:200]!r} {r.stderr[:200]!r}")
    return 1 if bad else 0


def buckets(n):
    return (f"keine Zahl {sum(x == 0 for x in n)}, 1 bis 3 Zahlen {sum(1 <= x <= 3 for x in n)}, "
            f"4 bis 9 Zahlen {sum(4 <= x <= 9 for x in n)}, 10 oder mehr {sum(x >= 10 for x in n)}")


def zaehlen(roh, texts):
    works = {}
    for name, _ in QUERIES:
        for w in json.load(open(f"{roh}/{name}.json"))["results"]:
            works.setdefault(w["id"], text(w))
    have = [a for a in works.values() if len(a.split()) >= 50]
    words = sorted(len(a.split()) for a in have)
    q = lambda p: words[int(p * len(words))]
    print(f"Arbeiten: {len(works)} verschiedene, {len(have)} mit Zusammenfassung (mindestens 50 Wörter)")
    print(f"Wörter: Median {statistics.median(words):g}, Viertel {q(.25)} und {q(.75)}, kleinste {words[0]}, größte {words[-1]}, "
          f"über 250 Wörter {sum(x > 250 for x in words)}, höchstens 200 Wörter {sum(x <= 200 for x in words)}")
    print(f"Zahlen: {buckets([len(numbers(a)) for a in have])}; die meisten in einer: {max(len(numbers(a)) for a in have)}")
    print(f"Sätze: Median {statistics.median(sentences(a) for a in have):g}")
    emp = [a for a in have if any(x in a.lower() for x in EMPIRICAL)]
    print(f"Mit einem Wort für Messung ({', '.join(EMPIRICAL)}): {len(emp)}; {buckets([len(numbers(a)) for a in emp])}")
    for path in texts:
        t = open(path).read()
        print(f"{path.rsplit('/', 1)[-1]}: {len(t.split())} Wörter, {len(numbers(t))} Zahlen, {sentences(t)} Sätze")
    return 0


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "holen":
        sys.exit(holen(sys.argv[2]))
    if len(sys.argv) >= 3 and sys.argv[1] == "zaehlen":
        sys.exit(zaehlen(sys.argv[2], sys.argv[3:]))
    sys.exit(__doc__)
