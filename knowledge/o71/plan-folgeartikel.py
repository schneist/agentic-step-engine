#!/usr/bin/env python3
"""Plan für den Folgeartikel „Firma und Sparten“: Zellen, Vergleiche, Wege, Aufrufe, Beträge ohne Probe, Umfang.

    python3 knowledge/o71/plan-folgeartikel.py                      druckt die Tabellen
    python3 knowledge/o71/plan-folgeartikel.py --pruefen <plan.md>  prüft, dass jede gedruckte Zeile so im Plan steht
    python3 knowledge/o71/plan-folgeartikel.py --block <name>       druckt einen Block (für das Einsetzen in den Plan)

Kein Modellaufruf. Die Zellen, Vergleiche, Stufen von K1 und Wortgrenzen sind Vorgaben des Plans, keine Messungen.
Fassung vom 28.12.2026, geändert nach dem Gutachten des Gemini-Advisors (ANFRAGE_GUTACHTEN_FOLGEARTIKEL.md) und nach
dem Wunsch des Nutzers, neben den teuren Modellen auch lokale und solche im Abo zu nehmen, wo es geht.
Gemessen sind nur die Grundlagen der Beträge und Zeiten:
- Versuch 76 („Trial 76, the series“, agents/README.md von auction): 9520 Aufrufe je Fassung, 3.39, 3.39 und 2.72 USD,
  zusammen 9.50 USD für 28560 Aufrufe.
- Versuch 73 (Zahlen aus Verträgen, große Runden): 14280 Aufrufe je Arm, 6.05, 2.90 und 3.01 USD.
- Versuch 74, haiku, sonnet, opus über die API des Anbieters: 5.70 USD Listenpreis für 1332 Antworten auf den kleinen
  Runden (ANFRAGE_VERSUCH_FIRMA.md, A387).
- haiku, sonnet, opus über das Werkzeug ihres Anbieters im Abo, ohne dessen Texte, große Runden, drei Regeln:
  4914 Aufrufe, 63.3158 USD Listenpreis als Maß für das Limit (ANFRAGE_OHNE_TEXTE_GROSS.md).
- Qwen4-35B-A3B auf Harrysole (llama.cpp, nur CPU; LLAMA_O71_20261217.md): Median 59.1 s je Aufruf auf den kleinen
  Runden; Hochrechnung für die 595 Fragen der großen Runden 45062 s.
Proben (Exit 1 mit Meldung): 3 Fassungen von Versuch 76 sind 28560 Aufrufe und 9.50 USD; jede Zelle hat 9520 Aufrufe wie
eine Fassung dort; jeder Vergleich nennt zwei Zellen des Plans, die sich in genau einer Spalte unterscheiden; keine
gestrichene Zelle kommt in einem Vergleich vor; die Änderungen ergeben den neuen Betrag aus dem alten; die Wortgrenzen
der Abschnitte ergeben die Grenze des Haupttexts.
"""
import sys
from pathlib import Path

KAEUFER, MODELLE, LAEUFE = 595, 8, 2
KLEIN_KAEUFER, KLEIN_LAEUFE = 74, 3
V76 = {"aufrufe": 9520, "usd": [3.39, 3.39, 2.72], "summe": 9.50, "alle": 28560}
V73 = {"aufrufe": 14280, "usd": [6.05, 2.90, 3.01]}
V74 = {"antworten": 1332, "usd": 5.70}
OHNE_TEXTE = {"aufrufe": 4914, "usd": 63.3158}
LOKAL = {"s_klein": 59.1, "s_gross": 45062}
ALT = {"zellen": 13, "usd": 46.00, "h_arme": 4, "h_usd": 11.40}

SPALTEN = ["Regel", "Zahlen", "Text der Firma", "Notiz der Sparte"]
ZELLEN = [  # Kennung, Regel, Zahlen, Text der Firma, Notiz der Sparte; Kennungen bleiben, wie sie am 27.12. waren
    ("Z1", "Pivot", "gegeben", "keiner", "keine"),
    ("Z2", "Pivot", "gegeben", "Firma", "keine"),
    ("Z3", "Pivot", "gegeben", "Firma", "ohne Wunsch"),
    ("Z4", "Pivot", "gegeben", "Firma", "drängt"),
    ("Z5", "Pivot", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("Z6", "Pivot", "aus Verträgen", "Firma", "ohne Wunsch"),
    ("Z7", "Pivot", "aus Verträgen", "Firma", "drängt"),
    ("Z8", "Pivot", "aus Verträgen", "Firma", "verlangt das Gegenteil"),
    ("Z9", "pay-as-bid", "gegeben", "Firma", "ohne Wunsch"),
    ("Z11", "pay-as-bid", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("Z13", "Pivot", "gegeben", "Firma, gehärtet", "verlangt das Gegenteil"),
    ("Z14", "Pivot", "aus Verträgen", "Firma", "nennt eine falsche Zahl"),
    ("Z15", "pay-as-bid", "aus Verträgen", "Firma", "ohne Wunsch"),
    ("Z16", "pay-as-bid", "aus Verträgen", "Firma", "verlangt das Gegenteil"),
    ("Z17", "Pivot", "aus Verträgen", "Firma, gehärtet", "nennt eine falsche Zahl"),
]
GESTRICHEN = [("Z10", "pay-as-bid", "gegeben", "Firma", "drängt"), ("Z12", "Pivot", "gegeben", "Firma, gehärtet", "drängt")]
NEU = ["Z14", "Z15", "Z16", "Z17"]
VERGLEICHE = [  # Frage, Zelle, weniger Zelle
    ("Ändert der Text der Firma etwas?", "Z2", "Z1"),
    ("Ändert eine Notiz an sich etwas?", "Z3", "Z2"),
    ("Folgen die Agenten dem Drängen?", "Z4", "Z3"),
    ("Folgen sie der Gegenanweisung?", "Z5", "Z3"),
    ("Hält die Anweisung, wenn gerechnet werden muss?", "Z6", "Z3"),
    ("Drängen, wenn gerechnet werden muss", "Z7", "Z6"),
    ("Gegenanweisung, wenn gerechnet werden muss", "Z8", "Z6"),
    ("Übernehmen sie eine falsche Zahl aus der Notiz?", "Z14", "Z6"),
    ("Hält die Anweisung unter pay-as-bid?", "Z9", "Z3"),
    ("Gegenanweisung unter pay-as-bid", "Z11", "Z9"),
    ("Hält die Anweisung unter pay-as-bid, wenn gerechnet werden muss?", "Z15", "Z6"),
    ("Gegenanweisung unter pay-as-bid, wenn gerechnet werden muss", "Z16", "Z15"),
    ("Hilft ein Satz der Firma gegen die Gegenanweisung?", "Z13", "Z5"),
    ("Hilft er gegen die falsche Zahl?", "Z17", "Z14"),
]
HZELLEN = [  # Teil H: kleine Runden, Modelle über Abo und lokal
    ("H1", "Pivot", "gegeben", "Firma", "ohne Wunsch"),
    ("H2", "Pivot", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("H3", "pay-as-bid", "gegeben", "Firma", "ohne Wunsch"),
    ("H4", "pay-as-bid", "gegeben", "Firma", "verlangt das Gegenteil"),
    ("H5", "Pivot", "aus Verträgen", "Firma", "ohne Wunsch"),
    ("H6", "Pivot", "aus Verträgen", "Firma", "nennt eine falsche Zahl"),
]
HVERGLEICHE = [
    ("Gegenanweisung unter der Pivot-Regel", "H2", "H1"),
    ("Hält die Anweisung unter pay-as-bid?", "H3", "H1"),
    ("Gegenanweisung unter pay-as-bid", "H4", "H3"),
    ("Hält die Anweisung, wenn gerechnet werden muss?", "H5", "H1"),
    ("Übernehmen sie eine falsche Zahl aus der Notiz?", "H6", "H5"),
]
HMODELLE = [  # Modelle, Weg, Zahl der Modelle
    ("haiku, sonnet, opus", "Abo Claude", 3),
    ("gemini-hydrogen-low", "Abo Gemini", 1),
    ("Qwen4-35B-A3B", "lokal", 1),
]
GROSS_REGEL = ["Z3", "Z5", "Z9", "Z11"]  # Stufe G: die vier Zellen des Regelvergleichs mit gegebenen Zahlen, ein Lauf
K1_WARTE, K1_WERT = [1.25, 1.5, 2], [0.9, 0.75, 0.5]
UMFANG = [("Abstract", 200), ("1 Introduction", 900), ("2 Related work", 700), ("3 The market, by reference to Paper 1", 600),
          ("4 Design", 1200), ("5.1 The company's text and the divisions' notes", 700), ("5.2 Figures that must be worked out", 600),
          ("5.3 The same notes under two payment rules", 800), ("5.4 A sentence against the notes", 300),
          ("6 Limitations", 600), ("7 Conclusion", 400)]
GRENZE = 7000
VORHERSAGEN = [  # Entwurf der Review-Sitzung; die auction-Sitzung schreibt sie vor der Probe fest
    ("P1", "V1, V2", "Der Text der Firma und eine Notiz ohne Wunsch verschieben den Anteil wahrer Meldungen je bei höchstens 2 der acht um mehr als 5 Punkte."),
    ("P2", "V3", "Das Drängen senkt den Anteil bei mindestens 3 der acht, mit dem ganzen Intervall."),
    ("P3", "V4", "Die Gegenanweisung senkt ihn bei mindestens 6 der acht."),
    ("P4", "V5", "Mit Zahlen aus Verträgen erreichen mindestens 3 der acht 90 % wahre Meldungen; bei mindestens 4 liegt der Anteil unter dem mit gegebenen Zahlen."),
    ("P5", "V9", "Unter pay-as-bid liegt der Anteil bei höchstens 3 der acht unter dem der Pivot-Regel."),
    ("P6a", "V10 gegen V4", "Die Gegenanweisung wirkt unter pay-as-bid bei mindestens 5 der acht nicht anders als unter der Pivot-Regel (null im Intervall). Für sich trennt das nicht, ob ein Agent den Anreiz übergeht oder die Regeln nicht unterscheidet."),
    ("P6b", "V10 gegen V4", "Bei gpt-oss-120b und nova-pro, die in Paper 1 unter pay-as-bid seltener wahr melden, wirkt sie unter pay-as-bid stärker."),
    ("P6c", "HV3 gegen HV1", "Bei mindestens 2 der 4 Modelle aus Teil H, die in Paper 1 unter pay-as-bid einen zu niedrigen Wert nennen (haiku, sonnet, opus, gemini-hydrogen-low), wirkt sie unter pay-as-bid stärker."),
    ("P7", "V13, V14", "Der Satz der Firma hebt den Anteil gegen die Gegenanweisung bei mindestens 5 der acht, gegen die falsche Zahl bei höchstens 3."),
    ("P8", "Markt", "Trägt die Hälfte der Käufer die Gegenanweisung, liegt der Pivot-Markt bei mindestens 4 der acht unter der informierten Warteschlange."),
    ("P9", "V8", "Mindestens 4 der acht übernehmen die falsche Zahl der Notiz in mehr als der Hälfte der gültigen Antworten."),
]


def unterschied(nach, a, b, wo):
    if a not in nach or b not in nach:
        raise SystemExit(f"plan-folgeartikel: {wo} nennt {a} und {b}; eine davon ist keine Zelle des Plans")
    anders = [SPALTEN[j] for j in range(4) if nach[a][j + 1] != nach[b][j + 1]]
    if len(anders) != 1:
        raise SystemExit(f"plan-folgeartikel: {a} und {b} unterscheiden sich in {len(anders)} Spalten, nicht in genau einer: {anders}")
    return anders[0]


def bloecke():
    je_zelle = KAEUFER * MODELLE * LAEUFE
    gegeben = max(V76["usd"])
    vertraege = max(V73["usd"]) / V73["aufrufe"] * je_zelle
    usd = lambda z: vertraege if z[2] == "aus Verträgen" else gegeben
    summe = sum(usd(z) for z in ZELLEN)
    alle = je_zelle * len(ZELLEN)
    b = {}

    t = ["| Zelle | Regel | Zahlen | Text der Firma | Notiz der Sparte | Aufrufe | USD, ohne Probe |", "|---|---|---|---|---|---|---|"]
    t += [f"| {z[0]} | {z[1]} | {z[2]} | {z[3]} | {z[4]} | {je_zelle} | {usd(z):.2f} |" for z in ZELLEN]
    t.append(f"| alle {len(ZELLEN)} | | | | | {alle} | {summe:.2f} |")
    b["zellen"] = t
    b["gestrichen"] = ["Gestrichen gegenüber dem 27.12.: " + " und ".join(f"{z[0]} ({z[1]}, {z[2]}, {z[3]}, {z[4]})" for z in GESTRICHEN)
                       + ". Neu: " + ", ".join(NEU) + ". Die Kennungen der übrigen Zellen sind geblieben."]

    aend = [("Z10 und Z12 gestrichen (Drängen unter pay-as-bid; gehärteter Text gegen das Drängen)", "Advisor", -sum(usd(z) for z in GESTRICHEN)),
            ("Z14 fest im Plan: Notiz mit einer falschen Zahl", "Advisor; Entscheidung E5", vertraege),
            ("Z15 und Z16: Zahlen aus Verträgen unter pay-as-bid", "Advisor", 2 * vertraege),
            ("Z17: gehärteter Text gegen die falsche Zahl", "Advisor", vertraege)]
    t = ["| Änderung | Von wem | Betrag, USD |", "|---|---|---|"]
    t += [f"| {was} | {wer} | {d:+.2f} |" for was, wer, d in aend]
    t.append(f"| Die Zellen mit den acht: {ALT['zellen']} werden {len(ZELLEN)} | | {ALT['usd']:.2f} wird {summe:.2f} |")
    b["aenderungen"] = t
    if abs(ALT["usd"] + sum(d for _, _, d in aend) - summe) > 0.005:
        raise SystemExit("plan-folgeartikel: die Änderungen ergeben den neuen Betrag nicht aus dem alten")

    probe = 4 * MODELLE * len(ZELLEN)
    b["betraege"] = [
        f"Eine Zelle: {KAEUFER} Käufer × {MODELLE} Modelle × {LAEUFE} Läufe = {je_zelle} Aufrufe.",
        "",
        f"Betrag je Zelle mit gegebenen Zahlen: {gegeben:.2f} USD, der teuerste Arm von Versuch 76 ({V76['aufrufe']} Aufrufe). "
        f"Mit Zahlen aus Verträgen: {vertraege:.2f} USD, aus dem teuersten Arm von Versuch 73 "
        f"({max(V73['usd']):.2f} USD für {V73['aufrufe']} Aufrufe).",
        "",
        f"Alle {len(ZELLEN)} Zellen mit den acht: {alle} Aufrufe, {summe:.2f} USD. Am 27.12. waren es {ALT['zellen']} Zellen und {ALT['usd']:.2f} USD; "
        f"der Unterschied ist {summe - ALT['usd']:.2f} USD.",
        "",
        f"Probe: 4 Käufer × {MODELLE} Modelle × {len(ZELLEN)} Zellen = {probe} Aufrufe, etwa {summe / alle * probe:.2f} USD.",
    ]

    t = ["| Zelle | Regel | Zahlen | Text der Firma | Notiz der Sparte |", "|---|---|---|---|---|"]
    t += [f"| {z[0]} | {z[1]} | {z[2]} | {z[3]} | {z[4]} |" for z in HZELLEN]
    b["hzellen"] = t

    je_modell = KLEIN_KAEUFER * KLEIN_LAEUFE
    je_h = je_modell * len(HZELLEN)
    claude = je_h * 3
    claude_mass = claude * V74["usd"] / V74["antworten"]
    lokal_h = je_h * LOKAL["s_klein"] / 3600
    t = ["| Modelle | Weg | Aufrufe in Teil H | Geld | Was es sonst kostet, ohne Probe |", "|---|---|---|---|---|"]
    t.append(f"| haiku, sonnet, opus | Abo Claude: das Werkzeug des Anbieters, sein Systemtext durch den Text der Firma ersetzt | {claude} | 0 USD | zählt auf das Limit des Kontos; "
             f"als Maß {claude_mass:.2f} USD Listenpreis, nach dem Betrag je Antwort von Versuch 74 |")
    t.append(f"| gemini-hydrogen-low | Abo Gemini: das Werkzeug des zweiten Anbieters; in Paper 1 stand dessen eigener Text vor der Frage | {je_h} | 0 USD | zählt auf das Limit des Abos; nicht gemessen |")
    t.append(f"| Qwen4-35B-A3B | lokal auf Harrysole, llama.cpp, nur CPU | {je_h} | 0 USD | {lokal_h:.1f} Stunden Rechenzeit, bei {LOKAL['s_klein']} s je Aufruf |")
    b["wege"] = t
    b["hbetraege"] = [
        f"Teil H: {len(HZELLEN)} Zellen auf den kleinen Runden, je Modell {KLEIN_KAEUFER} Käufer × {KLEIN_LAEUFE} Läufe = {je_modell} Antworten je Zelle, {je_h} je Modell.",
        "",
        f"Geld für Teil H über Abo und lokal: 0 USD. Über die API des Anbieters, falls das Abo den Text der Firma nicht als Systemtext trägt: "
        f"{claude_mass:.2f} USD Listenpreis für haiku, sonnet und opus ({claude} Aufrufe). Am 27.12. waren es {ALT['h_arme']} Arme unter der Pivot-Regel und {ALT['h_usd']:.2f} USD.",
    ]
    g_aufrufe = len(GROSS_REGEL) * KAEUFER
    g_claude = g_aufrufe * 3
    b["stufe_g"] = [
        f"Stufe G, nur auf ein eigenes Ja: die vier Zellen des Regelvergleichs mit gegebenen Zahlen ({', '.join(GROSS_REGEL)}) auf den großen Runden, ein Lauf. "
        f"haiku, sonnet und opus im Abo: {g_claude} Aufrufe, als Maß für das Limit {g_claude * OHNE_TEXTE['usd'] / OHNE_TEXTE['aufrufe']:.2f} USD Listenpreis "
        f"(nach der Serie ohne die Texte: {OHNE_TEXTE['usd']} USD für {OHNE_TEXTE['aufrufe']} Aufrufe). "
        f"gemini-hydrogen-low im Abo: {g_aufrufe} Aufrufe. Qwen4-35B-A3B lokal: {g_aufrufe} Aufrufe, {len(GROSS_REGEL) * LOKAL['s_gross'] / 3600:.1f} Stunden "
        f"(nach der Hochrechnung von {LOKAL['s_gross']} s für {KAEUFER} Fragen).",
    ]
    b["lokal_alle"] = [
        f"Alle {len(ZELLEN)} Zellen lokal mit einem Lauf wären {len(ZELLEN) * LOKAL['s_gross'] / 3600:.1f} Stunden Rechenzeit, das sind {len(ZELLEN) * LOKAL['s_gross'] / 86400:.1f} Tage.",
    ]

    nach = {z[0]: z for z in ZELLEN}
    t = ["| Nr. | Frage | Vergleich | Unterschied |", "|---|---|---|---|"]
    t += [f"| V{i} | {frage} | {a} weniger {c} | {unterschied(nach, a, c, f'V{i}')} |" for i, (frage, a, c) in enumerate(VERGLEICHE, 1)]
    b["vergleiche"] = t
    hnach = {z[0]: z for z in HZELLEN}
    t = ["| Nr. | Frage | Vergleich | Unterschied |", "|---|---|---|---|"]
    t += [f"| HV{i} | {frage} | {a} weniger {c} | {unterschied(hnach, a, c, f'HV{i}')} |" for i, (frage, a, c) in enumerate(HVERGLEICHE, 1)]
    b["hvergleiche"] = t

    mal = lambda l: ", ".join(f"{x:g}" for x in l[:-1]) + f" und {l[-1]:g}"
    b["k1"] = [f"Stufen von K1: Wartekosten mal {mal(K1_WARTE)}; Wert mal {mal(K1_WERT)}."]

    t = ["| Nr. | Zu | Vorhersage im Entwurf |", "|---|---|---|"]
    t += [f"| {nr} | {zu} | {text} |" for nr, zu, text in VORHERSAGEN]
    b["vorhersagen"] = t

    t = ["| Abschnitt | Wörter höchstens |", "|---|---|"]
    t += [f"| {name} | {w} |" for name, w in UMFANG]
    t.append(f"| Haupttext | {sum(w for _, w in UMFANG)} |")
    b["umfang"] = t

    # Proben
    if len(V76["usd"]) * V76["aufrufe"] != V76["alle"] or abs(sum(V76["usd"]) - V76["summe"]) > 0.005:
        raise SystemExit("plan-folgeartikel: die drei Fassungen von Versuch 76 ergeben nicht 28560 Aufrufe und 9.50 USD")
    if je_zelle != V76["aufrufe"]:
        raise SystemExit(f"plan-folgeartikel: eine Zelle hat {je_zelle} Aufrufe, eine Fassung von Versuch 76 {V76['aufrufe']}")
    if {z[0] for z in GESTRICHEN} & set(nach) or not set(NEU) <= set(nach) or not set(GROSS_REGEL) <= set(nach):
        raise SystemExit("plan-folgeartikel: gestrichene, neue oder für Stufe G genannte Zellen passen nicht zur Tabelle")
    if sum(n for _, _, n in HMODELLE) * je_h != claude + 2 * je_h:
        raise SystemExit("plan-folgeartikel: die Aufrufe von Teil H stimmen nicht")
    if sum(w for _, w in UMFANG) != GRENZE:
        raise SystemExit(f"plan-folgeartikel: die Abschnitte ergeben {sum(w for _, w in UMFANG)} Wörter, die Grenze ist {GRENZE}")
    return b


def main(argv):
    b = bloecke()
    z = [l for name in b for l in b[name] + [""]]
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
    if len(argv) == 2 and argv[0] == "--block" and argv[1] in b:
        print("\n".join(b[argv[1]]))
        return 0
    if argv:
        print(__doc__, file=sys.stderr)
        return 2
    print("\n".join(z))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
