# Pickaxe audit pass 15 round 5 - PickaxeSwing.attach refuses a hidden Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach anchored a hidden pickaxe Handle even though toolOf and carry already refused it as invisible.
- **Fix:** PickaxeSwing.attach now returns nil when Handle.Transparency or Handle.LocalTransparencyModifier is 1 or more, using nil-safe reads.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round05` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
