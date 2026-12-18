# Pickaxe audit pass 50 round 09 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** ToolOwn.wantedIds refuses a non-table Tools.IDS

**Fault:** wantedIds walked ipairs(Tools.IDS) without checking Tools.IDS was a table, so a malformed tool id list errored during the tool scan.

**Fix:** wantedIds now resets a non-table Tools.IDS to an empty table before the HG_Tools scan.

**New vs earlier passes:** Fresh pass 50 guard; pass 49 round 17 guarded sync and round 19 guarded ours, but wantedIds walked Tools.IDS unguarded.

**Pass note:** Pass 50 was claimed as free on newest main after pass 49 closed at `0f2e3cf7d`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass50_round09.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.009s FAILED (failures=20)`) and passed after the fix. Fix commit `358d53af6`. BETA source `projects/hidden-gems-beta/src/server/ToolOwn.luau` and map copy `projects/hidden-gems/Server/ToolOwn.luau` are byte-identical with cmp. Focused pass 50: `Ran 20 tests in 0.006s OK`; focused pickaxe: `Ran 1345 tests in 0.791s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.057s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
