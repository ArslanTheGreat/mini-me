# Pickaxe audit pass 13 round 6 - PickaxeCarry.carryBasis rejects a head vector whose magnitude overflows

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** carryBasis only checked rawHead.Magnitude > 0.0001 before Unit, so a finite vector with huge components could overflow its magnitude to infinity and make a zero or NaN carry basis.
- **Fix:** carryBasis now requires a finite head magnitude before calling Unit and falls back to the designed sling axis otherwise.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
