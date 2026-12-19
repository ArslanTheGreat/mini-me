# Pickaxe audit pass 51 round 16 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Tools.build refuses a non-table shape.tiers table

**Fault:** Tools.build indexed shape.tiers[tierKey] without checking shape.tiers was a table, so a malformed tiers field errored the tool build.

**Fix:** Tools.build now prints no tiers for tool and returns nil before indexing when shape.tiers is not a table.

**New vs earlier passes:** Fresh pass 51 guard; pass 25 round 4 guarded a non-string tier and pass 50 round 17 guarded Tools.triangles, but Tools.build read shape.tiers raw.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round16.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/Tools.luau` and map copy `projects/hidden-gems/shared/Tools.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
