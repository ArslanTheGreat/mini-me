# Pickaxe audit pass 14 round 7 - PickaxeSwing cancels a swing when the pickaxe is unequipped or disabled

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PreSimulation never rechecked toolOf, so unequipping or disabling the pickaxe mid-swing still finished the pose and fired the contact.
- **Fix:** PreSimulation now releases the swing and clears active state when toolOf returns nil, before the swing clock advances.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round07` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
