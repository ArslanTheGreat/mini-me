# Pickaxe audit pass 12 round 5 - PickaxeCarry.targetFor rejects non-number or infinite Health

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** targetFor only rejected a numeric Health at or below zero, so a nil, text or infinite Health still produced a carry pose on a body that was not healthy.
- **Fix:** targetFor now requires Health to be a finite number greater than zero before it allows carry.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round05` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
