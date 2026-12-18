# Pickaxe audit pass 29 round 1 - PickaxeSwing.camShake

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeSwing.camShake kept writing CameraOffset for a non-number or infinite Health body.
- **Fix:** The shake loop reads live Health and returns when it is not a number, NaN or infinite.
- **New vs earlier passes:** Pass 17 round 19 and pass 18 round 20 guarded PickaxeJuiceClient.shake on invalid Health; PickaxeSwing.camShake had no Health type or infinity guard.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 29 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass29_round01.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 29 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `f9747e88` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
