# Pickaxe audit pass 44 round 12 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** PhysicalMining.toolOf refuses a non-Instance player

**Fault:** PhysicalMining.toolOf fell through pickaxeInHand and read player:GetAttribute("BETA_Pick") on a non-Instance player.

**Fix:** toolOf returns TOOL[1], 1 before the pick read when typeof(player) is not Instance.

**New vs earlier passes:** Fresh pass 44 guard; pass 11/21 round 17 sanitized numeric pick levels and pass 28/39 guarded pickaxeInHand's player/character, not toolOf's player.

**Renumber note:** Pass 42 and pass 43 were already claimed and closed by other lanes on origin/main before this cycle landed; this cycle renumbered its draft pass 43 cycle to pass 44 and kept all pass 42 and pass 43 tests, fixes, proofs and ledger rows untouched. An initial round 17 draft for ToolUse.setFor non-Instance player overlapped pass 42 round 18 and was replaced with PhysicalMining.refuse.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass44_round12.py`
- Before fix: exit 1 (test failed first)
- After fix: exit 0
- Focused pass 44: `Ran 20 tests in 0.008s OK`
- Focused pickaxe suite: `Ran 1244 tests in 0.767s OK (skipped=211)` (after origin merge; rerun in final check)
- BETA and map copies byte-identical with `cmp`
- Commit: `81872815`
- Proof folder: `captures/pickaxe-audit-pass44/round-12`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
