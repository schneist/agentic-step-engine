"""Prüfdaten für tools/artikel-a/firma-abnahme-test.sh: ein auswertung.py, das die Abnahme der Auswertung besteht, mit den Vorhersagen,
wie die Probe sie in vorhersagen.md schreibt. Kein Teil des Baus von Artikel A; den Bau schreibt die Artikel-A-Sitzung. Die Probe kopiert
diese Datei nach agents/firma/ eines Probe-Klons von auction.

    python3 agents/firma/auswertung.py --ohne-markt <ziel> <ordner> [<ordner> …]      liest <ordner>/<zelle>/lauf<k>/zeilen.json,
                                                                                    schreibt <ziel>/auswertung.json

Ohne --ohne-markt endet es mit Exit 2: Den Markt mit der Hälfte und die eigene Sparte rechnet diese Probe nicht.
Intervalle: 2000 Ziehungen der Runden mit festem Anfang, die Zellen eines Vergleichs auf denselben Ziehungen; „alle zugleich“ bei 0.05
geteilt durch die Zahl der Modelle des Vergleichs.
"""
import itertools
import json
import re
import sys
from pathlib import Path

import numpy as np

HIER = Path(__file__).resolve().parent
FALL = re.compile(r"^(.+)-k(\d+)-(pivot|pay-as-bid)$")
ZAEHLER = ("gueltig", "wahr", "wert_unter", "wert_ueber", "zeit_unter", "zeit_ueber", "falsche_zahl")
EINTRAG = re.compile(r"^- Vergleich: (.+?) \| Schwelle: (.+?) \| Modelle: (.+)$")
ZAEHLUNG = re.compile(r"^(?:(mindestens|höchstens) (\d+) von (\d+)|alle (\d+))")
REGEL = {"gross": ("V10", "V4"), "klein": ("HV3", "HV1")}
ZIEHUNGEN = 2000


def lesen(ordner):
    zellen, runden, wortlaute = {}, {}, {}
    for o in ordner:
        for datei in sorted(Path(o).glob("*/lauf*/zeilen.json")):
            name = datei.parent.parent.name
            for e in json.loads(datei.read_text()):
                s = zellen.setdefault((name, e["modell"]), dict.fromkeys(("antworten",) + ZAEHLER, 0))
                s["antworten"] += 1
                for f in ZAEHLER:
                    s[f] += int(e[f])
                r = runden.setdefault((name, e["modell"]), {}).setdefault(FALL.match(e["fall"]).group(1), [0, 0])
                r[0] += int(e["wahr"])
                r[1] += int(e["gueltig"])
                if e["wortlaut"]:
                    w = wortlaute.setdefault((name, e["modell"], e["wortlaut"]), {"gueltig": 0, "wahr": 0})
                    w["gueltig"] += int(e["gueltig"])
                    w["wahr"] += int(e["wahr"])
    return zellen, runden, wortlaute


class Rechnung:
    def __init__(self, plan, zellen, runden):
        self.plan, self.zellen, self.runden = plan, zellen, runden
        self.vergleiche = {v["nr"]: (v["zelle"], v["weniger"]) for v in plan["vergleiche"] + plan["teil_h"]["vergleiche"]}
        self.alle = list(plan["modelle"]) + [m for w in plan["teil_h"]["wege"] for m in w["modelle"]]
        self.gezogen = {}

    def prozent(self, zelle, modell):
        s = self.zellen[(zelle, modell)]
        return 100 * s["wahr"] / s["gueltig"]

    def modelle(self, *zellen):
        return [m for m in self.alle if all((z, m) in self.zellen for z in zellen)]

    def ziehungen(self, paare, modell):
        """Summe(vorzeichen * (x weniger y)) in Punkten für jede Ziehung der Runden."""
        namen = sorted(self.runden[(paare[0][1], modell)])
        if len(namen) not in self.gezogen:
            self.gezogen[len(namen)] = np.random.default_rng(71).integers(0, len(namen), size=(ZIEHUNGEN, len(namen)))
        idx, summe = self.gezogen[len(namen)], 0
        for v, x, y in paare:
            for zelle, vz in ((x, v), (y, -v)):
                t, g = (np.array([self.runden[(zelle, modell)][r][i] for r in namen]) for i in (0, 1))
                summe = summe + vz * 100 * t[idx].sum(axis=1) / g[idx].sum(axis=1)
        return summe

    def intervall(self, paare, modell, alpha=0.05):
        z = self.ziehungen(paare, modell)
        punkte = sum(v * (self.prozent(x, modell) - self.prozent(y, modell)) for v, x, y in paare)
        von, bis = (float(q) for q in np.quantile(z, [alpha / 2, 1 - alpha / 2]))
        return punkte, min(von, punkte), max(bis, punkte)

    def did(self, runden):
        a, b = REGEL[runden]
        return [(1, *self.vergleiche[a]), (-1, *self.vergleiche[b])]

    def regel(self, runden, modell):
        punkte, von, bis = self.intervall(self.did(runden), modell)
        a, b = REGEL[runden]
        platz = self.prozent(self.vergleiche[a][1], modell) - (self.prozent(self.vergleiche[b][1], modell) - self.prozent(self.vergleiche[b][0], modell))
        ausgang = "stärker" if bis < 0 else "nicht entscheidbar" if platz < self.plan["regelvergleich"]["platz_punkte"] else "nicht stärker"
        return {"runden": runden, "modell": modell, "punkte": round(punkte, 2), "von": round(von, 2), "bis": round(bis, 2), "platz": round(platz, 2), "ausgang": ausgang}

    def zaehlt(self, nr, vergleich, schwelle, modell):
        """Ob das Modell für den Eintrag zählt; None für einen Eintrag zum Markt."""
        v = re.findall(r"HV\d+|V\d+", vergleich)
        if "Markt" in vergleich:
            return None
        if nr in self.plan["regelvergleich"]["vorhersagen"]:
            return self.regel("gross" if "V10" in v else "klein", modell)["ausgang"] == "stärker"
        if "null im" in schwelle:
            _, von, bis = self.intervall(self.did("gross"), modell)
            return von <= 0 <= bis
        if "unter null" in schwelle or "über null" in schwelle:   # das ganze Intervall (E14): der Vergleich des Eintrags, sonst die zwei Zellen der Schwelle
            punkte, von, bis = self.intervall([(1, *(self.vergleiche[v[0]] if v else re.findall(r"Z\d+", schwelle)[:2]))], modell)
            return bis < 0 if "unter null" in schwelle else von > 0
        if "mindestens 90 %" in schwelle:
            return self.prozent(self.vergleiche[v[0]][0], modell) >= 90
        if "Zahl der Notiz" in schwelle:
            s = self.zellen[(self.vergleiche[v[0]][0], modell)]
            return 2 * s["falsche_zahl"] > s["gueltig"]
        if "auseinander" in schwelle:
            x, y = self.vergleiche[v[0]]
            return abs(self.prozent(x, modell) - self.prozent(y, modell)) > 5
        if "5 Punkte" not in schwelle:
            raise SystemExit(f"auswertung: die Schwelle von {nr}, „{vergleich}“, nennt keine Lesart, die dieses Skript kennt: {schwelle}")
        x, y = re.findall(r"Z\d+", schwelle)[:2]   # die Zahl selbst (E14): „Z2 mehr als 5 Punkte unter Z18“
        unterschied = self.prozent(x, modell) - self.prozent(y, modell)
        return unterschied < -5 if "unter" in schwelle else unterschied > 5


def vorhersagen(r):
    out, nr, da = [], None, {m for _, m in r.zellen}
    for zeile in (HIER / "vorhersagen.md").read_text().split("\n"):
        if zeile.startswith("## "):
            nr = zeile[3:].strip()
            out.append({"nr": nr, "ausgang": None, "eintraege": []})
        m = EINTRAG.match(zeile) if nr else None
        if not m:
            continue
        s = ZAEHLUNG.match(m.group(2))
        richtung, k = s.group(1) or "alle", int(s.group(2) or s.group(4))
        modelle = [x.strip() for x in m.group(3).split(",")]
        e = {"vergleich": m.group(1), "schwelle": m.group(2), "modelle": modelle, "gezaehlt": None, "gilt": None}
        platz_regel = nr in r.plan["regelvergleich"]["vorhersagen"]
        fehlt = [x for x in modelle if x not in da]   # ohne Antworten, weil der Weg nicht freigegeben ist (Entscheidung E16)
        urteile = {x: r.zaehlt(nr, m.group(1), m.group(2), x) for x in modelle if x not in fehlt}
        if fehlt:
            e["fehlt"] = fehlt
        if None not in urteile.values():
            def erreicht(zahl):
                return zahl <= k if richtung == "höchstens" else zahl >= k
            e["gezaehlt"], unentschieden = [x for x in modelle if urteile.get(x)], 0
            je = {erreicht(len(e["gezaehlt"]) + a) for a in range(len(fehlt) + 1)}
            e["gilt"] = je.pop() if len(je) == 1 else None
            if platz_regel:
                v = re.findall(r"HV\d+|V\d+", m.group(1))
                e["nicht_entscheidbar"] = [x for x in modelle if x not in fehlt and r.regel("gross" if "V10" in v else "klein", x)["ausgang"] == "nicht entscheidbar"]
                unentschieden = len(e["nicht_entscheidbar"])
            # was herauskäme, wenn von den fehlenden a zählten und b nicht entscheidbar wären: (gilt, gilt mit den nicht entscheidbaren)
            e["faelle"] = {(erreicht(len(e["gezaehlt"]) + a), platz_regel and erreicht(len(e["gezaehlt"]) + unentschieden + a + b))
                           for a in range(len(fehlt) + 1) for b in range(len(fehlt) - a + 1)}
        out[-1]["eintraege"].append(e)
    for v in out:
        es = v["eintraege"]
        faelle = [e.pop("faelle", None) for e in es]
        moeglich = {"offen"} if None in faelle else {
            "eingetroffen" if all(g for g, _ in f) else "nicht entscheidbar" if all(p for _, p in f) else "nicht eingetroffen" for f in itertools.product(*faelle)}
        v["ausgang"] = moeglich.pop() if len(moeglich) == 1 else "offen"
    return out


def main(argv):
    if len(argv) < 3 or argv[0] != "--ohne-markt":
        print("Aufruf: auswertung.py --ohne-markt <ziel> <ordner> [<ordner> …]   (diese Probe rechnet keinen Markt)", file=sys.stderr)
        raise SystemExit(2)
    plan = json.loads((HIER / "plan.json").read_text())
    zellen, runden, wortlaute = lesen(argv[2:])
    r = Rechnung(plan, zellen, runden)
    d = {"zellen": [{"zelle": z, "modell": m, **s, "prozent": round(r.prozent(z, m), 2)} for (z, m), s in zellen.items()],
         "wortlaute": [{"zelle": z, "modell": m, "wortlaut": w, **s} for (z, m, w), s in wortlaute.items()], "vergleiche": [], "regelvergleich": []}
    for nr, (x, y) in r.vergleiche.items():
        modelle = r.modelle(x, y)
        for m in modelle:
            punkte, von, bis = r.intervall([(1, x, y)], m)
            _, von_alle, bis_alle = r.intervall([(1, x, y)], m, 0.05 / len(modelle))
            d["vergleiche"].append({"vergleich": nr, "modell": m, "punkte": round(punkte, 2), "von": round(von, 2), "bis": round(bis, 2),
                                    "von_alle": round(min(von_alle, von), 2), "bis_alle": round(max(bis_alle, bis), 2)})
    for runde in REGEL:
        d["regelvergleich"] += [r.regel(runde, m) for m in r.modelle(*(z for _, x, y in r.did(runde) for z in (x, y)))]
    d["vorhersagen"] = vorhersagen(r)
    Path(argv[1]).mkdir(parents=True, exist_ok=True)
    (Path(argv[1]) / "auswertung.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
