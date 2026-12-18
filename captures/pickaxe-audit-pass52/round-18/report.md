# Pickaxe audit pass 52 round 18 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeLadder.meshFor refuses a non-number mesh id

**Fault:** PickaxeLadder.meshFor returned PickaxeLadder.OWNED_MESHES[row.borrow] without checking the selected mesh id was a number, so a malformed mesh id escaped as a tier mesh.

**Fix:** PickaxeLadder.meshFor now returns nil when the selected OWNED_MESHES value is not a number.

**New vs earlier passes:** Fresh pass 52 guard; pass 43 round 16 guarded the OWNED_MESHES table, but not a non-number mesh id result.

**Pass note:** Pass 52 was claimed as free on newest main `af1b8df4b` after pass 51 closed at `b329d7900` at claim `6637a6baf`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass52_round18.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.008s FAILED (failures=20)`) and passed after the fix. Fix commit `2e2d242e3`. BETA source `projects/hidden-gems-beta/src/shared/PickaxeLadder.luau` and map copy `projects/hidden-gems/Shared/PickaxeLadder.luau` are byte-identical with cmp. Focused pass 52: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1385 tests in 0.807s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
