# Pickaxe audit pass 50 round 10 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** ToolOwn.start refuses a non-table Tools.IDS at startup print

**Fault:** ToolOwn.start passed Tools.IDS to table.concat for the ready print without checking it was a table, so a malformed list errored at start.

**Fix:** ToolOwn.start now resets a non-table Tools.IDS to an empty table before the ready print.

**New vs earlier passes:** Fresh pass 50 guard; sync guarded its own list use, but startup table.concat had no table guard.

**Pass note:** Pass 50 was claimed as free on newest main after pass 49 closed at `0f2e3cf7d`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass50_round10.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `358d53af6`. BETA source `projects/hidden-gems-beta/src/server/ToolOwn.luau` and map copy `projects/hidden-gems/Server/ToolOwn.luau` are byte-identical with cmp. Focused pass 50: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1345 tests in 0.791s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.057s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
