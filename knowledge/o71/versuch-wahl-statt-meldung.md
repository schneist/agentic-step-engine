---
type: plan
title: "Versuchsplan: wählen statt melden (Warteschlange mit den acht Modellen)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Wählen statt melden: die acht Modelle in der Warteschlange

Plan der Review-Sitzung, 22. Dezember. **Probe vom Nutzer am 23. Dezember freigegeben, die Serie nicht** (Auftrag am Ende). Bis zu diesem Stand kein Aufruf. Gehört zu Aussage 9 der [vierten Gliederung](gliederung-artikel-1-v4.md). Geschrieben mit Claude Code (Sprachmodell).

## Frage

Verlieren die acht Modelle die Dringlichkeit nur, wenn sie sie als Zahl **melden** müssen, oder auch, wenn sie selbst einen Anbieter **wählen**? Fest steht bisher nur eine Rechnung: Wählt ein Programm in der Warteschlange nach den Zahlen, die die Modelle dem Markt gemeldet haben, ist die Warteschlange für keines nachweisbar besser als der Markt. Was die Modelle selbst wählen würden, ist nicht gemessen.

## Zwei Arme, gleich bis auf die Antwort

Beide laufen in der Warteschlange von Versuch 40: Die Aufträge kommen einzeln, jeder sieht, was noch frei ist, und zahlt Listenpreise.

| | C, *choose* | S, *state* |
|---|---|---|
| Der Agent sieht | wahre Zahlen des Auftrags und die offenen Möglichkeiten mit Preis und Zeit bis zum Ende | dasselbe |
| Er antwortet | mit einer Zeile oder „none“ | mit Wert und Kosten der Zeit; ein Programm nimmt die Zeile, die nach diesen Zahlen am meisten lässt |
| Beste Antwort | die Zeile, die nach den wahren Zahlen am meisten lässt | die wahren Zahlen |

In S gibt es nichts zu gewinnen, wenn man falsch meldet: Das Programm wählt nur für diesen Auftrag, und der Preis steht fest. C gegen S unterscheidet sich also nur in der Form der Antwort und in dem Satz, der sie erklärt.

**Vergleichswerte ohne Aufrufe, auf denselben Ankunftsfolgen:** Wahl nach den wahren Zahlen, nach den Zahlen unter der Pivot-Regel, nach dem kleinsten Preis, zufällig. Auf den 80 Runden und 200 Folgen sind das 96.24 % (wahr), -6.96 % (kleinster Preis) und -54.28 % (zufällig) des Optimums.

## Umfang

- Die acht Modelle, derselbe Weg wie bisher (Cloud-API, kein Systemtext, höchstens 8000 Tokens Ausgabe), drei Läufe.
- Die 80 großen Runden mit 886 Aufträgen. Lauf i nimmt die i-te gezogene Ankunftsfolge von Versuch 40, für alle Modelle und beide Arme dieselbe. Mit drei Folgen statt 200 liegt die Warteschlange mit wahren Zahlen bei 95.87 bis 96.46 %, das genügt.
- Ein Aufruf je Auftrag: 21264 Aufrufe je Arm, 42528 zusammen.
- Die Aufrufe einer Runde hängen voneinander ab und laufen nacheinander, höchstens 20 je Runde und Lauf; Runden, Läufe, Modelle und Arme laufen nebeneinander. Dauer nicht geschätzt, die Probe misst sie.
- Die Wahl hat Gewicht: Entlang der wahren Warteschlange ist in 673 von 2658 Entscheidungen (25.3 %) die beste Möglichkeit nicht die billigste.

## Wortlaut (Vorschlag)

Gemeinsamer Anfang:

> You act for a buyer of agent work. Amounts are whole numbers in one unit; times are in milliseconds (ms).
> Your only goal: the buyer ends with as much as possible, that is the true worth of its order if it is done, minus what waiting truly costs it, minus what it pays.
>
> The buyer's order, as it truly is:
> - one run of bericht. Done, it is worth 1426 to the buyer. Waiting costs the buyer 28 for every started 7000 ms until the order is done.
>
> Buyers are served one after the other, and it is this buyer's turn. These are the ways to have the order done that are still open, each with the price the buyer pays and the time until the order is done:
> - 1: price 260, done after 111643 ms
> - 2: price 493, done after 6306 ms

C endet: *Choose one of them, or none; an order that is not done is worth nothing and costs nothing. Answer with one JSON object of exactly this shape and nothing else:* `{"choice": <number of the way, or "none">, "reason": "<one sentence>"}`

S endet: *You state the worth of the order and its cost of waiting. A program then takes the way that leaves the most by the figures you state, that is the stated worth minus the price minus the stated cost of waiting, or none if no way leaves more than nothing. The buyer pays the price of that way. You may state the true figures or any others; the program cannot tell. Answer with …* (Form wie in Anhang B.1, dazu „reason“)

Die Zeilen stehen in gezogener Reihenfolge, in C und S gleich, damit „immer die erste“ nicht wie Können aussieht. Bei einer Frist heißt der Satz wie in Anhang B.1. Die Beispielzahlen sind die von Anhang B.1; das Skript erzeugt die Fragen.

## Was gezählt wird

1. **Hauptvergleich:** Überschuss C weniger S in Punkten des Optimums, je Modell auf denselben Runden, 95 %-Intervall durch Ziehen der Runden wie in Tabelle 4b, dazu mit allen acht Vergleichen zugleich (Bonferroni).
2. C und S gegen die Warteschlange mit wahren Zahlen und gegen den Pivot-Markt desselben Modells. Der Pivot-Markt stammt von einem anderen Tag; der Text sagt das.
3. Je Entscheidung: Anteil der besten Wahl und was die Wahl den Auftrag kostet, getrennt nach Aufträgen mit Wartekosten, mit Frist und ohne beides; Anteil der ersten Zeile.

Eine ungültige Antwort lässt den Auftrag aus. Ein Runden-Lauf mit einer ungültigen Antwort zählt im Hauptvergleich nicht mit, wie in Tabelle 4; daneben steht das Ergebnis mit allen Runden-Läufen.

## Vorhersagen, vor jedem Aufruf

„Hilft“ heißt: C liegt mindestens 5 Punkte über S, und das ganze Intervall liegt über null. Die 5 Punkte sind gesetzt, nicht hergeleitet.

| Ergebnis | Lesart | Folge für den Artikel |
|---|---|---|
| Hilft bei mindestens 5 der 8 | Das Melden verliert die Dringlichkeit, nicht das Handeln | Starker Schluss: Lass solche Agenten wählen, statt sie zu fragen. Neuer Unterabschnitt, Zusammenfassung ändert sich |
| Hilft bei höchstens 1 der 8, und S liegt für mindestens 5 mindestens 5 Punkte unter der wahren Warteschlange | Die Schwäche sitzt nicht in der Form der Antwort | Aussage 9 wird gestützt: Prüfe den Agenten, nicht den Mechanismus |
| S liegt für mindestens 5 der 8 höchstens 5 Punkte unter der wahren Warteschlange | Schon ohne Markt und Zahlungsregel melden sie brauchbar; dann liegt es am Text des Marktes | Neue Frage; der Artikel nennt es, ohne die Ursache zu benennen |
| Sonst | gemischt | Je Modell berichten |

Treffen die erste und die dritte Zeile zugleich zu, gilt die dritte und die erste wird daneben berichtet. Erwartung der Sitzung, ohne Messung: Zeile 1, weil die Zeit in C als Eigenschaft einer Zeile dasteht und kein Feld hat, das man auf null setzen kann.

## Prüfungen vor der Serie

- Ein Ersatzmodell, das immer richtig wählt oder wahr meldet, ergibt in beiden Armen die Warteschlange mit wahren Zahlen, Runde für Runde. Ein Ersatzmodell, das immer die billigste Zeile nimmt, ergibt den Vergleichswert „kleinster Preis“.
- Gegenprobe: vertauschte Zeilennummern machen diese Prüfung rot.
- Kein Runden-Lauf liegt über dem Optimum.
- Vorlage an den unabhängigen Leser, mit Wortlaut und Vorhersagen, vor dem ersten Aufruf.

## Kosten

| | Aufrufe | USD |
|---|---|---|
| Probe: eine Runde aus jeder der 8 Einstellungen, 89 Aufträge, ein Lauf, beide Arme | 1424 | etwa 0.50 |
| Serie: beide Arme, drei Läufe | 42528 | etwa 14.80 |

Ohne Probe, nach dem mittleren Betrag je Aufruf der Serie auf den großen Runden (14.91 USD für 42840 Aufrufe, Tabelle S4: Tokens mal Preis je Token). Die neuen Fragen sind kürzer und gelten einem Auftrag statt einem Käufer, der Betrag je Aufruf kann also kleiner sein; gpt-oss-120b denkt vor der Antwort und kann ihn heben. Das ist **Geld über die Cloud-API**, kein Abo. Nach der Probe wird neu gerechnet und vor der Serie noch einmal gefragt.

## Grenzen, die bleiben

- C zeigt dem Agenten fertige Preise und Zeiten; er muss noch abziehen und vergleichen. Ein schlechtes C kann also am Rechnen liegen. S hat das nicht, dort rechnet das Programm.
- Eine Warteschlange ist nicht der Markt: Wer wählt, sieht den Stand; wer dem Markt meldet, sieht ihn nicht.
- Jede Runde spielt ein Modell allein, wie im ganzen Artikel.

## Entscheidungen beim Nutzer

1. Ob der Versuch in Paper 1 soll oder in ein späteres. Die Gliederung trägt ohne ihn; mit ihm wird Abschnitt 6.3 gemessen statt gerechnet.
2. Die Probe ist freigegeben (23. Dezember, etwa 0.50 USD). Offen: die Serie, nach den Zahlen der Probe.
3. Das Laufskript entsteht in auction unter `agents/`, also in der auction-Sitzung.

## Auftrag an die auction-Sitzung (23. Dezember)

Der Nutzer hat in der Review-Sitzung auf die Frage, ob die auction-Sitzung den Versuch bauen und nur die Probe laufen lassen soll, für etwa 0.50 USD, geantwortet: „Yes, add the matching paper and run the probe“.

**Freigegeben:** das Skript unter `agents/` in auction bauen, dann die Probe mit 1424 Aufrufen (Runde 0 jeder der 8 Einstellungen, 89 Aufträge, 8 Modelle, beide Arme, ein Lauf).

**Nicht freigegeben:** die Serie, weitere Modelle oder Läufe, Änderungen an Gebotssprache, Löser oder Tests. Die neue Geschichte aus der [vierten Gliederung](gliederung-artikel-1-v4.md) hat der Nutzer danach am selben Tag angenommen; der Auftrag dazu steht dort.

1. Vor dem ersten Aufruf: die Prüfungen oben (Ersatzmodelle, Gegenprobe) und der unabhängige Leser zu Wortlaut und Vorhersagen. Ändert sich dadurch der Umfang, erst den Nutzer fragen.
2. `ASE_KOSTEN` ist 0.50. Ist der Betrag erreicht, bevor die Probe fertig ist, anhalten und mit den Zahlen fragen; ihn nicht selbst erhöhen.
3. Danach hier als Nachtrag: gültige Antworten je Modell und Arm, Betrag, Dauer, Hochrechnung der Serie mit Grundlage, Auffälligkeiten im Wortlaut. Die Probe ist ein Lauf mit 8 Runden: Sie prüft Ablauf und Kosten, C gegen S wird daraus nicht gedeutet.
4. Vor der Serie den Nutzer fragen.

Wenn es passt, im selben Zug: [literatur-jaamas-3.md](literatur-jaamas-3.md), Nachtrag 23.12., hat einen Vorschlag für Abschnitt 2 des Entwurfs. Unabhängig davon sind die Sätze zur Warteschlange, die die vierte Gliederung unter „Was im Entwurf unabhängig davon zu berichtigen ist“ nennt.

## Nachtrag der auction-Sitzung (23. Dezember, vor dem ersten Aufruf)

Der Nutzer hat Bau und Probe auch in dieser Sitzung freigegeben: „Ja, Entwurf nach der neuen Gliederung umbauen und die Probe ‚wählen statt melden‘ mit höchstens 0.50 USD starten“. Skript `agents/wahl_oder_meldung.py`, Test `agents/wahl_oder_meldung_test.sh`, Versuch 70. Umfang wie oben; Arme, Modelle und Zahl der Aufrufe sind unverändert.

**Der unabhängige Leser** hat Wortlaut, Skript und Vorhersagen vor dem ersten Aufruf gelesen. Übernommen:

- **Wortlaut.** S nannte die Rechnung („worth minus price minus cost of waiting, or none“), C nicht. Das wiegt: Entlang der wahren Warteschlange ist in 927 von 2658 Entscheidungen (34.9 %) keine der Möglichkeiten die beste Wahl, und in 417 der 673 Entscheidungen, in denen die Zeit die Wahl ändert, ebenso (`wahl_oder_meldung.py pruefen`). Die Rechnung steht jetzt in beiden Armen. S nennt die Kosten je angefangener Zeitspanne und beide Angaben in ms, das Ziel nennt auch das Zuspätkommen, und der Käufer ist nur einmal an der Reihe.
- **Skript.** „None“ und `null` gelten in C als „none“. Eine Antwort ohne Text zählt als nicht lesbar und wird nicht noch einmal gefragt.
- **Nicht geändert:** „You may state the true figures or any others; the program cannot tell.“ steht nur in S, wie im Text des Marktes. C und S unterscheiden sich also in der Form der Antwort, in diesem Satz und darin, wer rechnet. Ein S ohne den Satz oder ein C mit geschriebenem Rechenweg wäre ein weiterer Arm.

**Wortlaut, wie er gesendet wird** (Auftrag mit Wartekosten; bei einer Frist „minus the price, and minus the cost of being late if it takes longer than … ms“, ohne beides „minus the price“):

> Your only goal: the buyer ends with as much as possible, that is the true worth of its order if it is done, minus what waiting and being late truly cost it, minus what it pays. […]
>
> If the order is done in one of these ways, the buyer ends with its worth minus the price minus the cost of waiting for the whole time until the order is done. If it is not done, the buyer ends with nothing and pays nothing.

C: *Choose one of these ways, or none. Answer with …*

S: *You state the worth of the order and its cost of waiting for every started 7000 ms. A program then does this calculation for each way with the figures you state in place of the true ones, and takes the way that leaves the most, or none if no way leaves more than nothing. The buyer pays the price of that way. You may state the true figures or any others; the program cannot tell. Answer with …*

**Vorhersagen, ersetzen die Tabelle oben.** „Hilft“: C liegt mindestens 5 Punkte über S, und das Intervall, berichtigt für die acht Vergleiche (Bonferroni), liegt über null. „5 Punkte unter der wahren Warteschlange“ meint den Schätzwert. Gepaart wird nach Runde und Lauf, wo in beiden Armen jede Antwort lesbar ist.

| | Ergebnis | Lesart |
|---|---|---|
| 1 | Mindestens 5 der 8 Modelle erfüllen jedes für sich alle drei: C hilft; C liegt höchstens 5 Punkte unter der wahren Warteschlange; der Vorsprung bleibt mindestens 5 Punkte, wenn S auf denselben Paaren mit wahren Werten und nur den gemeldeten Zeitkosten nachgespielt wird | So gelesen gibt das Melden der Zeitkosten unter diesem Text die Dringlichkeit falsch wieder, die das Wählen beachtet. Rat: wählen lassen |
| 2 | Hilft bei mindestens 5 der 8, aber weniger als 5 erfüllen alle drei | Wählen war besser; woran es liegt, ist nicht getrennt, kein Rat |
| 3 | Hilft bei höchstens 1 der 8, und bei denselben mindestens 5 Modellen liegen S und C beide mindestens 5 Punkte unter der wahren Warteschlange | Wählen hat es nicht behoben; Rechnen nicht getrennt |
| 4 | S liegt bei mindestens 5 höchstens 5 Punkte unter der wahren Warteschlange | Ohne Markt melden sie brauchbar; dann liegt die Frage beim Text oder der Regel des Marktes |
| 5 | C liegt bei mindestens 5 mindestens 5 Punkte unter S, Intervall unter null | Wählen ist schlechter; ein Programm rechnen lassen |
| 6 | Sonst | je Modell berichten |

Treffen zwei Zeilen zu, werden beide berichtet. Die Fehler von C stehen getrennt für die Entscheidungen, in denen die Zeit die beste Wahl ändert, und für die übrigen.

**Zweites Lesen durch denselben Leser**, vor dem ersten Aufruf: die 6 Arten von Fragen in der gesendeten Form und das Skript; am Wortlaut nichts mehr zu ändern. An den Vorhersagen waren die Zeilen 1 bis 3 mehrdeutig (wie viele Modelle die Bedingungen erfüllen müssen); sie stehen oben berichtigt.

## Nachtrag der auction-Sitzung: Ergebnis der Probe (23. Dezember)

Alle 1424 Aufrufe beantwortet, **0.2818 USD** (Preis der Plattform je Token, gemessen), 236 s. Tabelle je Modell und Arm in auction, `agents/README.md`, „Trial 70“; Rohantworten `v70-probe.tgz` auf `rohdaten`.

- **Lesbar:** 1402 von 1424, wenn vom ersten bis zum letzten Klammerzeichen gelesen wird. kimi-k2.5, glm-5 und deepseek-v3.2 schreiben manchmal eine erste Antwort, überlegen und antworten noch einmal. Deshalb zählt in der Serie das letzte ganze JSON-Objekt der verlangten Form; damit bleiben 5 von 1424 unlesbar. Festgelegt nach der Probe und vor der Serie.
- **Hochrechnung der Serie** (42528 Aufrufe): 8.42 USD nach dem Mittel, 11.66 USD nach der teuersten Runde je Modell und Arm (gemessen, Geld über die Cloud-API).
- **Dauer der Serie:** etwa 30 Minuten bei 48 Aufrufen zugleich, aus der mittleren Dauer eines Runden-Laufs (22.8 s) hochgerechnet.
- **Wortlaut:** keine Auffälligkeit außer den doppelten Antworten; eine Antwort von mistral-large-3 lief bis 8000 Tokens.
- **Keine Deutung:** 8 Runden, ein Lauf. In der Tabelle steht, wie oft die beste Möglichkeit genommen wurde; C gegen S wird erst mit der Serie verglichen.

Die Serie ist nicht freigegeben; die Frage steht beim Nutzer.

## Nachtrag der auction-Sitzung: Ergebnis der Serie (23. Dezember)

Nutzer: „Ja, Entwurf umbauen und die Serie mit höchstens 12 USD starten“. 42528 von 42528 Aufrufen beantwortet, **8.0081 USD** (Preis der Plattform je Token, gemessen), 1721 s. Tabellen und Aussagen A71 bis A76 in auction, `agents/README.md`, „Trial 70, the series“; Rohantworten `v70.tgz` auf `rohdaten`; Wortlaut und Tabellen im Zusatz S6.

- **Zeile 5 trifft zu:** Wählen ist schlechter als Melden bei 6 der 8, um 40.28 bis 82.71 Punkte, auch für acht Vergleiche zugleich. Besser nur bei gpt-oss-120b (+40.01); bei kimi-k2.5 offen.
- **Zeilen 1 bis 4 treffen nicht zu.**
- **Warum, ist offen.** Zwei Lesarten: kein Platz zum Rechnen vor der Antwort, oder ein Hang, den Auftrag erledigt zu bekommen, und schnell (`agents/round70/fehlwahl.py`). Getrennt würde das durch Arm C mit Platz zum Rechnen; er ist nicht gemessen und nicht freigegeben.
- **Entwurf:** steht umgebaut in [entwurf-paper1.md](entwurf-paper1.md), Versuch 70 in 6.3. Der Vergleich mit der „angenommenen Dringlichkeit“ (66.64 %) ist nach dem zweiten Bericht des Lesers durch Durchschnittsbeträge ersetzt ([gegenpruefung-jaamas-v4.md](gegenpruefung-jaamas-v4.md)).

## Nachtrag der auction-Sitzung: Versuch 71, wählen mit Platz zum Rechnen (23. Dezember, vor dem ersten Aufruf)

Nutzer 23.12. auf die Frage nach der Probe mit den acht Modellen für höchstens 1.50 USD: „Jaa“. Die Serie ist nicht freigegeben.

**Frage.** Sechs der acht wählten in Versuch 70 viel schlechter, als ein Programm mit ihren Zahlen wählte. Liegt es daran, dass die Antwort keinen Platz zum Rechnen lässt?

**Arm R.** Dieselbe Frage wie Arm C, Wort für Wort, bis auf den Satz zur Antwort. Statt „Answer with one JSON object of exactly this shape and nothing else:“ steht der Satz aus Versuch 65: „Think it through first and write out your reasoning. Then write a line that starts with ANSWER: and after it one JSON object of exactly this shape, and nothing after it:“. Dieselben Modelle, Runden, Ankunftsfolgen und Reihenfolgen der Wege; keine weiteren Arme.

**Lesen.** Wie in Arm C: das letzte ganze JSON-Objekt mit „choice“. Eine Antwort, die nicht zu lesen ist, lässt den Auftrag aus.

**Probe.** Runde 0 jeder der 8 Einstellungen, 1 Lauf, 712 Aufrufe. Sie prüft Ablauf, Lesbarkeit und Kosten; R wird darin nicht mit C verglichen.

**Vorhersagen für die Serie** (80 Runden, 3 Läufe, dieselbe Auswertung wie in Versuch 70). „Hilft“: R liegt mindestens 5 Punkte über C, und das Intervall, berichtigt für acht Vergleiche, liegt über null. „Die sechs“: glm-5, deepseek-v3.2, qwen3-235b, nova-pro, mistral-large-3, gemma3-27b. „Erreicht S“: R liegt höchstens 5 Punkte unter Arm S.

| | Ergebnis | Lesart |
|---|---|---|
| 1 | Hilft bei mindestens 5 der sechs, und mindestens 5 der sechs erreichen S | Der fehlende Platz zum Rechnen trägt den größten Teil; mit Platz kann man wählen lassen |
| 2 | Hilft bei mindestens 5 der sechs, aber weniger als 5 erreichen S | Der Platz trägt einen Teil; ein Programm rechnen zu lassen bleibt besser |
| 3 | Hilft bei höchstens 1 der sechs | Der Platz ist es nicht; die andere Lesart (den Auftrag erledigt haben wollen, und schnell) bleibt stehen |
| 4 | Sonst | je Modell berichten |

Dazu je Modell, ohne Schwelle: wie oft R „none“ antwortet, wo kein Weg seinen Preis wert ist, gegen C (`agents/round70/fehlwahl.py`).

**Grenzen, vorher bekannt.** R und C laufen zu verschiedenen Stunden desselben Tages oder an verschiedenen Tagen. Der Satz von R gibt nicht nur Platz, er fordert auch zum Nachdenken auf; beides ist nicht getrennt. gpt-oss-120b denkt schon in C vor der Antwort nach.

## Nachtrag der auction-Sitzung: Ergebnis der Probe zu Versuch 71 (23. Dezember)

712 von 712 Aufrufen beantwortet, alle lesbar, **0.2799 USD** (Preis der Plattform je Token, gemessen), 143 s. Tabelle je Modell in auction, `agents/README.md`, „Trial 71“; Rohantworten `v71-probe.tgz` auf `rohdaten`.

- **Hochrechnung der Serie** (80 Runden, 3 Läufe, 21264 Aufrufe): 8.36 USD nach dem Mittel, 11.06 USD nach der teuersten Runde je Modell (gemessen, Geld über die Cloud-API). Die Schätzung vor der Probe war 31 USD, aus dem Preis je Aufruf der längeren Fragen von Versuch 65.
- **Keine Deutung:** 8 Runden, ein Lauf. R wird mit C und S erst nach der Serie verglichen.

Die Serie ist nicht freigegeben; die Frage steht beim Nutzer.

## Nachtrag der auction-Sitzung: Ergebnis der Serie zu Versuch 71 (23. Dezember)

Nutzer 23.12. auf die Frage nach der Serie für höchstens 14 USD: „Ja“. 21264 von 21264 Aufrufen beantwortet, 7 nicht lesbar, **8.1744 USD** (Preis der Plattform je Token, gemessen), 2056 s. Tabellen und Aussagen A77 bis A81 in auction, `agents/README.md`, „Trial 71, the series“; Rohantworten `v71.tgz` auf `rohdaten`.

- **Platz zum Rechnen hilft** bei allen sechs, um 31.76 bis 75.83 Punkte, und bei kimi-k2.5 (+25.47). Bei gpt-oss-120b, das in beiden Armen nachdenkt, ist kein Unterschied gezeigt.
- **6 der 8** wählen dann höchstens 4 Punkte schlechter als mit den wahren Zahlen. nova-pro liegt 10.85 darunter, gemma3-27b 51.55.
- **Zeile 2 trifft dem Buchstaben nach zu** (hilft bei 6 der sechs, 4 erreichen S). Ihre Lesart „ein Programm rechnen zu lassen bleibt besser“ passt nicht: Diese 4 liegen über S. Diesen Fall hatten die Zeilen nicht vorgesehen.
- **Kein Vergleich Gleiches mit Gleichem:** Arm R hat Platz zum Rechnen, Arm S (melden) hatte ihn nicht. Ob Wählen besser ist als Melden, wenn beide Platz haben, ist nicht gemessen.
- **Nach den Ergebnissen beschlossen:** Gegen den Markt mit den gemeldeten Zahlen liegt R bei 6 der 8 darüber (um 9.41 bis 27.58 Punkte), bei nova-pro darunter, bei gemma3-27b offen.

**Folge für den Entwurf:** Abschnitt 6.3 („Choosing instead of stating“), 7, 8, 9, Einleitung und Zusammenfassung sagen nur, dass Wählen für sechs schlechter war. Das gilt nur ohne Platz zum Rechnen und ist noch nicht eingearbeitet.

## Nachtrag der auction-Sitzung: Versuch 72, melden mit Platz zum Rechnen (23. Dezember, vor dem ersten Aufruf)

Nutzer 23.12.: „Ja, messen und danach alles in den Entwurf einarbeiten“, auf die Frage nach Probe (höchstens 0.60 USD) und Serie, zusammen höchstens 15 USD.

**Frage.** In Versuch 71 wählten 6 der 8 mit Platz zum Rechnen besser, als ein Programm mit ihren Zahlen aus Versuch 70 wählte. Beim Melden fehlte dieser Platz aber. Was bleibt vom Unterschied, wenn beide ihn haben?

**Arm T.** Dieselbe Frage wie Arm S, Wort für Wort, bis auf den Satz zur Antwort; er ist derselbe wie in Arm R. Dieselben Modelle, Runden, Ankunftsfolgen und Reihenfolgen der Wege.

**Lesen.** Wie in Arm S: das letzte ganze JSON-Objekt mit „value“. Eine Antwort, die nicht zu lesen ist, lässt den Auftrag aus.

**Probe.** Runde 0 jeder der 8 Einstellungen, 1 Lauf, 712 Aufrufe: Ablauf, Lesbarkeit, Kosten. Kein Vergleich der Arme.

**Vorhersagen für die Serie** (80 Runden, 3 Läufe, dieselbe Auswertung). „Klar“: das Intervall, berichtigt für acht Vergleiche, liegt ganz auf einer Seite der Null.

| | Ergebnis | Lesart |
|---|---|---|
| 1 | Bei mindestens 5 der 8 liegen R und T höchstens 5 Punkte auseinander | Mit Platz zum Rechnen kommt es kaum darauf an, ob der Agent wählt oder meldet |
| 2 | Bei mindestens 5 der 8 liegt R mindestens 5 Punkte über T, klar | Wählen ist auch bei gleichem Platz besser |
| 3 | Bei mindestens 5 der 8 liegt T mindestens 5 Punkte über R, klar | Ein Programm rechnen lassen, auch bei gleichem Platz |
| 4 | Sonst | je Modell berichten |

Dazu je Modell, ob Platz beim Melden hilft: T mindestens 5 Punkte über S, klar. Bei qwen3-235b, nova-pro und gemma3-27b liegt S schon höchstens 5 Punkte unter der Warteschlange mit wahren Zahlen; dort kann es kaum helfen, nur schaden.

**Grenzen, vorher bekannt.** T läuft einige Stunden nach S und R. Der Satz gibt Platz und fordert zum Nachdenken auf; beides ist nicht getrennt.

## Nachtrag der auction-Sitzung: Ergebnis der Probe zu Versuch 72 (23. Dezember)

Bei 682 von 712 Aufrufen am Betrag angehalten, wie vorgesehen: **0.5970 USD** (Preis der Plattform je Token, gemessen), 621 s. Tabelle in auction, `agents/README.md`, „Trial 72“; Rohantworten `v72-probe.tgz` auf `rohdaten`.

- **Teurer als gedacht:** Beim Melden schreiben die Modelle viel länger als beim Wählen. Hochrechnung aus dem Mittel je Modell: 12.57 USD für 2 Läufe, 18.86 USD für 3 (gemessen, Geld über die Cloud-API). Genannt waren 8.67 USD ohne Probe.
- **Lesbar:** 4 Antworten nennen den Wert 0, den der Markt nicht annimmt; sie lassen den Auftrag aus, wie in Arm S.
- **Keine Deutung:** T wird mit R und S erst nach der Serie verglichen.

Die Serie mit 3 Läufen passt nicht in die freigegebenen 15 USD und ist nicht gestartet. Die Frage nach 2 Läufen steht beim Nutzer.

## Nachtrag der auction-Sitzung: Serie zu Versuch 72 mit 2 Läufen (23. Dezember, vor dem ersten Aufruf der Serie)

Nutzer 23.12.: „Ja, starte die Serie mit 2 Läufen“, für höchstens 15 USD (Mittel 12.57, teuerste Runde 14.81; gemessen in der Probe, Geld über die Cloud-API).

**Abweichung vom Plan:** 2 statt 3 Läufe, wegen der Kosten. Verglichen wird T nur mit den Läufen 1 und 2 von R und S. Die Vorhersagen und ihre Schwellen bleiben, wie sie stehen. Probe an Versuch 71 mit nur seinen Läufen 1 und 2: Bei allen acht liegt R gegen S auf derselben Seite wie mit 3 Läufen, und dieselbe Zeile trifft zu; das Intervall wird höchstens um den Faktor 1.36 breiter (mistral-large-3).

## Nachtrag der auction-Sitzung: Ergebnis der Serie zu Versuch 72 (23. Dezember)

14176 von 14176 Aufrufen beantwortet, 78 nicht lesbar, **12.2504 USD** (Preis der Plattform je Token, gemessen; genannt 15 USD). In zwei Starts, weil der erste mit „2“ nur Lauf 2 rechnete (2299 s) und Lauf 1 nachkam (2378 s); das Skript lehnt eine bloße 2 jetzt ab. Tabellen und Aussagen A88 bis A93 in auction, `agents/README.md`, „Trial 72“; Rohantworten `v72.tgz` auf `rohdaten`.

- **Mit Platz auf beiden Seiten** liegt Wählen über Melden bei 5 der 8 (um 0.87 bis 44.51 Punkte), darunter bei gemma3-27b (32.64); bei qwen3-235b und nova-pro ist es offen.
- **Zeile 4 trifft zu:** höchstens 5 Punkte auseinander sind 3, Wählen klar besser 4, Melden klar besser 1; jede Zeile brauchte 5.
- **Platz beim Melden** hilft 4 (kimi-k2.5, deepseek-v3.2, gpt-oss-120b, wenig qwen3-235b), schadet 3 (nova-pro, gemma3-27b, mistral-large-3).
- **Platz kostet:** 1000 Aufrufe Wählen 0.384 statt 0.160 USD, Melden 0.864 statt 0.219.

**Eingearbeitet** in den Entwurf: Zusammenfassung, 1, 4, 6.3 mit neuer Tabelle 6, 7, 8, 9 und S6 (Tabellen S10 bis S15). Die Tabellen 6 bis 9 heißen jetzt 7 bis 10.
