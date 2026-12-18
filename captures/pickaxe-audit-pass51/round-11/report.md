# Pickaxe audit pass 51 round 11 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** Mining.nodeKind refuses a non-table Config.nodes row

**Fault:** Mining.nodeKind asserted only that the Config.nodes[kind] row was truthy, so a malformed non-table row passed the assertion and returned as a node definition.

**Fix:** Mining.nodeKind now asserts false with unknown node kind when the Config.nodes row is not a table.

**New vs earlier passes:** Fresh pass 51 guard; pass 48 round 8 guarded the Config.nodes table and pass 28 round 2 guarded the kind, but the row value itself was trusted.

**Pass note:** Pass 51 was claimed as free on newest main `d03493f6b` after pass 50 closed at `8e3cce97e`; no pass was overwritten.

**Proof:** Test `scripts/test/test_pickaxe_pass51_round11.py` failed first in the 20-test pre-fix run (`Ran 20 tests in 0.007s FAILED (failures=20)`) and passed after the fix. Fix commit `de4b9fdb2`. BETA source `projects/hidden-gems-beta/src/shared/Mining.luau` and map copy `projects/hidden-gems/shared/Mining.luau` are byte-identical with cmp. Focused pass 51: `Ran 20 tests in 0.005s OK`; focused pickaxe: `Ran 1365 tests in 0.915s OK (skipped=211)`; pickaxe-lane stale pins: `Ran 29 tests in 0.044s OK`. Real Studio Play proof on TahaLaptop against clip 8860 and Master's MP4 is still owed; R6 rows 7 and 10 stay OPEN.
