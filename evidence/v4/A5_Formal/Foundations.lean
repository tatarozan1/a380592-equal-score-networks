/- A380592 V4. No imports except Lean 4 core; no sorry or added axioms. -/
import Lean

namespace A380592

/- A fixture is ordered. The two legs are two separate list entries. -/
abbrev Fixture (n : Nat) := Fin n × Fin n
abbrev Score (n : Nat) := Fin n → Nat

inductive Outcome | home | draw | away deriving DecidableEq

def addOutcome (f : Fixture n) (o : Outcome) (s : Score n) : Score n :=
  fun i => s i + match o with
    | .home => if i = f.1 then 3 else 0
    | .draw => (if i = f.1 then 1 else 0) + (if i = f.2 then 1 else 0)
    | .away => if i = f.2 then 3 else 0

/- Direct, labelled fixture-outcome enumeration with multiplicity. -/
def allScores : List (Fixture n) → Score n → List (Score n)
  | [], s => [s]
  | f::fs, s => allScores fs (addOutcome f .home s) ++
      allScores fs (addOutcome f .draw s) ++ allScores fs (addOutcome f .away s)

/- A monomial has a score vector as its exponent. Multiplication by the
   local factor shifts the vector in each of three ways, with addition
   of coefficients. General terminal weights include coefficient/diagonal indicators. -/
def expand : List (Fixture n) → (Score n → Nat) → Score n → Nat
  | [], weight, s => weight s
  | f::fs, weight, s => expand fs weight (addOutcome f .home s) +
      expand fs weight (addOutcome f .draw s) + expand fs weight (addOutcome f .away s)

def mass (w : α → Nat) : List α → Nat
  | [] => 0
  | x::xs => w x + mass w xs

theorem mass_append (w : α → Nat) (xs ys : List α) :
    mass w (xs ++ ys) = mass w xs + mass w ys := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih => simp [mass, ih, Nat.add_assoc]

theorem fixture_product (fs : List (Fixture n)) (w : Score n → Nat) (s : Score n) :
    mass w (allScores fs s) = expand fs w s := by
  induction fs generalizing s with
  | nil => simp [allScores, mass, expand]
  | cons f fs ih => simp [allScores, expand, mass_append, ih, Nat.add_assoc]

/- Integer congruence and a score-width restriction give exactly two levels. -/
theorem two_levels (S P L : Int) (hL : 0 < L) (lo : P ≤ S)
    (width : S < P + 2 * L) (res : S % L = P % L) :
    S = P ∨ S = P + L := by
  have hv : L ∣ S - P :=
    Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp res)
  obtain ⟨k, hk⟩ := hv
  have hk0 : 0 ≤ k := by
    by_cases hn : k < 0
    · have := Int.mul_neg_of_pos_of_neg hL hn
      omega
    · omega
  have hk2 : k < 2 := by
    by_cases hn : 2 ≤ k
    · have hx := Int.mul_le_mul_of_nonneg_left hn (by omega : 0 ≤ L)
      omega
    · omega
  have : k = 0 ∨ k = 1 := by omega
  cases this with
  | inl hh => subst k; simp at hk; omega
  | inr hh => subst k; simp at hk; omega

/- Private definitions of the length and high count using integers make
   nonpositive reference differences explicit. -/
def teams : List Bool → Int
  | [] => 0
  | _::xs => teams xs + 1

def highs : List Bool → Int
  | [] => 0
  | b::xs => highs xs + (if b then 1 else 0)

def scoreSum (P L : Int) : List Bool → Int
  | [] => 0
  | b::xs => scoreSum P L xs + (if b then P + L else P)

theorem teams_nat (xs : List Bool) : teams xs = (xs.length : Int) := by
  induction xs with
  | nil => rfl
  | cons _ xs ih => simp [teams, ih]

theorem highs_bounds (xs : List Bool) : 0 ≤ highs xs ∧ highs xs ≤ teams xs := by
  induction xs with
  | nil => simp [highs, teams]
  | cons b xs ih => cases b <;> simp [highs,teams] <;> omega

theorem weights (xs : List Bool) (P L : Int) :
    scoreSum P L xs = teams xs * P + highs xs * L := by
  induction xs with
  | nil => simp [scoreSum, teams, highs]
  | cons b xs ih => cases b <;> simp [scoreSum, teams, highs, ih, Int.add_mul] <;> omega

theorem twist_numerator (xs : List Bool) (ref : Bool) (P L : Int) :
    scoreSum P L xs - teams xs * (if ref then P + L else P) =
      (highs xs - if ref then teams xs else 0) * L := by
  cases ref <;> simp [weights, Int.mul_add, Int.sub_mul] <;> omega

theorem shift_divisibility (r h n : Int) (ref : Bool) (hr : r ∣ n) :
    (r ∣ h - (if ref then n else 0)) ↔ r ∣ h := by
  cases ref with
  | false => simp
  | true =>
    simp only [Bool.true_eq, decide_True, ite_true]
    constructor
    · intro hh
      have hv := Int.dvd_add hh hr
      simpa using hv
    · intro hh
      exact Int.dvd_sub hh hr

/- Extremal counts determine every flag, not just their numerical sum. -/
theorem zero_forces_low (xs : List Bool) (h : highs xs = 0) :
    ∀ b ∈ xs, b = false := by
  induction xs with
  | nil => simp
  | cons b xs ih =>
    have hb := highs_bounds xs
    cases b with
    | true => simp [highs] at h; omega
    | false =>
      have h' : highs xs = 0 := by simpa [highs] using h
      intro x hx
      rcases List.mem_cons.mp hx with hx | hx
      · exact hx
      · exact ih h' x hx

theorem full_forces_high (xs : List Bool) (h : highs xs = teams xs) :
    ∀ b ∈ xs, b = true := by
  induction xs with
  | nil => simp
  | cons b xs ih =>
    have hb := highs_bounds xs
    cases b with
    | false => simp [highs,teams] at h; omega
    | true =>
      have h' : highs xs = teams xs := by simp [highs, teams] at h; omega
      intro x hx
      rcases List.mem_cons.mp hx with hx | hx
      · exact hx
      · exact ih h' x hx

theorem full_modulus_rejects_aliases (xs : List Bool) (ref : Bool)
    (pass : teams xs ∣ highs xs - (if ref then teams xs else 0)) :
    (∀ b ∈ xs, b = false) ∨ (∀ b ∈ xs, b = true) := by
  have hd := (shift_divisibility _ _ _ ref (Int.dvd_refl (teams xs))).mp pass
  have hb := highs_bounds xs
  by_cases h : highs xs = 0
  · exact Or.inl (zero_forces_low xs h)
  · have hp : 0 < highs xs := by omega
    have := Int.le_of_dvd hp hd
    exact Or.inr (full_forces_high xs (by omega))

#print axioms fixture_product
#print axioms two_levels
#print axioms full_modulus_rejects_aliases
end A380592
