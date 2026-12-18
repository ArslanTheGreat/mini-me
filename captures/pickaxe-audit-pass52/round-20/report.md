# Pickaxe audit pass 52 round 20 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeTiers module load guards malformed speed inputs before math.min

**Fault:** PickaxeTiers passed Ladder.MAX_SPEED and row.speed straight to math.min during the tier build without checking both were finite positive numbers, so a malformed speed errored module load.

**Fix:** PickaxeTiers now validates row.speed and Ladder.MAX_SPEED and substitutes 1 and 1.5 before the math.min tier speed line.

**New vs earlier passes:** Fresh pass 52 guard; pass 47 rounds 13-16 guarded runtime speedFor and gapFor, but PickaxeTiers module load still passed raw speed inputs to math.min.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round20.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeTiers.luau` and map copy `projects/hidden-gems/Shared/PickaxeTiers.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
