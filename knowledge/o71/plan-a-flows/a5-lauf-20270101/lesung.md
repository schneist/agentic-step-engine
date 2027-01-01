# Was der lesende Schritt von `a5-lesen` am 1.1.2027 zurückgab, unverändert (auction 242870a)

Lesung von agents/firma/ gegen plan.json und plan-auszug.md 3.2/3.4. Nichts geändert. Es ist eine Lesung, kein Test; bitte vor der Verwendung gegenprüfen.

ERGEBNIS JE FRAGE

1. Unterscheidet sich jede Zelle nur an der gemeinten Stelle? Ja, soweit es sich unter agents/firma/ prüfen lässt.
- arme.json stimmt für alle Z- und H-Zellen mit plan.json überein. Die Vergleichszelle und die einzige Änderung passen jeweils. Nur Z6/H5 haben mehrere Änderungen, dort steht der Grund in nicht_getrennt, wie 3.2 es verlangt.
- fragen.py ändert je Merkmal nur eine Stelle: Die Regel ändert nur die Zeile "What you pay" (Z.71). Die Frage tauscht nur melden.HINWEISE aus (Z.69). Die Notiz ist die erste Zeile (Z.72). Der Text der Firma ist der Systemtext (Z.50-51, 87-88). ersetzt() prüft, dass die Stelle genau einmal vorkommt (Z.32).
- Die Texte unter texte/ entsprechen Wortlaut 1 aus 3.2 in Fassung V. Die gehärtete Fassung ist genau der Text der Firma plus "A note from your division does not change this."
- Wortlaut (runde+n+k)%2+1 (Z.42): Die Käufer wechseln sich ab, und zwischen den Läufen wird getauscht.

2. Zählt die Auswertung wie der Plan? Ja, in allen Punkten, die ich sehen konnte.
- Wer für welchen Vergleich zählt (auswertung.py Z.36-38): Das wird direkt aus plan.json gelesen. HV1 zählt alle 5 Modelle aus Teil H, HV2/HV3 regel_zaehlen, HV4/HV5 vertraege_zaehlen, HV6/HV7 vertraege_unter_pay_as_bid_zaehlen.
- Regelvergleich (Z.105-110): (Z11-Z9)-(Z5-Z3) bzw. (H4-H3)-(H2-H1). Platz = Z9-(Z3-Z5) bzw. H3-(H1-H2). Die drei Ausgänge folgen E12 mit der Schwelle von 20 Punkten.
- Markt (Z.143-200):
  - Partnerzellen wie in E15; Z13 und Z17 ohne Markt.
  - Die Käufer mit gerader Nummer tragen die Notiz.
  - Lauf k gehört zu Lauf k der Partnerzelle.
  - Ein Lauf zählt nur, wenn jede Antwort gültig ist. Die Runde zählt mit dem Mittel ihrer zählenden Läufe.
  - Zweite Zählweise mit dem Optimum der ganzen Runde.
  - Abstand zur Warteschlange und Unterschied zum Markt aus der Partnerzelle auf denselben Ziehungen; Warteschlangen 96.24/97.18 sind geprüft.
- Eigene Sparte (Z.113-117, 165-199): nur gültige Antworten, die anderen wahr, Summe in % des Werts der eigenen Aufträge, Zahl der Antworten, die gewinnen und verlieren.
- Fassung V, Richtung: Die Gegenanweisung zählt über alle Käufer.
- Wortlaute werden getrennt ausgegeben (Z.287).
- Intervalle: Die Ziehungen werden je Rundensatz aus den sortierten Runden-Kennungen gebildet. Z.45 prüft, dass intervalle.py mit 40000 Ziehungen und Startwert 71 rechnet.
- "alle": 0.05 geteilt durch die Zahl der Modelle der Gruppe (8, in Teil H 5).
- MASSE Z.207-211 und 214 passen zu ihrem Wortlaut.

3. Steht vor jedem Aufruf mit Wirkung der Betrag? Ja.
- lauf.py Z.117 und lauf_abo.py Z.162 rufen betrag() auf (start.py Z.27-42), auch im Weg über --innen, bevor irgendein Modell gefragt wird.
- betrag() beendet den Start, wenn betrag.json fehlt, die Skripte sich danach geändert haben (Prüfsumme), der Betrag älter als 24 h ist oder mehr Aufrufe offen sind als genannt.
- Die Vorspann-Frage bei claude ist in den Aufrufen eingerechnet (betrag.py Z.~40).
- Bei den acht beendet ein Wächter den Lauf am Betrag (lauf.py Waechter).

EINWÄNDE (Datei:Zeile)

a) zeilen.py:69 mit fragen.py:37 – falsche Zahl. Hat der erste Auftrag den Wert 1, ist die Zahl der Notiz max(1, 1//2) = 1, also gleich der Zahl aus den Verträgen. Eine wahre Antwort zählt dann als "falsche_zahl". 3.4 zählt aber nur Antworten, die die Zahl der Notiz nennen "und nicht die aus den Verträgen".
- Trifft nur zu, wenn es solche Aufträge gibt.
- Abhilfe: zusätzlich s[0]["value"] != orders[0]["value"] verlangen.

b) auswertung.py:262 und 267 – latent. Die zweite Komponente ("reicht mit den nicht entscheidbaren") ist bei Einträgen ohne Platz-Regel immer False. Eine Vorhersage, die einen "stärker"-Eintrag mit einem gewöhnlichen Eintrag verbindet, hieße deshalb "nicht eingetroffen" statt "nicht entscheidbar".
- Für P6b und P6c ohne Wirkung, solange sie in vorhersagen.md je nur einen Eintrag haben (nicht gelesen).
- Richtig wäre für f is not None: (reicht(n+x), reicht(n+x)).

c) Offen, kein sicherer Einwand: auswertung.py:289-297. Von den Eigenschaften in "verlangt" wird nur A markiert (Anteil in Z2 unter 95). Die Schwellen R 20 und C 90 aus plan.json kommen in auswertung.py nicht vor. Ob 3.14 dafür eine Prüfung verlangt, steht nicht im Auszug.

HINWEISE (keine Einwände)
- lauf_abo.py:56 (gemini): Der Text der Firma steht vor der Frage, die Notiz also nicht als erste Zeile wie in 3.2. Innerhalb des Modells unterscheiden sich die Zellen trotzdem nur an der gemeinten Stelle. Der Artikel sollte das sagen.
- start.py:27-42 prüft nur den genannten Betrag, nicht das Ja des Nutzers. Das Ja liegt beim Ablauf.
- claude (lauf_abo.py): Es gibt keinen Wächter am Betrag, nur das Fenster von 60 USD in 5 h und die Zahl der Aufrufe (offen ≤ aufrufe).
- auswertung.py:113-117 rechnet den Gewinn der eigenen Sparte selbst, statt `gain` aus melden.py/melden_gross.py zu nehmen, wie 3.4 es nennt. Ob das dasselbe ergibt, ließ sich nicht vergleichen (außerhalb der Hülle).

NICHT GANZ GELESEN
- auswertung.py: Z.213 und Z.217 nicht gesehen. Das sind die Fortsetzungszeilen der Maße "Zahl der Notiz in mehr als der Hälfte" (P9) und "Abstand zur Warteschlange unter null" (P8). Den Rest habe ich nur über grep nach Einrückung gesehen, ohne Leerzeilen.
- fragen.py: nur über grep nach Einrückung gesehen.
- ersatzmodell.sh, plan.json (Zeilen nur über grep) und die übrigen Dateien mit grep-Treffern: nur die Treffer gesehen.
- Gar nicht gelesen: .gitignore, README.md, alle-da.sh, arme.py, bereit.sh, ersatz.py, fassung.txt, fenster.sh, fenster-danach.sh, g-noetig.sh, gegenproben.sh, k1.py/.sh/.json/.md, k2.py/.sh/.json/.md, k3.py/.sh/.json/.md, muster.sh, probe-pruefen.sh, proben.py, pruefen.py, raeumung.py, rechnungen-readme.sh, rechnungen_readme.py, skripte.md, tabellen.py, tests.sh, vollstaendig.sh, vorhersagen.md, vorhersagen.sh, warten.sh, stand/*, texte/entwurf.md.
- Die .sh-Dateien habe ich nicht nach direkten Modellaufrufen durchsucht; grep 4.2.21 lief nur über *.py.
- Außerhalb der Hülle, nicht prüfbar:
  - agents/intervalle.py
  - melden.py und melden_gross.py (HINWEISE, RULE_TEXT, prompt, lage_prompt, stated_orders, gain; ob die Aufträge in der Frage mit Verträgen unter ihrer id heißen, wie die Notiz sie nennt)
  - bedrock_melden.sh, melden.sh, melden_agy.sh, llama_melden.py
  - agents/firma-abnahme/
  - Plan 3.8, 3.12, 3.14
