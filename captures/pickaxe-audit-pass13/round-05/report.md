# Pickaxe audit pass 13 round 5 - PickaxeCarry.attach retries the render bind on a repeated attach

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** When attach was called again for the same tool and character, it returned the existing state before ensureBound, so a failed render bind was never retried.
- **Fix:** The same-state attach path now calls ensureBound before it returns the existing state.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round05` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
