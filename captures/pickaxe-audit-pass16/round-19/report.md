# Pickaxe audit pass 16 round 19 - MineLifeClient.startStrike cancels and rolls back when faceAim refuses the body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** startStrike ignored PickaxeSwing.faceAim's false result, so a body with a missing or non-finite root still published active, played the arm and spent the cooldown without facing the seam.
- **Fix:** startStrike now checks faceAim and, when it refuses, resets the pattern, stops the loop, publishes idle, clears nextSwingAt and returns before the active publish and arm play.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
