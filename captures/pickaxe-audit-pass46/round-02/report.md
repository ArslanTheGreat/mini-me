# Pickaxe audit pass 46 round 02 (TEST ONLY)

**Status:** TEST ONLY, 0 Studio Play frames, no save, no publish. Clip 8860 stays the judge.

**Title:** MineLifeClient.publishPattern refuses a non-number or non-finite stage

**Fault:** MineLifeClient.publishPattern compared stage > 0 and passed stage to PickaxeClip.strike without a numeric check.

**Fix:** publishPattern sets a non-number, NaN or infinite stage to 0 before the > 0 compare and strike call.

**New vs earlier passes:** Fresh pass 46 guard; pass 42 round 3 guarded publishPattern's player.Character, and pass 7/11 guarded stale attributes, not stage.

**Renumber note:** Pass 42 and pass 43 were already claimed and closed by other lanes on origin/main before this cycle landed; this cycle renumbered its draft pass 43 cycle to pass 46 and kept all pass 42 and pass 43 tests, fixes, proofs and ledger rows untouched. An initial round 17 draft for ToolUse.setFor non-Instance player overlapped pass 42 round 18 and was replaced with PhysicalMining.refuse.

**Proof:**
- Test: `scripts/test/test_pickaxe_pass46_round02.py`
- Before fix: exit 1 (test failed first)
- After fix: exit 0
- Focused pass 46: `Ran 20 tests in 0.008s OK`
- Focused pickaxe suite: `Ran 1265 tests in 0.683s FAILED (failures=1, skipped=211) with 0 pass 46 failures (1 outside-lane item: test_pickaxe_pass335 board heading lost on origin main)` (after origin merge; rerun in final check)
- BETA and map copies byte-identical with `cmp`
- Commit: `81872815`
- Proof folder: `captures/pickaxe-audit-pass46/round-02`

**Rules kept:** TEST ONLY, no Studio work, no save or publish; one hit per click and three-swing pattern unchanged; upright right-fist pick, slung idle/walk/run/jump rule and light hit/break rule unchanged; no map, movement, HUD, lighting or protected files changed.
