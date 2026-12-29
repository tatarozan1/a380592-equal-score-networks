import ReducedProjection
namespace A380592.Certificate

instance : Fact (Nat.Prime 17) := ⟨by decide⟩
def z17 : (ZMod 17)ˣ := ZMod.unitOfCoprime 2 (by decide)
theorem z17_root : IsPrimitiveRoot z17 8 :=
  primitive_test z17 (by decide) (by decide) (by decide)

set_option maxRecDepth 10000 in
set_option maxHeartbeats 0 in
theorem eval2_reduced : reducedResidue z17 (0 : Fin 2) (fixtures 2) 4 = 3 := by decide

theorem fft2 : count (fixtures 2) (0 : Fin 2) = 3 := by
  apply sound 3 9 _ [(17,3)] (by decide)
  · exact le_trans (count_upper _ _) (by decide)
  · simp only [claims, and_true]
    rw [← reducedResidue_sound (n := 2) (L := 4) z17 z17_root _ _ (by decide) (by decide) (by decide), eval2_reduced]

#print axioms eval2_reduced
#print axioms fft2
end A380592.Certificate
