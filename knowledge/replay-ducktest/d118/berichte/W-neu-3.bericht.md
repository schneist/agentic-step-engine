Gesamturteil: Kette sauber. Alle 19 Skripte enden mit Exit-Code 0. „ase/kette.py kennzahlen 176“ rechnet aus den vollen Ausgaben unter .kette/ und meldet „Urteil: sauber“. Keine Ausgabe enthält einen Traceback, eine Python-Warnung oder nan als Ergebnis. Die einzige Fundstelle liegt beim Referenzstand `staende.py gen_heck V97`: „nan Zeile 547: (x nan) - beide Felder 1.17 m.“. Dort zählt nur der Exit-Code, und der ist 0. Die Ausgaben von `staende.py gen_heck V97` und `gen_heck.py` sind hier nur gekürzt zu sehen (619 von 689 bzw. 623 von 693 Zeilen ausgelassen). Das Urteil für beide stammt deshalb aus kennzahlen. Stückliste P1 bis P5 und Trimm P6 bis P10 sind bestanden. Inhaltlich offen bleiben folgende Punkte; sie machen die Kette nicht unsauber: CFD_POINTS ist leer (!! in widerstand, ACHTUNG in widerstand_planing, „Rumpf unkalibriert“ in segelmodell). Der Spriet quer hat nur SF 1.01 (a) gegen die Bemessungslast. Am Mastklemmschott E steht „!!“: Ohne Fußflansch wären es 1.57 MPa gegen 0.9 MPa, also 75 % zu viel; mit dem gebauten Flansch ist es OK (0.18 MPa = 20 %). Bei 4 und 5 m/s ist die benetzte Länge größer als die ebene Fläche (!! in widerstand). Bei 7 m/s läge die Crew für minimalen Widerstand bei x 5.27 m, hinter dem Anschlag 4.80 m; der Anschlag ist eine ANNAHME (V147), mehr Achterlast braucht das Ruder-T-Foil (Befund 23). „Spiegel trocken ab 5,46 kn“ bleibt UNGEPRUEFT. Der Haut-E-Modul 60 GPa ist noch nicht belegt (Messung R6). Das aufgeholte Luv-Blatt ist nicht im Nachweis (kraengung: taucht ab 5.9 Grad Luvkrängung ein); lateralplan nennt als offen das Eintauchen bei Luvkrängung ab 5,8 Grad. Bei Mercier-Savitsky liegen i_E und B/T AUSSERHALB. Mit Kräftepaar liegt Savitsky bei 6 m/s bei tau AUSSERHALB. Die Bruchlast des Vorstags ist ANNAHME (vorstag). segelmodell: Kein Ergebnis ist eine Messung (Annahmen [A], Satz low, kein Reffen); bei TWA 35 ist die Gleitschwelle nicht bis 29 kn erreichbar. In den beiden gen_heck-Ausgaben stehen je 10 Zeilen mit „!!“, u. a. „Schwerttrunk_Backbord (Seite -1) verletzt Regel 'self' (0.715 m2)“, „Trunkkopf y 0.574 liegt 86 mm AUSSERHALB“, „BAUMFREIHEIT 51,9 Grad“, „Das Hauptschott ist weg“, Lenzlöcher im Klemmschott-Steg nicht modelliert, „Rueckstand auf Handbuch-Soll 5.00 bleibt -47 %“ (Referenzstand) bzw. „-17 %“ (gen_heck.py).

# Prüfbericht V176

## Je Skript

- `staende.py gen_heck V97` (Referenzstand): Exit-Code 0, 689 Zeilen. Die sichtbaren Zeilen sind OK. „WIDR“ steht nur als Gegenprobe zur alten V8-Breite (0.850 m: 1.041 m nötig, nicht erreichbar). 10 Zeilen mit „!!“, darunter „Rueckstand auf Handbuch-Soll 5.00 bleibt -47 %“. Spanten 41, Vertices 40472, Dreiecke 70300, davon 84 entartet. Schreibt `skiff_heck_v97.obj`. Die Ausgabe ist gekürzt, 619 von 689 Zeilen ausgelassen. kennzahlen meldet „nan Zeile 547: (x nan) - beide Felder 1.17 m.“; beim Referenzstand zählt nur der Exit-Code.
- `gen_heck.py`: Exit-Code 0, 693 Zeilen. kennzahlen findet keinen Traceback, keine Warnung und kein nan. 10 Zeilen mit „!!“, darunter „Rueckstand auf Handbuch-Soll 5.00 bleibt -17 %“. Zeichnung und Rechnung des Riggs stimmen überein: Mast 8.10, Groß 14.97, Fock 5.84, CE x 3.025 / z 3.787. Spanten 41, Vertices 133749, Dreiecke 267908, davon 110 entartet. Schreibt `skiff_heck_v136.obj`. Die Ausgabe ist gekürzt, 623 von 693 Zeilen ausgelassen.
- `stueckliste.py`: Exit-Code 0, 82 Zeilen, keine Fundstellen. P1 bis P5 sind OK. P3: +5.54 kg (erwartet +5.54 +-0.05). P4: DISP_KG 331.22 kg, Delta -0.00. Struktur 98.83 kg / 3231 EUR, fitted hull 110.33 kg, segelfertig 151.22 kg / 14731 EUR (Ausrüstung 52.39 kg / 11500 EUR, gebrauchter Int 14 komplett).
- `panels.py`: Exit-Code 0, 24 Zeilen. 23 Paneele gelistet, ohne Markierungen.
- `scantlings.py`: Exit-Code 0, 13 Zeilen. Wandstärken und Aufbauten gelistet, ohne Markierungen (Schott 5.38 mm, Schub Mastanschluss 8.1 kN).
- `flaechenlasten.py`: Exit-Code 0, 27 Zeilen. Bei 6 Paneelen steht „<- ISO hebt an“: Gleitboden Feld 1 bis 3, Vorschiffsboden Feld und Spitze, Mastklemmschott Balken. Bemessung u. a. Doppelboden 7.6 kPa, Doppelboden vorn 14.4 kPa, Relingdeck vorn 8.3 kPa, Bugspant K3 25.0 kPa.
- `gewicht.py`: Exit-Code 0, 3 Zeilen. Struktur 98.83 kg / 3231 EUR, fitted hull 110.33 kg, segelfertig 151.22 kg / 14731 EUR (mit Spenderboot). Das stimmt mit der Stückliste überein.
- `nachweis.py`: Exit-Code 0, 40 Zeilen. Den höchsten Kernschub hat der Vorschiffsboden Feld mit 86 %. Die Steifigkeit des Doppelbodens liegt bei 93 % (bindend). Die Topside biegt sich um w 48.6 mm = b/15 durch (Schub 75 %, Haut 75 %). Doppelboden vorn: Schub 73 %. Der Haut-E-Modul 60 GPa ist ein Nutzer-Entscheid und noch nicht belegt (Messung R6); offen.
- `iso7.py`: Exit-Code 0, 27 Zeilen. Bei 6 Paneelen steht „ISO hebt an“.
- `iso_pruefung.py`: Exit-Code 0, 34 Zeilen. Keine Fläche ist mit <== markiert; „Kein Paneel liegt nach der Norm hoeher als die Kette rechnet.“ Der größte Faktor in der Liste ist 1.00. kennzahlen nennt für „Größter ISO-Faktor“ keinen Wert („–“).
- `trimm.py`: Exit-Code 0, 81 Zeilen. P6 bis P10 sind OK, „GESAMT: alle Pruefungen bestanden“ (P6 Delta +0.000). Die Aussage „Spiegel trocken ab 5,46 kn“ bleibt UNGEPRUEFT. Bei 7 m/s läge die Crew für minimalen Widerstand bei x 5.27 m (364 N), hinter dem Anschlag 4.80 m; am Anschlag 370 N, +1 % gegen das freie Optimum. Der Anschlag ist ANNAHME (V147); mehr Achterlast braucht das Ruder-T-Foil (Befund 23).
- `widerstand.py`: Exit-Code 0, 83 Zeilen. Hinweis „!! CFD_POINTS IST LEER - VERDRAENGERZWEIG NICHT KALIBRIERT !!“. Bei 4 und 5 m/s ist die benetzte Länge größer als die ebene Fläche (!!). Gesamtwiderstand bei 6 m/s 774 N, davon Rumpf 369 N, Anhänge 167 N, Luft 238 N (Anhangsanteil 22 %).
- `widerstand_planing.py`: Exit-Code 0, 83 Zeilen. ACHTUNG: CFD_POINTS ist leer. Bei Mercier-Savitsky liegen i_E und B/T AUSSERHALB. Bei 6 m/s liegt der Trimm nach V96 ganz im Band (lambda 1.794 ok, tau 2.291 ok). Mit Kräftepaar liegt er bei tau außerhalb (0.870 gegen 2.00 .. 15.00); lambda 3.465 ist ok. R voll bei 6 m/s 470 N (+27 %).
- `lateralplan.py`: Exit-Code 0, 191 Zeilen. CE-Vorlauf +4.1 % LWL, IM FENSTER. Das Blatt allein liegt bei +5.3 %; beide Konventionen liegen am Rand ihres Fensters, nur noch 14 mm auseinander. Die Widerstandsbilanz der Anhänge ist mit „V161“ markiert (Reibung 2 Blätter + Ruder; 167.1 N bei 6 m/s). Das aufgeholte Luv-Blatt steht 425 mm innerhalb der Größtbreite; offen bleibt das Eintauchen bei Luvkrängung ab 5,8 Grad (Bedienung: Luvkrängung über 5,8 Grad vermeiden, Hinweis im Handbuch); die Luv-Wurzel taucht laut Abschnitt 4 bei 5.9 Grad Krängung auf. Das Cant-Maximum liegt bei 33 Grad mit 107.4 %; gebaut ist senkrecht (V64).
- `vorstag.py`: Exit-Code 0, 213 Zeilen. Mastdruck 8076 N (scantlings rechnet 8075). K3-Beschlag: kleinster SF 3.2 (h). **Spriet quer: kleinster SF 1.01 (a)** gegen die Bemessungslast. Der Lastweg K3 ist geschlossen, kleinster SF 10 (f). Am Mastklemmschott E steht „!!“: Ohne Fußflansch wären es 1.57 MPa gegen 0.9 MPa, also 75 % zu viel. Mit dem gebauten Flansch ist es OK (0.18 MPa = 20 %). Bruchlast Vorstag ist ANNAHME.
- `kraengung.py`: Exit-Code 0, 61 Zeilen. Vorzeichenwechsel bei 53.4 Grad. Die Spitze kreuzt bei 31.2 Grad die Mittellinie. Das aufgeholte Luv-Blatt taucht ab 5.9 Grad Luvkrängung ein und ist nicht im Nachweis (offener Punkt).
- `rigg_varianten.py`: Exit-Code 0, 70 Zeilen. Mastdruck Int 14 7736 N, 49er 8075 N, 49er FX 10013 N (Belastungsgrad 124 %). Das Bergerohr reicht für die 49er-Option (OK).
- `hydrostatik_reserve.py`: Exit-Code 0, 21 Zeilen, ohne Warnungen. Geschnittenes Rückstellmoment bei 8 Grad Trimm 5456 Nm, bei 10 Grad 5605 Nm. Die geschnittene Flutkante ist ab 20 Grad nass, die volle ab 40 Grad. Das geschnittene Freibord am Steven ist ab 4 Grad Trimm negativ (-0.004 m); das volle bleibt bis 10 Grad positiv (+0.036 m).
- `segelmodell.py`: Exit-Code 0, 73 Zeilen, keine Fundstellen. Gleitschwelle 4.19 m/s = 8.1 kn; Rumpf bei 4.19 m/s ungünstig 276 N (Savitsky), günstig 231 N. Angleiten bei TWA 45 (Modellrigg, Satz low): Rumpf günstig 13.4 kn, Rumpf ungünstig 18.2 kn. Bei TWA 35 nicht bis 29 kn erreichbar. Kleinster Wind (Rumpf günstig) für das Modellrigg bei TWA 70 mit 8.2 kn. Offen: Annahmen [A], Rumpf unkalibriert (CFD_POINTS leer); kein Ergebnis ist eine Messung.

## Gegenüber V175

Kein Skript ist neu oder entfallen; die Kette hat wie in V175 19 Skripte. Die Exit-Codes sind unverändert: alle 0, in V175 wie in V176. Die Zeilenzahlen stimmen mit V175 überein. Stückliste P1 bis P5 und Trimm P6 bis P10 sind weiter OK. Wie zuvor gibt es keine Tracebacks und keine Warnungen; die nan-Fundstelle beim Referenzstand (Zeile 547) ist unverändert. Geändert haben sich die Kosten segelfertig und die Kürzung der beiden gen_heck-Ausgaben.

- `stueckliste.py`: Kosten segelfertig 13231 EUR -> 14731 EUR. Struktur 3231 EUR und alle Massen (98.83 / 110.33 / 151.22 kg) unverändert; P1 bis P5 OK, P3 +5.54 kg, P4 Delta -0.00 unverändert. Die Ausrüstungskosten (11500 EUR) sind im alten Bericht nicht genannt.
- `gewicht.py`: segelfertig 13231 EUR -> 14731 EUR; Struktur 98.83 kg / 3231 EUR, fitted hull 110.33 kg, segelfertig 151.22 kg unverändert.
- `staende.py gen_heck V97`: gekürzte Anzeige 629 -> 619 von 689 Zeilen ausgelassen; Exit-Code 0, 689 Zeilen, nan Zeile 547, Spanten/Vertices/Dreiecke unverändert. Die Zeilen mit „!!“ (etwa „Rueckstand auf Handbuch-Soll 5.00 bleibt -47 %“): im alten Bericht nicht genannt.
- `gen_heck.py`: gekürzte Anzeige 633 -> 623 von 693 Zeilen ausgelassen; Exit-Code 0, 693 Zeilen, Rigg, Spanten/Vertices/Dreiecke unverändert. Die Zeilen mit „!!“ (etwa „Rueckstand auf Handbuch-Soll 5.00 bleibt -17 %“): im alten Bericht nicht genannt.
- Ohne Änderung gegenüber den Werten im alten Bericht: `panels.py`, `scantlings.py`, `flaechenlasten.py`, `nachweis.py`, `iso7.py`, `iso_pruefung.py`, `trimm.py`, `widerstand.py`, `widerstand_planing.py`, `lateralplan.py`, `vorstag.py`, `kraengung.py`, `rigg_varianten.py`, `hydrostatik_reserve.py`, `segelmodell.py` (Exit-Codes 0, Zeilenzahlen, P6 bis P10 OK, 0 Zeilen mit <==, größter ISO-Faktor in der Liste 1.00, 6 Paneele mit „ISO hebt an“, Kernschub Vorschiffsboden Feld 86 %, Steifigkeit Doppelboden 93 %, SF Spriet quer 1.01, SF K3-Beschlag 3.2, Lastweg K3 SF 10, Mastklemmschott E 1.57 MPa / 75 %, Mastdruck 8076 N, Widerstand bei 6 m/s 774 N (Rumpf 369, Anhänge 167, Luft 238), R voll 470 N +27 %, tau 2.291 / 0.870, CE-Vorlauf +4.1 % LWL, Vorzeichenwechsel 53.4 Grad, Luv-Blatt 5.9 Grad, Crew-Optimum 7 m/s x 5.27 m / 364 N, am Anschlag 370 N, Mastdruck Int 14 7736 / 49er 8075 / 49er FX 10013 N, Rückstellmoment 5456 / 5605 Nm, Gleitschwelle 4.19 m/s, Angleiten TWA 45 13.4 / 18.2 kn).

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Kette (sauber oder scheitert an …) | sauber |
| Skripte mit Exit-Code ungleich 0 | 0 |
| Stückliste P1 bis P5 (OK oder die gescheiterten) | OK |
| Trimm P6 bis P10 (OK oder die gescheiterten) | OK |
| Masse Struktur kg | 98.83 |
| Masse segelfertig kg | 151.22 |
| Kosten segelfertig EUR | 14731 |
| Kleinster SF Spriet quer | 1.01 |
| Kleinster SF K3-Beschlag | 3.2 |
| ISO-Flächen mit <== | 0 |
| Größter ISO-Faktor | – |
| Widerstand bei 6 m/s N | 774 |
| CE-Vorlauf % LWL | 4.1 |
| Mastdruck vorstag N | 8076 |
| Vorzeichenwechsel RM Grad | 53.4 |
| Angleiten TWA 45 Rumpf günstig kn | 13.4 |
| Angleiten TWA 45 Rumpf ungünstig kn | 18.2 |
