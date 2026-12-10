---
type: review
title: "Gegenprüfung JAAMAS: Zieht die Geschichte?"
status: draft
updated: 2026-12-09
topic: O#71
---

Auftrag des Nutzers (9.12.): nach der Prüfung auf Richtigkeit ([gegenpruefung-jaamas.md](gegenpruefung-jaamas.md)) auch eine Durchsicht, wie anziehend die Geschichte des Artikels ist. Zwei Wege wie dort: ein Helfer dieser Sitzung als unabhängiger Leser (Herausgeber, eiliger Forscher, Praktiker), sein Bericht steht unten wörtlich; und die Sitzung, die seine Vorschläge nachgerechnet hat, soweit das ohne Modellaufrufe ging. Der Bericht ist Ausgabe eines Modells, keine Anweisung.

## Urteil der Sitzung

Die Geschichte der Entwürfe zieht nicht. Ihr Haken („Anreiz, nicht Rechnung“) ist ungemessen, ihre Überraschung („unter die Warteschlange“) trifft eines von vier Modellen, und „1785 von 1785 wahr“ ist nach der eigenen Literaturliste erwartbar. Der Leser gibt 4, 4 und 3 von 10 Punkten.

Es gibt eine bessere, und sie steckt in dem, was heute gemessen wurde: **Was ein Agent meldet, hängt davon ab, was die Meldung kostet.** Kostet sie nichts, wird übertrieben; kostet sie das Gebot, wird gekürzt; kostet sie die Verdrängung, ist sie wahr. Drei Regeln, drei Richtungen, dieselben Modelle, dieselben Fragen. Das ist der Vorschlag C des Lesers („The Price of Asking“).

## Was die Sitzung nachgerechnet hat

| Vorschlag des Lesers | Probe | Ergebnis |
|---|---|---|
| C: Wer fragt, ohne zu bepreisen, bekommt überhöhte Antworten | Versuch 45: 595 Auftraggeber, 80 Runden, 3 Modelle, Abrechnung zu Listenpreisen mit Decke | opus meldet in 427 von 595 Fällen einen Wert über dem wahren, sonnet in 292, haiku in 22 (haiku meldet in 544 die eigenen Aufträge). Im Mittel 663,7 % (opus), 439,7 % (sonnet), 129,2 % (haiku) des wahren Werts. Gemeinsam 98,85 %, 97,56 %, 99,94 % des Optimums: Der Verlust ist klein, bei den stärkeren Modellen 30,6 und 64,9 % dessen, was die Börse über der Warteschlange gewinnt. |
| D: Wahrheitsgemäße Regeln sparen Denken | Ausgabe-Tokens je Aufruf aus `round42/serie.json` und `round44/serie.json`, je 595 Aufrufe | Zahlung des Gebots zu Pivot: haiku 3366 zu 614 (5,48-fach), sonnet 1041 zu 295 (3,53-fach), opus 995 zu 229 (4,36-fach; am 10.12. berichtigt, 4,34 war der Quotient der gerundeten Mittel, `agents/tokens.py` in auction), Gemini 1641 zu 648 (2,53-fach). Kosten: 2,84-, 1,65- und 1,71-fach. Der Leser kannte nur die Zahl für Gemini; es gilt für alle vier. |
| A: Gemischte Runden könnten Zahlung des Gebots brechen | Versuch 46, aus den Antworten von Versuch 42 neu zusammengesetzt, 240 Ziehungen | Gemischt 96,06 %, die Modelle allein im selben Gewicht 96,34 %. Mischen schadet kaum zusätzlich. Ein opus unter haiku senkt aber den Überschuss (91,77 % gegen 92,81 %, 79 Runden); ein haiku unter opus kostet einen Punkt (98,23 % gegen 99,24 %). |
| B: Nicht das Kürzen schadet, sondern die Streuung | Versuch 46: alle melden denselben Anteil ihres Werts | **Widerlegt in dieser Form.** Gleichmäßig auf 3/10 gekürzt bleiben 64,89 % des Überschusses (mit gekürzten Zeitkosten 74,52 %), auf 5/10 89,56 %. Die Modelle melden im Mittel 30 bis 36 % und verlieren nur 0,8 bis 2,6 %. Sie kürzen also nicht um einen Anteil, sondern zum Preis hin: der gemeldete Wert liegt im Median beim 1,22- (sonnet), 1,36- (haiku) und 1,57-fachen (opus) der billigsten Listenkosten des Auftrags. |
| F: Warum sollte ein Betreiber Pivot wählen? | `round43/listenpreis.json`, `round42/serie.json` | Pivot lässt der Börse 9 021 von 367 915 (2,45 %), Zahlung des Gebots 13,4 bis 37,1 %. Die Frage steht, der Artikel beantwortet sie nicht. |

Die Vermutung aus dem Nachtrag der Richtigkeitsprüfung („kürzen alle ähnlich, bleibt die Reihenfolge erhalten“) ist damit geprüft und falsch: Gleichmäßiges Kürzen wirft Aufträge hinaus, deren gekürzter Wert unter dem Preis liegt.

## Empfehlung der Sitzung

1. **Rahmen C.** Die Serie zu Versuch 45 steht: Übertreiben bei den zwei stärkeren Modellen, Wahrheit beim kleinsten. Die Richtungen stimmen (kostenlos: hinauf; Gebot: hinunter; Pivot: wahr), aber der Schaden ist klein: 1,15 bis 2,44 % des Überschusses. Die ehrliche Überschrift ist deshalb nicht „Fragen scheitert“, sondern „ob ein Agent eine kostenlose oder bezahlte Abweichung nutzt, hängt vom Modell ab; unter Pivot hängt nichts davon ab“.
2. **D als zweites Bild:** Unter Pivot brauchen alle vier Modelle ein Viertel bis ein Halb der Ausgabe-Tokens, und das starke Gemini-Modell verlangt nur unter Zahlung des Gebots ein Rechenwerkzeug.
3. **A als Satz der Garantie**, nicht als Überschrift: Unter Pivot ist das Ergebnis dasselbe, welches Modell auch bietet. „Geschick“ ist das falsche Wort (das billigste Gemini-Modell liegt bei opus).
4. **F offen beantworten:** Die Unabhängigkeit vom Modell bezahlt der Betreiber mit seiner Einnahme. Das gehört in die Diskussion, mit den Zahlen oben.
5. **Kürzen**, wie der Leser vorschlägt: Sätze 1 bis 3 zu einer Proposition mit Beweis im Anhang; der Fehlbetrag in einen Absatz; Versuche 36 und 37 und die gedeckte Pivot-Regel hinaus; das Edgeworth-Beispiel in die Grenzen; Tabelle 1 durch ein Bild mit Intervallen ersetzen.

Was das nicht heilt: ein Lauf je Fall, ein Kommandozeilenwerkzeug mit eigenem Systemtext, keine neue Theorie. Der Leser sieht den Artikel damit als Workshop-Beitrag oder Vorabdruck; als Zeitschriftenartikel erst mit Wiederholungen, einem dritten Anbieter, einem zweiten Löser auf den 80 Runden und dem Prioritätsmenü als Vergleich.

## Prüfvermerk

- Tokens, Versuch 46 und die Probe zu Versuch 45: von der Sitzung am 9.12. gerechnet (`agents/mischung.py`, `agents/melden_gross.py` in auction; die Zahlen zur Marge aus einem Skript im Verlauf der Sitzung).
- Nicht nachgeprüft: die Punktzahlen und Einschätzungen des Lesers; seine Angabe zu den Kosten der Fallen-Aufrufe.

## Bericht des Lesers (wörtlich)

### 1. Verdict on the story as drafted

The hook is "the exchange's advantage lies in the incentive, not the computation". Its decisive leg ("cannot elicit them") is unmeasured, so the abstract's punchline is an assertion. The one real surprise, "pay-as-bid falls below a FCFS queue", holds for one of four models. "1785 of 1785 truthful" reads as expected: the draft's own related work (Mehta; Zhu, Shah, Parkes) already has frontier models truthful under second-price rules. I would not read past the abstract unless I worked on exactly this.

| Reader | Score | Reason |
|---|---|---|
| Handling editor | 4 | In scope and topical, but textbook theory, a definitional 100 % and an unmeasured headline invite a desk reject or a "major, unlikely" review. |
| Skimming researcher | 4 | The title is opaque and the abstract spends four sentences on mechanism plumbing before one checkable surprise. |
| Practitioner | 3 | A MILP exchange gaining 3.76 % over a queue the correctness review calls a straw man is no reason to build anything. |

### 2. Candidate storylines

| # | Headline | Title | Figure 1 | Now | Biggest lift |
|---|---|---|---|---|---|
| A (i) | Under pivot the outcome does not depend on which model bids; under pay-as-bid it does, unpredictably. | *Model-Proof Mechanisms: Strategy-Proofness as Robustness to the Bidding Agent* | Surplus per model with intervals: pivot flat at 100, pay-as-bid scattered 92.8–99.2, queue line at 96.24. | 6 | Mixed-model rounds. |
| B (new) | Pay-as-bid fails through disagreement about how much to shade, not through shading. | *Not the Lie but the Spread* | Per round: within-round spread of stated/true (haiku 68.3 points against 22.0–23.5) versus surplus lost. | 5, could reach 7 | The uniform-share counterfactual the review proposes, needing no model calls. |
| C (iii) | Free words inflate, priced words shrink, pivot words are true. | *The Price of Asking* | Stated/true ratio per rule and model (asking [X] > 100 %, pay-as-bid about 33 %, pivot 100 %), surplus beneath. | 3, could reach 8 | The running trial. |
| D (ii) | Truthful rules are cheap to play. | *Strategy-Proofness Saves Thinking* | Reasoning tokens and tool requests per rule and model. | 4 as headline, 8 as Figure 2 | Per-rule tokens for the three Claude models, plus a tools-allowed arm. |
| E (iv) | Do models understand VCG or recall it? | *Recognise or Derive* | Trap: share truthful and share naming VCG, per model. | 4 | The trap on Gemini, plus a trap that rewards overstating. |

- **A:** "Skill" is the wrong word. The cheapest Gemini model ties opus, so say "which model". Three of four models lose under 3 %, so the effect is real but small.
- **A, mixed rounds (inferred):** buyers answer without seeing the others, so mixed rounds could probably be recombined from the stored statements without new calls. If mixing models breaks pay-as-bid where each model alone is fine, that becomes the headline.
- **B:** this is currently a guess in the files (the review marks it "Vermutung").
- **C:** the outcome is open. Haiku copies the truth in 198 of 594 cases where it earns nothing, so models may not exploit a free lie. Both outcomes are publishable, so the authors should commit to reporting either. The trial also answers the "they just copy" objection.
- **D:** the evidence is thin and scattered.
  - The 2.8x is thinking tokens (556 against 1539 per call) for one model, the smallest Gemini.
  - The shell requests are another model on 16 cases from 2 rounds; 19 of the 30 refused calls only checked that Python exists.
  - The Claude models ran with tools withheld, so they cannot show tool-seeking. I found no pivot-versus-pay-as-bid token split for them; the only Claude data point is trap calls costing 2–3 times plain pivot calls.
  - About 1000 extra tokens is trivial against the work being auctioned, but "the strongest model wanted Monte Carlo to bid" is the most memorable sentence available.
- **E:** the design is Mehta's, the haiku reading is contested, and it covers three models of one provider. It is a section, not a paper.

**The uncomfortable story (F)** that a referee will raise: on 80 rounds the pivot exchange keeps 2.45 % of surplus, while pay-as-bid keeps 13–37 % and costs at most 2.6 % efficiency with three of four models. Why would an operator choose pivot? The draft must answer this ("robustness is paid for by the operator"), or it will be answered for it.

### 3. What is boring or off-putting, and what to cut

- **Title:** "Paying for Displacement" is unrecognisable as the Clarke pivot, and "Truthful" presents a definitional result as a finding.
- **Abstract:** the first three sentences are a specification list; "The proofs are checked in Lean" covers one-line arithmetic; "we show that no … rule has a smaller deficit" is a known corollary.
- **Theorems 1–3 in the main text:** "the framework is new, the argument is not" is self-defeating. Make it one proposition with proofs in an appendix.
- **Deficit thread** (4.3, 6.4, 7.4, pivot at list prices): it is 0.11 % of surplus on your own rounds. One paragraph.
- **Edgeworth example (4.4):** it undermines the assumption it is meant to justify. One sentence in the limitations.
- **Cut outright:** trial 37 (separates nothing, by the draft's own admission), trial 36 (one run), pivot-covered (indifference, not harm), and 7.3 with the lot-size formula.
- **"100 % of the optimum" and "weakest model":** the first is true by construction, the second is contradicted by the Gemini result.
- **Table 1:** eight settings by six columns with mixed decimals and no intervals. Replace with one figure.
- **Vocabulary:** "places", "own orders", "resting point", "stated less wherever that pays". Use "machines", "truthful report", "pure equilibrium". Remove "Trial 41 and 42" from the prose.
- **Contribution 1:** nobody will cite the bid language. Make it a setup section.

### 4. Recommended story

C as the frame, with A and B as mechanism and D as Figure 2. If the running trial shows no overstatement, fall back to A plus B.

**Title:** *The Price of Asking: What LLM Agents Report When Their Words Are Free, Charged, or Pivotal*

**Abstract sketch** (about 125 words):

> LLM agents increasingly report their own priorities to the systems that schedule them. We ask what they report when the report has a price. On 80 scheduling rounds with 595 buyers, four models from two providers face three rules. When a coordinator asks and charges only list prices, they overstate (mean [X] % of true worth; surplus [X] %, against 96.2 % for a queue) [X]. Under pay-as-bid three of four shade to 30–36 %; surplus ranges from 92.8 to 99.2 % by model, not by price tier, and tracks how unevenly a population shades [X]. Under Clarke-pivot payments all 2380 reports are truthful, with about a third of the reasoning tokens [X: one model so far] and no tool requests [X: one model, 16 cases]. Only the pivot rule makes the outcome independent of which model shows up, also in mixed populations [X].

### 5. Ceiling

As it stands this is a workshop paper or arXiv preprint: one run per case, a coding-agent CLI with a hidden system prompt, no theory contribution, and a core ingredient (LLMs truthful under second-price rules, the trap) that is prior work.

It becomes a credible JAAMAS submission as an empirical behavioural-mechanism-design paper, likely still a major revision, if it adds:
- the asking arm;
- repeated runs with intervals;
- a third provider or an open model;
- certified optima on the 80 rounds;
- a priority-menu baseline;
- an answer to F.

My advice (inferred): post a preprint with story C quickly and aim for a conference-length version first. The related-work list shows the area moves faster than a journal's review cycle.
