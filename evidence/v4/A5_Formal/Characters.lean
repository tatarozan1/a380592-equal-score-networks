import Mathlib.RingTheory.RootsOfUnity.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Intervals
import Foundations

namespace A380592
open Finset

/- Unnormalized primitive-root average, also valid for negative exponents
   and fields of positive characteristic. Unit prevents 0^(-q) ambiguity. -/
theorem cyclic_sum {K : Type*} [Field K] {m : ℕ}
    (w : Kˣ) (hw : IsPrimitiveRoot w m) (d : ℤ) :
    (∑ t ∈ range m, (↑(w ^ d) : K) ^ t) =
      if (m : ℤ) ∣ d then (m : K) else 0 := by
  by_cases h : (m : ℤ) ∣ d
  · rw [if_pos h, (hw.zpow_eq_one_iff_dvd d).2 h]
    simp
  · rw [if_neg h]
    have ne : ((w ^ d : Kˣ) : K) ≠ 1 := by
      intro hh
      exact h ((hw.zpow_eq_one_iff_dvd d).1 (Units.ext (by simpa using hh)))
    have oneU : (w ^ d) ^ m = 1 := by
      rw [← zpow_natCast (w ^ d) m, ← zpow_mul, mul_comm d, zpow_mul,
          hw.zpow_eq_one, one_zpow]
    have oneK : (↑(w ^ d) : K) ^ m = 1 := by
      simpa only [Units.val_pow_eq_pow_val, Units.val_one] using congrArg Units.val oneU
    rw [geom_sum_eq ne, oneK, sub_self, zero_div]

/- Actual signed finite-field sector average on a two-level monomial:
   no coprimality assumption between the number of teams and grid size. -/
theorem twisted_sector {K : Type*} [Field K] {r : ℕ} (w : Kˣ)
    (hw : IsPrimitiveRoot w r) (xs : List Bool) (ref : Bool) (P L : ℤ)
    (hL : 0 < L) (hr : (r : ℤ) ∣ teams xs) :
    (∑ t ∈ range r, (↑(w ^ ((scoreSum P L xs -
       teams xs * (if ref then P + L else P)) / L)) : K) ^ t) =
      if (r : ℤ) ∣ highs xs then (r : K) else 0 := by
  rw [cyclic_sum w hw, twist_numerator, Int.mul_ediv_cancel _ (by omega : L ≠ 0)]
  simp only [shift_divisibility _ _ _ ref hr]

/- A nonempty proper *contiguous* zero-sum interval already exists in
   any auxiliary abelian group of order strictly less than n. -/
theorem proper_zero_interval {G : Type*} [AddCommGroup G] [Fintype G]
    (n : ℕ) (w : ℕ → G) (hn : Fintype.card G < n) :
    ∃ i j : ℕ, i < j ∧ j < n ∧ ∑ k ∈ Ico i j, w k = 0 := by
  let pref : Fin n → G := fun i => ∑ k ∈ range (i : ℕ), w k
  obtain ⟨i,j,ne,heq⟩ := Fintype.exists_ne_map_eq_of_card_lt pref
      (by simpa only [Fintype.card_fin] using hn)
  have nij : (i : ℕ) ≠ j := fun h => ne (Fin.ext h)
  change (∑ k ∈ range (i : ℕ), w k) = ∑ k ∈ range (j : ℕ), w k at heq
  rcases lt_or_gt_of_ne nij with hij | hji
  · exact ⟨i,j,hij,j.isLt, by rw [sum_Ico_eq_sub w (Nat.le_of_lt hij), heq, sub_self]⟩
  · exact ⟨j,i,hji,i.isLt, by rw [sum_Ico_eq_sub w (Nat.le_of_lt hji), heq, sub_self]⟩

/- If all-zero and all-one profiles pass, weights sum to zero. A bad
   support OR its complement then has size >=3 when n>=5. This is the
   cardinality range realized by the explicit football construction. -/
theorem large_zero_support {G : Type*} [AddCommGroup G] [Fintype G]
    (n : ℕ) (w : ℕ → G) (hn : Fintype.card G < n) (h5 : 5 ≤ n)
    (diag : ∑ i ∈ range n, w i = 0) :
    ∃ H : Finset ℕ, H ⊆ range n ∧ 3 ≤ H.card ∧ H.card < n ∧ ∑ i ∈ H, w i = 0 := by
  classical
  obtain ⟨i,j,hij,hjn,hz⟩ := proper_zero_interval n w hn
  have sub : Ico i j ⊆ range n := by
    intro x hx
    exact mem_range.mpr (lt_trans (mem_Ico.mp hx).2 hjn)
  have hc : (Ico i j).card = j - i := Nat.card_Ico i j
  by_cases hb : 3 ≤ j - i
  · exact ⟨_,sub,by omega,by omega,hz⟩
  · refine ⟨range n \ Ico i j, sdiff_subset _ _, ?_, ?_, ?_⟩
    · rw [card_sdiff sub, card_range, hc]; omega
    · rw [card_sdiff sub, card_range, hc]; omega
    · have hs := sum_sdiff (f := w) sub
      rw [hz, add_zero, diag] at hs
      exact hs

#print axioms cyclic_sum
#print axioms twisted_sector
#print axioms large_zero_support
end A380592
