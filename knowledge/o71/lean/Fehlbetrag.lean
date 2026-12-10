/-!
# Der Fehlbetrag der Zahlung nach Verdrängung ist der kleinste (Satz U)

Zu `knowledge/o71/theorie.md`, Abschnitt „Fehlbetrag als untere Schranke“. Kern von Lean 4, ohne Mathlib; geprüft
mit Lean 4.36.0.

Rahmen wie in `Boerse.lean`. Eine Groves-Regel verlangt von Auftraggeber b die Zahlung h − others(x*), wobei h nicht
von seiner Meldung abhängt (wohl von den Meldungen der anderen, die hier fest sind). Die Zahlung nach Verdrängung
ist die Groves-Regel mit h = W_−b. `z` ist die Meldung „kein Auftrag ist mir etwas wert“: Ihr Wert ist in jeder
Zuteilung 0, und die Räumung wählt dann eine für die anderen beste Zuteilung (`hz`: others(choose z) = W_−b).

Hier bewiesen: Lässt eine Groves-Regel auch den Auftraggeber mit der Meldung z freiwillig teilnehmen (Nutzen ≥ 0),
dann ist h ≤ W_−b, also jede ihrer Zahlungen höchstens die Zahlung nach Verdrängung, und die Summe der Zahlungen
höchstens die Summe der Zahlungen nach Verdrängung. NICHT hier bewiesen, sondern aus der Literatur übernommen: dass
jede Regel, die die beste Zuteilung wählt und wahre Meldungen zur besten Antwort macht, eine Groves-Regel ist.

Nachtrag 10.12.2026: `hz` gilt nur, wenn ein Auftrag ohne Wert den anderen nichts nützt (W⁰_b = W_−b). Bei einem
Rabatt auf jede Einheit gilt es nicht (Beispiel N in `knowledge/o71/anhang-a.md`). Der Beweis ohne diese Annahme
steht in `Proposition2.lean`.
-/

namespace Fehlbetrag

/-- **Satz U1.** Freiwillige Teilnahme bei der Meldung z erzwingt h ≤ W_−b. -/
theorem u1 {X : Type} (others : X → Int) (wMinus h : Int) (choose : (X → Int) → X)
    (z : X → Int) (hzero : ∀ x, z x = 0) (hz : others (choose z) = wMinus)
    (hir : 0 ≤ z (choose z) - (h - others (choose z))) :
    h ≤ wMinus := by
  have h0 := hzero (choose z)
  omega

/-- **Satz U2.** Dann ist bei jeder Meldung r die Zahlung der Groves-Regel höchstens die Zahlung nach Verdrängung. -/
theorem u2 {X : Type} (others : X → Int) (wMinus h : Int) (choose : (X → Int) → X)
    (z : X → Int) (hzero : ∀ x, z x = 0) (hz : others (choose z) = wMinus)
    (hir : 0 ≤ z (choose z) - (h - others (choose z))) (r : X → Int) :
    h - others (choose r) ≤ wMinus - others (choose r) := by
  have := u1 others wMinus h choose z hzero hz hir
  omega

/-- Summen über eine Liste erhalten ≤ gliedweise. -/
theorem summe_mono {B : Type} (L : List B) (c p : B → Int) (h : ∀ b, c b ≤ p b) :
    (L.map c).sum ≤ (L.map p).sum := by
  induction L with
  | nil => simp
  | cons b t ih =>
    have hb := h b
    simp only [List.map_cons, List.sum_cons]
    omega

/-- **Satz U3.** Über alle Auftraggeber: Die Einnahmen jeder solchen Groves-Regel sind höchstens die der Zahlung
nach Verdrängung. Bei gleichen Zahlungen an die Anbieter ist ihr Fehlbetrag also mindestens so groß. `xs` ist die
gewählte Zuteilung, `hG b` das h der Regel für b, `wMinus b` sein W_−b. -/
theorem u3 {B X : Type} (L : List B) (others : B → X → Int) (wMinus hG : B → Int) (xs : X)
    (hle : ∀ b, hG b ≤ wMinus b) :
    (L.map (fun b => hG b - others b xs)).sum ≤ (L.map (fun b => wMinus b - others b xs)).sum :=
  summe_mono L _ _ (fun b => by have := hle b; omega)

end Fehlbetrag

#print axioms Fehlbetrag.u1
#print axioms Fehlbetrag.u2
#print axioms Fehlbetrag.u3
