---
type: concept
title: "Mechanismen im Vergleich"
status: draft
updated: 2026-12-06
topic: O#71
---

# Mechanismen im Vergleich

- **Auktion (Zuschlag über alle Aufträge):** kleinste Summe aus Zahlungen und Warten; mit Zeitplan am knappen Bieter (Versuch 18). In auction: `auction/winner.py`, Rechnungen `agents/listenpreis.py`, `agents/zeitplan.py`.
- **Listenpreis mit Warteschlange:** fester Preis, Aufträge nehmen in der Reihenfolge der Ankunft das für sie Günstigste. Varianten: ganzer Flow bei Ankunft gebucht; Stufe für Stufe gekauft, wenn sie gebraucht wird.
- **Bezahlt je abgenommener Stufe („bis zur Abnahme“):** Gebot = Kosten je Versuch durch Erfolgsquote; der Käufer trägt den Verzug, gezählt nach Zeit.
- **Zahlung zum Gebot gegen Zahlung nach Ersparnis (Vickrey):** bei eigennützigen Bietern und reichlicher Kapazität gleich teuer (Versuch 16); was den Preis senkt, ist ein Nachbar, nicht die Regel.
- **Verdrängungszahlung der Aufträge:** ein Auftrag zahlt, was seine Anwesenheit die anderen kostet, an den Auktionator (Versuche 7, 17).
- **Noch nicht gerechnet:** einheitlicher Stückpreis je Einheit des knappen Bieters; Menü aus Dienststufen (Batch, Standard, Priority), wie Anbieter es heute verkaufen; aufschiebbare Aufträge mit Rabatt; unvollständige Information.

Siehe [Versuche](versuche.md), [Grenzen](grenzen.md).
