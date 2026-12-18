# Pickaxe audit pass 53 round 06 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeJuice.profile guards a malformed chosen profile

**Fault:** PickaxeJuice.profile indexed PickaxeJuice.PROFILES[PickaxeJuice.ORDER[n]] and returned the result without checking the ORDER key was a string or the chosen row was a table, so a malformed ORDER or profile error escaped.

**Fix:** PickaxeJuice.profile now returns nil for a non-string ORDER key and for a chosen row that is not a table, and clears a non-string first key before the pinned profile return.

**Pass note:** Pass 53 was free on newest main `e8807117f` after pass 52 closed at `90fa17ca2`; no pass was overwritten. Fix commit `ce8e16ae0`.

**Proof:** Test `scripts/test/test_pickaxe_pass53_round06.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `ce8e16ae0`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeJuice.luau` and map copy `projects/hidden-gems/Shared/PickaxeJuice.luau` are byte-identical with cmp. Focused pass 53: `Ran 20 tests in 0.004s OK`; focused pickaxe: `Ran 1434 tests in 0.541s OK (skipped=211)`; regression: `Ran 42 tests in 0.048s OK (skipped=8)` plus `test_tool_rig` `Ran 11 tests in 0.008s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
