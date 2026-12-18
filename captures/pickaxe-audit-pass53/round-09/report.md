# Pickaxe audit pass 53 round 09 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Tools.cooldown guards a malformed cooldown value

**Fault:** Tools.cooldown returned shape.cooldown without checking it was a finite positive number, so a malformed cooldown escaped to callers.

**Fix:** Tools.cooldown now resets a non-number, non-finite or non-positive shape.cooldown to 1 before the pinned return.

**Pass note:** Pass 53 was free on newest main `e8807117f` after pass 52 closed at `90fa17ca2`; no pass was overwritten. Fix commit `ce8e16ae0`.

**Proof:** Test `scripts/test/test_pickaxe_pass53_round09.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `ce8e16ae0`. BETA source `projects/hidden-gems-beta/src/shared/Tools.luau` and map copy `projects/hidden-gems/Shared/Tools.luau` are byte-identical with cmp. Focused pass 53: `Ran 20 tests in 0.004s OK`; focused pickaxe: `Ran 1434 tests in 0.541s OK (skipped=211)`; regression: `Ran 42 tests in 0.048s OK (skipped=8)` plus `test_tool_rig` `Ran 11 tests in 0.008s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
