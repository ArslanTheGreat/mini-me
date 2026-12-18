# Pickaxe audit pass 35 round 1 - PickaxeCarry.dropReturnFor raw stage guard

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.dropReturnFor raw stage guard fault on the pickaxe path.
- **Fix:** dropReturnFor refuses a non-number, non-string stage before tonumber.
- **New vs earlier passes:** Pass 27 round 4 guarded a non-table DROP_RETURN_STAGE and pass 33 round 17 guarded dropDepthFor; dropReturnFor's own raw stage was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 35 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass35_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 35 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `7598154c` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
