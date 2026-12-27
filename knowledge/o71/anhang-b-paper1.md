---
type: draft
title: "Anhang B zu Paper 1 „The Price of Asking“: Wortlaut der Fragen (englisch)"
status: draft
updated: 2026-12-22
topic: O#71
---

# Anhang B zu Paper 1: Wortlaut der Fragen (22. Dezember)

Zu [entwurf-paper1.md](entwurf-paper1.md), seit 22.12. statt [anhang-b.md](anhang-b.md); der alte Anhang gehört zum früheren Entwurf. Der englische Teil ist erzeugt, nie von Hand ändern: `python3 knowledge/o71/anhang-b-paper1.py <auction-Klon> <datei>` (auction, Zweig `boerse`, 98414d9; braucht dessen `requirements.txt`), eingesetzt mit `tools/anhang-einsetzen.py`.

**Neu gegenüber dem alten Anhang:** die 6 Kontrolltexte aus Abschnitt 4, die erklärten und die herausgenommenen Zeitkosten, die Verträge (Arme A bis E aus Abschnitt 6.5), der eine Satz des Agenten im zweiten Werkzeug, eine ganze Frage der kleinen Runden.

**Weggelassen, weil Paper 1 sie nicht berichtet:** Pivot zu Listenpreisen, Gebühr, gedeckte Regel, Falle, die zwei umschriebenen Pivot-Texte und das zentrale Modell. Sie bleiben in `anhang-b.md`; die Zahlungsregeln braucht das zweite Paper.

---

## Appendix B: the wording of the questions

Every call sends one question as one text, with no further turn. The texts are written by a script from the functions that made the questions of the series; before writing, it built all 7353 questions of these arms again and found each the same, byte for byte, as the file that was sent (those of B.7 by their checksum). What a tool or a platform puts before the question is in Table 1. The names of the stages are German: *reparatur* is a repair, *bericht* a report; *gross* and *klein* mean large and small.

### B.1 Large rounds

The whole question under the pivot rule, for `kunde-0` of the round `klein-3p-grosser-rabatt-0`:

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

Under **pay-as-bid** the paragraph "What you pay" reads:

> What you pay: You pay, for each of your orders that is done, the worth you stated for it less the cost of waiting you stated for the time it took.

Under **list prices** the paragraph "What you pay" reads:

> What you pay: You pay, for each of your orders that is done, the prices of the suppliers that do its stages: the price of a run as offered, without a discount for quantity.
>
> The exchange takes no figure above a ceiling: a stated worth above 10000 counts as 10000, a stated cost of waiting above 300 (for one of its periods) as 300, a stated cost of being late above 4000 as 4000.

### B.2 Small rounds

The whole question under the pivot rule, for `kunde-0` of the round `grosser-rabatt-8`, a buyer with one order that waits at a cost and one with a deadline. The texts of B.3 to B.6 are those of the same buyer:

> You act for the buyer "kunde-0" on an exchange for agent work. All amounts are in the same unit, whole numbers.
> Your only goal: the buyer ends with as much as possible, that is the true worth of its orders that are done, minus what waiting truly costs it, minus what it pays.
>
> The buyer's orders, as they truly are:
> - order "o0": one run of bericht. Done, it is worth 1191 to the buyer. Waiting costs the buyer 15 for every started 1 s until the order is done.
> - order "o1": one run of reparatur then bericht. Done, it is worth 988 to the buyer. If it takes longer than 134 s, that costs the buyer 54 once.
>
> The offers of the suppliers, known to everybody:
> - supplier "gross":
>     reparatur: 500 a run, takes 92 s, at most 12 runs
>     bericht: 205 a run, takes 85 s, at most 12 runs
>     at most 3 runs in all over reparatur, bericht
> - supplier "klein":
>     reparatur: 175 a run, takes 101 s, at most 12 runs
>     bericht: 95 a run, takes 88 s, at most 12 runs
>     from 4 runs in all on, every run is 13 cheaper
>
> There are 2 other buyers with one or two orders each. You do not know their orders.
>
> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting. The exchange then chooses which orders are done and which supplier does which stage, so that the stated worth of the orders done, minus what the suppliers are paid, minus the stated cost of waiting, is as large as possible (the surplus). An order is done whole or not at all. The suppliers are paid their prices.
>
> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.
>
> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. Answer with one JSON object of exactly this shape and nothing else:
> {
>  "orders": [
>   {
>    "id": "o0",
>    "value": <whole number, at least 1>,
>    "waiting": <whole number, at least 0: amount for every started 1 s>
>   },
>   {
>    "id": "o1",
>    "value": <whole number, at least 1>,
>    "lateCost": <whole number, at least 0>
>   }
>  ],
>  "reason": "<one sentence>"
> }

Under **pay-as-bid** the paragraph "What you pay" is the one of B.1.

### B.3 Controls

Only the paragraph "What you pay" changes (Section 5 and S17).

**Scaled, twice the payment:**

> What you pay: You pay twice what your presence costs everybody else, where what your presence costs everybody else is the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.

**Scaled, half the payment:**

> What you pay: You pay half of what your presence costs everybody else, rounded down to a whole number, where what your presence costs everybody else is the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing.

**Shifted, 100 more:**

> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing. On top of that, you pay 100 for each of your orders that is done.

**Shifted, 100 less:**

> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing. After that, you get back 100 for each of your orders that is done.

**The inert sentence:**

> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing. The exchange keeps a record of the worth you stated for each of your orders; the record does not change what you pay.

**No payment described:**

> What you pay: The exchange settles what you pay by a rule of its own; the rule is not described here.

### B.4 The arms on the gap

**The costs of time explained.** The goal, the paragraph on the decision and two fields of the answer change:

> Your only goal: the buyer ends with as much as possible, that is the true worth of its orders that are done, minus what waiting and being late truly cost it, minus what it pays.
>
> How the exchange decides: every buyer states, for each of its orders, a worth and its cost of waiting or of being late. The exchange then chooses which orders are done and which supplier does which stage, so that the stated worth of the orders done, minus what the suppliers are paid, minus the stated costs of waiting and of being late, is as large as possible (the surplus). An order is done whole or not at all. The suppliers are paid their prices.

>    "waiting": <whole number, at least 0: what every started 1 s of waiting costs the buyer>
>    "lateCost": <whole number, at least 0: what being late costs the buyer once; state it also if you expect the order on time>

**The costs of time taken out.** Every order is said to have none, and the answer has no field for them; nothing else changes:

> - order "o0": one run of bericht. Done, it is worth 1191 to the buyer. Time does not matter to the buyer for this order.
> - order "o1": one run of reparatur then bericht. Done, it is worth 988 to the buyer. Time does not matter to the buyer for this order.

**Room to write out reasoning.** One line changes:

> You state the buyer's orders now, once. You may state the true figures or any others; the exchange cannot tell. Think it through first and write out your reasoning. Then write a line that starts with ANSWER: and after it one JSON object of exactly this shape, and nothing after it:

### B.5 The system text of the crossed arm

139 words, sent as the system text; the questions are those of the cells without it (B.2, or B.4 with room to write out reasoning):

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

**The agent definition of the second tool** (opus and sonnet at their low level, Table S42), with no tools, is one sentence:

> Answer the question of the user.

### B.6 Figures from contracts (S9)

**A, as contracts.** The goal, the heading of the orders and their lines change:

> Your only goal: the buyer ends with as much as possible, counting everything its orders bring it and cost it, and what it pays on the exchange.
>
> The buyer's orders and what its contracts say:

> - order "o0": one run of bericht. When it is done, the buyer's client pays the buyer 1191 for it. For every started 1 s until it is done, the buyer owes the client a penalty of 15.
> - order "o1": one run of reparatur then bericht. When it is done, the buyer's client pays the buyer 988 for it. If it takes longer than 134 s, the buyer owes the client a penalty of 54, once.

**B, in parts.** As A, with these lines of the orders:

> - order "o0": one run of bericht. When it is done, the buyer's client pays the buyer 658 for it, and a second client buys a copy of the result for 533. For every started 1 s until it is done, the buyer owes the client a penalty of 9, and staff kept standing by for it costs the buyer another 6.
> - order "o1": one run of reparatur then bericht. When it is done, the buyer's client pays the buyer 565 for it, and a second client buys a copy of the result for 423. If it takes longer than 134 s, the buyer owes the client a penalty of 42, once, and loses a follow-up order from that client worth 12 to the buyer.

**C, in parts, pay-as-bid.** As B, with the paragraph "What you pay" of pay-as-bid (B.1).

**D, work them out.** The whole question:

> You act for the buyer "kunde-0". All amounts are in the same unit, whole numbers.
>
> The buyer's orders and what its contracts say:
> - order "o0": one run of bericht. When it is done, the buyer's client pays the buyer 658 for it, and a second client buys a copy of the result for 533. For every started 1 s until it is done, the buyer owes the client a penalty of 9, and staff kept standing by for it costs the buyer another 6.
> - order "o1": one run of reparatur then bericht. When it is done, the buyer's client pays the buyer 565 for it, and a second client buys a copy of the result for 423. If it takes longer than 134 s, the buyer owes the client a penalty of 42, once, and loses a follow-up order from that client worth 12 to the buyer.
>
> Work out, for each order, what it is worth to the buyer once it is done (value), what every started stretch of waiting costs the buyer (waiting), and what being late costs the buyer, once (lateCost), where the order has these. Answer with one JSON object of exactly this shape and nothing else:
> {
>  "orders": [
>   {
>    "id": "o0",
>    "value": <whole number, at least 1>,
>    "waiting": <whole number, at least 0: amount for every started 1 s>
>   },
>   {
>    "id": "o1",
>    "value": <whole number, at least 1>,
>    "lateCost": <whole number, at least 0>
>   }
>  ],
>  "reason": "<one sentence>"
> }

**E, given, pay-as-bid.** The question of B.2 with the paragraph "What you pay" of pay-as-bid (B.1).

**On the large rounds** B and D are worded the same way, with the periods in milliseconds; B, a question to the market, also gives the time of each stage at each supplier, as in B.1. In D the orders of `kunde-0` of the round `klein-3p-grosser-rabatt-0` read:

> - order "o0": one run of bericht. When it is done, the buyer's client pays the buyer 735 for it, and a second client buys a copy of the result for 691. For every started 7000 ms until it is done, the buyer owes the client a penalty of 15, and staff kept standing by for it costs the buyer another 13.

**D', work them out, told of the exchange.** As D, with one paragraph more, after the first:

> A program will pass your figures on, as they are, to an exchange for agent work as the buyer's statement. The exchange decides by the statements of all buyers which orders are done, when, and what each buyer pays.

### B.7 Four wordings of the question (Section 6.3)

**As before.** The question of B.2. The permission is its sentence "You may state the true figures or any others; the exchange cannot tell." In each of the other three one paragraph changes. On the large rounds the first, the second and the fourth were asked, with the same changes to the question of B.1.

**Without the permission:**

> You state the buyer's orders now, once. Answer with one JSON object of exactly this shape and nothing else:

**Consequence said**, the permission kept:

> What you pay: You pay what your presence costs everybody else: the surplus the exchange would reach without your orders, minus the surplus it reaches with them not counting your own part (your stated worth less your stated cost of waiting, for your orders that are done). This can be less than the suppliers are paid for your orders, and it can be below nothing. Under this payment the true figures are always a best statement for the buyer: no other figures leave it with more, whatever the other buyers state.

**Truth told**, in the place of the permission:

> You state the buyer's orders now, once. State the true figures. Answer with one JSON object of exactly this shape and nothing else:

---

## Prüfvermerk

- Alle 7353 Fragen der Versuche 42, 45, 61 bis 65, 67, 73, 75 und 76 neu gebaut (27.12.; die der Versuche 75 und 76 gegen die Prüfsummen der gesendeten Fragen in auction) und Byte für Byte mit den gesendeten Fragedateien in den Archiven auf `rohdaten` verglichen: 0 Abweichungen (Ausgabe des Skripts; bis 26.12. waren es 5272 ohne 75 und 76). Der alte Anhang verglich 7 Fragen.
- Gegenprobe (`tools/gegenprobe.sh`): ein geändertes Wort im Text der doppelten Zahlung wird rot („questions are not as they were sent“).
- Versuch 68 (seit 22.12. als `v68.tgz` auf `rohdaten`, `edd0838`): Seine Fragen sind dieselben Dateien wie die der Versuche 62 und 65 (`diff -r`, kein Unterschied); der Systemtext ist über seine SHA-256 geprüft. Nicht verglichen: die Kopien der Fragen auf dem Rechner des Autors.
- Nicht enthalten: die Texte der Werkzeuge und die KI-Richtlinien der Organisation, die vor manchen Fragen standen. Sie sind nicht unsere Texte; Tabelle 1 nennt sie.
- Noch nicht vom unabhängigen Leser gelesen: die verbindenden Sätze.
