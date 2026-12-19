# Pickaxe audit pass 50 round 18 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeJuice.windowFrames refuses a zero fallback end frame

**Fault:** When FOLLOW_FRAME was bad and both fallback frame counts were bad or missing, the fallback sum became 0 and skipped the 12-frame fallback, leaving an empty trail window.

**Fix:** windowFrames now replaces a zero fallback endFrame with 12 before the final finite validation.

**New vs earlier passes:** Fresh pass 50 guard; pass 39 guarded raw fallback types, but a zero sum from two bad fallbacks was accepted.

**Pass note:** Pass 50 was claimed as free on newest main after pass 49 closed at `0f2e3cf7d`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass50_round18.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `358d53af6`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeJuice.luau` and map copy `projects/hidden-gems/Shared/PickaxeJuice.luau` are byte-identical with cmp. Focused pass 50: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1345 tests in 0.791s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.057s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
