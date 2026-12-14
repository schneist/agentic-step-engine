/-!
# Proposition 2: Keine Regel verlangt mehr als die Zahlung nach Verdrängung

Zu `knowledge/o71/anhang-a.md`, Abschnitt A.3, Schritte 1 bis 4. Kern von Lean 4, ohne Mathlib; geprüft mit
Lean 4.36.0.

Rahmen. `X` sind die zulässigen Zuschläge, `S x` der gemeldete Überschuss der anderen in `x`. `Θ` sind die Meldungen
eines Käufers mit festen Workflows, `val s x` der Wert von `x` für den Käufer mit den Aufträgen `s`. Eine Regel
wählt zu jeder Meldung einen Zuschlag `x s` und eine Zahlung `p s`. Die Meldungen der anderen sind fest.

Annahmen an die Regel, wie im Text:
- (i) `hOpt`: der Zuschlag maximiert den gemeldeten Überschuss,
- (ii) `hIC`: die wahre Meldung ist eine beste Antwort,
- (iii) `hIR`: wer die Wahrheit meldet, hat mindestens 0.

Annahmen an die Aufträge: Zu den wahren Aufträgen gibt es den Strahl `ray l` (alle Beträge mal `l`, `0 ≤ l ≤ 1`),
dessen Wert `l * v x` ist. Zum zögernden Käufer aus Schritt 3 (Wert 0, Wartekosten `w` je Periode) gibt es den
Strahl `ray' l` mit Wert `l * v' x`. `done x` heißt: In `x` wird ein Auftrag des Käufers ausgeführt. Dann ist
`v' x ≤ -w` (jeder Lauf braucht Zeit), sonst `v' x = 0`. `Wm` ist der beste Überschuss der anderen ohne einen
Auftrag des Käufers (W_−b), `W0` der beste mit (W⁰_b), und `w > W0 - Wm`.

Hier bewiesen (`proposition2`): Die Zahlung bei der wahren Meldung ist höchstens `Wm - S (x (ray 1))`, die Zahlung
nach Verdrängung.

Die Zahlen sind rationale (`Rat`); der Kern von Lean hat keine reellen. Gebraucht werden nur die Rechenregeln eines
geordneten Körpers und in `archimedes`, dass es zu jeder Zahl eine größere natürliche gibt. Nichts verbindet den
Lean-Text mit dem Programm: Jede Eigenschaft der Räumung geht als Annahme ein.
-/

namespace Proposition2

/-- Zu `c` und `d > 0` gibt es ein `n ≥ 1` mit `c < n * d`. -/
theorem archimedes (c d : Rat) (hd : 0 < d) : ∃ n : Nat, 0 < n ∧ c < (n : Rat) * d := by
  refine ⟨(c / d).floor.toNat + 1, Nat.succ_pos _, ?_⟩
  have h1 : c / d < (((c / d).floor + 1 : Int) : Rat) := Rat.lt_floor_add_one (c / d)
  have h2 : (c / d).floor + 1 ≤ (((c / d).floor.toNat + 1 : Nat) : Int) := by
    have := Int.self_le_toNat (c / d).floor
    omega
  have h3 : (((c / d).floor + 1 : Int) : Rat) ≤ ((((c / d).floor.toNat + 1 : Nat) : Int) : Rat) :=
    Rat.intCast_le_intCast.mpr h2
  have h4 : c / d < (((c / d).floor.toNat + 1 : Nat) : Rat) := by
    rw [Rat.intCast_natCast] at h3
    grind
  have h5 := Rat.mul_lt_mul_of_pos_right h4 hd
  rw [Rat.div_mul_cancel (Rat.ne_of_gt hd)] at h5
  exact h5

/-- Gilt `n * d ≤ c` und `n * (-d) ≤ c` für jedes `n ≥ 1`, dann ist `d = 0`. -/
theorem null_wenn_klein (c d : Rat) (h : ∀ n : Nat, 0 < n → (n : Rat) * d ≤ c ∧ (n : Rat) * (-d) ≤ c) :
    d = 0 := by
  by_cases hneg : d < 0
  · obtain ⟨n, hn, hlt⟩ := archimedes c (-d) (by grind)
    have := (h n hn).2
    grind
  · by_cases hpos : 0 < d
    · obtain ⟨n, hn, hlt⟩ := archimedes c d hpos
      have := (h n hn).1
      grind
    · grind

/-- Die Summe über ein Gitter mit Schrittweite `h`: Weicht `D` von Punkt zu Punkt um höchstens `h` mal den Zuwachs
von `g` ab, dann über `n` Schritte um höchstens `h` mal den ganzen Zuwachs. -/
theorem teleskop (D g : Nat → Rat) (h : Rat) (n : Nat)
    (hs : ∀ k, k < n → D (k + 1) - D k ≤ h * (g (k + 1) - g k) ∧ D k - D (k + 1) ≤ h * (g (k + 1) - g k)) :
    D n - D 0 ≤ h * (g n - g 0) ∧ D 0 - D n ≤ h * (g n - g 0) := by
  induction n with
  | zero => grind
  | succ m ih =>
    have hm := hs m (Nat.lt_succ_self m)
    have ih' := ih (fun k hk => hs k (Nat.lt_succ_of_lt hk))
    grind

/-- **Schritt 1.** Entlang eines Strahls wächst der Nutzen wie das Optimum:
`U(1) − U(0) = G(1) − G(0)`. `xr l` und `pr l` sind Zuschlag und Zahlung bei der Meldung `l` mal die Aufträge,
`hIC` ist (ii) und `hOpt` ist (i), beide nur für `l` und `m` zwischen 0 und 1. -/
theorem strahl {X : Type} (v S : X → Rat) (xr : Rat → X) (pr : Rat → Rat)
    (hIC : ∀ l m, 0 ≤ l → l ≤ 1 → 0 ≤ m → m ≤ 1 → l * v (xr m) - pr m ≤ l * v (xr l) - pr l)
    (hOpt : ∀ l, 0 ≤ l → l ≤ 1 → ∀ y, l * v y + S y ≤ l * v (xr l) + S (xr l)) :
    (1 * v (xr 1) - pr 1) - (0 * v (xr 0) - pr 0)
      = (1 * v (xr 1) + S (xr 1)) - (0 * v (xr 0) + S (xr 0)) := by
  -- D = U − G und g, an einer Stelle l
  let D : Rat → Rat := fun l => (l * v (xr l) - pr l) - (l * v (xr l) + S (xr l))
  let g : Rat → Rat := fun l => v (xr l)
  -- Ein Schritt der Weite h von m nach m + h
  have schritt : ∀ m h, 0 ≤ m → 0 ≤ h → m + h ≤ 1 →
      D (m + h) - D m ≤ h * (g (m + h) - g m) ∧ D m - D (m + h) ≤ h * (g (m + h) - g m) := by
    intro m h hm hh hmh
    have a1 := hIC (m + h) m (by grind) hmh hm (by grind)
    have a2 := hIC m (m + h) hm (by grind) (by grind) hmh
    have b1 := hOpt (m + h) (by grind) hmh (xr m)
    have b2 := hOpt m hm (by grind) (xr (m + h))
    simp only [D, g]
    grind
  suffices hD : D 1 - D 0 = 0 by simp only [D] at hD; grind
  apply null_wenn_klein (g 1 - g 0)
  intro n hn
  -- Gitter k/n
  have hnpos : (0 : Rat) < (n : Rat) := Rat.natCast_pos.mpr hn
  have hnh : (n : Rat) * (n : Rat)⁻¹ = 1 := Rat.mul_inv_cancel _ (Rat.ne_of_gt hnpos)
  have hhpos : (0 : Rat) ≤ (n : Rat)⁻¹ := by
    by_cases hlt : (n : Rat)⁻¹ < 0
    · have := Rat.mul_lt_mul_of_pos_left hlt hnpos
      grind
    · grind
  obtain ⟨t, ht⟩ : ∃ t : Nat → Rat, ∀ k, t k = (k : Rat) * (n : Rat)⁻¹ := ⟨_, fun _ => rfl⟩
  have t0 : t 0 = 0 := by rw [ht]; simp
  have tn : t n = 1 := by rw [ht]; exact hnh
  have tsucc : ∀ k, t (k + 1) = t k + (n : Rat)⁻¹ := by
    intro k
    rw [ht, ht, Rat.natCast_add]
    grind
  have tnonneg : ∀ k, 0 ≤ t k := by
    intro k
    induction k with
    | zero => grind
    | succ j ih => have := tsucc j; grind
  have tmono : ∀ k j, t k ≤ t (k + j) := by
    intro k j
    induction j with
    | zero => exact Rat.le_refl
    | succ i ih => have := tsucc (k + i); have e : k + (i + 1) = k + i + 1 := rfl; grind
  have tle : ∀ k, k ≤ n → t k ≤ 1 := by
    intro k hk
    have := tmono k (n - k)
    have e : k + (n - k) = n := by omega
    rw [e, tn] at this
    exact this
  have tel := teleskop (fun k => D (t k)) (fun k => g (t k)) (n : Rat)⁻¹ n (by
    intro k hk
    have s := schritt (t k) (n : Rat)⁻¹ (tnonneg k) hhpos (by have := tsucc k; have := tle (k + 1) hk; grind)
    have := tsucc k
    grind)
  simp only [t0, tn] at tel
  have kuerzen : ∀ c : Rat, (n : Rat) * ((n : Rat)⁻¹ * c) = c := by
    intro c
    rw [← Rat.mul_assoc, hnh, Rat.one_mul]
  have hn0 : (0 : Rat) ≤ (n : Rat) := Rat.natCast_nonneg
  have e1 := Rat.mul_le_mul_of_nonneg_left tel.1 hn0
  have e2 := Rat.mul_le_mul_of_nonneg_left tel.2 hn0
  rw [kuerzen] at e1 e2
  refine ⟨e1, ?_⟩
  have e3 : -(D 1 - D 0) = D 0 - D 1 := by
    clear schritt tel e1 e2 kuerzen tle tmono tnonneg tsucc
    grind
  rw [e3]
  exact e2

/-- **Schritt 3, erster Teil.** Für den zögernden Käufer lässt jeder beste Zuschlag seine Aufträge liegen, und das
Optimum ist `Wm`. `xo` ist ein bester Zuschlag bei seiner Meldung. -/
theorem zoegernd {X : Type} (v' S : X → Rat) (done : X → Prop) (w W0 Wm : Rat) (xo y0 : X)
    (hdone : ∀ y, done y → v' y ≤ -w) (hundone : ∀ y, ¬ done y → v' y = 0)
    (hW0 : ∀ y, S y ≤ W0) (hWm : ∀ y, ¬ done y → S y ≤ Wm)
    (hy0 : ¬ done y0) (hy0S : S y0 = Wm) (hw : W0 - Wm < w)
    (hopt : ∀ y, v' y + S y ≤ v' xo + S xo) :
    ¬ done xo ∧ v' xo + S xo = Wm := by
  have hnot : ¬ done xo := by
    intro hd
    have := hdone xo hd
    have := hW0 xo
    have := hopt y0
    have := hundone y0 hy0
    grind
  have := hundone xo hnot
  have := hWm xo hnot
  have := hopt y0
  have := hundone y0 hy0
  exact ⟨hnot, by grind⟩

/-- **Proposition 2.** Unter (i) bis (iii) zahlt der Käufer bei der wahren Meldung `ray 1` höchstens
`Wm - S (x (ray 1))`, seine Zahlung nach Verdrängung. -/
theorem proposition2 {X Θ : Type} (S : X → Rat) (val : Θ → X → Rat) (x : Θ → X) (p : Θ → Rat)
    -- (i), (ii), (iii)
    (hOpt : ∀ s y, val s y + S y ≤ val s (x s) + S (x s))
    (hIC : ∀ s t, val s (x t) - p t ≤ val s (x s) - p s)
    (hIR : ∀ s, 0 ≤ val s (x s) - p s)
    -- der Strahl der wahren Aufträge
    (v : X → Rat) (ray : Rat → Θ)
    (hray : ∀ l, 0 ≤ l → l ≤ 1 → ∀ y, val (ray l) y = l * v y)
    -- der zögernde Käufer und sein Strahl
    (v' : X → Rat) (ray' : Rat → Θ)
    (hray' : ∀ l, 0 ≤ l → l ≤ 1 → ∀ y, val (ray' l) y = l * v' y)
    (done : X → Prop) (w Wm : Rat) (y0 : X)
    (hdone : ∀ y, done y → v' y ≤ -w) (hundone : ∀ y, ¬ done y → v' y = 0)
    (hWm : ∀ y, ¬ done y → S y ≤ Wm) (hy0 : ¬ done y0) (hy0S : S y0 = Wm)
    (hw : S (x (ray 0)) - Wm < w) :
    p (ray 1) ≤ Wm - S (x (ray 1)) := by
  have z0 : (0 : Rat) ≤ 0 := Rat.le_refl
  have z1 : (0 : Rat) ≤ 1 := by decide
  have o1 : (1 : Rat) ≤ 1 := Rat.le_refl
  -- Schritt 1 auf beiden Strahlen
  have s1 := strahl v S (fun l => x (ray l)) (fun l => p (ray l))
    (by intro l m hl hl1 hm hm1
        have := hIC (ray l) (ray m)
        rw [hray l hl hl1, hray l hl hl1] at this
        exact this)
    (by intro l hl hl1 y
        have := hOpt (ray l) y
        rw [hray l hl hl1, hray l hl hl1] at this
        exact this)
  have s1' := strahl v' S (fun l => x (ray' l)) (fun l => p (ray' l))
    (by intro l m hl hl1 hm hm1
        have := hIC (ray' l) (ray' m)
        rw [hray' l hl hl1, hray' l hl hl1] at this
        exact this)
    (by intro l hl hl1 y
        have := hOpt (ray' l) y
        rw [hray' l hl hl1, hray' l hl hl1] at this
        exact this)
  -- Schritt 2: Die beiden Käufer, denen nichts etwas wert ist, zahlen dasselbe und sehen denselben Überschuss
  have val0 : ∀ y, val (ray 0) y = 0 := by intro y; rw [hray 0 z0 z1]; grind
  have val0' : ∀ y, val (ray' 0) y = 0 := by intro y; rw [hray' 0 z0 z1]; grind
  have pgleich : p (ray 0) = p (ray' 0) := by
    have a := hIC (ray 0) (ray' 0)
    have b := hIC (ray' 0) (ray 0)
    rw [val0, val0] at a
    rw [val0', val0'] at b
    grind
  have Sgleich : S (x (ray 0)) = S (x (ray' 0)) := by
    have a := hOpt (ray 0) (x (ray' 0))
    have b := hOpt (ray' 0) (x (ray 0))
    rw [val0, val0] at a
    rw [val0', val0'] at b
    grind
  have hW0 : ∀ y, S y ≤ S (x (ray 0)) := by
    intro y
    have a := hOpt (ray 0) y
    rw [val0, val0] at a
    grind
  -- Schritt 3: der zögernde Käufer
  have zo := zoegernd v' S done w (S (x (ray 0))) Wm (x (ray' 1)) y0 hdone hundone hW0 hWm hy0 hy0S hw
    (by intro y
        have := hOpt (ray' 1) y
        rw [hray' 1 z1 o1, hray' 1 z1 o1] at this
        grind)
  have ir := hIR (ray' 1)
  rw [hray' 1 z1 o1] at ir
  -- Schritt 4
  grind

/-! ## Die Annahmen sind erfüllbar

Ein Käufer mit einem Auftrag im Wert von 500, ein Anbieter zum Preis 100. `X = Bool`: Der Auftrag wird ausgeführt
oder nicht. Die Meldungen sind die beiden Strahlen. Die Regel ist die Zahlung nach Verdrängung: ausgeführt, wenn der
gemeldete Wert mindestens 100 ist, und dann zahlt der Käufer 100. Der zögernde Käufer hat Wartekosten 1. Alle
Annahmen von `proposition2` gelten hier, und die Schranke wird angenommen: Der Käufer zahlt 100. -/

def bS : Bool → Rat := fun y => if y then -100 else 0
def bv : Bool → Rat := fun y => if y then 500 else 0
def bv' : Bool → Rat := fun y => if y then -1 else 0
def bval : Bool × Rat → Bool → Rat := fun s y => s.2 * (if s.1 then bv' y else bv y)
def bx : Bool × Rat → Bool := fun s => decide (100 ≤ bval s true)
def bp : Bool × Rat → Rat := fun s => if bx s then 100 else 0

theorem beispiel : bp (false, 1) ≤ 0 - bS (bx (false, 1)) :=
  proposition2 bS bval bx bp
    (by intro s y
        by_cases h : (100 : Rat) ≤ bval s true <;> cases y <;>
          simp [bx, bS, h] <;> simp [bval, bv, bv'] at h ⊢ <;> grind)
    (by intro s t
        by_cases h : (100 : Rat) ≤ bval s true <;> by_cases h' : (100 : Rat) ≤ bval t true <;>
          simp [bx, bp, h, h'] <;> simp [bval, bv, bv'] at h h' ⊢ <;> grind)
    (by intro s
        by_cases h : (100 : Rat) ≤ bval s true <;>
          simp [bx, bp, h] <;> simp [bval, bv, bv'] at h ⊢ <;> grind)
    bv (fun l => (false, l)) (by intro l _ _ y; simp [bval])
    bv' (fun l => (true, l)) (by intro l _ _ y; simp [bval])
    (fun y => y = true) 1 0 false
    (by intro y hy; simp [bv', hy])
    (by intro y hy; simp [bv', hy])
    (by intro y hy; simp [bS, hy])
    (by simp) (by simp [bS])
    (by simp [bx, bS, bval, bv]; grind)

/-- Im Beispiel zahlt der Käufer genau die Schranke, 100. -/
theorem beispiel_scharf : bp (false, 1) = 100 ∧ (0 : Rat) - bS (bx (false, 1)) = 100 := by
  simp [bp, bx, bS, bval, bv]; grind

end Proposition2

#print axioms Proposition2.archimedes
#print axioms Proposition2.strahl
#print axioms Proposition2.zoegernd
#print axioms Proposition2.proposition2
#print axioms Proposition2.beispiel
#print axioms Proposition2.beispiel_scharf
