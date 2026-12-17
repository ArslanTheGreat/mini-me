# Pickaxe audit pass 15 round 14 - MineLifeClient.startStrike rejects an aim whose magnitude overflows

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** startStrike rejected infinite components and tiny aim, but huge finite camera components made aim.Magnitude infinite and still passed the overflowed aim to faceAim, the log and the Swing remote.
- **Fix:** startStrike now computes aimMag after the infinite-component guard and falls back to forward aim when aimMag is not at least 0.1, infinite or NaN before faceAim.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round14` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
