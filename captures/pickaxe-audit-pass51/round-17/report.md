# Pickaxe audit pass 51 round 17 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeClient.studs refuses a non-Vector3 size

**Fault:** PickaxeClient.studs read size.X, size.Y and size.Z without checking size was a Vector3, so a malformed size errored the fit log line.

**Fix:** PickaxeClient.studs now returns 0.00 x 0.00 x 0.00 before reading XYZ when size is not a Vector3.

**New vs earlier passes:** Fresh pass 51 guard; pass 30 round 20 guarded a non-BasePart handle before passing its Size, but studs itself trusted the vector.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round17.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/client/PickaxeClient.luau` and map copy `projects/hidden-gems/Client/PickaxeClient.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
