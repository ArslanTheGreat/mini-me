# Pickaxe audit pass 38 round 6 - PickaxeCarry.feelPose IDLE_DRIFT_BEND and IDLE_DRIFT_MOVE_CUT and AIR_STRAFE_CUT and AIR_STRAFE_LEAN and BACK_PULL and TURN_SWAY and TURN_HEAD config reads refuse non-number values

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. 0 Studio Play frames; no fake Play claim or screenshot.
- **Fault found:** PickaxeCarry.feelPose passed non-number, non-string IDLE_DRIFT_BEND, IDLE_DRIFT_MOVE_CUT, AIR_STRAFE_CUT, AIR_STRAFE_LEAN, BACK_PULL, TURN_SWAY, TURN_HEAD to tonumber.
- **Fix:** Each raw constant is cleared to nil before the existing tonumber read when it is not a number or string.
- **New vs earlier passes:** Fresh pass 38 guard on remaining unguarded PickaxeCarry.feelPose config fields; earlier pass 35 and pass 36 rounds covered different fields.
- **Renumber note:** Pass 37 was already claimed and completed rounds 1-20 by another lane on newest main while this cycle ran, so this cycle renumbered to pass 38 and did not overwrite pass 37. Three draft faults overlapped pass 37 (OreNodes.letter index, OreNodes.folders root and OreNodes.dress pick requirement); pass 37 fixes were kept and rounds 13, 14 and 16 were replaced with fresh guards.
- **Proof method:** all 20 new tests failed first on the pre-fix tree (exit 1, 20 failures); the fresh replacement rounds 13, 14 and 16 then failed first (exit 1, 3 failures) and passed after their fixes. Focused pass 38 run: 20 tests OK. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass38_round06.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0; focused pass 38 `Ran 20 tests in 0.010s OK`
- **Map copies:** synced byte-identical under `projects/hidden-gems` for the changed BETA files.
- **Commit:** `8bd2b497`.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; one hit per click and three-swing pattern unchanged; R6 C0 only, no RightShoulder.Transform, no R15; no screen shake, trail or aura changes.
