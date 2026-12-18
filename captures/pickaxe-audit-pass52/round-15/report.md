# Pickaxe audit pass 52 round 15 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Tools.build refuses a malformed shape.handle

**Fault:** Tools.build read shape.handle.size, shape.handle.key and shape.handle.material straight into the handle part without checking the handle was a table with a Vector3 size and string key, so a malformed handle errored the build.

**Fix:** Tools.build now checks shape.handle and destroys the partial Tool before returning nil when the handle is malformed.

**New vs earlier passes:** Fresh pass 52 guard; pass 25 round 04 guarded tier selection, but build still read shape.handle fields raw.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round15.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/shared/Tools.luau` and map copy `projects/hidden-gems/Shared/Tools.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
