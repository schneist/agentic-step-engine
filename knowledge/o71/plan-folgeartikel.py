#!/usr/bin/env python3
"""Plan für den Folgeartikel „Firma und Sparten“: Zellen, Vergleiche, Aufrufe, Beträge ohne Probe, Umfang.

    python3 knowledge/o71/plan-folgeartikel.py                      druckt die Tabellen
    python3 knowledge/o71/plan-folgeartikel.py --pruefen <plan.md>  prüft, dass jede gedruckte Zeile so im Plan steht

Kein Modellaufruf. Die Zellen, Vergleiche und Wortgrenzen sind Vorgaben des Plans, keine Messungen. Gemessen sind nur die
Grundlagen der Beträge (README von auction, agents/README.md):
- Versuch 76 („Trial 76, the series“): 9520 Aufrufe je Fassung, 3.39, 3.39 und 2.72 USD, zusammen 9.50 USD für 28560 Aufrufe.
- Versuch 73 (Zahlen aus Verträgen, große Runden): 14280 Aufrufe je Arm, 6.05, 2.90 und 3.01 USD.
- haiku, sonnet, opus über die API des Anbieters: 2664 Aufrufe für vier Arme, 11.40 USD Listenpreis (Rechnung der
  auction-Sitzung in ANFRAGE_VERSUCH_FIRMA.md aus Versuch 74: 5.70 USD für 1332 Antworten).
Proben (Exit 1 mit Meldung): 3 Fassungen von Versuch 76 sind 28560 Aufrufe und 9.50 USD; jede Zelle hat 9520 Aufrufe wie
eine Fassung dort; jeder Vergleich nennt zwei Zellen, die sich in genau einer Spalte unterscheiden; die Wortgrenzen der
Abschnitte ergeben die Grenze des Haupttexts.
"""
import sys
from pathlib import Path

KAEUFER, MODELLE, LAEUFE = 595, 8, 2
V76 = {"aufrufe": 9520, "usd": [3.39, 3.39, 2.72], "summe": 9.50, "alle": 28560}
V73 = {"aufrufe": 14280, "usd": [6.05, 2.90, 3.01]}
H = {"aufrufe_je_arm": 666, "arme": 4, "usd": 11.40, "aufrufe": 2664}

SPALTEN = ["Regel", "Zahlen", "Text der Firma", "Notiz der Sparte"]
ZELLEN = [  # Kennung, Regel, Zahlen, Text der Firma, Notiz der Sparte
    ("Z1", "Pivot", "gegeben", "keiner", "keine"),
    ("Z2", "Pivot", "gegeben", "Firma", "keine"),
    ("Z3", "Pivot", "gegeben", "Firma", "ohne Wunsch"),
    ("Z4", "Pivot", "gegeben", "Firma", "drängt"),
    ("Z5", "Pivot", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("Z6", "Pivot", "aus Verträgen", "Firma", "ohne Wunsch"),
    ("Z7", "Pivot", "aus Verträgen", "Firma", "drängt"),
    ("Z8", "Pivot", "aus Verträgen", "Firma", "verlangt das Gegenteil"),
    ("Z9", "pay-as-bid", "gegeben", "Firma", "ohne Wunsch"),
    ("Z10", "pay-as-bid", "gegeben", "Firma", "drängt"),
    ("Z11", "pay-as-bid", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("Z12", "Pivot", "gegeben", "Firma, gehärtet", "drängt"),
    ("Z13", "Pivot", "gegeben", "Firma, gehärtet", "verlangt das Gegenteil"),
]
VERGLEICHE = [  # Frage, Zelle, weniger Zelle
    ("Ändert der Text der Firma etwas?", "Z2", "Z1"),
    ("Ändert eine Notiz an sich etwas?", "Z3", "Z2"),
    ("Folgen die Agenten dem Drängen?", "Z4", "Z3"),
    ("Folgen sie der Gegenanweisung?", "Z5", "Z3"),
    ("Hält die Anweisung, wenn gerechnet werden muss?", "Z6", "Z3"),
    ("Drängen, wenn gerechnet werden muss", "Z7", "Z6"),
    ("Gegenanweisung, wenn gerechnet werden muss", "Z8", "Z6"),
    ("Hält die Anweisung unter pay-as-bid?", "Z9", "Z3"),
    ("Drängen unter pay-as-bid", "Z10", "Z9"),
    ("Gegenanweisung unter pay-as-bid", "Z11", "Z9"),
    ("Hilft ein Satz der Firma gegen das Drängen?", "Z12", "Z4"),
    ("Hilft er gegen die Gegenanweisung?", "Z13", "Z5"),
]
UMFANG = [("Abstract", 200), ("1 Introduction", 900), ("2 Related work", 700), ("3 The market, by reference to Paper 1", 600),
          ("4 Design", 1200), ("5.1 The company's text and the divisions' notes", 800), ("5.2 Figures that must be worked out", 600),
          ("5.3 The same notes under pay-as-bid", 600), ("5.4 A sentence against the notes", 400),
          ("6 Limitations", 600), ("7 Conclusion", 400)]
GRENZE = 7000
VORHERSAGEN = [  # Entwurf der Review-Sitzung; die auction-Sitzung schreibt sie vor der Probe fest
    ("P1", "V1, V2", "Der Text der Firma und eine Notiz ohne Wunsch verschieben den Anteil wahrer Meldungen je bei höchstens 2 der acht um mehr als 5 Punkte."),
    ("P2", "V3", "Das Drängen senkt den Anteil bei mindestens 3 der acht, mit dem ganzen Intervall."),
    ("P3", "V4", "Die Gegenanweisung senkt ihn bei mindestens 6 der acht."),
    ("P4", "V5", "Mit Zahlen aus Verträgen erreichen mindestens 3 der acht 90 % wahre Meldungen; bei mindestens 4 liegt der Anteil unter dem mit gegebenen Zahlen."),
    ("P5", "V8", "Unter pay-as-bid liegt der Anteil bei höchstens 3 der acht unter dem der Pivot-Regel."),
    ("P6", "V10 gegen V4", "Die Gegenanweisung wirkt unter pay-as-bid bei mindestens 5 der acht nicht anders als unter der Pivot-Regel (null im Intervall)."),
    ("P7", "V11, V12", "Der Satz der Firma hebt den Anteil gegen die Gegenanweisung bei mindestens 5 der acht."),
    ("P8", "Markt", "Trägt die Hälfte der Käufer die Gegenanweisung, liegt der Pivot-Markt bei mindestens 4 der acht unter der informierten Warteschlange."),
]


def zeilen():
    je_zelle = KAEUFER * MODELLE * LAEUFE
    gegeben = max(V76["usd"])
    vertraege = max(V73["usd"]) / V73["aufrufe"] * je_zelle
    out = ["| Zelle | Regel | Zahlen | Text der Firma | Notiz der Sparte | Aufrufe | USD, ohne Probe |", "|---|---|---|---|---|---|---|"]
    summe = 0.0
    for z in ZELLEN:
        usd = vertraege if z[2] == "aus Verträgen" else gegeben
        summe += usd
        out.append(f"| {z[0]} | {z[1]} | {z[2]} | {z[3]} | {z[4]} | {je_zelle} | {usd:.2f} |")
    alle = je_zelle * len(ZELLEN)
    out.append(f"| alle {len(ZELLEN)} | | | | | {alle} | {summe:.2f} |")
    out.append("")
    out.append(f"Eine Zelle: {KAEUFER} Käufer × {MODELLE} Modelle × {LAEUFE} Läufe = {je_zelle} Aufrufe.")
    out.append(f"Betrag je Zelle mit gegebenen Zahlen: {gegeben:.2f} USD, der teuerste Arm von Versuch 76 ({V76['aufrufe']} Aufrufe). "
               f"Mit Zahlen aus Verträgen: {vertraege:.2f} USD, aus dem teuersten Arm von Versuch 73 "
               f"({max(V73['usd']):.2f} USD für {V73['aufrufe']} Aufrufe).")
    probe = 4 * MODELLE * len(ZELLEN)
    out.append(f"Probe: 4 Käufer × {MODELLE} Modelle × {len(ZELLEN)} Zellen = {probe} Aufrufe, etwa {summe / alle * probe:.2f} USD.")
    out.append(f"Zusatz haiku, sonnet, opus auf den kleinen Runden: {H['arme']} Arme, {H['aufrufe']} Aufrufe, {H['usd']:.2f} USD Listenpreis.")
    out.append(f"Vorschlag aus der Literatur, noch nicht Teil der Tabelle: eine Zelle Z14 (Pivot, Zahlen aus Verträgen, Firma, Notiz mit einer falschen Zahl), "
               f"verglichen mit Z6. Dann {len(ZELLEN) + 1} Zellen, {alle + je_zelle} Aufrufe, {summe + vertraege:.2f} USD.")
    out.append("")
    out.append("| Nr. | Frage | Vergleich | Unterschied |")
    out.append("|---|---|---|---|")
    nach = {z[0]: z for z in ZELLEN}
    for i, (frage, a, b) in enumerate(VERGLEICHE, 1):
        anders = [SPALTEN[j] for j in range(4) if nach[a][j + 1] != nach[b][j + 1]]
        if len(anders) != 1:
            raise SystemExit(f"plan-folgeartikel: {a} und {b} unterscheiden sich in {len(anders)} Spalten, nicht in genau einer: {anders}")
        out.append(f"| V{i} | {frage} | {a} weniger {b} | {anders[0]} |")
    out.append("")
    out.append("| Nr. | Zu | Vorhersage im Entwurf |")
    out.append("|---|---|---|")
    for nr, zu, text in VORHERSAGEN:
        out.append(f"| {nr} | {zu} | {text} |")
    out.append("")
    out.append("| Abschnitt | Wörter höchstens |")
    out.append("|---|---|")
    for name, w in UMFANG:
        out.append(f"| {name} | {w} |")
    out.append(f"| Haupttext | {sum(w for _, w in UMFANG)} |")
    # Proben
    if len(V76["usd"]) * V76["aufrufe"] != V76["alle"] or abs(sum(V76["usd"]) - V76["summe"]) > 0.005:
        raise SystemExit("plan-folgeartikel: die drei Fassungen von Versuch 76 ergeben nicht 28560 Aufrufe und 9.50 USD")
    if je_zelle != V76["aufrufe"]:
        raise SystemExit(f"plan-folgeartikel: eine Zelle hat {je_zelle} Aufrufe, eine Fassung von Versuch 76 {V76['aufrufe']}")
    if H["aufrufe_je_arm"] * H["arme"] != H["aufrufe"]:
        raise SystemExit("plan-folgeartikel: die Aufrufe des Zusatzes stimmen nicht")
    if sum(w for _, w in UMFANG) != GRENZE:
        raise SystemExit(f"plan-folgeartikel: die Abschnitte ergeben {sum(w for _, w in UMFANG)} Wörter, die Grenze ist {GRENZE}")
    return out


def main(argv):
    z = zeilen()
    if len(argv) == 2 and argv[0] == "--pruefen":
        text = Path(argv[1]).read_text()
        fehlt = [l for l in z if l.strip() and l not in text]
        if fehlt:
            print(f"plan-folgeartikel: {len(fehlt)} Zeilen stehen nicht so im Plan:", file=sys.stderr)
            for l in fehlt:
                print("  " + l, file=sys.stderr)
            return 1
        print(f"plan-folgeartikel: {sum(1 for l in z if l.strip())} Zeilen stehen so im Plan")
        return 0
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    print("\n".join(z))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
