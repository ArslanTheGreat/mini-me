# Pickaxe audit pass 51 round 05 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeIK.clear refuses a non-string CONTROL_NAME

**Fault:** PickaxeIK.clear passed PickaxeIK.CONTROL_NAME to FindFirstChild without checking it was a string, so a malformed control name errored cleanup.

**Fix:** PickaxeIK.clear now resets a non-string CONTROL_NAME to HG_IKControl before the control lookup.

**New vs earlier passes:** Fresh pass 51 guard; pass 26 round 13 guarded a non-Instance character, but the control attribute name constant was raw.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round05.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeIK.luau` and map copy `projects/hidden-gems/shared/PickaxeIK.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
