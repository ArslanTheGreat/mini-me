# Pickaxe audit pass 36 round 10 - PickaxeCarry.motionNow strafe, back and turn-speed config reads refuse non-number values

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.motionNow passed non-number, non-string STRAFE_SPEED, STRAFE_BLEND, STRAFE_DEADZONE, STRAFE_FLIP_BLEND, STRAFE_STOP_BLEND, STRAFE_PUSH_BLEND, BACK_SPEED, BACK_BLEND, BACK_START_BLEND, BACK_SETTLE_BLEND and TURN_SPEED to tonumber.
- **Fix:** Each raw constant is cleared to nil before the existing tonumber read when it is not a number or string.
- **New vs earlier passes:** Pass 35 had already fixed PhysicalMining coreSeconds while this cycle ran, so this round was replaced with fresh unguarded PickaxeCarry.motionNow strafe, back and turn-speed config fields.
- **Renumber note:** Pass 35 was claimed by another lane on newest main while this cycle ran, so this cycle renumbered to pass 36 and did not overwrite pass 35. Pass 35 later fixed this earlier draft's fault (PickaxeSwing dt or PhysicalMining core timer), so this round was replaced with the fresh fault above.
- **Proof method:** the new test was run first on the pre-fix tree and failed (3 fresh rounds failed first), then the fix was applied and the same test plus the focused pass 36 tests passed (20 tests OK). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass36_round10.py`
- **Before fix:** exit 1 (expected fail) on fresh replacement test
- **After fix:** exit 0 (pass); pass 36 focused run 20 tests OK
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `a04c4dfa` (fresh replacement fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
