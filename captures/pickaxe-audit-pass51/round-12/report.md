# Pickaxe audit pass 51 round 12 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Seams.closestOnBox refuses non-finite size components

**Fault:** Seams.closestOnBox passed size into the half extents and math.clamp without checking its components were finite, so NaN or infinite size returned a non-finite closest point.

**Fix:** Seams.closestOnBox now returns Vector3.zero before the transform when any size component is NaN or infinite.

**New vs earlier passes:** Fresh pass 51 guard; pass 47 round 20 guarded non-Vector3 inputs and pass 50 round 16 guarded a non-finite point, but the box size components were unguarded.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round12.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/Seams.luau` and map copy `projects/hidden-gems/shared/Seams.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
