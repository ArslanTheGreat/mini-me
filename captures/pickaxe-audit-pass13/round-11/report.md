# Pickaxe audit pass 13 round 11 - PickaxeSwing.toolOf refuses a disabled pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** toolOf accepted a pickaxe with Tool.Enabled false, so a direct swing or the swing tool measure could still use a disabled pickaxe.
- **Fix:** toolOf now requires child.Enabled ~= false in addition to ToolId pickaxe and a BasePart Handle.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round11` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
