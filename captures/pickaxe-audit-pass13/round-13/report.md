# Pickaxe audit pass 13 round 13 - PickaxeClient.bindTool tears down a reused Tool whose ToolId changes away

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** bindTool stayed bound by tool instance forever, so a Tool whose ToolId changed away from pickaxe kept stale swing and carry state and never rebound if it became a pickaxe again.
- **Fix:** bindTool now listens for ToolId changes and, when the ToolId is no longer pickaxe, detaches swing and carry, clears equippedChar and clears bound so a later pickaxe identity can bind again.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
