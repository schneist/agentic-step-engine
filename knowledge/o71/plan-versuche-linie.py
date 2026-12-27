#!/usr/bin/env python3
"""Größenordnung der Versuche, die die neue Linie des Artikels härten könnten (ANFRAGE_LINIE.md, Abschnitt 5).

Aufruf: plan-versuche-linie.py <agents/README.md von auction> <entwurf-paper1.md>

Liest die gemessenen Beträge von Versuch 73 und die Hochrechnung für die Frage mit gegebenen Zahlen aus dem README
von auction, die Zahl der Käufer und der ungültigen Antworten aus dem Entwurf, und rechnet daraus Aufrufe und Beträge
ohne Probe. Proben, jede bricht mit einer Meldung ab: 595 Käufer mal 3 Läufe mal 8 Modelle ist die Zahl der Aufrufe
je Arm, die das README nennt; drei Arme sind die Zahl, für die es hochrechnet; die Beträge der Arme B und D je 1000
Aufrufe sind die zwei Zahlen in Abschnitt 7 des Entwurfs.
"""
import re
import sys


def such(muster, text, was):
    m = re.search(muster, text)
    if not m:
        sys.exit(f"nicht gefunden: {was}")
    return m.groups()


def main(readme, entwurf):
    r = open(readme, encoding="utf-8").read()
    e = open(entwurf, encoding="utf-8").read()
    je_arm, gesamt, b, d, d_strich = such(
        r"`vollstaendig\.py` (\d+) of \d+ in each arm; ([\d.]+) USD \(([\d.]+), ([\d.]+)\s+and ([\d.]+) from its second lines",
        r, "Beträge von Versuch 73 im README")
    je_aufruf, hoch, hoch_aufrufe = such(
        r"calls at the ([\d.]+) USD a call of the large rounds under three rules, ([\d.]+) USD for\s+(\d+) calls projected",
        r, "Hochrechnung für die Frage mit gegebenen Zahlen im README")
    (kaeufer,) = such(r"The 80 large rounds \((\d+) buyers\)", e, "Käufer der großen Runden im Entwurf")
    ungueltig, antworten = such(r"up to (\d+) of (\d+) answers are invalid", e, "ungültige Antworten in Arm D im Entwurf")
    nennen, rechnen = such(r"costs more: ([\d.]+) USD for 1000 calls, against ([\d.]+) for", e, "Beträge je 1000 Aufrufe im Entwurf")
    je_arm, hoch_aufrufe, kaeufer, ungueltig, antworten = map(int, (je_arm, hoch_aufrufe, kaeufer, ungueltig, antworten))
    gesamt, b, d, d_strich, hoch = map(float, (gesamt, b, d, d_strich, hoch))
    modelle, laeufe = 8, 3
    if kaeufer * laeufe * modelle != je_arm:
        sys.exit(f"{kaeufer} Käufer mal {laeufe} Läufe mal {modelle} Modelle sind {kaeufer * laeufe * modelle} Aufrufe, das README nennt {je_arm} je Arm")
    if 3 * je_arm != hoch_aufrufe:
        sys.exit(f"drei Arme sind {3 * je_arm} Aufrufe, das README rechnet für {hoch_aufrufe} hoch")
    if kaeufer * laeufe != antworten:
        sys.exit(f"{kaeufer} Käufer mal {laeufe} Läufe sind {kaeufer * laeufe} Antworten je Modell, der Entwurf nennt {antworten}")
    if abs(b + d + d_strich - gesamt) > 0.011:
        sys.exit(f"die Beträge der drei Arme ergeben {b + d + d_strich:.2f}, das README nennt {gesamt:.2f}")
    if f"{b / je_arm * 1000:.2f}" != nennen or f"{d / je_arm * 1000:.2f}" != rechnen:
        sys.exit(f"je 1000 Aufrufe: B {b / je_arm * 1000:.2f}, D {d / je_arm * 1000:.2f}; der Entwurf nennt {nennen} und {rechnen}")
    nach = modelle * ungueltig
    print("| Versuch | Arme | Aufrufe | USD ohne Probe | Grundlage |")
    print("|---|---|---|---|---|")
    print(f"| a) gesagt und angewiesen | 3 | {3 * je_arm} | {hoch:.2f} | Hochrechnung im README für {hoch_aufrufe} Aufrufe der Frage mit gegebenen Zahlen |")
    print(f"| b) Leiter zwischen D und B | 2 | {2 * je_arm} | {2 * b:.2f} | zweimal Arm B von Versuch 73 ({b:.2f}) |")
    print(f"| c) nachfragen bei ungültiger Antwort | 1 | höchstens {nach} | {nach * d / je_arm:.2f} | höchstens {ungueltig} ungültige Antworten je Modell, je Aufruf wie Arm D |")
    print(f"| d) schwerere Verträge | 2 | {2 * je_arm} | mindestens {b + d:.2f} | Arm B und Arm D von Versuch 73 ({b:.2f} und {d:.2f}); längere Verträge kosten mehr |")
    print()
    print(f"Versuch 73 zum Vergleich: 3 Arme, {3 * je_arm} Aufrufe, {gesamt:.2f} USD gemessen (B {b:.2f}, D {d:.2f}, D' {d_strich:.2f}).")
    print(f"Proben: {kaeufer} Käufer mal {laeufe} Läufe mal {modelle} Modelle sind die {je_arm} Aufrufe je Arm des README; drei Arme sind die {hoch_aufrufe}, für die es hochrechnet; B und D kosten je 1000 Aufrufe {nennen} und {rechnen} USD wie in Abschnitt 7 des Entwurfs.")
    # Firmentext gegen Spartentext (ANFRAGE_VERSUCH_FIRMA.md): haiku, sonnet und opus auf den kleinen Runden
    (klein,) = such(r"Thirty \*small rounds\* \([^)]*?(\d+) buyers\)", e, "Käufer der kleinen Runden im Entwurf")
    v74, v74_usd = such(r"Series: (\d+) answers of \d+, none invalid,\s+([\d.]+) USD", r, "Antworten und Betrag von Versuch 74 im README")
    klein, v74 = int(klein), int(v74)
    drei = klein * laeufe * 3
    if 2 * drei != v74:
        sys.exit(f"zwei Arme mit {klein} Käufern, {laeufe} Läufen und 3 Modellen sind {2 * drei} Aufrufe, Versuch 74 hatte {v74} Antworten")
    print()
    print(f"Firmentext gegen Spartentext, haiku, sonnet und opus auf den kleinen Runden: {klein} Käufer mal {laeufe} Läufe mal 3 Modelle sind {drei} Aufrufe je Arm, {3 * drei} für drei Arme. Zum Vergleich Versuch 74: 2 Arme, {v74} Antworten, {v74_usd} USD. Die acht auf den großen Runden: {je_arm} Aufrufe je Arm.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
