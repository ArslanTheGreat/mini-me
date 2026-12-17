# Pickaxe audit pass 15 round 13 - PickaxeSwing.attach does not anchor a sprint-wind-posed shoulder

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Attaching mid-sprint captured the right shoulder C0 while MoveFeel's sprint wind still posed it, so the swing rest anchor and release restored the wind pose instead of the rest pose.
- **Fix:** PickaxeSwing.attach now returns nil without capturing an anchor when HG_RunArmsWeight is a finite value above 0.002, letting playR6 capture the shoulder after MoveFeel restores the right arm for a carried tool.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
