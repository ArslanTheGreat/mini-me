# Pickaxe audit pass 27 round 10 - PickaxeJuiceClient.criticalColour rejects a non-finite Color3 channel

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Pass note:** pass 25 closed on `origin/main` while this cycle ran. Pass 27 is a fresh cycle after pass 25 and does not overwrite pass 25.
- **Fault found:** PickaxeJuiceClient.criticalColour accepted a Color3 with a NaN or infinite channel for label and banner text.
- **Fix:** criticalColour requires finite R, G and B channels and uses the warm fallback otherwise.
- **New vs earlier passes:** Pass 21 round 13 guarded a non-Color3 criticalColour only; non-finite Color3 channels were not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass27_round10.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass27_round10.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `db7a169f`
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
