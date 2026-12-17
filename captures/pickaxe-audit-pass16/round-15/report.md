# Pickaxe audit pass 16 round 15 - MineLifeClient.startStrike rolls back the pattern and cooldown when PickaxeSwing.play refuses

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** swingArm ignored PickaxeSwing.play's return value, so a refused R6 swing still consumed the pattern stage, started the pattern loop, published active and set the click cooldown.
- **Fix:** swingArm now returns PickaxeSwing.play and startStrike resets the pattern, stops the loop, publishes idle and clears nextSwingAt when the play length is not positive.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
