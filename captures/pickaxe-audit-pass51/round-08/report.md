# Pickaxe audit pass 51 round 08 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Mining.pick skips malformed weight entries

**Fault:** Mining.pick added every ipairs(weights) entry raw into the total and running sums, so a non-number or non-finite weight errored the weighted pick.

**Fix:** Mining.pick now adds only finite number weights in both the total and running loops.

**New vs earlier passes:** Fresh pass 51 guard; pass 48 rounds 3 and 4 guarded non-table or empty weight lists, but malformed entries inside a table were still added raw.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round08.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/Mining.luau` and map copy `projects/hidden-gems/shared/Mining.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
