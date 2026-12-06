---
type: concept
title: "Effekte beim Model Serving"
status: draft
updated: 2026-12-06
topic: O#71
---

# Effekte beim Model Serving

Aus einer Web-Recherche vom 2026-12-06 (Suchtreffer und Kurzfassungen, im Detail ungeprüft) und aus den eigenen Läufen.

| Effekt | Aussage der Quellen | Art der Nichtlinearität |
|---|---|---|
| Batching | mehr Durchsatz je GPU, mehr Latenz; ab einem Knickpunkt kaum noch Gewinn | Skaleneffekt beim Anbieter, erkauft mit Zeit |
| Prefill gegen Decode | Eingabe parallel, Ausgabe Token für Token; ein Modell schätzt Eingabe etwa dreimal billiger | Kosten hängen an der Mischung, nicht an der Tokenzahl |
| Cache | Treffer etwa ein Zehntel des Eingabepreises, Schreiben teurer, hält Minuten | Verbundeffekt für Folgeschritte beim selben Anbieter |
| Latenz unter Last | Zeit je Ausgabe-Token steigt mit der Batchgröße | externer Effekt zwischen Aufträgen |
| Dienststufen | Batch und Flex etwa 50 % billiger, Priority bei einem Anbieter 75 % teurer, reservierte Kapazität | Zeitwert als grobes Menü |
| Langer Kontext | Aufschlag über einer Schwelle | Sprung im Preis |

Eigene Läufe (288 Stufenläufe, nach Tarif): 87 bis 97 % der Eingabe-Tokens sind Cache-Treffer; ohne Cache-Rabatt wären die Läufe 1,5- bis 3,6-mal so teuer; Cache-Schreiben macht 38 bis 41 % der Reparaturkosten bei opus und sonnet aus. Nicht gemessen: ob eine zweite Stufe beim selben Anbieter vom Cache der ersten profitiert.

Versuch 20 (90 Läufe mit der Modell-CLI): 95 bis 97 % der Eingabe-Tokens sind Cache-Treffer. Die CLI schreibt den Cache für eine Stunde zum doppelten Eingabepreis statt für fünf Minuten zum 1,25-Fachen; das macht aus 5,92 USD nach Tarif 7,05 USD. Die Haltedauer des Caches ist also selbst eine Preisstufe, die der Harness wählt.

Quellen: arXiv 2403.02310, 2503.08311, 2503.05248, 2506.04645, 2608.13573; Preisseiten von Anthropic, Amazon Bedrock, Vertex AI. Siehe [Literatur](literatur.md).
