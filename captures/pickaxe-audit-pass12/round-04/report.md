# Pickaxe audit pass 12 round 4 - PickaxeCarry.attach rejects a pickaxe with a non-BasePart Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach bound state and the render step even when the pickaxe Handle child was not a BasePart, leaving a live state that could never resolve a joint.
- **Fix:** attach now checks the Handle child is a BasePart before it stores state or binds the render step.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round04` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
