# Pickaxe audit pass 50 round 01 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClip.patternStep refuses malformed totalFrames

**Fault:** patternStep divided row.totalFrames by PickaxeClip.FPS without checking totalFrames was a positive finite number, so a malformed row poisoned the swing end time.

**Fix:** patternStep now clears activeStage and elapsed and returns end, 0, fromStage before the divide when row.totalFrames is not a positive finite number.

**New vs earlier passes:** Fresh pass 50 guard; pass 49 round 04 guarded a missing strike row and round 05 guarded FPS, but the totalFrames field had no guard.

**Pass note:** Pass 50 was claimed as free on newest main after pass 49 closed at `0f2e3cf7d`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass50_round01.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `358d53af6`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeClip.luau` and map copy `projects/hidden-gems/shared/PickaxeClip.luau` are byte-identical with cmp. Focused pass 50: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1345 tests in 0.791s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.057s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
