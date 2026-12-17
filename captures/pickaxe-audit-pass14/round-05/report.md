# Pickaxe audit pass 14 round 5 - PickaxeClient treats non-number and infinite Health as dead

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** refresh and the CharacterAdded settle check only rejected numeric zero or NaN Health, so text Health or infinite Health still showed the no-pick notice and watched the body.
- **Fix:** refresh now hides the notice and returns for a non-number or infinite Health, and CharacterAdded skips watching that body.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round05` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
