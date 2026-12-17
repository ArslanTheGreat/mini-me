# Pickaxe audit pass 14 round 13 - PickaxeSwing.attach rejects a non-finite shoulder C0 anchor

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach stored joint.C0 as the swing anchor without checking its components, so a NaN or infinite shoulder C0 poisoned every later swing write.
- **Fix:** attach now has a finiteCFrame check and refuses a non-finite live C0 or stored anchor instead of returning the joint.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
