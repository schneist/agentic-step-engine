"""Abnahme der festgeschriebenen Vorhersagen von Artikel A (Flow a4-bau, zweiter Agentenschritt): <bau>/vorhersagen.md.

    vorhersagen-pruefen.sh [ordner-des-baus]      Vorgabe agents/firma

Die Form: je Vorhersage aus plan.json, in dessen Reihenfolge, ein Abschnitt

    ## P7
    Entwurf: <der Text der Vorhersage aus plan.json, wörtlich>
    - Vergleich: V13 | Schwelle: mindestens 4 von 6, <woran ein Modell gezählt wird> | Modelle: <die Modelle, durch Komma getrennt>
    - Vergleich: V14 | Schwelle: höchstens 2 von 4, <…> | Modelle: <…>

Geprüft wird:
  - Jede Nummer aus plan.json steht genau einmal da, in der Reihenfolge dort, und keine andere.
  - Je Abschnitt genau eine Zeile „Entwurf: …“, wörtlich der Text aus plan.json: keine Zahl und keine Richtung ist geändert.
  - Mindestens ein Eintrag je Abschnitt, jeder in der Form oben; jeder Vergleich, den plan.json für die Vorhersage nennt (Feld zu),
    steht in einem Eintrag, „Markt“ als Wort; jede Kennung eines Eintrags gibt es in plan.json.
  - Modelle: die, über die plan.json für den Eintrag zählt. Nennt das Feld zu „alle acht“, sind es die acht; sonst die Modelle des
    ersten Vergleichs im Eintrag (zaehlen; in Teil H regel_zaehlen, mit Verträgen vertraege_zaehlen, mit Verträgen unter pay-as-bid
    vertraege_unter_pay_as_bid_zaehlen); für „Markt“ die des Vergleichs von Gegenanweisung und Notiz ohne Wunsch unter der
    Pivot-Regel mit gegebenen Zahlen; für einen Eintrag nur aus Zellen der acht die acht.
  - Schwelle: beginnt mit „mindestens k von n“, „höchstens k von n“ oder „alle n“; n ist die Zahl der Modelle des Eintrags; Richtung
    und k stehen so im Entwurf („mindestens k“ oder „höchstens k“); „alle n“ nur, wo der Entwurf keine Zahl von Modellen nennt.
    Jede weitere Zahl der Schwelle steht im Entwurf, oder ist 95 (das Intervall), 0, 50 (wo der Entwurf „Hälfte“ sagt) oder der
    Platz aus plan.json (bei den Vorhersagen, die regelvergleich nennt).
Nicht geprüft (das liest die Review-Sitzung in a5-lesen): ob die Worte der Schwelle das Maß und die Richtung des Entwurfs treffen.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import abnahme  # noqa: E402

NAME = "vorhersagen-pruefen"
KENNUNG = re.compile(r"(?<![A-Za-z0-9])(HV\d+|V\d+|Z\d+|H\d+)(?![A-Za-z0-9])")
EINTRAG = re.compile(r"^- Vergleich: (.+?) \| Schwelle: (.+?) \| Modelle: (.+)$")
ZAEHLUNG = re.compile(r"^(?:(mindestens|höchstens) (\d+) von (\d+)|alle (\d+))(?![0-9])")
IM_ENTWURF = re.compile(r"\b(mindestens|höchstens) (\d+)\b", re.I)
ZAHL = re.compile(r"\d+(?:[.,]\d+)?")
FORM = ("Form: je Vorhersage aus plan.json, in dessen Reihenfolge, „## <Nummer>“, dann „Entwurf: <ihr Text aus plan.json, wörtlich>“, dann je Vergleich "
        "eine Zeile „- Vergleich: <V…, HV…, Zellen oder Markt> | Schwelle: <mindestens|höchstens> <k> von <n>, <woran ein Modell gezählt wird> | "
        "Modelle: <die n Modelle aus plan.json, durch Komma getrennt>“ („alle <n>“, wo der Entwurf keine Zahl von Modellen nennt).")


def modelle_fuer(plan, zu, feld):
    """(Modelle, über die plan.json für diesen Eintrag zählt; oder None, mit dem Grund)."""
    zellen = {z["zelle"]: z for z in plan["zellen"]}
    h_zellen = {z["zelle"]: z for z in plan["teil_h"]["zellen"]}
    vergleiche = {v["nr"]: v for v in plan["vergleiche"]}
    h_vergleiche = {v["nr"]: v for v in plan["teil_h"]["vergleiche"]}
    ids = KENNUNG.findall(feld)
    fremd = [k for k in ids if k not in zellen and k not in h_zellen and k not in vergleiche and k not in h_vergleiche]
    if fremd:
        return None, f"nennt Kennungen, die plan.json nicht hat: {', '.join(fremd)}"
    if "alle acht" in zu:
        return list(plan["modelle"]), ""
    erster = next((k for k in ids if k in vergleiche or k in h_vergleiche), None)
    if erster in vergleiche:
        return list(vergleiche[erster]["zaehlen"]), ""
    if erster in h_vergleiche:
        z = h_zellen[h_vergleiche[erster]["zelle"]]
        feld_h = "regel_zaehlen" if z["zahlen"] == "gegeben" else "vertraege_zaehlen" if z["regel"] == "Pivot" else "vertraege_unter_pay_as_bid_zaehlen"
        return list(plan["teil_h"][feld_h]), ""
    if re.search(r"\bMarkt\b", feld):
        passt = [v for v in plan["vergleiche"] if (zellen[v["zelle"]]["notiz"], zellen[v["weniger"]]["notiz"]) == ("verlangt das Gegenteil", "ohne Wunsch")
                 and all(zellen[v[s]][k] == w for s in ("zelle", "weniger") for k, w in (("regel", "Pivot"), ("zahlen", "gegeben"), ("text_der_firma", "Firma")))]
        if len(passt) != 1:
            abnahme.aufruf(f"{NAME}: plan.json hat nicht genau einen Vergleich von Gegenanweisung und Notiz ohne Wunsch unter der Pivot-Regel mit gegebenen Zahlen")
        return list(passt[0]["zaehlen"]), ""
    if ids and all(k in zellen for k in ids):
        return list(plan["modelle"]), ""
    return None, "nennt weder einen Vergleich noch „Markt“ noch Zellen der acht"


def pruefen(ordner):
    plan, _, _, maengel = abnahme.fest(ordner, NAME)
    datei = ordner / "vorhersagen.md"
    if not datei.is_file():
        return maengel + [f"{datei} fehlt"], 0, 0
    soll = [(v["nr"], v["zu"], v["text"]) for v in plan["vorhersagen"]]
    bekannt = set(plan["modelle"]) | {m for w in plan["teil_h"]["wege"] for m in w["modelle"]}
    abschnitte, nr = [], None
    for zeile in datei.read_text().split("\n"):
        if zeile.startswith("## "):
            nr = zeile[3:].strip()
            abschnitte.append((nr, []))
        elif nr is not None and zeile.strip():
            abschnitte[-1][1].append(zeile)
    da = [a[0] for a in abschnitte]
    if da != [s[0] for s in soll]:
        maengel.append(f"die Abschnitte sind {', '.join(da) or 'keine'}; plan.json nennt, in dieser Reihenfolge und je einmal, {', '.join(s[0] for s in soll)}")
    eintraege = 0
    for nr, zu, text in soll:
        zeilen = next((z for n, z in abschnitte if n == nr), None)
        if zeilen is None:
            continue
        entwurf = [z[len("Entwurf: "):] for z in zeilen if z.startswith("Entwurf: ")]
        if entwurf != [text]:
            maengel.append(f"{nr}: nicht genau eine Zeile „Entwurf: …“ mit dem Text aus plan.json, wörtlich")
        zahlen_ok = set(ZAHL.findall(text)) | {"95", "0"} | ({"50"} if "Hälfte" in text else set()) | ({"8"} if "acht" in text else set())
        if nr in plan["regelvergleich"]["vorhersagen"]:
            zahlen_ok.add(str(plan["regelvergleich"]["platz_punkte"]))
        im_entwurf = {(r.lower(), k) for r, k in IM_ENTWURF.findall(text)}
        genannt = []
        zeilen_eintrag = [z for z in zeilen if z.startswith("- ")]
        if not zeilen_eintrag:
            maengel.append(f"{nr}: kein Eintrag „- Vergleich: … | Schwelle: … | Modelle: …“")
        for z in zeilen_eintrag:
            m = EINTRAG.match(z)
            if not m:
                maengel.append(f"{nr}: ein Eintrag steht nicht in der Form „- Vergleich: … | Schwelle: … | Modelle: …“: {z[:60]}")
                continue
            eintraege += 1
            feld, schwelle, namen = m.group(1), m.group(2), [x.strip() for x in m.group(3).split(",")]
            genannt.append(feld)
            erwartet, grund = modelle_fuer(plan, zu, feld)
            if erwartet is None:
                maengel.append(f"{nr}, Vergleich „{feld}“: {grund}")
                continue
            if len(set(namen)) != len(namen) or [x for x in namen if x not in bekannt]:
                maengel.append(f"{nr}, Vergleich „{feld}“: die Modelle sind nicht lauter verschiedene Modelle aus plan.json")
            elif set(namen) != set(erwartet):
                maengel.append(f"{nr}, Vergleich „{feld}“: gezählt wird über {', '.join(erwartet)}; da steht {', '.join(namen)}")
            s = ZAEHLUNG.match(schwelle)
            if not s:
                maengel.append(f"{nr}, Vergleich „{feld}“: die Schwelle beginnt nicht mit „mindestens k von n“, „höchstens k von n“ oder „alle n“")
                continue
            richtung, k, n = (s.group(1), s.group(2), s.group(3)) if s.group(1) else ("alle", s.group(4), s.group(4))
            if int(n) != len(erwartet):
                maengel.append(f"{nr}, Vergleich „{feld}“: die Schwelle zählt von {n}, gezählt wird über {len(erwartet)} Modelle")
            if richtung == "alle" and im_entwurf:
                maengel.append(f"{nr}, Vergleich „{feld}“: „alle {n}“, aber der Entwurf nennt eine Zahl von Modellen")
            elif richtung != "alle" and (richtung, k) not in im_entwurf:
                maengel.append(f"{nr}, Vergleich „{feld}“: „{richtung} {k}“ steht so nicht im Entwurf")
            fremd = [x for x in ZAHL.findall(KENNUNG.sub("", schwelle[s.end():])) if x not in zahlen_ok | {k, n}]
            if fremd:
                maengel.append(f"{nr}, Vergleich „{feld}“: Zahlen in der Schwelle, die der Entwurf nicht hat: {', '.join(fremd)}")
        alle_felder = " ".join(genannt)
        fehlt = [k for k in re.findall(r"HV\d+|V\d+", zu) if k not in KENNUNG.findall(alle_felder)] + (["Markt"] if "Markt" in zu and not re.search(r"\bMarkt\b", alle_felder) else [])
        if fehlt and zeilen_eintrag:
            maengel.append(f"{nr}: kein Eintrag für {', '.join(fehlt)} (plan.json, Feld zu: {zu})")
    return maengel, len(soll), eintraege


def main(argv):
    ordner = abnahme.bau(argv, NAME)
    maengel, n, eintraege = pruefen(ordner)
    abnahme.ende(NAME, maengel, f"{n} Vorhersagen, jede einmal und mit dem Entwurf wörtlich, {eintraege} Einträge mit Vergleich, Schwelle und Modellen", FORM)


if __name__ == "__main__":
    main(sys.argv[1:])
