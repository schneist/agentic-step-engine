---
type: review
title: "Vorlage und Gegenprüfung: Schlussteil „wer zahlt“ nach Versuch 50"
status: draft
updated: 2026-12-10
topic: O#71
---

# Schlussteil „wer zahlt“ nach Versuch 50: Vorlage für einen unabhängigen Leser (L#40)

Der Nutzer hat am 10.12. zugestimmt, den Schlussteil des Entwurfs ([entwurf-preis-des-fragens.md](entwurf-preis-des-fragens.md), Abschnitt 7.1) mit den Zahlen von Versuch 50 neu zu schreiben. Damit ändern sich der letzte Satz der Zusammenfassung, Beitrag 4 und Tabelle 4. Nach L#40 gehen Titel, Hauptaussage und Zusammenfassung vor dem Fließtext an einen unabhängigen Leser; jede Aussage nennt den Versuch, der sie misst. Quellen in `schneist/auction`, Zweig `boerse`: `agents/README.md` (Abschnitte „Trial 50 (probe)“ und „Trial 50: … series“), `agents/round50/wer-zahlt.json`, `agents/round50/raster-probe.json`, `agents/round50/raster-fehlbetrag.json`, `agents/round43/listenpreis.json`.

## Vorlage (Teil 1, vor der Prüfung)

**Title** (unverändert). *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Main claim.** What a language model states for a buyer follows what the statement costs: free words are overstated, charged words understated, pivotal words true (trials 42, 44, 45, 47). True words leave a deficit under quantity discounts (trial 43; Proposition 2). In our measurement the buyers can cover it without the statements changing if a buyer's part does not grow with what it states (a fee in equal parts on the buyers served, trial 50), and not if it does (a share in proportion to stated worth, trials 35 and 50); clearing at list prices avoids the deficit with a guarantee, at 0.93 % of the surplus (trials 43, 50).

**Abstract, new ending** (replaces "True words have a price: the operator's income and, under quantity discounts, a deficit the buyers cannot cover without their statements ceasing to be true."):

> True words have a price: the operator's income and, under quantity discounts, a deficit. Whether the words stay true depends on how it is covered. Shared among the buyers in proportion to stated worth, it leads the strongest model to understate in 159 of 286 cases. Shared in equal parts among the buyers served, or avoided by clearing at list prices at 0.9 % of the surplus, it leaves 842 and 854 of 858 statements true; only the second comes with a guarantee.

To stay within 250 words the abstract loses the bracket that describes the exchange (kept: "with an exact clearing") and the clause "with the same model one round ends between 18 and 100 % of the optimum".

**Contribution 4.** *What true words cost, and who pays* (Section 7.1). The operator keeps 2.45 % of the surplus under the pivot rule against 13.4 to 37.1 % under pay-as-bid (trial 42). Under quantity discounts the pivot rule runs a deficit, one fixed part of a session, and no efficient, truthful, voluntary rule collects more (Proposition 2). On the 40 rounds with a discount (286 buyers) we measure three ways around it with the same three models (trial 50): clearing at list prices keeps the guarantee and the statements (854 of 858 are the buyer's own orders) at 0.93 % of the surplus; a fee in equal parts on the buyers served keeps the surplus and, without a guarantee, the statements (842 of 858); a share in proportion to stated worth moves the strongest model off its orders (127 of 286).

**Table 4.** Who pays for true statements under a discount. Statements: buyers that state their own orders, of 286, haiku / sonnet / opus (trial 50; first row trial 42 on the same 40 rounds).

| who pays | what it costs | guaranteed: truth a best answer whatever the others state; nobody worse off than staying away | statements of the models |
|---|---|---|---|
| somebody outside (the operator, the overhead of a firm, a public budget): the pivot rule | the shortfall (417 in 5 of the 40 rounds, trial 43; 10.4 to 19.1 % of what the suppliers receive in the application, trial 32), times what raising a unit of money costs | both (Proposition 1) | 286 / 286 / 286 |
| the work done: pivot at list prices | 0.93 % of the surplus on the 40 rounds (0.44 % on all 80, trial 43); 1.0 to 8.9 % in the application (trial 48) | both (Proposition 1) | 285 / 283 / 286 |
| the buyers served, in equal parts: a fee | no surplus (100.00, 99.99 and 100.00 % kept) | neither (Proposition 2 excludes both together); at the true orders none of the 19 buyers served in the 5 short rounds ends worse off than staying away (parts of 6 to 34; the closest keeps 4 of a gain of 27) | 285 / 274 / 283 |
| the buyers, in proportion to what the pivot payment leaves them of their stated worth: the covered rule | 0.36 % of the surplus with opus (99.64 % kept), none with the other two | neither | 282 / 277 / 127 |

**Reading of the table (planned paragraph).** The two rules that charge the buyers differ in what a reader of the rule can see. Under the proportional share a lower statement lowers the buyer's own part, and opus says so in its reasons ("shrinking the stated surplus that sets our share of any supplier-payment shortfall"): it states a worth below the true one in 159 of 286 cases, 12 of them gain (all in the 5 rounds where the pivot rule is short), 5 lose. Under equal parts a buyer's part does not depend on its own stated worth as long as the award stays the same; no statement of any model gains, and of the 160 statements of a grid for the 29 buyers of the 5 short rounds none gains, against 35 under the proportional share (in the other 35 rounds no statement can gain under either rule: without a shortfall at the true orders the payment is at least the pivot payment and equals it at the truth). Neither rule makes truth dominant, and by Proposition 2 no efficient, voluntary rule that collects more than the pivot rule can. So what the fee row reports is behaviour and a grid, not a guarantee: a buyer's part also depends on what the others pay, and a model that searched for it might find a statement that gains. [Argument aus den Formeln, an keinem Beispiel geprüft.]

**What is not claimed.** That a fee in equal parts is incentive compatible; that the result holds for other models, other wordings or repeated play; that 40 drawn rounds of one generator stand for an application. One run per case under these three rules.

## Fragen an den Leser

1. Trägt jede Zahl der Vorlage ihre Quelle, und steht sie dort so (Wert, Bezugsgröße, Einheit)?
2. Wo behauptet ein Satz mehr, als die genannte Messung hergibt (Stärke der Wörter, Verallgemeinerung, Ursache)?
3. Ist die Aussage zu Proposition 2 richtig gebraucht (Wortlaut in Abschnitt 4 des Entwurfs, Absatz „The deficit“)?
4. Was würde ein Gutachter von JAAMAS an Hauptaussage, Zusammenfassung und Tabelle 4 als Erstes beanstanden?
5. Fehlt eine naheliegende Gegenerklärung für den Unterschied zwischen Gebühr und anteiliger Regel?

