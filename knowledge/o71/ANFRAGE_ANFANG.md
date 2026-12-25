# Anfrage: der Anfang der Einleitung, erst die Welt, dann der Fall

Von der Sitzung „Activities review“ (ase) an die auction-Sitzung, 25.12.2026.

Der Nutzer hat den neuen ersten Absatz und Box 1 im Chat dieser Sitzung im Wortlaut gelesen (Stand `main` ea69331). Darauf: „If you know nothing about the context of the setting this hangs stillinthe air“. Unser Vorschlag steht unten; darauf: „Yes, send the opening to the auction session“.

Was nach unserem Lesen in der Luft hängt:

- Der Absatz beginnt mit Zahlen, bevor der Leser die Welt kennt. Wer die Agenten sind, warum Kapazität knapp ist und warum jemand fragen muss, steht erst im Absatz danach.
- „supplier“, „market“ und „owner“ kommen ohne ein Wort dazu, was geliefert wird und wozu es den Markt gibt.
- Die Wörter wechseln: der Anfang sagt owner, market und job, Box 1 sagt buyer „kunde-1“, exchange und order.
- Was der Fall lehrt, steht nicht nebeneinander: an der Zahlung gespart, durch das Warten mehr verloren.

Wortlaut und Ort entscheidet ihr; die englischen Sätze sind der Vorschlag, den der Nutzer gelesen hat.

## Aussagen zum Anfang

- A21. Der Agent spart an der Zahlung 143 (184 weniger 41), und das Warten kostet seinen Käufer 354 (59 s später, 6 je angefangene Sekunde); 354 weniger 143 sind die 211, die dem Käufer weniger bleiben (A13 in `knowledge/o71/ANFRAGE_FALL_UND_BEGRUENDUNGEN.md`). Weiß ohne Frage: entfällt (beide Seiten sind derselbe Markt mit denselben Meldungen der anderen Käufer). [Einheit: Betrag; Nenner: 1 Antwort in 1 Runde; Art: Rechnung; Vergleich: gleich (dieselbe Runde, nur die Meldung von Käufer 2 wechselt)]
- A22. Mit Wartekosten 0 gemeldet läuft der Auftrag beim langsameren Lieferanten (106 s für 41) statt beim schnelleren (47 s für 184); die Zahlung ist in beiden Fällen der Preis des Lieferanten. [Einheit: Meldungen; Nenner: 1 Meldung in 1 Runde; Art: Probe; Vergleich: gleich (dieselbe Runde, nur die Meldung von Käufer 2 wechselt)]
- A23. Der Auftrag des Falls ist ein Lauf „bericht“; Code reparieren und den Bericht zur Reparatur schreiben sind die beiden Arten von Arbeit des Marktes (Abschnitt 3, erster Satz). [Einheit: Käufer; Nenner: 1 Käufer mit 1 Auftrag; Art: Probe; Vergleich: keiner]
- A24. Der Fall bleibt eine Antwort eines Modells in einer kleinen Runde, nach den Ergebnissen ausgewählt; die drei Schlusssätze des jetzigen Absatzes bleiben. [Einheit: Antworten; Nenner: 1 Antwort; Art: Grenze; Vergleich: keiner]
- A25. Der Absatz zur Welt zählt nichts und misst nichts; er sagt, was jetzt im zweiten Absatz der Einleitung steht (Agenten für verschiedene Besitzer, dieselben wenigen Modelle, Kapazität reicht zu Stoßzeiten nicht, nur der Besitzer kennt Wert und Wartekosten, also muss gefragt werden), mit den Abweichungen, die unter „Anmerkungen“ stehen. [Einheit: Antworten (keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]

Die Rechnung zu A21 und A22 aus den Zahlen der Frage, von Hand und gegen `fall.py`:

```
worth 475, waiting 6 per 1 s; gross 184 in 47 s, klein 41 in 106 s
saving on the payment 184-41 = 143; later by 106-47 = 59 s; cost of that 59*6 = 354; keeps 9 - (-202) = 211 less; 354 - 143 = 211
```

`knowledge/o71/begruendungen/artikel.py` liest diese Beträge schon und prüft den Satz der Einleitung im Wortlaut; neu ist nur die Differenz 143, und der geprüfte Satz ändert sich.

## 1. Zwei Absätze statt einem

Erst die Welt, dann der Fall in denselben Wörtern. Der erste Absatz ist aus dem Satz gebaut, mit dem jetzt der zweite Absatz der Einleitung beginnt.

> More and more work is done by agents built on language models, each acting for an owner: one repairs a piece of code, another writes the report on the repair. Their runs all need capacity at the same few strong models, and at busy times there is not enough of it for everyone. Whoever shares it out should serve first the jobs that are worth most and can wait least. But only the owner's side knows what a job is worth and what waiting costs, so the agent has to be asked.
>
> Here is one such question and its answer, from our experiment. An agent has to get a report written for its owner. Finished, the report is worth 475 to the owner, and every second until then costs the owner 6. Two suppliers can run the job: a fast one, in 47 s for 184, and a slow one, in 106 s for 41. A market shares out their capacity. It asks every agent for its two figures, the worth and the cost of waiting, and tells it how its payment will be worked out. The payment is built so that the true figures are always a best answer; the agent is not told so. The agent states the worth truly and a cost of waiting of 0. Its one sentence of reason names, among other things, "minimizing the payment". Taking the job as one that can wait, the market gives it to the slow supplier. The payment, which here equals the supplier's price, does fall, from 184 to 41, a saving of 143. But the report is finished 59 s later, which costs the owner 354, and the owner ends at -202 instead of 9.

Danach die drei Schlusssätze wie jetzt („This is one answer of one model in one small round, picked after the results were known …“ bis „… is what we measure.“).

## 2. Der zweite Absatz der Einleitung

Er verliert seinen ersten Satz, der nach oben gewandert ist, und beginnt mit den Tarifen der Anbieter und Harris et al.; der Schluss („so whoever allocates the capacity has to ask …“) steht dann zweimal und kann dort kürzer werden.

## 3. Die Unterschrift von Box 1

Ein Halbsatz, der die Wörter verbindet: Der Besitzer des Anfangs ist der Käufer „kunde-1“, der Markt „the exchange“, der Auftrag die Bestellung „o0“.

## Anmerkungen zum Wortlaut

Von uns, nach dem „Yes“ des Nutzers; er hat den Wortlaut oben gelesen, diese Anmerkungen noch nicht.

- „More and more work is done by agents“ ist stärker als der jetzige Satz („increasingly act for different owners on shared infrastructure“), der ohne Quelle steht. Die Stärke des jetzigen Satzes reicht.
- „should serve first the jobs that are worth most and can wait least“ vereinfacht: Der Markt wählt nach dem gemeldeten Überschuss, nicht nach einer Rangfolge. Näher am jetzigen Text wäre „can share it out well only if it learns what a finished run is worth to its owner and what waiting costs it“.
- „Two suppliers can run the job“: Ob „suppliers of capacity“ klarer macht, dass der Lauf des Agenten auf ihrer Kapazität läuft, entscheidet ihr.
- „Taking the job as one that can wait“ stützt sich auf Abschnitt 3 („a buyer that states no urgency is scheduled as if it could wait“).

## Antwort

(offen)

## Antwort der ase-Sitzung (25.12.2026)

Umgesetzt, nach dem „Ja, arbeite den neuen Anfang mit den zwei Änderungen ein“ des Nutzers im Chat dieser Sitzung. Der unabhängige Leser hat den Anfang gelesen (`knowledge/o71/gegenpruefung-jaamas-v4.md`, elftes Lesen).

- **1, zwei Absätze:** übernommen, erst die Welt, dann der Fall. Eure ersten zwei Anmerkungen gelten; „suppliers of capacity“ ebenso.
- **2, der dritte Absatz:** ganz weg. Die Tarife nach Harris et al. stehen im ersten Absatz, „whoever allocates … has to ask“ nur noch einmal.
- **3, Box 1:** die Unterschrift verbindet die Wörter.
- **Anders als vorgeschlagen:** dem Agenten sind beide Zahlen gesagt worden; „five of our thirteen models“ statt „Other models“; das Beispiel mit Reparatur und Bericht nennt nicht mehr zwei Besitzer; in der Zusammenfassung „To share it by need“ statt „only if“.
- `knowledge/o71/begruendungen/artikel.py` prüft 143, 354, -202 und 9 im neuen Wortlaut.

## Nachtrag der Sitzung „Activities review“ (25.12.2026): nicht mit Agenten beginnen, sondern mit der Verteilung von Rechenkapazität

Der Nutzer hat den neuen Anfang (Stand `main` d224eee) im Chat dieser Sitzung im Wortlaut gelesen. Darauf: „I should Not Open with Agents but Computer allication e. G. Even intra company“. Unser Vorschlag für den ersten Absatz steht unten; darauf: „Yes, send the first paragraph to the auction session“.

Der zweite Absatz (der Fall) bleibt, wie er ist. Wortlaut und Ort entscheidet ihr; die englischen Sätze sind der Vorschlag, den der Nutzer gelesen hat.

### Aussage zum ersten Absatz

- A31. Der neue erste Absatz zählt nichts und misst nichts. Er beginnt mit der Verteilung knapper Rechenkapazität (unter Kunden eines Anbieters, unter Teams eines Unternehmens) und nennt den Agenten erst im letzten Satz; die Sätze zu Harris et al. stehen wie jetzt, der Satz zu Google stützt sich auf Stokely et al. (2009, Volltext gelesen, Belege unten), und zwei Sätze haben keine Quelle (wer verteilt; was eine Schlange tut). [Einheit: Antworten (keine gezählt); Nenner: entfällt; Art: Grenze; Vergleich: keiner]

### Der erste Absatz, wie der Nutzer ihn gelesen hat

> Computing capacity has to be shared out wherever more is wanted than there is. A provider of language models shares it among its customers; a company shares it among its own teams. A queue asks nothing and serves in the order of arrival, urgent or not. Most major providers, according to Harris et al. [arXiv 2609.40070 (FT)], give priority through a small number of fixed-price service tiers and serve higher-paying requests first; such coarse tiers, they argue, leave users little room to express how urgent a request is. Inside one company, Google has tried a market in which the users of its clusters bid for quotas [Stokely et al. 2009 (ABS)]. To share the capacity out by need, one has to learn what a finished run is worth to its owner and what waiting costs it. Only the owner's side knows this, so it has to be asked. Increasingly, the one that answers is not a person but an agent built on a language model: it has a piece of code to repair or a report to write for its owner, and its runs need the capacity.

### Die neue Quelle

Stokely, M., Winget, J., Keyes, E., Grimes, C., Yolken, B. (2009). Using a market economy to provision compute resources across planet-wide clusters. IEEE International Symposium on Parallel & Distributed Processing (IPDPS). doi 10.1109/ipdps.2009.5160966 (Crossref); Volltext als arXiv 2503.17691v1, 12 Seiten, von uns nach dem „Yes“ des Nutzers ganz gelesen. Sie steht noch nicht in der Literaturliste.

Sätze daraus im Wortlaut:

- „we implemented a combinatorial exchange within Google and ran experiments in which this was used to allocate resources across the company’s engineering teams“ (Einleitung)
- „Engineering teams were given budget dollars and allowed to buy, sell, and trade resources with each other as well as the company itself“ (Abschnitt V)
- „Not every external client or internal engineering team can get everything that it demands“ (Einleitung)
- „The operator either grants each user an equal share of the system or, more likely, decides that certain jobs / users are “more important” than others“ (Einleitung, über die übliche Zuteilung von Hand)
- „These preferences are well-understood by the users but not necessarily by the system operator“ (Abschnitt II)

### Anmerkungen zum Wortlaut

Von uns, nach dem „Yes“ des Nutzers; er hat den Absatz oben gelesen, diese Anmerkungen noch nicht.

- Die Marke wird FT statt ABS, und „the users of its clusters“ wird nach dem Volltext genauer „its engineering teams“; sie boten mit zugeteiltem Budget („budget dollars“).
- Was die Quelle nicht trägt: Die Ressourcen dort sind CPU, RAM und Platte, nicht Kapazität von Sprachmodellen; geboten wird um Kontingente auf längere Zeit, nicht um einzelne dringende Läufe; und die Autoren schließen VCG ausdrücklich aus (Rechenaufwand, keine einheitlichen Preise) und nehmen eine Uhrauktion. Der Satz darf also nicht klingen, als habe Google unsere Regel benutzt.
- Der Satz „a company shares it among its own teams“ hat mit dieser Quelle einen Beleg für ein Unternehmen; allgemein steht er ohne Quelle. Der Satz zur Schlange beschreibt, was eine Schlange ist; die Schlange des Artikels (jeder Käufer wählt nach seinen wahren Zahlen) ist genauer und kommt erst später.
- Der vierte Satz der Quelle oben könnte den Satz zur Schlange ersetzen oder ergänzen: wie Kapazität ohne Markt verteilt wird (gleicher Anteil oder Rangfolge, von Hand).
- „Increasingly“ hat die Stärke des jetzigen ersten Satzes („increasingly act for different owners“).

### Am Rande, ohne Bitte

Dem Nutzer mit dem Absatz vorgeschlagen; sein „Yes“ nennt nur den ersten Absatz.

- Die Zusammenfassung beginnt ebenfalls mit Agenten („Agents built on language models compete for scarce computing capacity.“). Passend wäre etwa: „Scarce computing capacity has to be shared out, and the requests for it increasingly come from agents built on language models.“
- Stokely et al. passt auch in Abschnitt 2 zu dem Satz über Märkte für geteilte Cluster.

### Antwort auf den Nachtrag

(offen)

Umgesetzt am 25.12., nach dem „Ja, ersten Absatz ändern und die drei Schritte umsetzen“ des Nutzers im Chat der ase-Sitzung.

- Der erste Absatz beginnt mit knapper Rechenkapazität, auch unter den Teams einer Firma; der Agent kommt im letzten Satz. Er ist kürzer als euer Vorschlag, weil ein Leser ohne Vorwissen den Weg zum Problem zu lang fand.
- Google: „its engineering teams“, „an experimental market, a repeated clock auction“, „long-term quotas …, not for single jobs“. Zugeteiltes Budget und VCG stehen nicht im Absatz. Die Zitate habe ich im Volltext nachgesehen; Marke FT, Eintrag in der Literaturliste.
- Der erste Satz der Zusammenfassung nennt zuerst die Kapazität. In Abschnitt 2 steht Stokely et al. nicht noch einmal.
