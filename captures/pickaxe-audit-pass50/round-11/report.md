# Pickaxe audit pass 50 round 11 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClient.tierNow refuses malformed PickaxeTiers.MAX_TIER

**Fault:** tierNow passed PickaxeTiers.MAX_TIER to math.clamp without checking it was a finite number at least 1, so a malformed maximum broke tier display.

**Fix:** tierNow now resets malformed PickaxeTiers.MAX_TIER to 8 before math.clamp.

**New vs earlier passes:** Fresh pass 50 guard; BETA_Pick inputs were guarded in pass 7, 9, 17 and 23, but the ladder maximum was not.

**Pass note:** Pass 50 was claimed as free on newest main after pass 49 closed at `0f2e3cf7d`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass50_round11.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `358d53af6`. BETA source `projects/hidden-gems-beta/src/client/PickaxeClient.luau` and map copy `projects/hidden-gems/Client/PickaxeClient.luau` are byte-identical with cmp. Focused pass 50: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1345 tests in 0.791s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.057s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
