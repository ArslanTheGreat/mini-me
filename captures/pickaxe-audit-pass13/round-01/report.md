# Pickaxe audit pass 13 round 1 - PickaxeCarry drops the carry when the pickaxe tool is disabled

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** targetFor ignored Tool.Enabled, so a disabled or locked pickaxe stayed slung over the shoulder as if it were usable.
- **Fix:** targetFor now returns 0 when tool.Enabled is false, so a disabled or locked pickaxe drops out of the shoulder carry.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round01` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
