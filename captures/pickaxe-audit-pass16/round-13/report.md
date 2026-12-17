# Pickaxe audit pass 16 round 13 - PickaxeClient.bindTool skips fit and attach for a hidden Handle in Equipped and already-equipped paths

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The delayed pendingFit checked Handle visibility, but the immediate Equipped and already-equipped paths still fitted and attached a pickaxe with a hidden Handle.
- **Fix:** Both bindTool attach paths now check the Handle is a visible BasePart before fitting or binding swing and carry.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round13` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
