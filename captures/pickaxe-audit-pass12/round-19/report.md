# Pickaxe audit pass 12 round 19 - PickaxeCarry.clearAttributes survives a destroyed character or tool

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** clearAttributes called SetAttribute directly on character and tool, so a destroyed instance during unequip or respawn could raise an error out of the cleanup path.
- **Fix:** clearAttributes now wraps the character and tool attribute clears in pcall, so cleanup is safe on destroyed instances.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
