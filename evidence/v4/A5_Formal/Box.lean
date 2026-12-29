import Characters
import Mathlib.Algebra.BigOperators.Ring
import Mathlib.Algebra.BigOperators.Intervals

namespace A380592
open Finset
/- Last coordinate eliminated as an INTEGER (its L-th root evaluation
   depends only on the corresponding residue). Here m is n/r and the
   dependent phase is -(n/r)j - sum of independent phases. -/
theorem eliminate_last_phase {ι : Type*} [Fintype ι] (p t : ι → ℤ)
    (s j r m : ℤ) :
    j * ((∑ i, p i) + s) + r * ((∑ i, t i * p i) +
      (-m*j - ∑ i, t i) * s) =
    r * (∑ i, t i * (p i - s)) + j * (((∑ i, p i) + s) - r*m*s) := by
  simp_rw [mul_sub, sum_sub_distrib, ← sum_mul]
  ring

/- Evaluation of the real (unsorted) independent phase box over a field,
   i.e. orthogonality for all coordinates, not merely point sampling. -/
theorem box_orthogonal {K ι : Type*} [Field K] [Fintype ι] [DecidableEq ι]
    {L : ℕ} (w : Kˣ) (hw : IsPrimitiveRoot w L) (d : ι → ℤ)
    [Decidable (∀ i, (L : ℤ) ∣ d i)] :
    (∑ t ∈ Fintype.piFinset (fun _ : ι => range L),
      ∏ i, (↑(w ^ d i) : K) ^ (t i)) =
    if ∀ i, (L : ℤ) ∣ d i then (L : K) ^ Fintype.card ι else 0 := by
  classical
  rw [sum_prod_piFinset]
  simp only [cyclic_sum w hw]
  by_cases h : ∀ i, (L : ℤ) ∣ d i
  · simp [h]
  · rw [if_neg h]
    obtain ⟨i,hi⟩ := not_forall.mp h
    exact prod_eq_zero (mem_univ i) (if_neg hi)

#print axioms eliminate_last_phase
#print axioms box_orthogonal
end A380592
