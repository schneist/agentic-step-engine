---
type: note
title: "Menschen und Agenten: die Laborversuche um Bichler, für Paper 1 und eine Folgearbeit"
status: draft
updated: 2026-12-22
topic: O#71
---

# Menschen und Agenten: die Laborversuche um Bichler (22. Dezember)

Frage des Nutzers: Arbeiten seines Doktorvaters Martin Bichler (TU München) mit Versuchen an Menschen prüfen; „der Vergleich Menschen Agenten könnte spannend sein“. Daten und Zusammenfassungen aus OpenAlex; **kein Volltext gelesen**, mediaTUM zeigte Gästen keinen. Bisher stand keine dieser Arbeiten im Entwurf.

## Was die Versuche zeigen

| Arbeit | Ergebnis laut Zusammenfassung (ABS) | Berührung mit Paper 1 |
|---|---|---|
| Scheffel, Ziegler, Bichler (2012), *Experimental Economics* 15(4), 667–692, doi 10.1007/s10683-012-9321-0 | „the main source of inefficiency in all formats is the bidders’ preselection of packages, rather than their strategies or auction rules“ | Am nächsten: Der Verlust entsteht dadurch, dass Bieter einen Teil ihrer Angaben weglassen. Bei uns kosten falsch genannte Zeitkosten allein bei 6 der acht mehr als falsch genannte Werte; wo diese 6 von Wartekosten abweichen, steht meist null |
| Bichler, Shabalin, Wolf (2013), *Experimental Economics* 16(4), 511–545, doi 10.1007/s10683-013-9350-3 | Eine Auktion mit „strong incentives for truthful bidding“ war im Modell mit mehreren Bändern deutlich weniger effizient als die einfachere; Bieter boten nur auf „a fraction of all bundles with a positive valuation“ | Dieselbe Richtung wie unsere Hauptaussage, bei Menschen: Anreiz zur Wahrheit reicht nicht. Kern- statt Pivot-Zahlung, mehrere Runden, Frequenzen statt Rechenzeit |
| Bichler, Güler, Mayer (2015), *Production and Operations Management* 24(6), 1012–1027, doi 10.1111/poms.12301 | Menschen bieten zu niedrig; gegen Computer und mit einer Bietfunktion für 100 Auktionen verschwindet der Abstand zum Gleichgewicht. „strategic complexity does not serve as an explanation“ | Verwandt mit unseren Kontrollen: Der Aufbau trennt Erklärungen (Bedauern, Risiko, Komplexität). Zahlung nach Gebot, keine Regel mit Wahrheit als bester Antwort |
| Kokott, Bichler, Paulsen (2019), *Production and Operations Management* 28(3), 721–739, doi 10.1111/poms.12947 | Erstpreisauktion mit Paketen bei Größenvorteilen „highly efficient“ | Paper 2: Rabatte |
| Scheffel, Pikovsky, Bichler, Güler (2010), *Information Systems Research* 22(2), 346–368, doi 10.1287/isre.1090.0267 | Laborvergleich mehrerer Paketauktionen, auch im Verhalten einzelner Bieter | Vergleich von Regeln am selben Aufbau |
| Bichler, Ewert, Ockenfels (2026), Datenpaket „Estimating Behavioral Motives from Experimental Auction Data“, doi 10.5281/zenodo.21244745 | keine Zusammenfassung gefunden | Könnte Daten von Menschen enthalten; Inhalt und Lizenz nicht geprüft (Zenodo ist von hier nicht freigegeben) |

Eigene Vorarbeit, die der Entwurf nicht nennt: Bichler, Schneider, Güler, Sayal (2011), Compact bidding languages and supplier selection for markets with economies of scale and scope, *European Journal of Operational Research* 214(1), 67–77, doi 10.1016/j.ejor.2011.03.048. Das README von auction nennt die Dissertation als Grundlage der Gebotssprache. Im Artikel zu nennen (Abschnitt 3) und im Informationsblatt bei Frage 4 abzugrenzen; keine Teile des Artikels sind dort veröffentlicht (Nutzer 22.12.: „noch nichts veröffentlicht“).

**Freigabe:** Nutzer am 22.12.: „Ja, gib beides an die auction-Sitzung“, gemeint sind der Absatz für Abschnitt 2 und das Zitat der Arbeit von 2011. Der Satz für Abschnitt 7 und die Folgearbeit sind nicht freigegeben. Neue Sätze gehen vor dem Einbau an den unabhängigen Leser.

Vorschlag für Abschnitt 3, nach „A posted schedule may carry a *quantity discount*.“ (die auction-Sitzung prüft am Programm, ob „follows“ zutrifft):

> The form of these schedules follows earlier work on compact bidding languages for markets with economies of scale and scope
> [Bichler, Schneider, Güler and Sayal 2011 (META)], of which the author of this article is a co-author.

## Was Paper 1 damit sagen darf

Kein Vergleich von Zahlen: Wir haben keine Menschen gefragt, und die Aufgaben unterscheiden sich in Regel, Runden, Gütern und Bezahlung. Vorschlag für Abschnitt 2, vor dem Einbau an den Leser:

> People depart from such rules too. In laboratory second-price auctions, prices persistently exceeded the predicted ones
> [Kagel, Harstad and Levin 1987 (ABS)]. In combinatorial auctions, Scheffel, Ziegler and Bichler [2012 (ABS)] trace most of the
> inefficiency to what bidders leave out, the packages they never bid on, rather than to their strategies or the rules, and Bichler,
> Shabalin and Wolf [2013 (ABS)] find a format meant to encourage truthful bidding less efficient than a simpler one in one of two settings.
> We did not ask people, and our market differs from theirs, so we compare the kind of departure and not its size.

Vorschlag für Abschnitt 7, als Lesart: Bei den Bietern in Scheffel et al. und bei sechs unserer acht Modelle hängt viel Verlust an Angaben, die fehlen oder als null genannt werden. Andere Lesart: Menschen wählen aus, weil sie nur begrenzt viele Pakete bearbeiten können, die Modelle lesen das Feld falsch oder halten es für unwichtig. Nicht getrennt; es fehlen dieselben Aufträge an Menschen gestellt.

## Der direkte Vergleich: eigene Arbeit

Shah et al. (arXiv 2507.09083) vergleichen Sprachmodelle schon mit Menschen, bei Auktionen über ein einzelnes Gut. Neu wäre der Vergleich bei Aufträgen aus mehreren Teilen und mit Dringlichkeit. Zwei Wege:

1. **Agenten in einen veröffentlichten Laborversuch setzen**, am besten Bichler, Güler und Mayer (2015): berechnetes Gleichgewicht, Bedingungen, die Erklärungen trennen. Braucht Anleitung und Daten von den Autoren. Kein neuer Versuch mit Menschen.
2. **Menschen in unsere Runden setzen**: die 74 Käufer der kleinen Runden mit denselben Fragen. Sauberster Vergleich, braucht aber Teilnehmer, Bezahlung, Datenschutz und je nach Einrichtung ein Ethikvotum.

Empfehlung: Paper 1 bekommt nur den Absatz; Weg 1 zuerst, als eigene Arbeit nach der Einreichung.

## Folge für die Einreichung

Als früherer Betreuer und Mitautor kommt Martin Bichler nicht als vorgeschlagener Gutachter in Frage. Als fachkundiger Leser vor der Einreichung wäre er naheliegend; dann gehört er in die Danksagung, wenn er zustimmt.

**Geparkt (Nutzer 22.12.):** Anfrage an Bichler (Gegenlesen, Anleitung und Daten von 2015, Datenpaket von 2026), weil vor dem neuen Jahr keine Antwort zu erwarten ist. Wieder aufnehmen im Januar 2027 mit der ersten vollständigen Fassung von Paper 1. Die beiden Ergänzungen für Paper 1 hängen nicht daran.
