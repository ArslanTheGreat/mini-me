# Pickaxe audit pass 16 round 10 - PickaxeCarry protects third-person camera bounds while the shoulder carry renders

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Another script or player setting could put the camera in Classic-free first person or inside the 8-12 stud third-person range while the shoulder sling was active, clipping the pickaxe into the lens.
- **Fix:** PickaxeCarry.step now calls a pure-range camera guard while carry weight is above zero that restores Classic mode and the 8/12 zoom bounds only when they differ.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round10` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
