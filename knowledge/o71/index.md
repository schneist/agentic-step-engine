---
type: index
title: "O#71: Agentenarbeit per Auktion zuteilen, Wissensstand für einen Fachartikel"
status: draft
updated: 2026-12-06
topic: O#71
---

# O#71: Agentenarbeit per Auktion zuteilen, Wissensstand für einen Fachartikel

Bündel im Open Knowledge Format (ein Begriff je Datei, YAML-Kopf mit `type`; angelegt nach Sekundärquellen, die Spezifikation selbst wurde nicht gelesen). Quelle der Zahlen ist `agents/README.md` in `schneist/auction` (Versuche 1 bis 34) und `findings.md` hier (O#71). Dieses Bündel ist eine Zusammenfassung, keine Quelle.

- [Forschungsfrage](frage.md)
- [Versuche und Befunde](versuche.md)
- [Mechanismen im Vergleich](mechanismen.md)
- [Effekte beim Model Serving](model-serving.md)
- [Verwandte Arbeiten](literatur.md)
- [Literatur für das Ziel JAAMAS: Sprachmodelle als Bieter, Märkte für Rechenzeit, Börsen und Fehlbetrag](literatur-jaamas.md) (Bericht einer Suche vom 7.12.; nur arXiv lesbar, Kennzeichnung je Eintrag)
- [Harness gegen ein Modell, das den Ablauf selbst macht](harness-gegen-modell.md)
- [Auswahl der Workflows und Aufgaben](workflow-auswahl.md)
- [Theorie-Teil (Skizze)](theorie.md)
- [Gliederung des Artikels für JAAMAS (Entwurf vom 8.12.)](gliederung-jaamas.md)
- [Textentwurf der Abschnitte 3 bis 6, englisch](entwurf-jaamas-3-6.md) (8.12.; Modell, Zahlungsregeln und Sätze, Versuchsaufbau, Ergebnisse)
- [Textentwurf: Zusammenfassung, Abschnitte 1, 2, 7 bis 9, Erklärungen, englisch](entwurf-jaamas-1-2-7-9.md) (8.12.)
- [Gegenprüfung der Entwürfe](gegenpruefung-jaamas.md) (9.12.; vom Artikel zurück zu Sätzen, Versuchen, Code und Daten) und der [Bericht des Helfers als feindlicher Gutachter](gegenpruefung-jaamas-gutachter.md) (wörtlich)
- [Gegenprüfung: Zieht die Geschichte?](gegenpruefung-jaamas-geschichte.md) (9.12.; unabhängiger Leser, Vorschläge nachgerechnet, Empfehlung)
- [Entwurf im Rahmen „The Price of Asking“](entwurf-preis-des-fragens.md) (9.12.; ganzer englischer Text, löst die Entwürfe vom 8.12. ab; [Abbildung 1](abbildung-1.svg))
- [Gegenprüfung: Gesamtnutzen mit Subvention aus einer Steuer](gegenpruefung-jaamas-steuer.md) (9.12.; als Überschrift nein, als Schlussteil ja; Versuch 48: was Geld von außen kauft; Literatur an Quellen geprüft)
- [Literatur für JAAMAS, zweite Suche: Klassiker, AAMAS, IJCAI, OpenAlex](literatur-jaamas-2.md) (8.12.; Kennzeichnung je Eintrag, vier Punkte selbst nachgeprüft)
- [Literatur für JAAMAS, dritte Prüfung: Autorenhinweise und vier Volltexte](literatur-jaamas-3.md) (8.12., Recherche im Browser des Nutzers; [Bericht wörtlich](literatur-jaamas-3-bericht.md))
- [Entwurf: Börse mit zwei bietenden Seiten](boerse-entwurf.md)
- [Gutachten zu Paper 1 (Fable-Agent, 22.12.)](gutachten-fable-2026-12-22.md): Bericht wörtlich, Nachprüfung, Rahmen des Nutzers, Plan bis Jahresende
- [Zuarbeit zu Paper 1: Abschnitt 2 und Literaturliste](abschnitt2-paper1.md) (22.12.; Vergleiche mit Zhou et al. und Gemp et al., Verbundvorteil und Cache; eingebaut in den Entwurf)
- [Anhang A](anhang-a-paper1.md) (Beweis von Proposition 1 und Folgerung zu den Kontrollen, nachgezählt von `folgerung-probe.py`) und [ergänzendes Material](zusatz-paper1.md) (S1 bis S3 zu Abschnitt 6.2) zu Paper 1; [Informationsblatt für JAAMAS](infoblatt-jaamas.md); [Belege zu den ABS-Quellen](quellen-belege.md); [Abgleich mit dem Gutachten](abgleich-gutachten.md) der Review-Sitzung
- [Anhang B](anhang-b-paper1.md) (Wortlaut aller Fragen, erzeugt von `anhang-b-paper1.py`) und [Anhang C](anhang-c-paper1.md) (Intervalle, erzeugt von `anhang-c-paper1.py`) zu Paper 1
- [anhang-a-paper1.md](anhang-a-paper1.md): Anhang A zu Paper 1, Vorschlag: Beweis von Proposition 1 und Folgerung zu den Kontrollzahlungen (Probe: `folgerung-probe.py`)
- [infoblatt-jaamas.md](infoblatt-jaamas.md): Informationsblatt für die Einreichung, Vorschlag, mit den Fragen der Zeitschrift
- [vergleich-menschen-bichler.md](vergleich-menschen-bichler.md): Laborversuche mit Menschen um Bichler, Absatz für Paper 1 und zwei Wege zu einem direkten Vergleich
- [abgleich-gutachten.md](abgleich-gutachten.md): Entwurf Paper 1 (cedb85f) gegen das Gutachten vom 22.12., offene Punkte mit Vorschlägen
- [harrysole-ohne-texte.sh](harrysole-ohne-texte.sh): Wiederholung von haiku, sonnet und opus ohne Systemtext und Richtlinien auf Harrysole; Auftrag in `CLAUDE_O71_20261222.md`, vom Nutzer am 22.12. freigegeben
- [price-of-asking-20261227.pdf](price-of-asking-20261227.pdf): der Artikel mit Anhängen und Zusatzmaterial als PDF, Stand `8247a51` (27.12.); Gutachten dazu in [GEMINI_REVIEW_O71_20261227.md](../../GEMINI_REVIEW_O71_20261227.md) angefragt
- [gegenpruefung-jaamas-v4.md](gegenpruefung-jaamas-v4.md): Vorlage an den unabhängigen Leser zur vierten Gliederung, seine vier Berichte vom 23.12. und die dritte Fassung der Geschichte (Entwurf umgebaut).
- [gliederung-artikel-1-v4.md](gliederung-artikel-1-v4.md): vierte Gliederung zu Paper 1, vom Nutzer am 23.12. angenommen: Geschichte, Zusammenfassung, Hauptaussagen, Umbau der Abschnitte
- [versuch-wahl-statt-meldung.md](versuch-wahl-statt-meldung.md): Versuchsplan, die acht Modelle in der Warteschlange, wählen gegen melden (Versuch 70), beide mit Platz zum Rechnen (71 und 72); alle am 23.12., Ergebnisse als Nachträge
- [warteschlange-gemeldet.py](warteschlange-gemeldet.py): Warteschlange von Versuch 40 mit den gemeldeten statt den wahren Zahlen, ohne Modellaufruf
- [kosten-eigener-fehler.py](kosten-eigener-fehler.py) und [kosten-eigener-fehler-gemeinsam.py](kosten-eigener-fehler-gemeinsam.py): was eine falsche Meldung unter der Pivot-Regel den Agenten selbst kostet, wenn die anderen wahr melden oder wie gemessen; Ergebnis in [literatur-jaamas-3.md](literatur-jaamas-3.md), Nachtrag 23.12.
- [gemischte-maerkte.md](gemischte-maerkte.md): verschiedene Agenten in einer Runde, Rechnung mit `gemischte-maerkte.py` und `gemischte-maerkte-regeln.py` (alle drei Zahlungsregeln) ohne Modellaufruf, und welche Versuche dazu Neues brächten
- [ohne-nachdenken.md](ohne-nachdenken.md): opus antwortet unter der Pivot-Regel oft ohne Nachdenken und meldet dabei wahr; Zählung mit `ohne-nachdenken.py`
- [pruefung-entwurf-3.md](pruefung-entwurf-3.md): Prüfung des ganzen Entwurfs (23.12.): Streichliste (`streichliste.py`), Vorschläge für Zusammenfassung und Schluss
- [Grenzen und offene Punkte](grenzen.md)
- [Quellen ohne Volltext: Liste und Prüfung](quellen-volltext.md) (23.12.; 4 von 15 jetzt im Volltext geprüft; die Pivot-Regel mit Menschen steht seit dem 23.12. in Abschnitt 2)
- [Gliederung Paper 2, eine Seite: Kauft eine Subvention Wahrheit, oder nehmen die Anbieter sie?](gliederung-paper2.md) (24.12.; Entwurf, nichts gemessen; Handbeispiel [paper2-beispiel.py](paper2-beispiel.py))
- [Geldfluss: wer den Überschuss behält](geldfluss/README.md) (24.12.; zu 6.2, Figure 4 und S11 des Entwurfs; dazu 6.1, Figure S1 und S12; Rechnung, Proben und Aussagen A1 bis A9)
- [Reparaturen: was jede je Modell erreicht](reparaturen/README.md) (24.12.; Figure 5 des Entwurfs, zu 6.2 und 6.3; Aussagen A1 bis A4)
- `abbildung-modelle.py` (24.12.; zeichnet Figure 3 des Entwurfs aus den Punkten von `agents/abbildung1_neu.py` in auction)
- `abbildung-regeln.py`, `abbildung-regeln-paper1.svg` (24.12.; Figure 1 des Entwurfs: die drei Zahlungsregeln an einem gebauten Beispiel; Anfrage und Antwort: `ANFRAGE_ABBILDUNG_REGELN.md`)

Review von außen: `GEMINI_REVIEW_O71_20261206.md` im Wurzelverzeichnis (Anfrage an Gemini über Harrysole, zehn Fragen zum Papier und zwei Gemini-Modelle als Bieter; Antwort vom 2026-12-06 in derselben Datei: in dieser Form kein Zeitschriftenartikel; empfohlen ein Kern aus knapper Kapazität, privatem Zeitwert und Verdrängungszahlung gegen Listenpreis und Prioritätsmenü, Aufgaben aus fremder Quelle; zwei Gemini-Modelle bestehen alle 30 Läufe).
