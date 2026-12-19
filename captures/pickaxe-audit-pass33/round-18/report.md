# Pickaxe audit pass 33 round 18 - PickaxeClient.watch late legacy welded model refresh

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeClient.watch late legacy welded model refresh fault exposed on the pickaxe path.
- **Fix:** the ChildAdded refresh handles Tool, Pickaxe welded and BETA_Pick so a late legacy welded pick is swept.
- **New vs earlier passes:** Pass 21 round 14 swept legacy picks on watch; a late Pickaxe welded or BETA_Pick model did not trigger a refresh.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 33 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass33_round18.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 33 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `34b105c8` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
