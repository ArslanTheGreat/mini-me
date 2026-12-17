# Pickaxe audit pass 15 round 19 - PickaxeClient ToolId watcher requests a refresh on every change

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The bindTool ToolId watcher only detached and unbound when a Tool changed away from pickaxe, so the no-pick notice and bound state stayed stale until another event refreshed them.
- **Fix:** PickaxeClient now declares a refreshHook before bindTool, sets it to refresh after refresh is defined, and defers refreshHook on every ToolId change while keeping detach and unbind intact.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
