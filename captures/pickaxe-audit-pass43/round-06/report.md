# Pickaxe audit pass 43 round 06 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PickaxeSwing.fireImpact refuses a non-Instance character or non-table state

**Fault:** PickaxeSwing.fireImpact read state.fired and wrote character attributes without guarding character or state.

**Fix:** fireImpact returns before state.fired and SetAttribute when character is not an Instance or state is not a table.

**New vs earlier passes:** Fresh pass 43 guard; pass 9 round 7 and pass 34/pass 29 covered contact timing and health, not fireImpact inputs.

**Renumber note:** Pass 42 was already claimed and closed by another lane on origin/main before this cycle landed; this cycle claimed pass 43 and kept all pass 42 tests, fixes, proofs and ledger rows untouched. An initial round 17 draft for ToolUse.setFor non-Instance player overlapped pass 42 round 18 and was replaced with PhysicalMining.refuse.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass43_round06.py`
- Before fix: exit 1 (test failed first)
- After fix: exit 0
- Focused pass 43: `Ran 20 tests in 0.008s OK`
- Focused pickaxe suite: `Ran 1224 tests in 0.804s OK (skipped=211)` (after origin merge; rerun in final check)
- BETA and map copies byte-identical with `cmp`
- Commit: `81872815`
- Proof folder: `captures/pickaxe-audit-pass43/round-06`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
