# Pickaxe audit pass 52 round 17 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeLadder.row refuses a non-table row entry

**Fault:** PickaxeLadder.row returned PickaxeLadder.rows[i] without checking the selected entry was a table, so a malformed row escaped to callers.

**Fix:** PickaxeLadder.row now returns nil, i when the selected row entry is not a table.

**New vs earlier passes:** Fresh pass 52 guard; pass 44 round 20 guarded the rows table and empty list, but not a non-table row entry.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round17.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` and map copy `projects/hidden-gems/Shared/PickaxeLadder.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
