import FullChecksum
import Small
namespace A380592.Certificate
open A380592 Finset

theorem prod_zpow_sum {K ι : Type*} [Field K] (w : Kˣ) (S : Finset ι) (d : ι → Int) :
    (∏ i ∈ S, w ^ d i) = w ^ (∑ i ∈ S, d i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i S hi ih => simp [hi,ih,zpow_add]

theorem chi_twist {K : Type*} [Field K] (z : Kˣ) (ref : Fin n)
    (p : Score n) (t : Fin n → Nat) (j : Nat) :
    chi (fun i => (z ^ n) ^ t i * z ^ j) ref p =
      chi (fun i => (z ^ n)^t i) ref p * (↑(z ^ (∑ i, diff p ref i)) : K)^j := by
  unfold chi
  simp only [mul_zpow,Units.val_mul,prod_mul_distrib]
  congr 1
  have h (i : Fin n) : (z ^ j) ^ diff p ref i = (z ^ diff p ref i) ^ j := by
    rw [← zpow_natCast, ← zpow_mul, mul_comm, zpow_mul, zpow_natCast]
  simp_rw [h]
  simp only [Units.val_pow_eq_pow_val]
  rw [prod_pow]
  have coeprod : (∏ i : Fin n, (↑(z ^ diff p ref i) : K)) =
     (↑(∏ i : Fin n, z ^ diff p ref i) : K) := by simp
  rw [coeprod, prod_zpow_sum]

def twistedProject {K : Type*} [Field K] (z : Kˣ) (ref : Fin n)
    (fs : List (Fixture n)) (L : Nat) : K :=
  ∑ j ∈ range n, ∑ t ∈ box n L, eval (fun i => (z ^ n)^t i * z^j) ref fs

theorem monomial_twisted {K : Type*} [Field K] {L : Nat} (z : Kˣ)
    (hz : IsPrimitiveRoot z (n*L)) (ref : Fin n) (p : Score n)
    (hL : 0 < L) (width : ∀ i, p i < 2*L) :
    (∑ j ∈ range n, ∑ t ∈ box n L, chi (fun i => (z^n)^t i * z^j) ref p) =
      (n : K)*(L : K)^n*(diagonal ref p : K) := by
  classical
  have hn : 0 < n := Nat.zero_lt_of_lt ref.isLt
  have hw : IsPrimitiveRoot (z^n) L := IsPrimitiveRoot.pow (Nat.mul_pos hn hL) hz rfl
  have hu : IsPrimitiveRoot (z^L) n := IsPrimitiveRoot.pow (Nat.mul_pos hn hL) hz (Nat.mul_comm n L)
  simp_rw [chi_twist, ← sum_mul, chi_nat_phases]
  simp only [box, box_orthogonal _ hw, Fintype.card_fin]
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

theorem twistedProject_sound {K : Type*} [Field K] {L : Nat} (z : Kˣ)
    (hz : IsPrimitiveRoot z (n*L)) (ref : Fin n) (fs : List (Fixture n))
    (hL : 0 < L) (width : ∀ i, 3 * incidence fs i < 2*L) :
    twistedProject z ref fs L = (n : K)*(L : K)^n*(count fs ref : K) := by
  classical
  let xs := allScores fs (fun _ => 0)
  have hs (q : Fin n → Kˣ) : eval q ref fs = massK (chi q ref) xs := by
    simp [xs,eval_semantics,chi_zero]
  unfold twistedProject
  simp_rw [hs, sum_massK_swap]
  unfold count
  change massK _ xs = _ * (mass (diagonal ref) xs : K)
  rw [← massK_cast_scale]
  apply massK_congr
  intro p hp
  have bound (i : Fin n) : p i < 2*L := by
    have hh := every_score_bounded fs (fun _ => 0) p hp i
    exact lt_of_le_of_lt (by simpa using hh) (width i)
  exact monomial_twisted z hz ref p hL bound

def twistedResidue {p : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (ref : Fin n) (fs : List (Fixture n)) (L : Nat) : Nat :=
  (twistedProject w ref fs L / ((n : ZMod p)*(L : ZMod p)^n)).val

theorem twistedResidue_sound {p L : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (hw : IsPrimitiveRoot w (n*L)) (ref : Fin n) (fs : List (Fixture n))
    (hL : 0 < L) (width : ∀ i, 3 * incidence fs i < 2*L)
    (nonzero : (n : ZMod p)*(L : ZMod p)^n ≠ 0) :
    twistedResidue w ref fs L = count fs ref % p := by
  unfold twistedResidue
  rw [twistedProject_sound w hw ref fs hL width, mul_comm, mul_div_cancel_right₀ _ nonzero]
  exact ZMod.val_natCast _

#print axioms twistedProject_sound
#print axioms twistedResidue_sound
end A380592.Certificate
