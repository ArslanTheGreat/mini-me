# Pickaxe audit pass 53 round 05 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClip.sampleR6Keys guards malformed clip constants

**Fault:** PickaxeClip.sampleR6Keys clamped time and computed frame and caps from PickaxeClip.LENGTH, FPS, PITCH_CAP_DEG and ROOT_CAP_DEG without checking the constants were finite positive numbers, so a malformed constant poisoned the sample.

**Fix:** PickaxeClip.sampleR6Keys now resets malformed LENGTH, FPS, PITCH_CAP_DEG and ROOT_CAP_DEG to 20/30, 30, 95 and 8 before clamping time and computing the frame.

**Pass note:** Pass 53 was free on newest main `e8807117f` after pass 52 closed at `90fa17ca2`; no pass was overwritten. Fix commit `ce8e16ae0`.

**Proof:** Test `scripts/test/test_pickaxe_pass53_round05.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `ce8e16ae0`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeClip.luau` and map copy `projects/hidden-gems/Shared/PickaxeClip.luau` are byte-identical with cmp. Focused pass 53: `Ran 20 tests in 0.004s OK`; focused pickaxe: `Ran 1434 tests in 0.541s OK (skipped=211)`; regression: `Ran 42 tests in 0.048s OK (skipped=8)` plus `test_tool_rig` `Ran 11 tests in 0.008s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
