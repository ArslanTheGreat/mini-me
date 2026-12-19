# Pickaxe audit pass 38 round 16 - MineLife.healthOf refuses a non-Instance player

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** MineLife.healthOf read player:GetAttribute("Mine_Health") on a non-Instance player.
- **Fix:** healthOf returns MAX_HEALTH before reading the attribute when player is not an Instance.
- **New vs earlier passes:** Pass 37 round 4 fixed OreNodes.dress pick requirement while this cycle ran, so this round was replaced with the fresh MineLife.healthOf player guard.
- **Renumber note:** Pass 37 was already claimed and completed rounds 1-20 by another lane on newest main while this cycle ran, so this cycle renumbered to pass 38 and did not overwrite pass 37. Three draft faults overlapped pass 37 (OreNodes.letter index, OreNodes.folders root and OreNodes.dress pick requirement); pass 37 fixes were kept and rounds 13, 14 and 16 were replaced with fresh guards.
- **Proof method:** all 20 new tests failed first on the pre-fix tree (exit 1, 20 failures); the fresh replacement rounds 13, 14 and 16 then failed first (exit 1, 3 failures) and passed after their fixes. Focused pass 38 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass38_round16.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 38 `Ran 20 tests in 0.010s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA files.
- **Commit:** `9b18ad05`.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; one hit per click and three-swing pattern unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no screen shake, trail or aura changes.
