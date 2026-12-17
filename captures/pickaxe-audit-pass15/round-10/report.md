# Pickaxe audit pass 15 round 10 - PickaxeSwing.camShake clears the current Humanoid camera offset after a replacement

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The shake loop followed the current Humanoid, but the final clear only reset the Humanoid captured at shake start, leaving a replacement Humanoid with a parked offset.
- **Fix:** camShake now also reads the current Humanoid at the end and clears its CameraOffset when it differs from the original Humanoid and the token still matches.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round10` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
