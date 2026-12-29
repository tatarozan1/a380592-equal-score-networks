import Projection
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace A380592.Certificate
open A380592 Finset

def quotient (p : Score n) (ref : Fin n) (L : Nat) (i : Fin n) : Int :=
  diff p ref i / (L : Int)

theorem bounded_flags {n : Nat} (q : Fin n → Int) (ref : Fin n)
    (h0 : ∀ i, 0 ≤ q i) (h1 : ∀ i, q i ≤ 1) (href : q ref = 0)
    (hd : (n : Int) ∣ ∑ i, q i) : ∀ i, q i = 0 := by
  have ltN : (∑ i, q i) < (n : Int) := by
    calc
     (∑ i, q i) < ∑ _ : Fin n, (1 : Int) :=
       sum_lt_sum (fun i _ => h1 i) ⟨ref, mem_univ _, by rw [href]; decide⟩
     _ = n := by simp
  have nonneg : 0 ≤ ∑ i, q i := sum_nonneg (fun i _ => h0 i)
  have hz : ∑ i, q i = 0 := by
    by_contra hn
    have hp : 0 < ∑ i, q i := by omega
    have := Int.le_of_dvd hp hd
    omega
  intro i
  exact (sum_eq_zero_iff_of_nonneg (fun i _ => h0 i)).1 hz i (mem_univ _)

theorem quotient_range (p : Score n) (ref i : Fin n) (L : Nat) (hL : 0 < L)
    (width : ∀ i, p i < 2 * L)
    (hd : (L : Int) ∣ diff p ref i) :
    -1 ≤ quotient p ref L i ∧ quotient p ref L i ≤ 1 := by
  have hm : quotient p ref L i * (L : Int) = diff p ref i := Int.ediv_mul_cancel hd
  have hpos : (0 : Int) < L := by omega
  have hi := width i
  have hr := width ref
  unfold diff at hm
  constructor
  · by_contra hn
    have hl : quotient p ref L i ≤ -2 := by omega
    have u := mul_le_mul_of_nonneg_right hl (le_of_lt hpos)
    omega
  · by_contra hn
    have hh : 2 ≤ quotient p ref L i := by omega
    have u := mul_le_mul_of_nonneg_right hh (le_of_lt hpos)
    omega

/- Full twist criterion: no two-level alias survives, for arbitrary
   profiles in the width bound, and any reference coordinate. -/
theorem checksum_iff_equal (p : Score n) (ref : Fin n) (L : Nat)
    (hL : 0 < L) (width : ∀ i, p i < 2 * L) :
    ((∀ i, (L : Int) ∣ diff p ref i) ∧
      (n : Int) ∣ ∑ i, quotient p ref L i) ↔
      ∀ i, p i = p ref := by
  constructor
  · intro h
    have qbound (i : Fin n) := quotient_range p ref i L hL width (h.1 i)
    have qref : quotient p ref L ref = 0 := by simp [quotient,diff]
    have mulq (i : Fin n) : quotient p ref L i * (L : Int) = diff p ref i :=
      Int.ediv_mul_cancel (h.1 i)
    have qzero : ∀ i, quotient p ref L i = 0 := by
      by_cases ex : ∃ i, 0 < quotient p ref L i
      · obtain ⟨j,hj⟩ := ex
        have j1 : quotient p ref L j = 1 := by have := qbound j; omega
        have nonneg (i : Fin n) : 0 ≤ quotient p ref L i := by
          by_contra hn
          have i1 : quotient p ref L i = -1 := by have := qbound i; omega
          have a := mulq i
          have b := mulq j
          rw [i1] at a
          rw [j1] at b
          simp only [diff] at a b
          have c := width j
          omega
        exact bounded_flags _ ref nonneg (fun i => (qbound i).2) qref h.2
      · have nonneg (i : Fin n) : 0 ≤ -quotient p ref L i := by
          by_contra hn
          exact ex ⟨i, by omega⟩
        have h1 (i : Fin n) : -quotient p ref L i ≤ 1 := by have := qbound i; omega
        have hd : (n : Int) ∣ ∑ i, -quotient p ref L i := by
          rw [sum_neg_distrib]; exact Int.dvd_neg.mpr h.2
        have hz := bounded_flags _ ref nonneg h1 (by rw [qref, neg_zero]) hd
        intro i
        have := hz i
        omega
    intro i
    have e := mulq i
    rw [qzero i, zero_mul] at e
    unfold diff at e
    omega
  · intro h
    have hz (i : Fin n) : diff p ref i = 0 := by simp [diff,h i]
    simp [quotient,hz]

#print axioms checksum_iff_equal
end A380592.Certificate
