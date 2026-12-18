# Pickaxe audit pass 40 round 4 - MineLife.swingGap raw BETA_Pick fallback refuses non-number values

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** MineLife.swingGap passed a non-number, non-string BETA_Pick attribute to tonumber when no equipped tier was found.
- **Fix:** A rawPick local is cleared to nil before tonumber(rawPick) or 1 when BETA_Pick is not a number or string.
- **New vs earlier passes:** Fresh pass 40 guard; pass 38 covered PickaxeCarry config fields and pass 39 round 1 covered PickaxeCarry.reset character walk, so this target was still unguarded.
- **Renumber note:** Pass 39 was free when this cycle pulled newest main (4195299a); while this cycle ran another lane claimed pass 39 round 1 (PickaxeCarry.reset) on main. This cycle renumbered to pass 40, did not overwrite pass 39, and kept the pass 39 round 1 test.
- **Proof method:** all 20 new tests failed first on the pre-fix tree (exit 1, 20 failures); after the fixes the focused pass 40 run passed 20 of 20. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass40_round04.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 40 `Ran 20 tests in 0.007s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA files.
- **Commit:** `a4ca5b54`.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; one hit per click and three-swing pattern unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no screen shake, trail or aura changes.
