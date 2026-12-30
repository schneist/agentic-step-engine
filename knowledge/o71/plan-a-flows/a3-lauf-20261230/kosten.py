"""Betrag des Laufs von a3-seite vom 30.12. nach Tarif aus den Tokens der Zusammenfassung (summary.json, fillTokens).
    python3 knowledge/o71/plan-a-flows/a3-lauf-20261230/kosten.py knowledge/o71/plan-a-flows/a3-lauf-20261230/summary.json
Preise je Million Tokens wie in betrag-a3.py (claude-opus-5-5: Eingabe 4 USD, Ausgabe 20 USD); Cache-Schreiben zum
Doppelten (teuerste Art, wie in der Schätzung) und zum 1.25-Fachen, Cache-Lesen 0.20 USD. Listenpreis als Maß für das Limit, kein Geld."""
import json, sys
s = json.load(open(sys.argv[1])); t = s["fillTokens"]
ein, aus, lesen = 4.0, 20.0, 0.20
for name, faktor in (("Cache-Schreiben zum Doppelten", 2.0), ("Cache-Schreiben zum 1.25-Fachen", 1.25)):
    usd = (t["input"] * ein + t["output"] * aus + t["cacheWrite"] * ein * faktor + t["cacheRead"] * lesen) / 1e6
    print(f"{name}: {usd:.2f} USD")
print(f"Tokens: Eingabe {t['input']}, Ausgabe {t['output']}, Cache schreiben {t['cacheWrite']}, Cache lesen {t['cacheRead']}; Summe {s['tokens']}")
print(f"Modellaufrufe {s['fillCalls']}, Durchläufe {s['holeRounds']}, Abnahmen nicht bestanden {s['verifyFailures']}, Schritte {s['steps']}, Sekunden {s['seconds']:.0f}, Ausgang {s['outcome']}")
print(f"Freigegeben waren höchstens 2.02 USD; Schätzung der Ausgabe 3 mal 16000 = {3*16000} Tokens, gemessen {t['output']}")
