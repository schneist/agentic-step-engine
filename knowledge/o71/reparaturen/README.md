# Reparaturen: was jede je Modell erreicht (Figure 5)

Fasst die Abschnitte 6.2 und 6.3 von Paper 1 in einem Bild zusammen. Kein Modellaufruf.

- `rechnen.py` rechnet den Pivot-Markt mit gemeldeten Werten und mittleren Zeitkosten (16 und 200) je Runde und Lauf neu und schreibt `mittel.jsonl`: 1846 Runden-Läufe, 9m14.634s mit 4 Kernen, davon das meiste für `gross-1p-grosser-rabatt-3` (bis 170.69 s je Lauf).
- `zeichnen.py` zeichnet `../abbildung-reparaturen-paper1.svg` und druckt alle Anteile mit Intervallen und die Zählungen unten.

**Proben (sonst Abbruch):** Der Pivot-Markt und der Unterschied zu mittleren Zeitkosten stehen für alle 8 Modelle so in Tabelle 5, die vier Arten rechts so in Tabelle 6, die Spanne mit mittleren Zeitkosten so im Text; die zwei Linien sind 96.24 und 95.96. `agents/mittlere_dringlichkeit.py` (auction) hat die Unterschiede in Tabelle 5 in einem eigenen Lauf gerechnet, das ist der zweite Weg.

**Einschränkungen:** Links zählen drei Läufe, rechts zwei. nova-pro unter Listenpreisen ruht auf 135 von 240 Runden-Läufen. Die Intervalle gelten je Punkt, nicht für den Unterschied zweier Punkte; den nennen Tabelle 4 bis 6. Die Auswahl der höchsten Art ist nach den Ergebnissen getroffen.

## Aussagen zu den Reparaturen

- A1. Mit den gemeldeten Werten und mittleren Zeitkosten erreicht der Pivot-Markt für 6 von 8 Modellen den höchsten der vier Anteile links, die Pivot-Regel für 1 (nova-pro), Listenpreise für 1 (qwen3-235b), pay-as-bid für 0 (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle, je Art 135 bis 240 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben 80 Runden, je Regel die gültigen Läufe)]
- A2. Der höchste der vier Anteile links liegt für 6 von 8 Modellen höchstens 5 Punkte unter der Warteschlange mit wahren Zahlen (96.24 %), nicht für glm-5 (88.96 %) und gpt-oss-120b (69.09 %) (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle auf 80 Runden; Art: Befund; Vergleich: gleich (dieselben Runden, die Warteschlange ohne Agenten)]
- A3. In der Warteschlange erreicht Wählen mit Raum für 6 von 8 Modellen den höchsten der vier Anteile, Melden ohne Raum für 2 (nova-pro, gemma3-27b); der höchste liegt für 8 von 8 höchstens 5 Punkte unter 95.96 % (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle, je Art 160 Runden-Läufe; Art: Befund; Vergleich: gleich (dieselben Runden und Läufe 1 und 2)]
- A4. Keine der acht Arten liegt für alle 8 Modelle höchstens 5 Punkte unter ihrer Linie; am häufigsten Wählen mit Raum, für 6 von 8, dann mittlere Zeitkosten, für 5 von 8 (`zeichnen.py`). [Einheit: Anteil am Optimum je Modell; Nenner: 8 Modelle je Art, 8 Arten; Art: Befund; Vergleich: ungleich (links Markt, drei Läufe, Linie 96.24; rechts Warteschlange, zwei Läufe, Linie 95.96)]
