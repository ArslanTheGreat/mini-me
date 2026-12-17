# Pickaxe audit pass 15 round 6 - PickaxeSwing.playR6 refuses a non-finite shoulder or root C0

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playR6 read shoulder.C0 and rootJoint.C0 straight into the writer base and restore frame without checking them for non-finite components.
- **Fix:** playR6 now rejects a non-Motor6D or non-finite shoulder C0 and root C0 before anchoring or writing, using the existing finiteCFrame helper.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
