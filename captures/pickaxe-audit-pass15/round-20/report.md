# Pickaxe audit pass 15 round 20 - PickaxeClient delayed pendingFit rechecks ToolId, Enabled and Handle visibility

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The 0.5 s pendingFit callback only checked parent links, so a Tool whose ToolId changed, became disabled or lost its visible Handle was still fit and passed to attach.
- **Fix:** The pendingFit callback now returns before fit when ToolId is not pickaxe, the Tool is disabled, the Handle is not a BasePart or the Handle is hidden.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round20` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
