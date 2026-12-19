# Pickaxe audit pass 52 round 09 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeSwing.camShake refuses a malformed token map value

**Fault:** PickaxeSwing.camShake computed the next token as (camShakeToken[character] or 0) + 1 without checking the stored token was a number, so a malformed token map value errored the shake setup.

**Fix:** PickaxeSwing.camShake now checks the stored token and resets a non-finite or non-number value to 0 before adding one.

**New vs earlier passes:** Fresh pass 52 guard; pass 8 round 11 guarded shake cancellation, but not a malformed token map value.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round09.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeSwing.luau` and map copy `projects/hidden-gems/Shared/PickaxeSwing.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
