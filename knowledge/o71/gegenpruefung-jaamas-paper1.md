---
type: review
title: "Vorlage an den unabhängigen Leser: Zusammenfassung und Hauptaussagen von Paper 1 (nach Versuch 61)"
status: draft
updated: 2026-12-16
topic: O#71
---

# Vorlage Paper 1: Zusammenfassung und Hauptaussagen (16. Dezember)

Nach [Gliederung, zweite Fassung](gliederung-artikel-1.md); vor jedem Fließtext (L#40). Quellen der Zahlen: der
Entwurf `entwurf-preis-des-fragens.md` (Tabelle 1, Abschnitte 6.3, 6.4, 7.1; Anhang C, Tabelle C.2) und
`agents/README.md` in auction (Zweig `boerse`, `accdd20`), Abschnitt „Trial 61: controls for the pivot rule, three
models, three runs“, gedruckt von `agents/kontrolle61.py`. Englisch wie der Artikel.

## Title

*The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

## Abstract (draft, 230 words, counted with `wc -w`; the journal allows 150 to 250)

When AI agents buy computing work on behalf of people, a market can only allocate it well if the agents say what the
work is worth. We ask what language-model agents state for a buyer when the payment rule is described to them in plain
words. In a market for agent work with posted supply schedules, a model acting for one buyer states its orders under
three rules. Where payment ignores the statement, two of three models of one provider state more for orders worth
being served and less for the others. Where the buyer pays what it states, every model states less. Where it pays what
its presence costs the others (the Clarke pivot), four models of two providers state the true orders in all 2380
cases. Controls separate working out the payment from repeating the given figures: when the same rule is scaled so
that truth is no longer best, the strongest model states the new best figures (median 50 % and 200 % of the truth),
while the smallest repeats the given figures under every rule. Misstatements cost up to 7.2 % of surplus, depending
on model and rule. Under quantity discounts the pivot rule can run a deficit; clearing at list prices avoids it and
keeps truth a best answer, at 0.9 % of surplus on drawn rounds and up to 8.9 % with measured discounts.

## Main statements

- A1. Under the pivot rule the four models state the buyer's own orders in 2380 of 2380 cases on the 80 large rounds (595 per model, one call each). [Einheit: Meldungen; Nenner: 2380; Art: Befund; Vergleich: gleich (dieselben 595 Käufer für jedes Modell, ein Lauf)]
- A2. Under pay-as-bid every model states less: own orders in 198 of 594 (haiku), 1, 4 and 7 of 595 (sonnet, opus, the second provider's model); mean stated worth 66.6, 29.6, 35.8 and 35.8 % of the true worth. [Einheit: Meldungen; Nenner: 2379; Art: Befund; Vergleich: gleich (dieselben Käufer und Modelle wie A1, ein Lauf)]
- A3. Under list prices with ceilings sonnet and opus state more for orders worth more than their cheapest list price (377 and 538 of 722 such orders) and less for orders worth at most that price (156 and 147 of 164); haiku states its own orders in 544 of 595 cases; the second provider's model was not asked. [Einheit: Meldungen; Nenner: 722 und 164 Aufträge je Modell, 595 Käufer für haiku; Art: Befund; Vergleich: gleich (dieselben 80 Runden, je Modell)]
- A4. In the controls (30 small rounds, 74 buyers, three runs, the first provider's three models) the pivot rule scaled by 2 makes about half the true figures best and scaled by 1/2 about double; there opus states a median 50.0 % and 200.0 % of the true worth and its own orders in 14 of 220 and 23 of 221 valid answers, against 222 of 222 under the unscaled rule. [Einheit: Antworten; Nenner: 220, 221 und 222; Art: Befund; Vergleich: gleich (dasselbe Modell, dieselben 74 Käufer, drei Läufe, derselbe Tag)]
- A5. haiku states its own orders in 207 to 222 of 222 answers under each of the five texts, also where the own orders are not best (scaled rules: 207 and 209) and where no rule is described (221); sonnet lies between (103 and 86 of 222 under the scaled rules). [Einheit: Antworten; Nenner: 222 je Arm und Modell; Art: Befund; Vergleich: gleich (dieselben 74 Käufer, drei Läufe, derselbe Tag)]
- A6. The truth of opus under the pivot rule comes from working out the payment, not from repeating a known answer. Andere Lesart: opus recognises the pivot rule and recalls how its scaled variants are answered, without working the payment out for the round. Probe: nicht getrennt; the scaled rules separate it from repeating the truth (own orders 14 and 23 of about 220), not from a recalled derivation; under the pivot rule 142 of 222 answers of opus name the rule. Im Text: „states the new best figures“. [Einheit: Antworten; Nenner: 220 und 221; Art: Lesart; Vergleich: gleich (dasselbe Modell, dieselben Käufer und Läufe)]
- A7. The own orders of haiku under the pivot rule do not show that it works the payment out. Andere Lesart: haiku works out the pivot payment and finds truth best. Probe: under the scaled rules the own orders are not best for 16 and 5 of the 74 buyers and haiku still states them in 207 and 209 of 222 answers, losing 1035 and 383 in all. [Einheit: Antworten; Nenner: 222 je Arm; Art: Lesart; Vergleich: gleich (dasselbe Modell, dieselben Käufer und Läufe)]
- A8. A sentence that names the stated worth and says it changes nothing moves no model: own orders 222, 221 and 222 of 222 against 220, 222 and 222 under the pivot rule alone. [Einheit: Antworten; Nenner: 222 je Modell; Art: Befund; Vergleich: gleich (dieselben Käufer, Läufe und Tag)]
- A9. Misstatements cost between 0.06 % (haiku, list prices) and 7.19 % (haiku, pay-as-bid) of the surplus at the true orders on the 80 large rounds, one run, all buyers of a round stated by the same model; sonnet and opus lose 2.44 and 1.15 % under list prices and 2.58 and 0.76 % under pay-as-bid. [Einheit: Anteil; Nenner: 80 Runden; Art: Befund, Grenze; Vergleich: gleich (dieselben 80 Runden je Modell, ein Lauf; über Läufe streut es mehr, Abschnitt 6.4)]
- A10. Under quantity discounts the pivot rule can collect less than the suppliers are paid; for real amounts and with known orders, no rule that chooses an optimal award, keeps truth a best answer whatever the others state and leaves no buyer worse off than staying away collects more from a buyer (a corollary of known results on Groves rules). [Einheit: Betrag; Nenner: entfällt; Art: Probe; Vergleich: keiner]
- A11. Clearing at list prices keeps both guarantees; the models state their own orders in 2569 of 2574 answers (286 buyers of the 40 discount rounds, three runs, three models); the surplus lost is 0.93 % on the 40 drawn rounds and 0.98 to 8.88 % on the 600 rounds of the application with measured discounts. [Einheit: Antworten, Anteil; Nenner: 2574 Antworten, 40 und 600 Runden; Art: Befund, Rechnung; Vergleich: ungleich (gezogene gegen gemessene Rabatte; beide Spannen stehen nebeneinander, keine wird als die richtige genannt)]
- A12. Limits: the controls and the list-price rule were asked of one provider's models only; one family of wordings; one-shot calls without feedback; under the share rule on rounds without a discount, where it pays as the pivot rule, opus states its own orders in 35 of 110 valid answers, which the controls do not explain. [Einheit: Antworten; Nenner: 110; Art: Grenze; Vergleich: keiner]

## Bericht des Lesers

(folgt)
