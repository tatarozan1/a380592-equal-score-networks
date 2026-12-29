import ScoreModel
import Box
import Mathlib.Data.Nat.ModEq

namespace A380592.Certificate
open A380592 Finset

def diff (p : Score n) (ref i : Fin n) : Int := (p i : Int) - (p ref : Int)

def chi {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n) (p : Score n) : K :=
  ∏ i, (↑(q i ^ diff p ref i) : K)

theorem chi_zero {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n) :
    chi q ref (fun _ => 0) = 1 := by
  simp [chi,diff]

theorem chi_outcome {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n)
    (f : Fixture n) (o : Outcome) (s : Score n) :
    chi q ref (addOutcome f o s) = chi q ref s * chi q ref (addOutcome f o (fun _ => 0)) := by
  unfold chi
  rw [← prod_mul_distrib]
  apply prod_congr rfl
  intro i _
  have hs (j : Fin n) : (addOutcome f o s j : Int) =
       (s j : Int) + (addOutcome f o (fun _ => 0) j : Int) := by
    cases o <;> simp [addOutcome, Nat.cast_add]
  simp only [diff,hs]
  rw [show (↑(s i) : Int) + ↑(addOutcome f o (fun _ => 0) i) -
      (↑(s ref) + ↑(addOutcome f o (fun _ => 0) ref)) =
      ↑(s i) - ↑(s ref) + (↑(addOutcome f o (fun _ => 0) i) -
       ↑(addOutcome f o (fun _ => 0) ref)) by ring]
  rw [zpow_add]
  rfl

def massK {K : Type*} [Field K] (w : α → K) : List α → K
  | [] => 0
  | a::xs => w a + massK w xs

theorem massK_append {K : Type*} [Field K] (w : α → K) (xs ys : List α) :
    massK w (xs++ys) = massK w xs + massK w ys := by
  induction xs with
  | nil => simp [massK]
  | cons a xs ih => simp [massK, ih, add_assoc]

def leg {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n) (f : Fixture n) : K :=
  chi q ref (addOutcome f Outcome.home (fun _ => 0)) +
  chi q ref (addOutcome f Outcome.draw (fun _ => 0)) +
  chi q ref (addOutcome f Outcome.away (fun _ => 0))

/- Evaluates the product, without enumeration of fixture histories. -/
def eval {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n) : List (Fixture n) → K
  | [] => 1
  | f::fs => leg q ref f * eval q ref fs

theorem eval_semantics {K : Type*} [Field K] (q : Fin n → Kˣ) (ref : Fin n)
    (fs : List (Fixture n)) (s : Score n) :
    massK (chi q ref) (allScores fs s) = chi q ref s * eval q ref fs := by
  induction fs generalizing s with
  | nil => simp [allScores,massK,eval]
  | cons f fs ih =>
    simp only [allScores,massK_append,ih,eval,leg]
    rw [chi_outcome q ref f Outcome.home s, chi_outcome q ref f Outcome.draw s, chi_outcome q ref f Outcome.away s]
    ring

theorem sum_massK_swap {K β : Type*} [Field K] (S : Finset β) (f : β → α → K)
    (xs : List α) : (∑ t ∈ S, massK (f t) xs) = massK (fun x => ∑ t ∈ S, f t x) xs := by
  induction xs with
  | nil => simp [massK]
  | cons a xs ih => simp [massK,sum_add_distrib,ih]

theorem massK_congr {K : Type*} [Field K] (f g : α → K) (xs : List α)
    (h : ∀ x ∈ xs, f x = g x) : massK f xs = massK g xs := by
  induction xs with
  | nil => simp [massK]
  | cons a xs ih =>
    simp only [massK]
    rw [h a (by simp), ih (fun x hx => h x (by simp [hx]))]

theorem massK_cast_scale {K : Type*} [Field K] (f : α → Nat) (xs : List α) (c : K) :
    massK (fun x => c * (f x : K)) xs = c * (mass f xs : K) := by
  induction xs with
  | nil => simp [massK,mass]
  | cons a xs ih => simp [massK,mass,ih,mul_add]

theorem chi_nat_phases {K : Type*} [Field K] (w : Kˣ) (ref : Fin n)
    (p : Score n) (t : Fin n → Nat) :
    chi (fun i => w ^ t i) ref p = ∏ i, (↑(w ^ diff p ref i) : K) ^ (t i) := by
  unfold chi
  apply prod_congr rfl
  intro i _
  change (↑((w ^ t i) ^ diff p ref i) : K) = _
  simp only [← zpow_natCast]
  rw [← zpow_mul, mul_comm, zpow_mul, Units.val_zpow_eq_zpow_val]

def box (n L : Nat) := Fintype.piFinset (fun _ : Fin n => range L)

def project {K : Type*} [Field K] (w : Kˣ) (ref : Fin n)
    (fs : List (Fixture n)) (L : Nat) : K :=
  ∑ t ∈ box n L, eval (fun i => w ^ t i) ref fs

theorem narrow_congruence (x y L : Nat) (hx : x < L) (hy : y < L) :
    ((L : Int) ∣ (x : Int) - (y : Int)) ↔ x = y := by
  rw [← Nat.modEq_iff_dvd]
  simp only [Nat.ModEq, Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy, eq_comm]

/- Complete finite-box product evaluation equals the actual count in the
   field, after multiplication by L^n (a redundant reference coordinate
   is retained to make the evaluator simple and independent). -/
theorem project_sound {K : Type*} [Field K] {L : Nat} (w : Kˣ)
    (hw : IsPrimitiveRoot w L) (ref : Fin n) (fs : List (Fixture n))
    (width : ∀ i, 3 * incidence fs i < L) :
    project w ref fs L = (L : K)^n * (count fs ref : K) := by
  classical
  let xs := allScores fs (fun _ => 0)
  unfold project
  have hs (t : Fin n → Nat) : eval (fun i => w ^ t i) ref fs =
      massK (chi (fun i => w ^ t i) ref) xs := by
    simp [xs, eval_semantics, chi_zero]
  simp_rw [hs]
  rw [sum_massK_swap]
  unfold count
  change massK _ xs = (L : K)^n * (mass (diagonal ref) xs : K)
  rw [← massK_cast_scale]
  apply massK_congr
  intro p hp
  have bound (i : Fin n) : p i < L := by
    have h := every_score_bounded fs (fun _ => 0) p hp i
    exact lt_of_le_of_lt (by simpa using h) (width i)
  simp only [chi_nat_phases,box,box_orthogonal w hw, Fintype.card_fin]
  have equiv : (∀ i : Fin n, (L : Int) ∣ diff p ref i) ↔
      ∀ i : Fin n, p i = p ref := by
    simp only [diff,narrow_congruence _ _ _ (bound _) (bound ref)]
  by_cases hd : ∀ i : Fin n, p i = p ref
  · simp [diagonal, hd, equiv.mpr hd]
  · have hn : ¬ (∀ i : Fin n, (L : Int) ∣ diff p ref i) := fun hh => hd (equiv.mp hh)
    rw [if_neg hn, diagonal, if_neg hd]
    simp

#print axioms eval_semantics
#print axioms project_sound
end A380592.Certificate
