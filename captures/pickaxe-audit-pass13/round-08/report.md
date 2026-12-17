# Pickaxe audit pass 13 round 8 - PickaxeCarry keeps the sling head up and back clear of the head

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** carryBasis accepted any finite head direction, so a forward or downward override pointed the pickaxe head into the body, head or camera.
- **Fix:** carryBasis now requires the head axis to point up and back (Y > 0.1 and Z > -0.05) before using it, and falls back to the designed sling axis otherwise.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round08` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
