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

(noch keine)
