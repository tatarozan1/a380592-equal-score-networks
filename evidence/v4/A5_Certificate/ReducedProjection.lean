import TwistedProjection

namespace A380592.Certificate
open A380592 Finset

def phaseSet (ref i : Fin n) (L : Nat) : Finset Nat := if i = ref then {0} else range L
def reducedBox (ref : Fin n) (L : Nat) := Fintype.piFinset (fun i => phaseSet ref i L)

theorem reduced_orthogonal {K : Type*} [Field K] {L : Nat} (w : Kˣ)
    (hw : IsPrimitiveRoot w L) (ref : Fin n) (d : Fin n → Int)
    (hzero : d ref = 0) [Decidable (∀ i, (L : Int) ∣ d i)] :
    (∑ t ∈ reducedBox ref L, ∏ i, (↑(w ^ d i) : K) ^ t i) =
      if ∀ i, (L : Int) ∣ d i then (L : K)^(n-1) else 0 := by
  classical
  rw [reducedBox, ← prod_univ_sum]
  have hterm (i : Fin n) : (∑ t ∈ phaseSet ref i L, (↑(w ^ d i) : K)^t) =
      if i = ref then 1 else if (L : Int) ∣ d i then (L : K) else 0 := by
    by_cases h : i = ref
    · simp [phaseSet,h]
    · simp only [phaseSet,if_neg h]
      exact cyclic_sum w hw (d i)
  simp_rw [hterm]
  by_cases hall : ∀ i, (L : Int) ∣ d i
  · simp only [if_pos hall, if_pos (hall _)]
    rw [← prod_erase_mul univ _ (mem_univ ref)]
    simp only [if_pos rfl, ite_true, mul_one]
    calc
      (∏ x ∈ univ.erase ref, if x = ref then (1:K) else L) =
          ∏ _ ∈ univ.erase ref, (L:K) := by
            apply prod_congr rfl
            intro i hi
            rw [if_neg (mem_erase.mp hi).1]
      _ = _ := by simp
  · rw [if_neg hall]
    obtain ⟨i,hi⟩ := not_forall.mp hall
    have ne : i ≠ ref := by
      intro eq
      subst i
      exact hi (by simp [hzero])
    exact prod_eq_zero (mem_univ i) (by simp [ne,hi])

def reducedProject {K : Type*} [Field K] (z : Kˣ) (ref : Fin n)
    (fs : List (Fixture n)) (L : Nat) : K :=
  ∑ j ∈ range n, ∑ t ∈ reducedBox ref L,
    eval (fun i => (z ^ n)^t i * z^j) ref fs

theorem monomial_reduced {K : Type*} [Field K] {L : Nat} (z : Kˣ)
    (hz : IsPrimitiveRoot z (n*L)) (ref : Fin n) (p : Score n)
    (hL : 0 < L) (width : ∀ i, p i < 2*L) :
    (∑ j ∈ range n, ∑ t ∈ reducedBox ref L, chi (fun i => (z^n)^t i * z^j) ref p) =
      (n : K)*(L : K)^(n-1)*(diagonal ref p : K) := by
  classical
  have hn : 0 < n := Nat.zero_lt_of_lt ref.isLt
  have hw : IsPrimitiveRoot (z^n) L := IsPrimitiveRoot.pow (Nat.mul_pos hn hL) hz rfl
  have hu : IsPrimitiveRoot (z^L) n := IsPrimitiveRoot.pow (Nat.mul_pos hn hL) hz (Nat.mul_comm n L)
  simp_rw [chi_twist, ← sum_mul, chi_nat_phases]
  have hb := reduced_orthogonal _ hw ref (diff p ref) (by simp [diff])
  simp_rw [hb]
  by_cases h : ∀ i, (L : Int) ∣ diff p ref i
  · simp only [if_pos h]
    rw [← mul_sum]
    have he : (∑ i, diff p ref i) = (L : Int)*(∑ i, quotient p ref L i) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro i _
      exact (Int.mul_ediv_cancel' (h i)).symm
    rw [he, zpow_mul, zpow_natCast, cyclic_sum _ hu]
    by_cases hd : (n : Int) ∣ ∑ i, quotient p ref L i
    · have hall := (checksum_iff_equal p ref L hL width).mp ⟨h,hd⟩
      simp [hd, diagonal, hall, mul_comm]
    · have hall : ¬ (∀ i, p i = p ref) := fun hh => hd ((checksum_iff_equal p ref L hL width).mpr hh).2
      rw [if_neg hd, diagonal, if_neg hall]
      simp
  · have hall : ¬ (∀ i, p i = p ref) := fun hh => h ((checksum_iff_equal p ref L hL width).mpr hh).1
    simp [h,diagonal,hall]

theorem reducedProject_sound {K : Type*} [Field K] {L : Nat} (z : Kˣ)
    (hz : IsPrimitiveRoot z (n*L)) (ref : Fin n) (fs : List (Fixture n))
    (hL : 0 < L) (width : ∀ i, 3 * incidence fs i < 2*L) :
    reducedProject z ref fs L = (n : K)*(L : K)^(n-1)*(count fs ref : K) := by
  classical
  let xs := allScores fs (fun _ => 0)
  have hs (q : Fin n → Kˣ) : eval q ref fs = massK (chi q ref) xs := by
    simp [xs,eval_semantics,chi_zero]
  unfold reducedProject
  simp_rw [hs, sum_massK_swap]
  unfold count
  change massK _ xs = _ * (mass (diagonal ref) xs : K)
  rw [← massK_cast_scale]
  apply massK_congr
  intro p hp
  have bound (i : Fin n) : p i < 2*L := by
    have hh := every_score_bounded fs (fun _ => 0) p hp i
    exact lt_of_le_of_lt (by simpa using hh) (width i)
  exact monomial_reduced z hz ref p hL bound

def reducedResidue {p : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (ref : Fin n) (fs : List (Fixture n)) (L : Nat) : Nat :=
  (reducedProject w ref fs L / ((n : ZMod p)*(L : ZMod p)^(n-1))).val

theorem reducedResidue_sound {p L : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (hw : IsPrimitiveRoot w (n*L)) (ref : Fin n) (fs : List (Fixture n))
    (hL : 0 < L) (width : ∀ i, 3 * incidence fs i < 2*L)
    (nonzero : (n : ZMod p)*(L : ZMod p)^(n-1) ≠ 0) :
    reducedResidue w ref fs L = count fs ref % p := by
  unfold reducedResidue
  rw [reducedProject_sound w hw ref fs hL width, mul_comm, mul_div_cancel_right₀ _ nonzero]
  exact ZMod.val_natCast _

#print axioms reducedProject_sound
#print axioms reducedResidue_sound
end A380592.Certificate
