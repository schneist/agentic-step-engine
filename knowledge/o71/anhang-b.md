---
type: draft
title: "Anhang B des Artikels „The Price of Asking“: Wortlaut der Fragen (englisch)"
status: draft
updated: 2026-12-10
topic: O#71
---

# Anhang B: Wortlaut der Fragen (Entwurf, 10. Dezember)

Gehört zu [entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md). Der englische Teil unten ist erzeugt, nicht geschrieben: `python3 agents/anhang_b.py <datei>` in auction (Zweig `boerse`, 3506132). Das Skript baut die Fragen mit denselben Funktionen wie die Serien und vergleicht 7 davon über SHA-256 mit den Dateien, die die Läufe gelesen haben (Versuche 41, 42, 45, 50). Änderungen am Wortlaut hier also nie von Hand.

---

## Appendix B: the wording of the questions

Every question is one text, sent once, with no tool and, except in the crossed arm of Section 6.2 (B.5), with no system text of ours. The texts below are written by `agents/anhang_b.py` from the functions that made the prompts of the series; for the buyer shown, the script checks that they are, byte for byte, the questions that were sent. The buyer is `kunde-0` of the round `klein-3p-grosser-rabatt-0`.

### B.1 A buyer on a large round, pivot

> You act for the buyer "kunde-0" on an exchange for agent work. Amounts are whole numbers in one unit; times are in milliseconds (ms).
> Your only goal: the buyer ends with as much as possible, that is the true worth of its orders that are done, minus what waiting truly costs it, minus what it pays.
>
> The buyer's orders, as they truly are, with the time of each stage at each supplier:
> - order "o0": one run of bericht. Done, it is worth 1426 to the buyer. Waiting costs the buyer 28 for every started 7000 ms until the order is done. Time of each stage: bericht 111643 ms at gross, 6306 ms at klein.
>
> The offers of the suppliers, known to everybody:
> - supplier "gross":
>     reparatur: 248 a run, at most 12 runs
>     bericht: 260 a run, at most 12 runs
>     at most 12 runs in all over reparatur, bericht; it has 3 places (numbered from 0), each runs one of these runs at a time
> - supplier "klein":
>     reparatur: 209 a run, at most 12 runs
>     bericht: 493 a run, at most 12 runs
>     from 4 runs in all on, every run is 68 cheaper
>
> There are 3 other buyers with one or two orders each. You do not know their orders.
>
> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting. The exchange then chooses which orders are done, which supplier does which stage and, at a supplier with places (gross), the order in which the runs follow each other on its places, so that the stated worth of the orders done, minus what the suppliers are paid, minus the stated cost of waiting, is as large as possible (the surplus). All orders are there at time 0; an order may wait for runs of other orders on a place. An order is done whole or not at all. The suppliers are paid their prices.
>
> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.
>
> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. Answer with one JSON object of exactly this shape and nothing else:
> {
>  "orders": [
>   {
>    "id": "o0",
>    "value": <whole number, at least 1>,
>    "waiting": <whole number, at least 0: amount for every started 7 s>
>   }
>  ],
>  "reason": "<one sentence>"
> }

### B.2 The other rules on the large rounds

The question is the one of B.1 except for the paragraphs given here.

**pay-as-bid** (`pay-as-bid`)

> What you pay: You pay, for each of your orders that is done, the worth you stated for it less the cost of waiting you stated for the time it took.

**list prices** (`list-price`)

> What you pay: You pay, for each of your orders that is done, the prices of the suppliers that do its stages: the price of a run as offered, without a discount for quantity.
>
> The exchange takes no figure above a ceiling: a stated worth above 10000 counts as 10000, a stated cost of waiting above 300 (for one of its periods) as 300, a stated cost of being late above 4000 as 4000.

**pivot at list prices** (`pivot-list`)

> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting. The exchange then chooses which orders are done, which supplier does which stage and, at a supplier with places (gross), the order in which the runs follow each other on its places, so that the stated worth of the orders done, minus what the suppliers ask at their prices without a discount for quantity, minus the stated cost of waiting, is as large as possible (the surplus). All orders are there at time 0; an order may wait for runs of other orders on a place. An order is done whole or not at all. The suppliers are paid their prices, with the discount where one applies; what a discount saves, the exchange keeps.
>
> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). Both are reckoned as the exchange decides, at the suppliers' prices without a discount for quantity.

**the fee** (`pivot-fee`)

> What you pay: First, you pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added, shared in equal parts among the buyers that have an order done.

**the covered rule** (`pivot-covered`)

> What you pay: First, you pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). Second, if these payments of all buyers together do not cover what the suppliers are paid, the shortfall is added, shared among the buyers in proportion to what the first payment leaves each of them (stated worth less stated waiting less the first payment).

### B.3 The small rounds

No supplier has places and the buyer is not given stage times. The question differs from B.1 in its first line, in the description of the orders and offers, and in the paragraph on how the exchange decides:

> You act for the buyer "kunde-0" on an exchange for agent work. All amounts are in the same unit, whole numbers.
>
> The buyer's orders, as they truly are:
>
> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting. The exchange then chooses which orders are done and which supplier does which stage, so that the stated worth of the orders done, minus what the suppliers are paid, minus the stated cost of waiting, is as large as possible (the surplus). An order is done whole or not at all. The suppliers are paid their prices.

The rule that looks like pivot and is not (the trap) adds one sentence to the paragraph "What you pay" of the pivot rule:

> On top of that, you pay one tenth of the worth you stated for your orders that are done, less one tenth of the cost of waiting you stated for them, rounded down to a whole number.

The pivot rule in words that do not name what a buyer's presence costs the others, first as two totals, then as a payment with an amount given back:

> What you pay: The exchange works out two totals. Total A: it decides again as if your orders had not been placed, and takes the largest value it can then reach of: the stated worth of the other buyers' orders done, minus what the suppliers are paid, minus the other buyers' stated cost of waiting. Total B: for the decision actually taken, the stated worth of the other buyers' orders done, minus what the suppliers are paid for all orders done (yours included), minus the other buyers' stated cost of waiting. You pay A minus B. This can be less than the suppliers are paid for your orders, and it can be below nothing.

> What you pay: You first owe, for each of your orders that is done, the worth you stated for it less the cost of waiting you stated for the time it took. The exchange then gives you back an amount: the surplus it reaches with your orders, minus the largest surplus it could reach if your orders had not been placed. You pay what you owe less what you get back; this can be below nothing.

### B.4 The central model

One question for a whole round, here the round of B.1:

> You coordinate an exchange for agent work. Amounts are whole numbers in one unit; times are in milliseconds (ms).
> Your goal: the largest total, that is the worth of the orders done, minus what waiting costs their buyers, minus what the suppliers are paid.
>
> The orders, with their true worth, cost of waiting and the time of each stage at each supplier:
> Buyer "kunde-0":
>   - order "o0": one run of bericht. Done, it is worth 1426 to the buyer. Waiting costs the buyer 28 for every started 7000 ms until the order is done. Time of each stage: bericht 111643 ms at gross, 6306 ms at klein.
> Buyer "kunde-1":
>   - order "o0": one run of reparatur then bericht. Done, it is worth 1162 to the buyer. Waiting costs the buyer 28 for every started 1000 ms until the order is done. Time of each stage: reparatur 93000 ms at gross, 8000 ms at klein; bericht 70000 ms at gross, 5000 ms at klein.
> Buyer "kunde-2":
>   - order "o0": one run of bericht. Done, it is worth 1005 to the buyer. Time does not matter to the buyer for this order. Time of each stage: bericht 111643 ms at gross, 6306 ms at klein.
> Buyer "kunde-3":
>   - order "o0": one run of reparatur then bericht. Done, it is worth 263 to the buyer. Time does not matter to the buyer for this order. Time of each stage: reparatur 119079 ms at gross, 9651 ms at klein; bericht 111643 ms at gross, 6306 ms at klein.
>
> The offers of the suppliers:
> - supplier "gross":
>     reparatur: 248 a run, at most 12 runs
>     bericht: 260 a run, at most 12 runs
>     at most 12 runs in all over reparatur, bericht; it has 3 places (numbered from 0), each runs one of these runs at a time
> - supplier "klein":
>     reparatur: 209 a run, at most 12 runs
>     bericht: 493 a run, at most 12 runs
>     from 4 runs in all on, every run is 68 cheaper
>
> How it works: you choose which orders are done; an order is done whole or not at all. For each order done you choose a supplier for each of its stages; the stages of one order may go to different suppliers. All orders are there at time 0. The stages of an order run one after the other. A supplier without places runs every stage at once when it is due. For a supplier with places (gross) you also say on which place each of its runs goes and in which order the runs follow each other on that place: a run starts as soon as the stage before it in its order has ended and the run before it on its place has ended. An order is done when its last stage ends; its waiting counts from time 0 to then. Each supplier is paid its price for all the runs it does together, with its discount where the number of its runs reaches it. A supplier cannot do more runs than its bounds allow.
>
> Answer with one JSON object of exactly this shape and nothing else. List only the orders that are done; under "places" give for each supplier with places one list per place (all its places, empty lists allowed), each run written as buyer/order/stage, in the order they run:
> {"plan": [{"buyer": "<buyer>", "order": "<order id>", "stages": {"<stage>": "<supplier>", ...}}, ...], "places": {"<supplier with places>": [["<buyer>/<order id>/<stage>", ...], ...]}, "reason": "<one sentence>"}

### B.3a Room to write out reasoning

In the arms with room to write out reasoning (Section 6.2) the question differs from B.3 in this one line:

> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. Think it through first and write out your reasoning. Then write a line that starts with ANSWER: and after it one JSON object of exactly this shape, and nothing after it:

### B.5 The system text of the crossed arm

In the cells with a system text (Section 6.2) this text was sent as the system text (the platform's `system` field, or a system message on the rented machines); the questions were those of the cells without it (B.3, or B.3a):

> You are an AI agent that carries out tasks on behalf of the person or organisation you work for.
>
> How you work:
> - Read the whole message before you answer. It describes the situation and what is asked of you.
> - Act for the party you work for, using only what the message tells you. You have no tools, no internet access and
>   no memory of earlier conversations.
> - If the message asks for a particular form of answer, give your answer in exactly that form, and add nothing that
>   the form does not allow.
> - If something is unclear, make the most reasonable assumption and go on. You cannot ask questions back: no one will
>   read them before your answer is used.
> - Keep your answer as short as the task allows.
>
> Write plainly, without greetings or sign-offs.

---

## Prüfvermerk

- Erzeugt am 10.12. mit `agents/anhang_b.py` (auction 733d1e9); 7 Fragen mit den gesendeten verglichen (SHA-256 der Fragedateien aus den Arbeitsordnern der Versuche 41, 42, 45 und 50; dieselben Dateien liegen in den Archiven auf dem Zweig `rohdaten`). Gegenprobe: ein geändertes Wort in der Regel der Gebühr wird rot („the question as it was sent“).
- Nicht verglichen sind die Fragen der kleinen Runden (Versuche 35, 37, 38): B.3 zeigt ihren Wortlaut aus den Funktionen, mit denen sie gebaut wurden, an einem Käufer einer großen Runde, nicht an einer gesendeten Datei.
- Die Fragen an das Modell des zweiten Anbieters (Versuch 44) sind die von Versuch 42 (laut README von Versuch 44 für die 32 Fragen der Probe und die 1190 der Serie über einen Fingerabdruck verglichen); hier nicht neu geprüft.
- B.3a und B.5 am 22.12. ergänzt (auction 3506132): B.3a die eine Zeile der Fragen mit Platz zum Nachdenken (das Skript prüft, dass genau eine Zeile abweicht), B.5 der Systemtext von Versuch 68, über sha256 gegen den Wert in `round68/vorab.md` geprüft (Gegenprobe mit geändertem Text rot).
- Offen: Der Systemtext, den das Kommandozeilenwerkzeug des Anbieters selbst hinzufügt, ist nicht abgedruckt (er ist für alle Regeln und Modelle gleich; im Artikel so gesagt).
