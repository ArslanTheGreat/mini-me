# Pickaxe audit pass 30 round 4 - ToolUse.sack Haul

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolUse sack job passed a table or boolean Haul to tonumber and let NaN or infinite poison the haul.
- **Fix:** sack reads raw Haul, rejects non-number and non-string values, resets non-finite or negative values to 0 and stores whole haul + 1.
- **New vs earlier passes:** Pass 29 guarded tonumber inputs in Pickaxe, PickaxeHit, PickaxeJuice, PickaxeTiers, PickaxeLadder, PickaxeCarry and ToolOwn; ToolUse sack Haul was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 30 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass30_round04.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 30 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `16d0410d` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
