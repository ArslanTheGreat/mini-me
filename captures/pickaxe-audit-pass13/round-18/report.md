# Pickaxe audit pass 13 round 18 - PickaxeCarry.attach requires a parented character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.attach checked tool.Parent == character but not character.Parent, so it could bind carry state and a Died connection to a detached or destroyed character.
- **Fix:** PickaxeCarry.attach now returns nil when character.Parent is nil.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
