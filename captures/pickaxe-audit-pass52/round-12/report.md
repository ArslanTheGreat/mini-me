# Pickaxe audit pass 52 round 12 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeJuiceClient.seamNear skips a non-table seam or non-Vector3 point

**Fault:** PickaxeJuiceClient.seamNear read entry.spent and entry.point on every Seams.all result without checking the entry was a table or the point was a Vector3, so a malformed seam entry errored the proximity scan.

**Fix:** PickaxeJuiceClient.seamNear now skips a non-table seam entry and a non-Vector3 point before reading spent or computing distance.

**New vs earlier passes:** Fresh pass 52 guard; pass 51 round 13 guarded Seams.nearest entries, but PickaxeJuiceClient.seamNear still read them raw.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round12.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau` and map copy `projects/hidden-gems/Client/PickaxeJuiceClient.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
