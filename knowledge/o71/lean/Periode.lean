/-!
# Räumperiode: wann Bündeln lohnt (Satz P)

Zu `knowledge/o71/theorie.md`, Abschnitt „Räumperiode“. Kern von Lean 4, ohne Mathlib; geprüft mit Lean 4.36.0.

Modell: Aufträge einer Klasse kommen in gleichem Abstand `a` (Minuten) bei einem Anbieter an. Eine Sitzung mit n
Aufträgen kostet n·Listenpreis − (n−1)·F (F: Fixanteil, die gemessene Gerade aus Versuch 31). Jeder Auftrag hat
Wartekosten `w` je Minute. Die Börse räumt, wenn der n-te Auftrag da ist: Die Aufträge warten (n−1)a, …, a, 0
Minuten, zusammen a·n(n−1)/2. Gegenüber sofortiger Bedienung zum Listenpreis gewinnt ein Bündel also
(n−1)·F − w·a·n(n−1)/2; das Doppelte davon ist `gewinn2 F w a n = (n−1)·(2F − w·a·n)`. Je Zeit zählt der Gewinn
geteilt durch die Länge n·a des Bündels.
-/

namespace Periode

/-- Das Doppelte des Gewinns eines Bündels aus n Aufträgen gegenüber sofortiger Bedienung. -/
def gewinn2 (F w a n : Int) : Int := (n - 1) * (2 * F - w * a * n)

/-- Die Wartezeit im Bündel, doppelt gezählt: Summe über i = 0 … n−1 von 2·a·i ist a·n·(n−1). -/
theorem wartezeit2 (a : Int) (n : Nat) :
    ((List.range n).map (fun i : Nat => 2 * a * (i : Int))).sum = a * n * (n - 1) := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp
    grind

/-- **Satz P1.** Ein Bündel aus n ≥ 2 Aufträgen gewinnt genau dann, wenn w·a·n < 2F. -/
theorem p1 (F w a n : Int) (hn : 2 ≤ n) : 0 < gewinn2 F w a n ↔ w * a * n < 2 * F := by
  unfold gewinn2
  have h1 : 0 < n - 1 := by omega
  constructor
  · intro h
    have h2 : 0 < 2 * F - w * a * n := Int.pos_of_mul_pos_right h h1
    omega
  · intro h
    exact Int.mul_pos h1 (by omega)

/-- **Folgerung P2.** Bündeln lohnt überhaupt (für n = 2) genau dann, wenn w·a < F: Der Fixanteil ist größer als
die Wartekosten eines Auftrags über einen Ankunftsabstand. -/
theorem p2 (F w a : Int) : 0 < gewinn2 F w a 2 ↔ w * a < F := by
  rw [p1 F w a 2 (by omega)]
  omega

/-- **Satz P3 (beste Bündelgröße je Zeit).** Der Gewinn je Zeit ist gewinn2/(n·a). Der Schritt von n auf n+1
verbessert ihn genau dann, wenn w·a·n·(n+1) < 2F; über Kreuz multipliziert:
gewinn2(n+1)·n − gewinn2(n)·(n+1) = 2F − w·a·n·(n+1). Die beste Größe ist also das kleinste n mit
w·a·n·(n+1) ≥ 2F, das ist die Wurzelformel n ≈ √(2F/(w·a)) in ganzen Zahlen. -/
theorem p3 (F w a n : Int) :
    gewinn2 F w a (n + 1) * n - gewinn2 F w a n * (n + 1) = 2 * F - w * a * n * (n + 1) := by
  unfold gewinn2
  grind

end Periode

#print axioms Periode.wartezeit2
#print axioms Periode.p1
#print axioms Periode.p2
#print axioms Periode.p3
