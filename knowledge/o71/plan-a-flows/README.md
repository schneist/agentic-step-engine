# Der Plan für Artikel A als Flows von ase

Stand 29.12.2026. Der Plan ([plan-folgeartikel.md](../plan-folgeartikel.md), Abschnitt 3) steht hier als Flows: ein Flow je Schritt, der Arbeit ist. `ase plan` prüft und erklärt jeden ohne Modell. **Der Plan ist seit dem 29.12. zum Abarbeiten freigegeben; Geld, Limit und Rechenzeit sind es nicht, davor fragt jeder Flow.** Mit einem Modell ist bisher nur `a0-freigabe` gelaufen (29.12., Artikel-A-Sitzung; ihr Nachtrag zur Freigabe in `../ANFRAGE_ARTIKEL_A_START.md`), `a2-rechnungen` ohne Modell bis zu seiner Frage. Die Flows legen fest, was in welcher Reihenfolge geschieht, wo ein Agent entscheidet und wo der Nutzer gefragt wird; von den Skripten, die sie aufrufen, sind die meisten noch zu schreiben ([skripte.md](skripte.md) nennt in der Spalte „Wer“, welche in ase dastehen).

Alle Dateien hier außer `bauen.py`, `pruefen.sh`, `tor-probe.sh`, `a0-probe.sh`, `a3-probe.sh` und diesem README erzeugt `bauen.py`. Wer einen Flow ändern will, ändert `bauen.py` und lässt `pruefen.sh --schreiben` laufen.

## Übersicht

| Flow | Schritt des Plans | Klon | Wer startet | Fragen an den Nutzer | Agentenschritte | Skripte | Schritte im schlechtesten Fall |
|---|---|---|---|---|---|---|---|
| `a0-freigabe` | Abschnitt 4 | ase | Artikel-A-Sitzung; der Nutzer antwortet | 9 | 1 | 2 | 64 |
| `a2-rechnungen` | S2 | auction | Artikel-A-Sitzung | 1 | 0 | 4 | 12 |
| `a3-seite` | S3 | ase | Review-Sitzung, dann Nutzer | 1 | 1 | 1 | 32 |
| `a4-bau` | S4 | auction | Artikel-A-Sitzung | 0 | 4 | 8 | 596 |
| `a5-lesen` | S5 | auction | Review-Sitzung | 0 | 2 | 1 | 53 |
| `a6-acht` | S6 | auction | Artikel-A-Sitzung | 2 | 0 | 6 | 36 |
| `a6-teil-h` | S6 | auction, auf Harrysole | Sitzung auf Harrysole | 2 | 0 | 8 | 68 |
| `a6-stufe-g` | S6 | auction, auf Harrysole | Sitzung auf Harrysole | 2 | 0 | 9 | 91 |
| `a7-auswertung` | S7 | auction | Artikel-A-Sitzung, dann Review-Sitzung | 0 | 1 | 5 | 48 |
| `a8-text` | S8 | ase | Artikel-A-Sitzung | 0 | 5 | 3 | 225 |
| `a8-leser` | S8 | ase | ein Agentenschritt ohne Vorwissen | 0 | 1 | 1 | 33 |
| `a8-abschluss` | S8 | ase | Artikel-A-Sitzung, Nutzer | 1 | 1 | 3 | 40 |

12 Flows und 2 Folgen; 18 Fragen an den Nutzer, 16 Agentenschritte, 37 Skripte, davon 7 in ase vorhanden; was im Klon von auction schon steht, sieht diese Zählung nicht. 6 Aufrufe kosten Geld, Limit oder Rechenzeit; vor jedem steht eine eigene Frage.

Die Spalte „Schritte im schlechtesten Fall“ rechnet `ase plan`; sie zählt jede Wiederholung und jeden Durchlauf einer Abnahme mit.

## Reihenfolge

```
a0-freigabe (ase)            die offenen Entscheidungen, dann artikel-a-plan.json und artikel-a-plan-auszug.md
  ├─ a3-seite (ase)          die Seite; der Nutzer liest sie
  └─ a2-rechnungen (auction) K1 bis K3, ohne Modell
       a4-bau                Texte, Vorhersagen, Fragen, Lauf, Auswertung; Abnahmen, Gegenproben, Ersatzmodell, Tests
       a5-lesen              der Bau gegen den Plan
         ├─ a6-acht          Probe und Serie der acht (kostet Geld)
         └─ a6-teil-h weg=…  auf Harrysole, je Weg: claude, gemini, lokal (kostet Limit oder Rechenzeit)
              a6-stufe-g     nur, wenn die Regel aus Entscheidung E7 es verlangt
       a7-auswertung         Tabellen, Vorhersagen, Aussagen, Nachzählen
a8-text → a8-leser → a8-abschluss (ase)   der Text, der Leser ohne Vorwissen, Prüfungen, PDF
```

Die Reihenfolge halten Marken fest. Im Klon von auction schreibt jeder Flow am Ende eine Datei unter `agents/firma/stand/`, und der nächste bricht am Anfang ab, wenn sie fehlt. Im Klon von ase sind es die Dateien `knowledge/o71/artikel-a-*`. `auction.folge.json` und `text.folge.json` reihen die Stufen eines Klons für einen Aufruf auf; die Flows laufen auch einzeln.

## Wie die Regeln des Plans in den Flows stehen

- **Geld nur nach einem Ja.** Vor jedem Aufruf, der Geld, Limit oder Rechenzeit kostet, nennt ein Schritt den Betrag (`betrag.py`), dann fragt der Flow. Weiter geht es nur bei einer Antwort mit „ja“ ohne „nein“ oder „nicht“. Die Aufrufe sind in der Konfiguration als `costs` oder `irreversible` markiert; `ase plan` prüft selbst, dass auf jedem Weg eine Frage davor steht (Zeile `--no-ask` im Explain). Erst die Probe, dann die Serie, je mit eigener Frage.
- **Alles vor dem ersten Aufruf.** `a6-*` verlangt die Marke von `a5-lesen`, und `bereit.sh` prüft, dass Tests, Gegenproben und der Lauf mit dem Ersatzmodell für genau diesen Stand gelten und die Vorhersagen in einem Commit stehen. Der Stand ist die Prüfsumme über `agents/firma/` und `agents/firma-abnahme/` ohne `stand/`, `wege/` und `muster/`: Marken, Ergebnisse und Kopien ändern ihn nicht. Endet ein Flow mit done, committet die Sitzung, die ihn gestartet hat, was er geschrieben hat, bevor der nächste startet.
- **Ein Unterschied je Vergleich.** Die Abnahme des Baus (`zellen-pruefen.sh`) prüft es für jeden Vergleich aus `plan.json`. Abnahmen liegen unter `agents/firma-abnahme/`, wohin kein Agentenschritt schreiben darf; `ase plan` lehnt einen Agentenschritt ab, der seine eigene Abnahme ändern könnte. Die Abnahmen des Baus liegen in ase unter `tools/artikel-a/firma-abnahme/`; `tools/artikel-a/firma-abnahme-auslegen.sh <auction-klon>` legt sie aus, mit Kopien von `plan.json`, `plan-auszug.md` und `fassung.txt`. Aus diesen Kopien lesen sie Plan und Fassung, und sie lehnen ab, wenn eine der drei Dateien unter `agents/firma/` davon abweicht: Die Agentenschritte für Fragen und Auswertung dürfen dort schreiben. `a4-bau` bricht am Anfang ab, wenn die Kopien fehlen.
- **Nach jeder Abnahme ein Tor.** Eine Abnahme, die in jedem Durchlauf scheitert, bricht den Lauf nicht selbst ab (SPEC, D#80). `bauen.py` setzt deshalb nach jedem Agentenschritt mit Abnahme einen Abbruch und verweigert einen Flow, in dem er fehlt. Ein Agentenschritt, dessen Datei schon daliegen kann, darf sie lesen und mit `EditFile` berichtigen; `WriteFile` überschreibt nichts.
- **Was ein Agentenschritt vom Plan sieht.** Er liest nur unter seinem Verzeichnis und sieht die Ergebnisse der Schritte davor, jedes bis 16 KiB ganz. `a0-freigabe` schreibt deshalb neben `artikel-a-plan.json` den Auszug `artikel-a-plan-auszug.md` (Abschnitte 3.2, 3.4, 3.7 und 3.13 des Plans, wörtlich). Im Klon von auction liegen Fassung, Auszug und `skripte.md` unter `agents/firma/`, und `muster.sh` legt die Skripte von Versuch 76 unverändert nach `agents/firma/muster/`.
- **Entscheidungen, deren Vorschlag den Plan ändert, fallen vor `a0-freigabe`.** Der Plan steht so da, wie die Vorschläge lauten; der Flow bricht am Anfang ab, solange eine solche Entscheidung offen ist (`plan-folgeartikel.py --vorab`), und vor der letzten Frage, wenn eine Antwort vom Vorschlag abweicht oder unklar ist. Seit dem 30.12. bricht `--vorab` auch ab, solange eine Vorhersage an einem Wort zählt, dessen Lesart das Skript nicht nennt, oder eine Rechnung ohne Modell aus 3.5 im Plan kein Ergebnis mit Datei und Commit hat (L#148). Probe `tools/artikel-a/plan-vorab-test.sh` (15 Proben); 12 Gegenproben am Skript wurden rot mit dem genannten Fall und sind zurückgenommen, 3 davon erst mit einem berichtigten Grund oder Fehler (der eingebaute Fehler traf zuerst einen anderen Fall der Probe). `a0-freigabe` ist bei der Artikel-A-Sitzung am 29.12. gelaufen; die neue Prüfung gilt für einen neuen Plan und für eine neue Freigabe.
- **Kein Arm nach den Ergebnissen.** Zellen, Vergleiche und wer zählt kommen nur aus `plan.json`, der Fassung des Plans, die `a0-freigabe` nach dem Ja des Nutzers schreibt.
- **Der Text entsteht aus Aussagen.** `a7-auswertung` schreibt Aussagen mit Block und lässt sie abnehmen; `a8-text` schreibt Abschnitt für Abschnitt, jeder mit der Abnahme `umfang.sh`.
- **Der Leser ohne Vorwissen** ist ein eigener Flow (`a8-leser`). In einem Flow mit dem Schreiben sähe der Agentenschritt die Ergebnisse der Schritte davor; im Explain von `a8-leser` liegt vor ihm kein Schritt mit einem Ergebnis.

## Prüfen

```
knowledge/o71/plan-a-flows/pruefen.sh        # bauen.py --pruefen, dann ase plan für jeden Flow und jede Folge
knowledge/o71/plan-a-flows/tor-probe.sh      # die Tore von a6-acht mit Ersatzskripten: kein Modell, kein Netz, kein Geld
knowledge/o71/plan-a-flows/a0-probe.sh       # a0-freigabe mit tools/ersatzmodell.py: der Agentenschritt, die Abnahme, die Fragen
knowledge/o71/plan-a-flows/a3-probe.sh       # a3-seite mit tools/ersatzmodell.py: die Seite, ihre Abnahme, die Frage danach
```

`pruefen.sh` vergleicht den Explain jedes Flows mit `explain/<flow>.txt`. Dort steht in Klartext, was ein Flow tut; das ist die Fassung zum Lesen.

Geprüft am 28.12.2026:

- Jeder Flow und beide Folgen bestehen DryRun (`pruefen.sh`).
- `tor-probe.sh` lässt `a6-acht` mit Ersatzskripten wirklich laufen (`ase run`): ohne die Marke von `a5-lesen` läuft nichts; bei „nein“ startet die Probe nicht; bei „ja, aber nicht heute“ startet die Serie nicht; ein zweiter Start fragt nicht noch einmal nach der Probe; ein dritter endet sofort.
- Seit dem 30.12. legt `tools/gegenprobe.sh` seine Sicherung als `<datei>.gegenprobe` neben die Datei (L#151): Liegt eine da, startet keine Gegenprobe, `.githooks/pre-commit` lehnt den Commit ab, und `tools/artikel-a/firma-abnahme-auslegen.sh` legt nichts aus. Probe `tools/gegenprobe-test.sh` (13 Proben); 4 Gegenproben an Kopien von Skript und Haken wurden rot mit ihrem Grund. Für das Auslegen sind es damit 7 Proben und 6 Gegenproben, je eine mehr als in den Zahlen unten vom 29.12.
- Gegenproben mit `tools/gegenprobe.sh`: Gilt im Flow ein „nein“ als Ja, wird `tor-probe.sh` rot mit „tor-probe: Fall b“; wird die Marke von `a5-lesen` nicht verlangt, mit „tor-probe: Fall a“. Beide zurückgenommen.
- `a0-probe.sh` lässt `a0-freigabe` mit dem Ersatzmodell laufen, die Antworten des Nutzers aus einer Liste: mit richtiger Datei bis zum Ende (a); nach einer Datei ohne E3 berichtigt der Agentenschritt sie mit `EditFile`, und der Lauf geht bis zum Ende (b); fehlt E3 in jedem Durchlauf, bricht das Tor nach der Abnahme ab, und die Fassung des Plans entsteht nicht (c); ein zweiter Start mit der Datei von vorher geht (e), und weicht eine Antwort vom Vorschlag ab, bricht er vor der letzten Frage ab (d); „nein“ am Ende gibt nicht frei (f); eine offene Entscheidung, die vorab fallen muss, hält den Flow vor der ersten Frage an (g). Anlass: Am Morgen des 28.12. gab der Flow eine dreimal abgelehnte Datei frei und überstand keinen zweiten Start (Probe der Artikel-A-Sitzung, `../startpruefung-artikel-a/a0_probe.txt`).
- Gegenproben dazu, jede rot aus dem genannten Grund und zurückgenommen: ohne das Tor nach der Abnahme „Fall c … Exit 0 statt 3“; ohne die Sperre bei abweichender Antwort „Fall d … Exit 0 statt 3“; ohne die Sperre für Entscheidungen vorab „Fall g … Exit 2 statt 3“; setzt `bauen.py` die Tore nicht, verweigert es den Flow mit „steht nach einer Abnahme kein Tor“.
- `a3-probe.sh` lässt `a3-seite` mit dem Ersatzmodell laufen: mit richtiger Seite bis zum Ende (a); fehlt einer Aussage der Block, berichtigt der Agentenschritt sie mit `EditFile`, und der Lauf geht bis zum Ende (b); steht in jedem Durchlauf eine Zahl, die nicht im Plan steht, bricht das Tor nach der Abnahme ab, und die Frage kommt nicht (c); sagt der Nutzer nein, ist die Seite nicht bestätigt (d); fehlt die Fassung des Plans, bricht der Flow vor dem Agentenschritt ab (e). Der Lauf nennt von der Abnahme nur Exit und Zeilenzahl; ihre Ausgabe sieht der Agentenschritt. Die Seiten dieser Probe hat die Review-Sitzung geschrieben, mit 2 Aussagen; eine Seite, wie ein Modell sie aus dem echten Plan schreibt, kam erst im Lauf vom 30.12. vor (L#154).
- Die Abnahme der Seite, `tools/artikel-a/seite-pruefen.sh`, hat ihre Probe in `tools/artikel-a/seite-pruefen-test.sh` (21 Proben, seit dem 30.12.). `tools/artikel-a/seite-pruefen-gegenproben.sh` baut je Prüfung einen Fehler ein: 15 von 15 Gegenproben wurden rot mit dem genannten Fall und sind zurückgenommen; besteht die Abnahme immer, wird `a3-probe.sh` rot mit „a3-probe: Fall c“.
- **Erster Lauf von `a3-seite` mit Modell, 30.12.** (`a3-lauf-20261230/`, Stand f620964 von ase): abgebrochen nach 3 Durchläufen, die Abnahme bestand in keinem; die Frage an den Nutzer kam nicht. 6 Modellaufrufe, 22 Schritte, 311 Sekunden, 230303 Tokens (Eingabe 12, Ausgabe 36549, Cache schreiben 134947, Cache lesen 58795). Betrag nach Tarif aus diesen Tokens, Listenpreis als Maß für das Limit des Kontos, kein Geld: 1.42 USD, wenn das Cache-Schreiben zum 1.25-Fachen der Eingabe zählt, 1.82 USD zum Doppelten (`a3-lauf-20261230/kosten.py`, Ausgabe in `kosten.txt`; gemessen hat das Werkzeug keinen Betrag, die Zusammenfassung nennt nur Tokens). Freigegeben waren höchstens 2.02 USD. Die Seite nach dem ersten Durchlauf hatte 24 Aussagen (`seite-durchlauf1.md`), die letzte 18 (`seite-nicht-abgenommen.md`); beide sind nicht abgenommen und vom Nutzer nicht gelesen.
- **Was daran an der Abnahme lag** (berichtigt am 30.12., vor einem zweiten Lauf): Sie zählte die Nummer einer Aussage als Zahl der Seite; ab der 19. Aussage war das ein Mangel, weil der Plan keine 19 nennt, und der Agentenschritt legte Aussagen zusammen, um unter 19 zu bleiben. Ihre Meldung zu einem Rat sagte nicht, dass „Bringt:“ eine Zahl verlangt, und die zu einem Vergleich nicht, dass die Klammer mindestens 8 Zeichen braucht; der Agentenschritt sieht nur die Meldung, nicht das Skript. Jetzt zählt die Nummer nicht mehr als Zahl (eine Zahl gleich dahinter zählt weiter), und nach den Mängeln steht, was jede Art vor dem Block verlangt. An den zwei Seiten des Laufs meldet die Abnahme jetzt 6 Mängel der Form für `seite-durchlauf1.md` und 1 für `seite-nicht-abgenommen.md` (den Rat ohne Zahl), keine Zahl mehr. Nicht geprüft: ob ein zweiter Lauf damit im ersten Durchlauf besteht.
- Die vier Abnahmen des Baus (`tools/artikel-a/firma-abnahme/`, seit dem 29.12.: Texte, Vorhersagen, Fragen, Auswertung) haben ihre Probe in `tools/artikel-a/firma-abnahme-test.sh`, gegen die Fassung des Plans im Repository: 224 Proben (Stand 30.12., Aufruf ohne `ASE_FRAGEN_GUT`), 127 für das Auslegen, die Texte, die Vorhersagen und die Fragen und 97 für die Auswertung, darunter ein guter Bau in Fassung V und einer in Fassung W, und das Auslegen mit `tools/artikel-a/firma-abnahme-auslegen.sh`. Für die Fragen erzeugt `tools/artikel-a/firma-abnahme-probe/fragen.py` einen guten Bau aus dem Code von auction (22 Zellen, 18436 Fragen); für die Auswertung stehen dort `zeilen.py`, `auswertung.py` und `vorhersagen.sh` als guter Bau der Review-Sitzung. Die Teile für Fragen und Auswertung brauchen einen Klon von auction (`ASE_AUCTION`) und das Python der Tests von auction, der Probebau der Auswertung dazu numpy. `tools/artikel-a/firma-abnahme-gegenproben.sh` baut je Prüfung einen Fehler ein: 239 Gegenproben (Stand 30.12.), 57 für Auslegen, Texte und Vorhersagen, 54 für die Fragen und 128 für die Auswertung; was davon am 30.12. lief, steht im nächsten Punkt. Am 29.12. waren es 216 (49, 54 und 113), alle rot mit dem genannten Fall und zurückgenommen. Beim ersten Lauf der ersten drei Teile blieben 2 Gegenproben grün (eine Bedingung der Abnahme war doppelt, und ein Fall der Probe prüfte den Aufruf nicht). Beim ersten Lauf für die Auswertung blieben 5 von 113 grün: 3 eingebaute Fehler änderten nichts oder ließen die Prüfung immer anschlagen, und für 2 fehlte den Sätzen der Abnahme der Fall (ein Modell von P6b ohne Platz auf den großen Runden; ein Modell knapp unter der Hälfte für P9). Beides ist berichtigt. Im Lauf danach über alle Teile blieb 1 von 217 grün: eine Gegenprobe, die mit dem neuen Fall für P9 dazukam und nur die Daten der Abnahme änderte, keine Prüfung; sie ist gestrichen, und das Skript hatte danach 216.
- Seit dem 30.12. prüfen zwei der Abnahmen die Lesart aus Entscheidung E14 (L#149, L#150). `vorhersagen-pruefen.sh` lehnt eine Schwelle ab, die nicht sagt, ob das ganze 95 %-Intervall zählt oder die Zahl selbst, die beides sagt, oder die anders zählt, als `plan.json` unter `lesart` für die Vorhersage nennt; fehlt `lesart` im Plan, endet sie mit Exit 2. `auswertung-pruefen.sh` hat in ihren Sätzen jetzt Fälle, in denen Zahl und Intervall auseinandergehen: ein Unterschied, der an einer Runde hängt (11 der 595 Käufer der großen Runden, 1.85 Punkte; das 95 %-Intervall reicht von 0.00 bis 5.79 und schließt null ein), und einer, der an 4 Runden hängt (42 Käufer, 7.06 Punkte, über den 5 Punkten von P1; das Intervall reicht von 1.55 bis 14.29, also darunter). Sie endet mit Exit 2, wenn ihren Sätzen zu einem Maß eines Eintrags ein Modell fehlt, das zählt, eines, das nicht zählt, oder eines für einen Fall dazwischen. Von den 239 Gegenproben liefen am 30.12. die 185 für Auslegen, Texte, Vorhersagen und Auswertung; alle wurden rot mit dem genannten Fall und sind zurückgenommen. Die 128 für die Auswertung liefen vor der letzten Änderung des Tages (die Abnahme der Vorhersagen nimmt für P9 auch „mehr als der Hälfte“ an); `auswertung_pruefen.py` ist seither unverändert, und die Probe der Auswertung ist danach grün gelaufen. 2 der 185 waren beim ersten Lauf rot aus einem anderen Grund, weil der eingebaute Fehler schon einen früheren Fall der Probe traf; beide sind durch einen engeren Fehler ersetzt. Die 54 Gegenproben für die Fragen liefen nicht noch einmal: `zellen_pruefen.py` und seine Fälle sind unverändert. Die Zahlen druckt `tools/artikel-a/firma-abnahme-gegenproben.sh` je Teil in seiner letzten Zeile; die Käufer je Runde und die beiden Intervalle sind am 30.12. außerhalb des Repositorys gerechnet, aus den Fragen der Zelle Z1 des guten Baus (eine Datei je Käufer und Regel, Runden nach Namen sortiert) und mit den Ziehungen aus `agents/intervalle.py` von auction; kein Skript im Repository druckt sie.
- Die Abnahme der Auswertung (`auswertung-pruefen.sh`) läuft ohne Modell und ohne Löser und schreibt ihre Antworten selbst. Am guten Bau der Probe prüft sie `zeilen.py` an 5 Läufen (3866 Antworten) gegen ihre Buchführung, `auswertung.py --ohne-markt` an 2 Sätzen mit je 172 Zählungen, 154 Vergleichen und 18 Zeilen des Regelvergleichs und 30 Einträge der Vorhersagen gegen ihr Maß. Die 10 Vorhersagen ohne Markt haben in den 2 Sätzen verschiedene Ausgänge (die Abnahme endet sonst mit Exit 2); P6c heißt in einem Satz „nicht entscheidbar“. Ein Lauf am Probebau braucht hier 8.7 s mit dem Aufbau der Probe.

Nicht geprüft:

- Mit einem Modell ist von hier aus kein Flow gelaufen; `a0-freigabe` lief bei der Artikel-A-Sitzung (oben). Mit dem Ersatzmodell sind `a0-freigabe` und `a3-seite` gelaufen; jeder andere Flow mit Agentenschritt läuft vor seiner ersten Probe einmal mit `tools/ersatzmodell.py` durch, mit einer richtigen Antwort bis zum Ende und mit einer falschen, die er aufhält (L#105). Seine Skripte gibt es dafür noch nicht.
- Die Budgets der Agentenschritte (höchstens 60 Schritte für den Bau der Fragen und für den Bau der Auswertung) und die Zeitgrenzen in den Konfigurationen sind gesetzt, nicht gemessen.
- `a4-bau` ist nicht gelaufen, auch nicht mit dem Ersatzmodell: Seine übrigen Skripte gibt es noch nicht. Die vier Abnahmen sind nur an den Dateien ihrer Probe gelaufen, nicht an einem Bau der Artikel-A-Sitzung; die Fragen und die Auswertung der Probe schreiben Skripte der Review-Sitzung, nicht der Bau.
- Die Abnahme der Auswertung rechnet nichts mit dem Löser: Markt mit der Hälfte, eigene Sparte, zweite Zählweise und P8 prüft sie nicht (dafür ist `nachzaehlen.sh` vorgesehen, das es noch nicht gibt). Die Breite eines Intervalls, das vom Ziehen abhängt, prüft sie nicht, auch nicht `auswertung.sh`, `alle-da.sh` und den Satz der Tabellen. Welche Lesart für „liegt unter“ (P4, P5) und „um mehr als 5 Punkte“ (P1) gilt, steht seit Entscheidung E14 in 3.6 des Plans (30.12.); die Abnahme prüft sie seit dem 30.12. an Fällen, in denen Zahl und Intervall auseinandergehen (oben).
- Für den Markt mit der Hälfte und die eigene Sparte ließ der Plan vier Stellen offen (welche Zelle die anderen Käufer stellt, welcher Lauf zu welchem gehört, welche Warteschlange in Teil H gilt, die Einheit der eigenen Sparte). Sie sind seit dem 30.12. mit Entscheidung E15 festgelegt und stehen in 3.4 des Plans; das Ziel des vierten Agentenschritts von `a4-bau` nennt die Felder dazu. E14 nennt seit dem 30.12. auch P8 und ist am selben Tag entschieden.
- Die Abnahme der Fragen hält 14 der 22 Zellen an den Prüfsummen der Fragen von Paper 1 fest. Für die 8 Zellen unter pay-as-bid oder mit Verträgen auf den kleinen Runden gibt es keine Prüfsumme; sie hängen über ihren Vergleich an einer Zelle mit Prüfsumme. Die Hälfte des Werts in der Notiz mit der falschen Zahl nimmt sie auf- oder abgerundet an: Der Plan legt die Rundung nicht fest. Die Artikel-A-Sitzung rundet ab, mindestens 1 (ihr Nachtrag vom 29.12. in `ANFRAGE_ARTIKEL_A_START.md`).
- Die Tore der anderen Flows sind aus denselben Bausteinen gebaut wie die von `a6-acht` und `a0-freigabe`, aber nur dort gelaufen.
- Die Probe für Stufe G (`a6-stufe-g`, seit dem 28.12. mit eigener Marke) ist nicht gelaufen.

## Einen Flow starten

Die Flows bleiben in diesem Ordner; das Arbeitsverzeichnis ist der Klon, in dem sie arbeiten.

```
bin/ase plan --flow knowledge/o71/plan-a-flows/a2-rechnungen.flow.json \
  --envelope knowledge/o71/plan-a-flows/a2-rechnungen.envelope.json \
  --config knowledge/o71/plan-a-flows/config-rechnen.json \
  --workspace <klon von auction> --out <plan.json>
bin/ase run --plan <plan.json> --workspace <klon von auction> --config knowledge/o71/plan-a-flows/config-rechnen.json \
  --approve <hash aus ase plan> --record <aufzeichnung.jsonl> --no-ask
```

Endet ein Lauf an einer Frage (Exit 2), setzt derselbe Aufruf mit `--envelope <hülle> --answer "<antwort>"` ihn fort; kein Schritt davor läuft noch einmal. `a6-teil-h` und `a6-stufe-g` nehmen den Weg als Wert: `weg=claude`, `weg=gemini` oder `weg=lokal`.

## Grenzen

- **Ohne die Sandbox von ase bei Probe und Serie.** `ase` gibt Code aus dem Arbeitsverzeichnis kein Netz (`runner/src/main/scala/ase/runner/RunnerConfig.scala`, Prüfung „führt Workspace-Code aus und bekommt darum kein Netz“), und Hintergrundprozesse enden mit dem Schritt. Die Skripte von `a6-*` rufen Modelle auf und starten abgelöste Läufe. `config-netz.json` und `config-abo.json` schalten die Sandbox deshalb ab; der Explain sagt es in der ersten Zeile. Die anderen Flows laufen in der Sandbox. Netz für ein einzelnes benanntes Skript wäre eine Änderung an der Engine mit neuem `D#` und Messung; Aufwand nicht geprüft.
- **Der Lauf von ase wartet mit.** `a6-*` wartet in einer Schleife auf die abgelöste Serie (`warten.sh`). Stirbt der Prozess oder der Container, setzt ein neuer Start des Flows auf: Die Probe wird nicht wiederholt (Marke), nach der Serie fragt er noch einmal, und `lauf.py` setzt Teilergebnisse fort.
- **Die Hülle jedes Flows ist das ganze Arbeitsverzeichnis.** `ase` verlangt das, sobald ein Flow ein Skript ohne Pfadargument aufruft. Eng sind die Hüllen der Agentenschritte: je eine Datei oder ein Ordner.
- **Die Antwort auf eine Entscheidung schreibt ein Agentenschritt auf** (`a0-freigabe`), weil ein Flow keine Variablen hat. Er darf nur die eine Datei anlegen und berichtigen, ein Skript nimmt sie ab, und der Nutzer bestätigt sie danach mit einer eigenen Frage.

## Nicht als Flow

- **S1, Literatur:** gemacht. `a8-text` prüft am Anfang, ob die Arbeiten, die vor dem Text ganz zu lesen sind, gelesen sind und die Suche wiederholt ist.
- **S9, Vorabdruck:** macht der Nutzer.
- **Vorauswahl neuer Modelle** (Entscheidung E9): Die Modellliste ist da (Plan 3.16), und der Vorschlag ist, bei den acht zu bleiben. Entscheidet der Nutzer anders, kommt dafür ein Flow dazu.
- **Artikel B und C:** im Plan nur Skizzen.
