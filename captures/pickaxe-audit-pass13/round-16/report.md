# Pickaxe audit pass 13 round 16 - PickaxeSwing.attach requires the pickaxe to be equipped in the character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeSwing.attach accepted a pickaxe Tool sitting in the Backpack or elsewhere, so it anchored the shoulder grip from an unequipped tool.
- **Fix:** PickaxeSwing.attach now requires tool.Parent == character before it stores the shoulder anchor or returns the joint.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round16` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
