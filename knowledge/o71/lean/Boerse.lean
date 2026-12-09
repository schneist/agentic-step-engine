/-!
# Börse: Sätze B1 bis B3 zur Abrechnung, maschinell geprüft

Zu `knowledge/o71/theorie.md`, Abschnitt „Börse: Sätze zur Abrechnung“. Nur der Kern von Lean 4, ohne Mathlib.
Geprüft mit Lean 4.36.0: `lean Boerse.lean` endet mit Exit 0 und nennt für jeden Satz nur die üblichen Axiome
(`propext`, `Quot.sound`, bei B3 `Classical.choice`), kein `sorryAx`.

Das Modell ist abstrakt. `X` sind die Zuteilungen, `feasX` sagt, welche zulässig sind. Für einen Auftraggeber b:
`v x` ist sein Wert von x, `others x` der Überschuss aller anderen in x, also Σ_{a≠b} v_a(x) − c(x); der Überschuss
ist `v x + others x`. `Y` sind die Zuteilungen ohne die Aufträge von b, `wY` ihr Überschuss, `wY y0` mit einem
besten `y0` ist W_−b. Zahlung nach Verdrängung: p_b = W_−b − others(x*). Beträge sind ganze Zahlen (Cent), wie im
Code.

Was hier NICHT bewiesen ist: dass die Räumung in `auction/exchange.py` die Annahmen erfüllt. Jede Annahme über die
Gestalt der Zuteilungen steht als Hypothese im Satz (`hembed`, `hrestrict`, `hremove`, `hadd`) und entspricht einem
Satz im Prosabeweis („ist auch mit b zulässig“, „ist ohne b zulässig“, „die Preise sind additiv“). Dass der Löser
wirklich ein größtes W findet, ist ebenfalls Hypothese (`hopt`, `hy0opt`).
-/

namespace Boerse

/-- **Satz B1.** Was die anderen auch melden (fest in `others` und `wMinus`): Der Nutzen bei einer beliebigen
Meldung `r` ist höchstens der Nutzen bei der wahren Meldung `v`. `choose r` ist die Zuteilung, die die Räumung bei
der Meldung `r` wählt: zulässig und mit größtem gemeldetem Überschuss. -/
theorem b1 {X : Type} (feasX : X → Prop) (others : X → Int) (wMinus : Int)
    (choose : (X → Int) → X)
    (hfeas : ∀ r, feasX (choose r))
    (hopt : ∀ r y, feasX y → r y + others y ≤ r (choose r) + others (choose r))
    (v r : X → Int) :
    v (choose r) - (wMinus - others (choose r)) ≤ v (choose v) - (wMinus - others (choose v)) := by
  have h := hopt v (choose r) (hfeas r)
  omega

/-- **Satz B2, erster Teil.** p_b ≤ v_b(x*). `embed y`: die Zuteilung ohne b, als Zuteilung mit b gelesen (seine
Aufträge bleiben unerledigt); sie ist zulässig, b hat darin den Wert 0, die anderen denselben Überschuss. -/
theorem b2_zahlung_hoechstens_wert {X Y : Type} (feasX : X → Prop) (feasY : Y → Prop)
    (v others : X → Int) (wY : Y → Int) (embed : Y → X)
    (hembed : ∀ y, feasY y → feasX (embed y) ∧ v (embed y) = 0 ∧ others (embed y) = wY y)
    (xs : X) (hopt : ∀ x, feasX x → v x + others x ≤ v xs + others xs)
    (y0 : Y) (hy0 : feasY y0) :
    wY y0 - others xs ≤ v xs := by
  have ⟨hf, hv, ho⟩ := hembed y0 hy0
  have h := hopt (embed y0) hf
  omega

/-- **Satz B2, zweiter Teil.** Bleiben die Aufträge von b in x* unerledigt, zahlt b 0. `restrict x`: eine Zuteilung,
in der b nichts bekommt, als Zuteilung ohne b gelesen. -/
theorem b2_unerledigt_zahlt_null {X Y : Type} (feasX : X → Prop) (feasY : Y → Prop)
    (v others : X → Int) (wY : Y → Int) (embed : Y → X)
    (hembed : ∀ y, feasY y → feasX (embed y) ∧ v (embed y) = 0 ∧ others (embed y) = wY y)
    (unserved : X → Prop) (restrict : X → Y)
    (hrestrict : ∀ x, feasX x → unserved x → feasY (restrict x) ∧ wY (restrict x) = others x ∧ v x = 0)
    (xs : X) (hxs : feasX xs) (hopt : ∀ x, feasX x → v x + others x ≤ v xs + others xs)
    (y0 : Y) (hy0 : feasY y0) (hy0opt : ∀ y, feasY y → wY y ≤ wY y0)
    (hu : unserved xs) :
    wY y0 - others xs = 0 := by
  have h1 := b2_zahlung_hoechstens_wert feasX feasY v others wY embed hembed xs hopt y0 hy0
  have ⟨hf, hw, hv⟩ := hrestrict xs hxs hu
  have h2 := hy0opt (restrict xs) hf
  omega

/-- **Satz B3 für einen Auftraggeber.** Bei additiven Preisen zahlt b mindestens die Stückpreise `cb` seiner
eigenen Stufen. `remove x`: x ohne die Aufträge von b; zulässig ohne b, und der Überschuss ist mindestens der der
anderen plus die Stückpreise von b, die wegfallen (hier steckt die Additivität). „Mindestens“, nicht „gleich“: Mit
Plätzen rücken die Läufe der anderen nach, wenn die von b fehlen, und ihre Wartekosten können nur sinken
(Gegenprüfung 9.12.; vorher stand hier eine Gleichung, die mit Plätzen nicht gilt). -/
theorem b3_zahlung_mindestens_stueckpreise {X Y : Type} (feasX : X → Prop) (feasY : Y → Prop)
    (others : X → Int) (wY : Y → Int) (cb : X → Int) (remove : X → Y)
    (hremove : ∀ x, feasX x → feasY (remove x) ∧ others x + cb x ≤ wY (remove x))
    (xs : X) (hxs : feasX xs)
    (y0 : Y) (hy0opt : ∀ y, feasY y → wY y ≤ wY y0) :
    cb xs ≤ wY y0 - others xs := by
  have ⟨hf, hw⟩ := hremove xs hxs
  have h := hy0opt (remove xs) hf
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

/-- **Satz B3.** Bei additiven Preisen decken die Zahlungen der Auftraggeber die Zahlungen an die Anbieter:
c(x*) ≤ Σ_b p_b. `L` ist die Liste der Auftraggeber, `hadd` die Additivität: c(x) ist die Summe der Stückpreise
der Stufen der einzelnen Auftraggeber. -/
theorem b3 {B X : Type} {Y : B → Type} (L : List B) (feasX : X → Prop) (feasY : ∀ b, Y b → Prop)
    (others : B → X → Int) (wY : ∀ b, Y b → Int) (cb : B → X → Int) (cost : X → Int)
    (remove : ∀ b, X → Y b)
    (hremove : ∀ b x, feasX x → feasY b (remove b x) ∧ others b x + cb b x ≤ wY b (remove b x))
    (hadd : ∀ x, cost x = (L.map (fun b => cb b x)).sum)
    (xs : X) (hxs : feasX xs)
    (y0 : ∀ b, Y b) (hy0opt : ∀ b y, feasY b y → wY b y ≤ wY b (y0 b)) :
    cost xs ≤ (L.map (fun b => wY b (y0 b) - others b xs)).sum := by
  rw [hadd xs]
  exact summe_mono L _ _ (fun b =>
    b3_zahlung_mindestens_stueckpreise feasX (feasY b) (others b) (wY b) (cb b) (remove b)
      (hremove b) xs hxs (y0 b) (hy0opt b))

end Boerse

#print axioms Boerse.b1
#print axioms Boerse.b2_unerledigt_zahlt_null
#print axioms Boerse.b3
