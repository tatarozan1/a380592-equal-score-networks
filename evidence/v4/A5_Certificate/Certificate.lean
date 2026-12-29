import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic

namespace A380592.Certificate

abbrev Row := Nat × Nat -- modulus, residue
def modulus : List Row → Nat
  | [] => 1
  | (p, _) :: rs => p * modulus rs

def claims (x : Nat) : List Row → Prop
  | [] => True
  | (p, r) :: rs => x % p = r ∧ claims x rs

def coprimeRows : List Row → Bool
  | [] => true
  | (p,r) :: rs => decide (p > 1 ∧ r < p ∧ Nat.gcd p (modulus rs) = 1) && coprimeRows rs

def residueCheck (x : Nat) : List Row → Bool
  | [] => true
  | (p,r) :: rs => decide (x % p = r) && residueCheck x rs

def check (a bound : Nat) (rs : List Row) : Bool :=
  decide (a ≤ bound ∧ bound < modulus rs) && coprimeRows rs && residueCheck a rs

theorem residueCheck_sound (x : Nat) (rs : List Row) :
    residueCheck x rs = true → claims x rs := by
  induction rs with
  | nil => simp [claims]
  | cons z rs ih =>
    rcases z with ⟨p,r⟩
    simp [residueCheck, claims, ih] -- implication may need explicit
    intro h₁ h₂
    exact ⟨h₁, ih h₂⟩

theorem modEq_sound (a b : Nat) (rs : List Row)
    (hc : coprimeRows rs = true) (ha : claims a rs) (hb : claims b rs) :
    Nat.ModEq (modulus rs) a b := by
  induction rs with
  | nil => exact Nat.modEq_one
  | cons z rs ih =>
    rcases z with ⟨p,r⟩
    simp only [coprimeRows, Bool.and_eq_true, decide_eq_true_eq] at hc
    simp only [claims] at ha hb
    have hp : Nat.ModEq p a b := ha.1.trans hb.1.symm
    have hrest := ih hc.2 ha.2 hb.2
    have hcop : p.Coprime (modulus rs) := hc.1.2.2
    exact (Nat.modEq_and_modEq_iff_modEq_mul hcop).1 ⟨hp,hrest⟩

theorem sound (a bound trueCount : Nat) (rs : List Row)
    (accept : check a bound rs = true)
    (trueBound : trueCount ≤ bound)
    (trueResidues : claims trueCount rs) :
    trueCount = a := by
  simp only [check, Bool.and_eq_true, decide_eq_true_eq] at accept
  have hc := modEq_sound a trueCount rs accept.1.2
      (residueCheck_sound a rs accept.2) trueResidues
  have ha : a < modulus rs := Nat.lt_of_le_of_lt accept.1.1.1 accept.1.1.2
  have hb : trueCount < modulus rs := Nat.lt_of_le_of_lt trueBound accept.1.1.2
  change a % modulus rs = trueCount % modulus rs at hc
  rwa [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb, eq_comm] at hc

/- Characteristic-prime status is deliberately not part of CRT uniqueness:
   pairwise coprime integer moduli suffice. The Fourier proof separately
   requires a field, primitive root and nonzero normalization factor. -/
theorem cast_residue {p a r : Nat} [NeZero p]
    (hr : r < p) (h : (a : ZMod p) = (r : ZMod p)) : a % p = r := by
  have hv := congrArg ZMod.val h
  simpa [ZMod.val_natCast, Nat.mod_eq_of_lt hr] using hv

#print axioms sound
#print axioms cast_residue
end A380592.Certificate
