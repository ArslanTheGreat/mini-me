# Pickaxe audit pass 12 round 12 - PickaxeCarry.step sanitizes a corrupted blend weight

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A NaN or infinite state weight made both comparisons false and wrote a NaN eased value into the grip joint every frame.
- **Fix:** step now resets a non-finite weight to zero and clamps the stored weight to the 0..1 range before the blend.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round12` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
