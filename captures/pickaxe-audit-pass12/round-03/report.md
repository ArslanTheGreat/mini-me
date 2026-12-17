# Pickaxe audit pass 12 round 3 - PickaxeCarry.targetFor requires a BasePart Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** targetFor accepted any child named Handle, so a folder or mesh object with that name returned carry 1 even though there was no part to carry.
- **Fix:** targetFor now requires the Handle child to be a BasePart before it returns 1.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round03.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round03` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
