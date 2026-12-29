import Foundations
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.BigOperators.Ring
namespace A380592.Certificate
open A380592

/- These are the n(n-1) ordered home/away fixtures. -/
def fixtures (n : Nat) : List (Fixture n) :=
  (List.finRange n).bind fun i => ((List.finRange n).filter fun j => j != i).map fun j => (i,j)

def diagonal (ref : Fin n) (s : Score n) : Nat :=
  if ∀ i : Fin n, s i = s ref then 1 else 0

def count (fs : List (Fixture n)) (ref : Fin n) : Nat :=
  mass (diagonal ref) (allScores fs (fun _ => 0))

theorem count_eq_expand (fs : List (Fixture n)) (ref : Fin n) :
    count fs ref = expand fs (diagonal ref) (fun _ => 0) := fixture_product _ _ _

def incidence (fs : List (Fixture n)) (i : Fin n) : Nat :=
  match fs with
  | [] => 0
  | f::rest => (if i = f.1 ∨ i = f.2 then 1 else 0) + incidence rest i

theorem bump_bound (f : Fixture n) (o : Outcome) (s : Score n) (i : Fin n) :
    addOutcome f o s i ≤ s i + 3 * (if i = f.1 ∨ i = f.2 then 1 else 0) := by
  by_cases h1 : i = f.1 <;> by_cases h2 : i = f.2 <;> cases o <;>
    simp [addOutcome,h1,h2] <;> split_ifs <;> omega

theorem every_score_bounded (fs : List (Fixture n)) (s : Score n)
    (p : Score n) (h : p ∈ allScores fs s) (i : Fin n) :
    p i ≤ s i + 3 * incidence fs i := by
  induction fs generalizing s with
  | nil =>
    simp [allScores] at h
    subst p
    simp [incidence]
  | cons f fs ih =>
    simp only [allScores, List.mem_append] at h
    rcases h with (h | h) | h
    · have u := ih _ h
      have v := bump_bound f Outcome.home s i
      simp only [incidence, Nat.mul_add]
      omega
    · have u := ih _ h
      have v := bump_bound f Outcome.draw s i
      simp only [incidence, Nat.mul_add]
      omega
    · have u := ih _ h
      have v := bump_bound f Outcome.away s i
      simp only [incidence, Nat.mul_add]
      omega

theorem allScores_length (fs : List (Fixture n)) (s : Score n) :
    (allScores fs s).length = 3 ^ fs.length := by
  induction fs generalizing s with
  | nil => simp [allScores]
  | cons f fs ih =>
    simp [allScores, ih, pow_succ]
    omega

theorem mass_le_length (w : α → Nat) (xs : List α) (h : ∀ x ∈ xs, w x ≤ 1) :
    mass w xs ≤ xs.length := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    have h1 := h x (by simp)
    have h2 := ih (fun y hy => h y (by simp [hy]))
    simp only [mass, List.length_cons]
    omega

theorem count_upper (fs : List (Fixture n)) (ref : Fin n) :
    count fs ref ≤ 3 ^ fs.length := by
  unfold count
  rw [← allScores_length fs (fun _ => 0)]
  apply mass_le_length
  intro x _
  simp [diagonal]
  split <;> omega

/-- Small direct counts are ordinary kernel reductions of the proved
    recurrence, not native_decide. -/
theorem direct2 : count (fixtures 2) (0 : Fin 2) = 3 := by
  rw [count_eq_expand]
  decide

theorem direct3 : count (fixtures 3) (0 : Fin 3) = 27 := by
  rw [count_eq_expand]
  decide

#print axioms every_score_bounded
#print axioms count_upper
#print axioms direct2
#print axioms direct3
end A380592.Certificate
