# Pickaxe audit pass 49 round 16 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** ToolOwn.toolName refuses a missing tier row

**Fault:** toolName read .name from PickaxeTiers.forPick without checking the result was a table with a string name, so a missing tier row errored.

**Fix:** toolName now returns HG_Tool_pickaxe before reading name when forPick returns a missing or malformed tier row.

**New vs earlier passes:** Fresh pass 49 guard; pass 48 round 20 guarded pickaxeCurrent record, but toolName read forPick.name unguarded.

**Pass note:** Pass 49 was claimed as free on newest main after pass 48 closed at `b12d83e76`; no pass was overwritten.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass49_round16.py`
- Before fix: exit 1 (this test failed first in the 20-test pre-fix run: `Ran 20 tests FAILED (failures=20)`)
- After fix: exit 0
- Focused pass 49: `Ran 20 tests in 0.007s OK`
- Focused pickaxe suite: `Ran 1325 tests in 0.820s OK (skipped=211)`
- Pickaxe-lane stale pins: 29 tests OK (`test_pickaxe_pass27_round10`, `test_ore_grades`, `test_pickaxe_pass9_round15`, `test_pickaxe_pass42_round16`, `test_pickaxe_pass43_round19`, `test_pickaxe_retime`)
- BETA and map copies byte-identical with `cmp`
- Commit: `129cc3a7b`
- Proof folder: `captures/pickaxe-audit-pass49/round-16`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
