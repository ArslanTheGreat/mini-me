# Pickaxe audit pass 16 round 20 - PickaxeClient Equipped and Unequipped hooks ignore a Tool whose ToolId is no longer pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** bindTool kept its Equipped and Unequipped listeners after a Tool's ToolId changed away from pickaxe, so equipping that repurposed tool fitted it and released the character's pickaxe swing.
- **Fix:** Both listeners now return at once unless the Tool's live ToolId is still pickaxe.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round20` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
