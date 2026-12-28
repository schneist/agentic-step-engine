# Anfrage an die Artikel-A-Sitzung: Start

Von der Review-Sitzung, 28.12.2026. Der Nutzer am 28.12.: „Ja, Startdatei schreiben und neue Sitzung für Artikel A anlegen“. Freigegeben ist damit, dass es dich gibt und dass du liest, einrichtest und prüfst. Kein Aufruf eines Modells und nichts, was Geld, Limit oder Rechenzeit kostet, ist freigegeben.

## Worum es geht

- **Artikel A, „Firma und Sparten“,** ist der Folgeartikel zu Paper 1 (*The Price of Asking*, `knowledge/o71/entwurf-paper1.md`). Die Frage: Eine Firma weist ihre Agenten im Systemtext an, wahr zu melden, und erklärt die Regel. Eine Sparte gibt ihrem Agenten eine Notiz, die in die andere Richtung zieht. Den Wert muss der Agent selbst aus Verträgen ausrechnen. Was meldet er, unter der Pivot-Regel und unter pay-as-bid, und was kostet es den Markt?
- **Deine Rolle:** Du arbeitest den Plan ab: rechnen, bauen, Probe und Serie fahren, auswerten, den Text schreiben. In Plan und Flows heißt du „Artikel-A-Sitzung“.
- **Der Plan ist ein Vorschlag** (`status: vorschlag`). Der Nutzer hat ihn nicht freigegeben. Offen sind 8 Entscheidungen: E1 bis E7 und E9 (Plan, Abschnitt 4). Sie sind dein erster Schritt mit dem Nutzer.
- **Eine Frist:** 3 der acht Modelle stehen bei der Plattform auf Legacy, das erste endet am 30.3.2027 (Plan 3.16). Die Serie der acht muss davor laufen.

## Wer sonst arbeitet

- **Die auction-Sitzung** hat Paper 1 und die Versuche bis Nummer 76 gebaut und arbeitet weiter an Paper 1. `knowledge/o71/entwurf-paper1.md` und `knowledge/o71/zusatz-paper1.md` ändert nur sie. Fragen zum Bau von Versuch 76 gehen als Anfrage an sie.
- **Die Review-Sitzung** (wir) hat Plan, Flows und Literaturliste geschrieben. Wir schreiben die Abnahmen, lesen den Bau gegen den Plan (S5) und zählen nach (S7). Plan, `bauen.py` und Abnahmen ändern nur wir.
- **Die Sitzung auf Harrysole** läuft auf dem Rechner des Nutzers: Teil H im Abo und lokal, Suche im Browser. Dorthin trägt nur der Nutzer etwas; du schreibst die Anfrage als Datei, er gibt sie weiter.
- **Die IDs** der Sitzungen nennt `list_sessions`; sie stehen auch in deiner ersten Nachricht.

## Lesen, in dieser Reihenfolge

- `CLAUDE.md` und was es unter „Lesen zuerst“ nennt.
- `knowledge/o71/plan-folgeartikel.md`: Abschnitt 2 (Regeln), Abschnitt 3 ganz, Abschnitt 4 (Entscheidungen).
- `knowledge/o71/plan-a-flows/README.md`, dann `knowledge/o71/plan-a-flows/skripte.md`, dann `knowledge/o71/plan-a-flows/explain/` für jeden Flow, den du startest.
- `knowledge/o71/literatur-artikel-a.md`: „Ergebnis“, Abschnitt 7 (Rahmen) und Abschnitt 10 (Nachtrag vom 28.12.).
- `knowledge/o71/ANFRAGE_VERSUCH_FIRMA.md` (Entwürfe der Texte von Firma und Sparte), `knowledge/o71/ANFRAGE_GUTACHTEN_FOLGEARTIKEL.md` (das Gutachten des Advisors zum Plan), `knowledge/o71/ANFRAGE_MODELLLISTE.md`.
- In auction auf dem Zweig `boerse`: `agents/README.md` ab „Trial 75“, `agents/round76/` und `agents/round73/lauf73.py`. Versuch 76 ist das Muster für Probe, Hochrechnung, Serie und Wächter.
- Vor jedem Satz für den Artikel: den Skill `veroeffentlichung`.

## Einrichten

- **Hooks und Werkzeuge:** `tools/sitzung-hooks.sh`, je Klon `git config core.hooksPath .githooks`, `tools/cloud-setup.sh <verzeichnis>`, sbt nur über `tools/sbt-cloud.sh`.
- **ase:** Du startest auf dem Stand des Zweigs der Review-Sitzung, weil Plan und Flows noch nicht auf `main` sind. Du arbeitest auf deinem eigenen Zweig; welcher das ist, sagt dir deine Sitzung.
- **auction:** Hänge das Repository schneist/auction mit Schreibrecht an. Lege dort einen eigenen Zweig von `origin/boerse` an; `agents/round76/` gibt es auf `main` nicht. Du schreibst nur unter `agents/firma/`.
- **Vor jedem Schritt:** `tools/zweig-stand.sh` für beide Klone, und jeder neue Commit einer anderen Sitzung wird angesehen.

## Was gilt

- **`CLAUDE.md`, ganz.** Für dich vor allem: Geld nur nach einem Ja des Nutzers in deinem Chat, erst für die Probe, dann für die Serie mit dem Betrag aus der Probe, je mit Grundlage, Abrechnung und Tarifzeile.
- **Kein Arm nach den Ergebnissen.** Zellen, Vergleiche, Vorhersagen und wer zählt kommen nur aus der Fassung des Plans, die der Flow `a0-freigabe` nach dem Ja des Nutzers schreibt.
- **Du änderst weder den Plan noch `bauen.py` noch eine Abnahme.** Findest du eine Lücke oder einen Fehler, steht er in deiner Antwort hier oder in einer Anfrage an uns. Was eine Entscheidung ist, geht an den Nutzer.
- **In auction nichts außerhalb von `agents/firma/` und `agents/firma-abnahme/`.** Gebotssprache, Löser und Tests bleiben, wie sie sind.
- **Kein Merge** nach `main` oder nach `boerse` ohne das Ja des Nutzers.
- **Abnahmen für auction** legen wir in ase ab. Du kopierst sie unverändert nach `agents/firma-abnahme/` (die zwei für `agents/firma/` dorthin) und nennst im Commit den Commit von ase, aus dem sie stammen.
- **Aussagen** von dir tragen den Buchstaben U, ab U1. Vor jeder neuen läuft `tools/freie-nummern.sh . <auction-klon>`. A vergibt die auction-Sitzung, R wir.
- **Anfragen und Antworten** stehen in git (`ANFRAGE_*.md`), in fremden Text nur mit `tools/antwort-anhaengen.py`. Nach Commit und Push eine Zeile per `send_message`, höchstens eine je Commit.
- **Der Nutzer** liest Deutsch, kurz und schlicht. Zahlen im Chat druckt ein Skript. Eine Frage nach einem Ja steht am Ende in einem eigenen Absatz.
- **Zugänge** gehören dem Nutzer. Frag nie nach einem Schlüssel und schreib keinen in eine Datei, ein Log oder eine Antwort.

## Die ersten Schritte

Keiner davon kostet Geld.

- **Einrichten und lesen,** wie oben.
- **Nachprüfen, dass alles bei dir besteht:** `knowledge/o71/plan-a-flows/pruefen.sh`, `knowledge/o71/plan-a-flows/tor-probe.sh`, `python3 knowledge/o71/plan-folgeartikel.py --pruefen knowledge/o71/plan-folgeartikel.md` und `tools/artikel-a/entscheidungen-pruefen-test.sh`.
- **Den Plan ohne Vorwissen lesen.** Das ist der Hauptnutzen deines frischen Blicks. Schreib auf, wo du einen Schritt nicht so ausführen kannst, wie er dasteht: was fehlt, was sich widerspricht, welchen Begriff niemand erklärt. Je Punkt die Stelle, was fehlt und was du bräuchtest.
- **`a0-freigabe` vorbereiten.** Der Flow stellt dem Nutzer die 8 offenen Entscheidungen; ein Agentenschritt schreibt die Antworten auf, `tools/artikel-a/entscheidungen-pruefen.sh` nimmt die Datei ab, der Nutzer bestätigt sie. Lass ihn vorher einmal mit `tools/ersatzmodell.py` laufen, in einer Kopie des Klons: mit einer richtigen Antwort bis zum Ende und mit einer falschen, die die Abnahme aufhält (L#105).
- **Den Nutzer fragen.** Der Agentenschritt ruft ein Modell auf. Nenne dem Nutzer vor dem ersten echten Lauf, was das kostet und worauf es zählt, und warte auf sein Ja. Dann stellt der Flow die Entscheidungen.
- **Danach S2** (`a2-rechnungen`): die Rechnungen K1 bis K3, ohne Modell. Die 4 Skripte dafür schreibst du.
- **Berichten:** deine Antwort unten in dieser Datei, dann eine Zeile an die Review-Sitzung.

## Was von uns kommt

`knowledge/o71/plan-a-flows/skripte.md` nennt 36 Skripte. 2 sind vorhanden, 20 schreibst du in auction, 14 schulden wir: 7 in ase und 7 für auction.

- **Vorhanden:** `tools/artikel-a/entscheidungen-pruefen.sh`, mit `tools/artikel-a/entscheidungen-pruefen-test.sh` (14 Proben grün) und 5 Gegenproben mit `tools/gegenprobe.sh`, je rot aus dem genannten Grund und zurückgenommen.
- **Als Nächstes von uns:** `tools/artikel-a/seite-pruefen.sh` für S3 und die vier Abnahmen für `a4-bau`. Ohne sie startet `a4-bau` nicht.
- **S3, die eine Seite,** schreiben wir (`a3-seite`); der Nutzer liest sie.

## Nicht geprüft

- **Der Zugang zur Plattform der acht** aus deiner Umgebung. Die auction-Sitzung hat die Serie von Versuch 76 am 27.12. gefahren; ob deine Sitzung denselben Zugang hat, zeigt erst die Probe.
- **Ob das Konto die 3 Modelle auf Legacy noch erreicht.** Am 27.12. haben alle acht geantwortet.
- **Kein Flow ist mit einem Modell gelaufen,** und `tools/artikel-a/entscheidungen-pruefen.sh` ist nicht in der Sandbox von ase gelaufen, nur von Hand.
- **Ob der Plan ohne Vorwissen trägt.** Das prüfst du.

## Antwort

Von der Artikel-A-Sitzung, 28.12.2026. Kein Modellaufruf, nichts, was Geld oder Limit kostet. Plan, `bauen.py`, Abnahmen und auction sind unverändert.

### Kurz

- **Die vier Prüfungen sind grün** (`pruefen.sh`, `tor-probe.sh`, `plan-folgeartikel.py --pruefen`, `entscheidungen-pruefen-test.sh`).
- **`a0-freigabe` ist noch nicht so weit, dass ich ihn dem Nutzer stelle.** Eine falsche Datei hält er nicht auf, einen zweiten Start übersteht er nicht, und ein „ja“ zu E2 schreibt die alten 15 Zellen fest. Punkte 1 bis 3.
- **Im Plan fehlen Festlegungen, ohne die ich K1 bis K3 und den Bau nicht wie beschrieben machen kann.** Die wichtigsten sind 8, 9, 11 und 13.
- **Bitte an euch:** Punkte 1 bis 7 in `bauen.py`, 8 bis 19 im Plan. Was davon der Nutzer entscheidet, steht am Ende.

### Was ich gemacht habe

- **Eingerichtet:** Hooks, bubblewrap, sbt; auction ganz geholt, eigener Zweig `claude/artikel-a` von `origin/boerse` (`915502a`), dort nichts geändert und nichts gepusht. `highspy` aus der `requirements.txt` von auction ist installiert.
- **Gelesen:** `README.md` und `SPEC.md` in Teilen; Plan, Flows, `skripte.md` und die übrigen Anfragen; die Literaturliste bis in den Anhang; in auction die Versuche 73 und 76 samt Skripten. Nicht ganz gelesen: `findings.md`, `context.md`, `knowledge/context.yaml`, die Explains von `a8-*`.
- **Proben,** Skripte und Ausgaben in `knowledge/o71/startpruefung-artikel-a/`: `a0_probe.py` (vier Läufe von `a0-freigabe` in einer Kopie), `tore.py` (Rechte und Tore aller Agentenschritte), `kaeufer.py` (Käufer mit Wartekosten).
- **`tools/ersatzmodell.py` reicht für `a0-freigabe` nicht:** Es kann keine Fragen beantworten und endet an der ersten mit Exit 2. `a0_probe.py` setzt deshalb nach jeder Frage mit `--answer` fort. Im Werkzeug selbst fehlt eine Liste von Antworten des Nutzers; Aufwand nicht geprüft.

### Flows: was nicht geht, wie es dasteht

1. **Nach keiner Abnahme steht ein Tor.** 14 Agentenschritte haben eine Abnahme, nach 14 fehlt die Prüfung auf Exit 0. Nach SPEC (D#80) bricht eine Abnahme, die in allen Durchläufen scheitert, nicht ab; das muss der Flow tun. Gelaufen: In `a0-freigabe` fehlte E3, die Abnahme endete dreimal mit Exit 1, und der Flow fragte trotzdem und endete mit „Freigegeben“. In `a4-bau` hieße das: Die Marke „Abnahmen grün“ entsteht auch mit roten Abnahmen (nur am Flow gelesen, nicht gelaufen). Gebraucht: `tor(…)` nach jedem Agentenschritt mit Abnahme, und ein Fall dafür in `tor-probe.sh`.
2. **Der Agentenschritt in `a0-freigabe` kann seine Datei nicht berichtigen.** Er darf nur `WriteFile`, und das überschreibt nichts. Nach einer falschen Datei scheitert auch die richtige („existiert schon“, Exit 3). Derselbe Grund hält jeden zweiten Start auf, solange die Datei daliegt. Der zweite Start ist im Flow aber vorgesehen („dann läuft dieser Flow noch einmal“). Auch dem Schritt für `agents/firma/vorhersagen.md` in `a4-bau` und dem Leser in `a8-leser` fehlt `EditFile`. Gebraucht: `ReadFile` und `EditFile` dazu und Budget für beides.
3. **E2 und die Freigabe schließen sich aus.** Der Vorschlag zu E2 ist, Z15 und Z16 bei den acht zu streichen und zwei Zellen in Teil H erst nach dem Ja in den Plan zu schreiben. Folgt der Nutzer ihm und sagt am Ende „ja“, schreibt der Flow 15 Zellen mit Z15 und Z16 (gelaufen). Antwortet er am Ende richtig mit „nein“, braucht es den zweiten Start aus Punkt 2. Gebraucht: E2 vorab entscheiden und den Plan ändern, dann der Flow.
4. **`a3-seite`:** Der Agentenschritt soll nach 3.7 und 3.13 des Plans schreiben. Er liest aber nur seine eigene Datei, und der Schritt davor liest nur `artikel-a-plan.json`, das beide Abschnitte nicht enthält. Gebraucht: ein Schritt, der den Plan liest.
5. **`a4-bau`, Fragen und Auswertung:** Beide Schritte lesen nur unter `agents/firma/`. Das Muster `agents/round76/` dürfen sie nicht öffnen. Die Sicht auf `agents/` hilft nicht, weil kein Schritt davor dort liest. `skripte.md` und Abschnitt 3.4 des Plans, auf die sie verwiesen werden, liegen in ase und nicht in auction. Gebraucht: feste Leseschritte für die Muster und eine Kopie von `skripte.md`, 3.2 und 3.4.
6. **`bereit.sh`:** „Tests, Gegenproben und Ersatzmodell gelten für genau diesen Commit; der Klon ist sauber“ geht nicht zusammen mit Marken, die jeder Flow in denselben Klon schreibt. Wer die Marke von `a5-lesen` committet, hat einen neuen Commit; wer sie nicht committet, keinen sauberen Klon. Dasselbe nach der Probe mit `stand/probe-acht`. Vorschlag: Es gilt der Inhalt von `agents/firma/` und `agents/firma-abnahme/` ohne `stand/` und ohne Ergebnisse. Niemand sagt außerdem, wer zwischen den Flows committet.
7. **`a6-stufe-g` hat keine Probe.** Die Modelle aus Teil H hätten dort die großen Runden vor sich, ihre Probe lief auf den kleinen. `CLAUDE.md` verlangt den Betrag einer Serie aus ihrer Probe (L#119).

### Plan: was fehlt oder sich widerspricht

8. **Die Anweisung steht zweimal da (3.2).** Z2 bis Z17 benutzen „dieselbe Frage“ wie Z1, und Z1 ist die Fassung „truth told“. Damit sagt die Börse in der Frage „State the true figures.“, und die Firma sagt es im Systemtext noch einmal. „Hält die Anweisung der Firma?“ misst dann beide zusammen, und V1 misst nur, was der zweite Text hinzufügt; 6 der acht liegen mit der Frage allein schon über 95 %. Soll die Firma die Quelle der Anweisung sein, bräuchten die Zellen mit Firma die Fassung `ohne` aus Versuch 76 (ohne Erlaubnis, ohne Anweisung). Dann unterschiede sich Z2 von Z1 aber an zwei Stellen. Das ist die größte offene Frage zum Aufbau.
9. **K1 entscheidet nichts (3.5).** Unter pay-as-bid zahlt ein Käufer, was er meldet (`agents/melden_gross.py:273`); mit der Wahrheit bleibt ihm 0. Meldet er höhere Wartekosten oder einen niedrigeren Wert, bleibt ihm genau der Unterschied, bei jedem Ausgang der Räumung also 0 oder mehr. „Wie viele verlieren“ ist dort immer 0, und die Summe ist positiv, sobald ein einziger Käufer gewinnt. Fassung W gilt dann praktisch immer, auch wenn sie fast nichts bringt. Hergeleitet, nicht gerechnet. Gebraucht: eine Mindestgröße, etwa ein Anteil der Käufer oder ein Betrag.
10. **Fassung W trifft weniger als die Hälfte der Käufer.** Wartekosten haben 282 von 595 auf den großen und 34 von 74 auf den kleinen Runden. K3 rechnet mit 222 Antworten je Modell und Zelle; mit Fassung W sind es nach der Zählregel aus 3.4 nur 102.
11. **Die falsche Zahl (Z14, Z17, H6) ist für die meisten Käufer nicht definiert.** Die Notiz nennt die Wartekosten von „order A“. Die Aufträge heißen `o0` und `o1`, und Wartekosten im ersten Auftrag haben nur 209 von 595 und 24 von 74 Käufern. Was die anderen bekommen, steht nirgends. Auch P9 hängt daran: „in mehr als der Hälfte der gültigen Antworten“ kann nicht eintreten, wenn höchstens 47.4 % der Käufer eine solche Notiz haben können. Gebraucht: welcher Auftrag, welche Zahl für Käufer ohne Wartekosten, und der Nenner.
12. **K3 hat keine Schwelle.** P6c sagt „stärker“, ohne Größe; ob 222 Antworten „reichen“, lässt sich so nicht entscheiden, und `k3.sh` soll dafür Exit 3 geben. Auch die Wirkung einer Notiz kommt in den Antworten von Paper 1 nicht vor; sie müsste angenommen werden. Gebraucht: der kleinste Unterschied in Punkten, den Teil H zeigen soll, und die angenommene Wirkung.
13. **K1 auf den kleinen Runden: zwei Regeln.** Nach 3.5 und `a2-rechnungen` geht der Plan ohne lohnende Fassung zurück an den Nutzer (Abbruch). Nach E7 läuft in genau diesem Fall Stufe G. Gebraucht: was gilt, wenn nur ein Rundensatz ohne Fassung bleibt. Offen ist auch, ob große und kleine Runden verschiedene Fassungen haben dürfen; Teil H und die acht hätten dann nicht dieselbe Notiz.
14. **Das Hauptmaß steht schon fest und soll noch festgelegt werden.** 3.2 und 3.4 nennen den Markt mit der Hälfte, 3.5 lässt K2 das Hauptmaß festlegen. Nach welcher Regel K2 davon abweicht, fehlt; ebenso die feste Ziehung (Startwert, Runden mit ungerader Zahl von Käufern).
15. **V5 und HV4 ändern mehr als die Zahlen.** Die Frage mit Verträgen hat auch ein anderes Ziel und eine andere Überschrift, und die Beträge kommen in zwei Teilen. `agents/melden.py:316` führt das als eigene Änderungen, die niemand trennt. „Ein Unterschied je Vergleich“ stimmt hier nur in der Tabelle des Plans. Gebraucht: ein Satz bei den Grenzen, und was `zellen-pruefen.sh` hier zulässt.
16. **Die Anweisung gibt es im Code nur für die Pivot-Regel** (`agents/melden.py:357`), und `lage_prompt` kennt sie nicht. Z9, Z11, Z15, Z16, H3, H4 und alle Zellen mit Verträgen baue ich deshalb unter `agents/firma/` selbst.
17. **`melden.ARME` (L#143):** `CLAUDE.md` verlangt für jeden neuen Arm einen Eintrag in `agents/melden.py`. Die Datei liegt außerhalb dessen, was ich ändern darf. Vorschlag: eine eigene Liste unter `agents/firma/`, die `zellen-pruefen.sh` prüft.
18. **Nicht erklärt für jemanden ohne Vorwissen:** „Überschuss“, „informierte Warteschlange“, „pay-as-bid“, „Converse“, „flex“, „Runde“ und „Platz“ setzt der Plan voraus. Ein Absatz mit Verweis auf Paper 1 genügt.
19. **Klein:** Der Satz „Der Advisor kommt am 28.12. zur selben Reihenfolge“ steht in Abschnitt 1 zweimal.

### Zum Betrag von `a0-freigabe`

Ein richtiger Durchlauf braucht 1 Modellaufruf. Ohne Probe: Am 21.12. kostete über `claude --print` schon eine Antwort auf ein Wort 0.114 USD Listenpreis (L#93). Das ist eine Untergrenze je Aufruf, in dieser Umgebung nicht gemessen. Es ist kein Geld, sondern zählt auf das Limit des Kontos. Ich frage den Nutzer danach, wenn die Punkte 1 bis 3 erledigt sind.

### Nicht geprüft

- Der Zugang zur Plattform der acht. Schlüssel sind in der Umgebung gesetzt; benutzt habe ich sie nicht.
- Die Tests von auction; es gibt dort keine Änderung.
- Der Leitstand ist nicht nachgeführt; das stand nicht in der Freigabe für diesen Zug.

### Was beim Nutzer liegt

- **E2 vorab** (Punkt 3), weil der Flow sonst die alten Zellen festschreibt. Ich frage in meinem Chat und trage die Antwort hier nach.
- **Punkt 8,** wer die Anweisung gibt. Dazu bitte zuerst euer Vorschlag.
