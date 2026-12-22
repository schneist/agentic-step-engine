#!/usr/bin/env python3
"""Sucht in den Bänden der ACM EC 2023 bis 2025 nach Arbeiten mit Sprachmodellen (OpenAlex, über den Anfang der DOI).

    python3 -I knowledge/o71/ec-suche.py holen <rohverzeichnis>
    python3 -I knowledge/o71/ec-suche.py zaehlen <rohverzeichnis>

Der Band 2026 war am 22.12.2026 weder in Crossref noch in OpenAlex zu finden und ist nicht enthalten. Die Rohdaten sind
fremde Texte und kommen nicht ins Repository. Die Abfrage trägt keine Angaben zur Person."""
import json, re, subprocess, sys

BAENDE = [(2023, "10.1145/3580507"), (2024, "10.1145/3670865"), (2025, "10.1145/3736252")]
WORTE = re.compile(r"language model|\bLLMs?\b|generative|\bGPT|\bAI\b|agentic|foundation model|chatbot", re.I)


def zusammenfassung(x):
    a = [(i, w) for w, stellen in (x.get("abstract_inverted_index") or {}).items() for i in stellen]
    return " ".join(w for _, w in sorted(a))


def main():
    art, ziel = sys.argv[1], sys.argv[2]
    summe = treffer = 0
    for jahr, doi in BAENDE:
        werke = {}
        for seite in (1, 2):
            datei = f"{ziel}/ec{jahr}-{seite}.json"
            if art == "holen":
                subprocess.run(["curl", "-sf", "-m", "40", "-o", datei, "https://api.openalex.org/works?filter=doi_starts_with:"
                                f"{doi}&per-page=200&page={seite}&select=doi,title,abstract_inverted_index"], check=True)
                continue
            for x in json.load(open(datei))["results"]:
                werke[x["doi"]] = x
        if art == "holen":
            continue
        h = sorted((x["title"], x["doi"][16:]) for x in werke.values() if WORTE.search(x["title"] + " " + zusammenfassung(x)))
        assert len(werke) > 100, f"EC {jahr}: nur {len(werke)} Arbeiten"
        summe, treffer = summe + len(werke), treffer + len(h)
        print(f"EC {jahr}: {len(werke)} Arbeiten, {sum(bool(zusammenfassung(x)) for x in werke.values())} mit Zusammenfassung, {len(h)} Treffer")
        for t, d in h:
            print("  -", t, d)
    if art != "holen":
        print(f"zusammen: {summe} Arbeiten, {treffer} Treffer")


main()
