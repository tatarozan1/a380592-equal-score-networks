import Polynomial
import ScoreModel

namespace A380592.Certificate
open A380592 MvPolynomial
noncomputable section

def toScore (e : Exp n) : Score n := fun i => e i

theorem bump_score (f : Fixture n) (o : Outcome) (s : Score n) (i : Fin n) :
    addOutcome f o s i = s i + bump f o i := by
  cases o <;> simp [addOutcome,bump,Finsupp.single_apply,eq_comm]

theorem histories_scores (fs : List (Fixture n)) (s : Score n) :
    (histories fs).map (fun e i => s i + e i) = allScores fs s := by
  induction fs generalizing s with
  | nil => simp [histories,allScores]
  | cons f fs ih =>
    simp only [histories, List.map_append, List.map_map, allScores]
    rw [← ih (addOutcome f Outcome.home s), ← ih (addOutcome f Outcome.draw s),
        ← ih (addOutcome f Outcome.away s)]
    simp only [Function.comp_def, Finsupp.add_apply, bump_score, add_assoc]

theorem ways_mass_score (p : Exp n) (xs : List (Exp n)) :
    ways p xs = mass (fun s : Score n => if s = toScore p then 1 else 0)
      (xs.map toScore) := by
  classical
  induction xs with
  | nil => simp [ways,mass]
  | cons x xs ih =>
    have h : toScore x = toScore p ↔ x = p := by
      constructor
      · intro hh
        apply Finsupp.ext
        intro i
        exact congrFun hh i
      · intro hh; rw [hh]
    by_cases he : x = p
    · simp [ways,mass,he,ih]
    · have hn : ¬toScore x = toScore p := fun e => he (h.mp e)
      simp [ways,mass,he,hn,ih]

/- This identifies the literal generating function coefficient with the
   same score-history list used by the verified Fourier evaluator. -/
theorem literal_coefficient_count (fs : List (Fixture n)) (p : Exp n) :
    coeff p (productGF fs) =
      mass (fun s : Score n => if s = toScore p then 1 else 0)
        (allScores fs (fun _ => 0)) := by
  rw [coeff_is_history_count,ways_mass_score]
  have hh := histories_scores fs (fun _ => 0)
  simp only [zero_add] at hh
  rw [← hh]
  rfl

#print axioms literal_coefficient_count
end
end A380592.Certificate
