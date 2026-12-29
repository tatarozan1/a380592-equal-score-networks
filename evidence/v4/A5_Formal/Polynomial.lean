import Mathlib.Algebra.MvPolynomial.Basic
import Foundations
noncomputable section
namespace A380592
open MvPolynomial

/- Exact symbolic exponent vector (finitely supported on the team labels).
   Each ordered fixture spells out its three possible point contributions. -/
abbrev Exp (n : ℕ) := Fin n →₀ ℕ
abbrev Pol (n : ℕ) := MvPolynomial (Fin n) ℕ

def bump (f : Fixture n) : Outcome → Exp n
  | .home => Finsupp.single f.1 3
  | .draw => Finsupp.single f.1 1 + Finsupp.single f.2 1
  | .away => Finsupp.single f.2 3

def legFactor (f : Fixture n) : Pol n :=
  (X f.1)^3 + (X f.1)*(X f.2) + (X f.2)^3

def bank : List (Exp n) → Pol n
  | [] => 0
  | p::ps => monomial p 1 + bank ps

def histories : List (Fixture n) → List (Exp n)
  | [] => [0]
  | f::fs => let ts := histories fs
             (ts.map fun p => bump f .home + p) ++
             (ts.map fun p => bump f .draw + p) ++
             (ts.map fun p => bump f .away + p)

def productGF : List (Fixture n) → Pol n
  | [] => 1
  | f::fs => legFactor f * productGF fs

theorem bank_append (xs ys : List (Exp n)) : bank (xs++ys) = bank xs + bank ys := by
  induction xs with
  | nil => simp [bank]
  | cons x xs ih => simp [bank, ih, add_assoc]

theorem bank_shift (e : Exp n) (xs : List (Exp n)) :
    bank (xs.map (fun p => e + p)) = monomial e 1 * bank xs := by
  induction xs with
  | nil => simp [bank]
  | cons x xs ih => simp [bank, ih, mul_add, monomial_mul]

theorem factor_monomials (f : Fixture n) : legFactor f =
    monomial (bump f .home) 1 + monomial (bump f .draw) 1 + monomial (bump f .away) 1 := by
  simp only [legFactor, bump, X_pow_eq_monomial]
  have x (i : Fin n) : (X i : Pol n) = monomial (Finsupp.single i 1) 1 := by
    rw [← X_pow_eq_monomial, pow_one]
  rw [x, x, monomial_mul, one_mul]

theorem coeff_product_semantics (fs : List (Fixture n)) : bank (histories fs) = productGF fs := by
  induction fs with
  | nil => simp [histories, bank, productGF, ← C_apply]
  | cons f fs ih =>
    simp only [histories, bank_append, bank_shift, ih, productGF, factor_monomials, add_mul]

def ways (target : Exp n) : List (Exp n) → ℕ
  | [] => 0
  | p::ps => (if p = target then 1 else 0) + ways target ps

/- Literal coefficient of ∏(X_i³ + X_i X_j + X_j³) equals the number of
   LABELED choices yielding target as total score, with all duplicates
   preserved. With both leg entries for each unordered pair the product
   has the squared factors used in V3. -/
theorem coeff_is_history_count (fs : List (Fixture n)) (p : Exp n) :
    coeff p (productGF fs) = ways p (histories fs) := by
  rw [← coeff_product_semantics]
  generalize histories fs = xs
  induction xs with
  | nil => simp [bank, ways]
  | cons x xs ih => simp [bank, ways, coeff_add, coeff_monomial, ih, eq_comm]

#print axioms coeff_is_history_count
end A380592
