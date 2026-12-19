# Pickaxe audit pass 28 round 8 - PickaxeLadder.row

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeLadder.row passed a table or boolean index to tonumber, which errored before the clamp.
- **Fix:** row resets a non-number, non-string index to 1 before tonumber.
- **New vs earlier passes:** Pass 7 round 1 and pass 22 round 17 guarded NaN and infinite row indexes; a table or boolean index still reached tonumber.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 28 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass28_round08.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 28 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `43ffa5e4` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
