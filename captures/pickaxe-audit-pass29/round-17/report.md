# Pickaxe audit pass 29 round 17 - MineLifeClient.startStrike contact

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** MineLifeClient.startStrike contact only refused numeric dead or NaN Health, so a non-number or infinite Health body still sent the blow.
- **Fix:** The contact callback returns when live Health is not a number or is infinite.
- **New vs earlier passes:** Pass 27 round 15 and pass 23 round 20 guarded startStrike entry Health; its contact callback had no non-number or infinite guard.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 29 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass29_round17.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 29 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `db202739` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
