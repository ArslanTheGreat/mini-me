# Pickaxe audit pass 43 round 09 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PhysicalMining.sibling refuses a non-string sibling name

**Fault:** PhysicalMining.sibling indexed siblings and called FindFirstChild/WaitForChild with a non-string name.

**Fix:** sibling returns nil before the cache lookup and child lookup when type(name) is not string.

**New vs earlier passes:** Fresh pass 43 guard; pass 149 added sibling timeouts, not a non-string name.

**Renumber note:** Pass 42 was already claimed and closed by another lane on origin/main before this cycle landed; this cycle claimed pass 43 and kept all pass 42 tests, fixes, proofs and ledger rows untouched. An initial round 17 draft for ToolUse.setFor non-Instance player overlapped pass 42 round 18 and was replaced with PhysicalMining.refuse.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass43_round09.py`
- Before fix: exit 1 (test failed first)
- After fix: exit 0
- Focused pass 43: `Ran 20 tests in 0.008s OK`
- Focused pickaxe suite: `Ran 1224 tests in 0.804s OK (skipped=211)` (after origin merge; rerun in final check)
- BETA and map copies byte-identical with `cmp`
- Commit: `81872815`
- Proof folder: `captures/pickaxe-audit-pass43/round-09`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
