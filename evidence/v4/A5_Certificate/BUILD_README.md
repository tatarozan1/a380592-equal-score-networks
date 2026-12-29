# Source-only Lean supplement: 14 modules

Historical build: Lean 4.8.0, mathlib v4.8.0 at commit `b5eba595428809e96f3ed113bc7ba776c5f801ac`. The preserved `replay.log` and `resources.txt` record the completed V4 run (4 prerequisite modules + 10 certificate modules; 57.809s, return code 0). This public release includes exactly those 14 Lean files unmodified. No precompiled modules, third-party source, Lake cache, or toolchain binaries are included. The public release check does **not** rebuild Lean.

For an optional rebuild, install the pinned public [Lean 4.8.0 toolchain](https://github.com/leanprover/lean4/releases/tag/v4.8.0) and prepare a [mathlib4 checkout](https://github.com/leanprover-community/mathlib4/tree/b5eba595428809e96f3ed113bc7ba776c5f801ac) at the matching commit, with required dependencies and module caches. Use local paths; a separate writable build directory is recommended. From the evidence root, on Linux/POSIX:

```sh
export OLD_A5_DIR="$(cd v4/A5_Formal && pwd)"
# Set MATHLIB_DIR to the actual prepared matching public mathlib4 checkout.
# Use Lean 4.8.0 and lake on PATH.
bash v4/A5_Certificate/reproduce.sh
```

The historical script checks the toolchain and mathlib commit, checks prerequisites Foundations/Polynomial/Characters/Box, checks 10 certificate modules, and uses a fresh temporary build directory. Its recorded declaration axiom dependencies are the standard allowed ones only (propext, Classical.choice, Quot.sound). Kernel checks model and polynomial link, finite character projectors, selected small counts (n=2 and 3), an actual reduced n=2 Fourier evaluation, and conditional CRT acceptance. True large numerical residues and the stronger n=13 upper-bound premise remain inputs; public release does not assert proof-assistant verification of the numerical production kernels, the full asymptotics, the n=14 residue truth, or the finite general-k theorem. Dependencies are acquired separately under their own terms.

To prepare a fresh matching public cache, the following setup is available in a separate workspace (network access and disk capacity needed; not part of the fast checker):

```sh
git clone --depth 1 --branch v4.8.0 https://github.com/leanprover-community/mathlib4.git mathlib4
export MATHLIB_DIR="$(cd mathlib4 && pwd)"
git -C "$MATHLIB_DIR" rev-parse HEAD
(cd "$MATHLIB_DIR" && lake exe cache get)
```

Expected mathlib commit is the exact hash given above; the included rebuild script refuses a mismatch. Before invoking the script, return to the unpacked evidence root and set `OLD_A5_DIR` as shown above.
