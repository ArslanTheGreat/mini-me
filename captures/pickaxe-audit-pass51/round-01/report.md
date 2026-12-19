# Pickaxe audit pass 51 round 01 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeTiers module load refuses a non-table Ladder.rows

**Fault:** The PickaxeTiers tier build loop walked ipairs(Ladder.rows) without checking Ladder.rows was a table, so a malformed ladder rows list errored module load.

**Fix:** PickaxeTiers now resets a non-table Ladder.rows to an empty table before the tier build loop.

**New vs earlier passes:** Fresh pass 51 guard; pass 44 rounds 3 and 6 guarded Ladder.rows in order and prices, but PickaxeTiers still walked it unguarded at module load.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round01.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeTiers.luau` and map copy `projects/hidden-gems/shared/PickaxeTiers.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
