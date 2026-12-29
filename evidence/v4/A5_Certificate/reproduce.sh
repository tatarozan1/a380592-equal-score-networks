#!/usr/bin/env bash
set -euo pipefail
HERE=$(cd -- "$(dirname -- "$0")" && pwd)
OUT="${1:-$(mktemp -d)}"; mkdir -p -- "$OUT"; OUT=$(cd "$OUT" && pwd)
OLD_A5_DIR="${OLD_A5_DIR:-$HERE/../a5}"; OLD_A5_DIR=$(cd "$OLD_A5_DIR" && pwd)
: "${MATHLIB_DIR:?Set path to prepared pinned mathlib4 checkout.}"
MATHLIB_DIR=$(cd "$MATHLIB_DIR" && pwd)
LEAN=$(command -v lean); LAKE=$(command -v lake)
"$LEAN" --version; "$LEAN" --githash
grep -q 'version 4.8.0' <<<"$("$LEAN" --version)"
test "$(git -C "$MATHLIB_DIR" rev-parse HEAD)" = "b5eba595428809e96f3ed113bc7ba776c5f801ac"
LP=$(cd "$MATHLIB_DIR" && "$LAKE" env printenv LEAN_PATH)
LP=$(cd "$MATHLIB_DIR" && python3 -c 'import os,sys;print(":".join(map(os.path.abspath,sys.argv[1].split(":"))))' "$LP")
export LEAN_PATH="$OUT:$LP"
build() {
  local dir="$1" mod="$2"
  printf 'checking %s.lean\n' "$mod"
  (cd "$dir" && "$LEAN" -j1 -o "$OUT/$mod.olean" "$mod.lean") | tee "$OUT/$mod.log"
  test -s "$OUT/$mod.olean"
  if grep -E 'depends on axioms:.*sorryAx|declaration uses.*sorry|warning:|error:' "$OUT/$mod.log"; then exit 1; fi
}
for m in Foundations Polynomial Characters Box; do build "$OLD_A5_DIR" "$m"; done
for m in Certificate ScoreModel Projection FullChecksum Small TwistedProjection ReducedProjection PolynomialLink CertifiedRows SmallEvaluation; do build "$HERE" "$m"; done
echo 'PASS: 4 prerequisite modules + 10 new modules, actual reduced n2 Fourier and CRT theorem, direct n2/n3 counts, conditional n12/n13 CRT certificates.'
