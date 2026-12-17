# Pickaxe audit pass 14 round 11 - PickaxeSwing.attach refuses a disabled pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** attach accepted a disabled or locked pickaxe, so it stored the equip anchor and returned the shoulder joint for a tool that cannot swing.
- **Fix:** PickaxeSwing.attach now returns nil when tool.Enabled is false before it looks for the Handle or joint.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
