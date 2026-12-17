# Pickaxe audit pass 13 round 12 - MineLifeClient refuses to swing a disabled pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** toolOnCharacter accepted a pickaxe with Tool.Enabled false, so F or context-action input still swung a disabled or locked pickaxe.
- **Fix:** toolOnCharacter now requires child.Enabled ~= false with ToolId pickaxe and a BasePart Handle.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round12` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
