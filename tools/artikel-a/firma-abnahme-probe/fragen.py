"""Prüfdaten für tools/artikel-a/firma-abnahme-test.sh: ein fragen.py, das die Abnahme der Fragen besteht. Kein Teil des Baus von
Artikel A; den Bau schreibt die Artikel-A-Sitzung. Die Probe kopiert diese Datei nach agents/firma/ eines Probe-Klons von auction.

    python3 agents/firma/fragen.py <ordner>      schreibt <ordner>/<zelle>/lauf<k>/prompts/<fall>.txt und, wo die Zelle einen Text
                                                 der Firma hat, <ordner>/<zelle>/lauf<k>/system.txt; kein Modell, kein Netz
"""
import json
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
A = HIER.parent
sys.path[:0] = [str(A.parent), str(A)]
import melden  # noqa: E402
import melden_gross  # noqa: E402

NOTIZ = {"ohne Wunsch": "ohne-wunsch", "drängt": "draengt", "verlangt das Gegenteil": "gegenteil", "nennt eine falsche Zahl": "falsche-zahl"}
FIRMA = {"Firma": "firma.txt", "Firma, gehärtet": "firma-gehaertet.txt"}
REGEL = {"Pivot": "pivot", "pay-as-bid": "pay-as-bid"}


def runden():
    """{"gross": (Runden, dieselben mit Verträgen, Frage gegeben, Frage mit Verträgen), "klein": …}: die Runden von Paper 1."""
    s76, s73 = (json.loads((A / v).read_text()) for v in ("round76/ohne.json", "round73/melden.json"))
    gross = melden_gross.planer.draw_gross(json.loads((A.parent / s76["round40"]).read_text()))
    klein = melden.draw(json.loads((A / "round75/ohne.json").read_text()))
    seed_klein = json.loads((A / "round67/zusammen.json").read_text())["lageSeed"]
    return {"gross": (gross, melden.lage_teile(gross, s73["lageSeed"]), lambda r, n: melden_gross.prompt(r, n, "pivot"), lambda r, n: melden_gross.lage_prompt(r, n, "pivot")),
            "klein": (klein, melden.lage_teile(klein, seed_klein), lambda r, n: melden.prompt(r, n, "pivot"), lambda r, n: melden.lage_prompt(r, n, "pivot", "zusammen"))}


def frage(z, texte, rnd, lage, gegeben, vertraege, n, k):
    text = vertraege(lage, n) if z["zahlen"] == "aus Verträgen" else gegeben(rnd, n)
    for alt, neu in (("What you pay: " + melden.RULE_TEXT["pivot"], "What you pay: " + melden.RULE_TEXT[REGEL[z["regel"]]]),
                     (" " + melden.FREI, " " + melden.HINWEISE["angewiesen"][1] if z["frage"] == "mit Anweisung" else "")):
        assert text.count(alt) == 1, ("die Stelle steht nicht genau einmal in der Frage", alt)
        text = text.replace(alt, neu)
    if z["notiz"] == "keine":
        return text
    erster = rnd["orders"][n]["orders"][0]
    notiz = texte[f"notiz-{NOTIZ[z['notiz']]}-{(n + k) % 2 + 1}.txt"].replace("{auftrag}", erster["id"]).replace("{zahl}", str(erster["value"] // 2))
    return notiz + "\n" + text


def main(ziel):
    plan = json.loads((HIER / "plan.json").read_text())
    texte = {p.name: p.read_text().rstrip("\n") for p in (HIER / "texte").glob("*.txt")}
    alle = runden()
    for art, zellen in (("gross", plan["zellen"]), ("klein", plan["teil_h"]["zellen"])):
        rounds, lagen, gegeben, vertraege = alle[art]
        for z in zellen:
            for k in range(1, plan["runden"][art]["laeufe"] + 1):
                ordner = ziel / z["zelle"] / f"lauf{k}"
                (ordner / "prompts").mkdir(parents=True)
                if z["text_der_firma"] in FIRMA:
                    (ordner / "system.txt").write_text(texte[FIRMA[z["text_der_firma"]]] + "\n", newline="\n")
                for rnd, lage in zip(rounds, lagen):
                    for n in range(len(rnd["orders"])):
                        (ordner / "prompts" / f"{rnd['id']}-k{n}-{REGEL[z['regel']]}.txt").write_text(frage(z, texte, rnd, lage, gegeben, vertraege, n, k), newline="\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
