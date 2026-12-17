# Pickaxe audit pass 16 round 17 - MineLifeClient ToolId watcher stops a live swing arm on the character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The ToolId watcher reset the pattern and cooldown but left a live PickaxeSwing arm on the character, so a tool swap could keep the old swing pose running.
- **Fix:** The ToolId watcher now stops PickaxeSwing on the current character before resetting the pattern.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round17` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
