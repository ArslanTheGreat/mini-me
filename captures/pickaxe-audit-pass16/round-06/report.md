# Pickaxe audit pass 16 round 6 - PickaxeSwing validates server wall time and keeps contact delay non-negative

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A non-finite GetServerTimeNow result at start or contact poisoned HG_SwingStartWall, HG_MarkerWall and HG_ContactDelay, and a rolled-back wall clock could publish a negative contact delay.
- **Fix:** playR6 clears a non-finite startedWall and fireImpact validates contactWall, falls back to the finite start wall, clamps contactWall forward and computes HG_ContactDelay from the validated start wall.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
