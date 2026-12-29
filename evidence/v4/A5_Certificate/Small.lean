import Projection
import Certificate

namespace A380592.Certificate
open A380592 Finset

theorem primitive_test {K : Type*} [Field K] {m : Nat} (w : Kˣ)
    (hm : 0 < m) (hw : w ^ m = 1)
    (hs : ∀ x : Fin m, x.val ≠ 0 → w ^ x.val ≠ 1) :
    IsPrimitiveRoot w m :=
  (IsPrimitiveRoot.iff hm).2 ⟨hw, fun x h0 hlt => hs ⟨x,hlt⟩ h0.ne'⟩

def projectResidue {p : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (ref : Fin n) (fs : List (Fixture n)) (L : Nat) : Nat :=
  (project w ref fs L / (L : ZMod p)^n).val

theorem projectResidue_sound {p L : Nat} [Fact (Nat.Prime p)] (w : (ZMod p)ˣ)
    (hw : IsPrimitiveRoot w L) (ref : Fin n) (fs : List (Fixture n))
    (width : ∀ i, 3 * incidence fs i < L)
    (hL : (L : ZMod p) ≠ 0) :
    projectResidue w ref fs L = count fs ref % p := by
  unfold projectResidue
  rw [project_sound w hw ref fs width, mul_comm, mul_div_cancel_right₀ _ (pow_ne_zero _ hL)]
  exact ZMod.val_natCast _

instance : Fact (Nat.Prime 29) := ⟨by decide⟩
instance : Fact (Nat.Prime 53) := ⟨by decide⟩
instance : Fact (Nat.Prime 79) := ⟨by decide⟩

def w29 : (ZMod 29)ˣ := ZMod.unitOfCoprime 7 (by decide)
def w53 : (ZMod 53)ˣ := ZMod.unitOfCoprime 10 (by decide)
def w79 : (ZMod 79)ˣ := ZMod.unitOfCoprime 8 (by decide)

theorem w29_root : IsPrimitiveRoot w29 7 := primitive_test w29 (by decide) (by decide) (by decide)
theorem w53_root : IsPrimitiveRoot w53 13 := primitive_test w53 (by decide) (by decide) (by decide)
theorem w79_root : IsPrimitiveRoot w79 13 := primitive_test w79 (by decide) (by decide) (by decide)


#print axioms projectResidue_sound
#print axioms w29_root
end A380592.Certificate
