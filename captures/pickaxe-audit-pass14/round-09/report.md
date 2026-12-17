# Pickaxe audit pass 14 round 9 - PickaxeSwing.faceAim refuses infinite Health

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** faceAim accepted a positive infinite Health as living, so a click could turn a body with corrupted Health.
- **Fix:** faceAim now returns false for an infinite Health after the dead/NaN guard and before the seated check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
