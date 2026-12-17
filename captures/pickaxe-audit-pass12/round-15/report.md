# Pickaxe audit pass 12 round 15 - PickaxeCarry guards non-finite carry constants

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A zero or non-finite CARRY_HEAD_DIR or a non-finite CARRY_OFFSET made carryBasis and carryHandleCFrame build an invalid CFrame.
- **Fix:** finiteVector3 now checks both constants, falls back to the designed sling offset and head axis, and normalizes only a finite non-zero head direction.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
