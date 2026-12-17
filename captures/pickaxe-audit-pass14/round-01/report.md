# Pickaxe audit pass 14 round 1 - PickaxeCarry.resolve reads the Handle before checking its parent

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** resolve indexed handle.Parent before declaring local handle, so every carry frame could raise on a nil global handle or skip the pack.
- **Fix:** resolve now finds the Handle, rejects a missing one, and only then checks handle.Parent, with no duplicate Handle lookup later.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
