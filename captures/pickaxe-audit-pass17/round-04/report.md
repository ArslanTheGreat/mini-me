# Pickaxe audit pass 17 round 4 - PickaxeClient.bindTool Equipped hook skips a disabled pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The already-equipped bind path refused a disabled Tool, but the Tool.Equipped hook still ran fit, set equippedChar and attached swing and carry for a pickaxe whose Tool.Enabled was false.
- **Fix:** The Equipped hook now returns before it reads the character, fits or attaches when tool.Enabled == false.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round04` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 527 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
