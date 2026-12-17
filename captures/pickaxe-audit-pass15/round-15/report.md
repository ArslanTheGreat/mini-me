# Pickaxe audit pass 15 round 15 - MineLifeClient.hookTool resets the pattern when ToolId changes

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Pattern reset only ran on Equipped or Unequipped while the ToolId was already pickaxe, so a ToolId swap or late ToolId left the old pattern stage and cooldown active.
- **Fix:** hookTool now connects a ToolId attribute watcher that resets the pattern, stops the pattern loop, publishes idle and clears nextSwingAt on any ToolId change.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
