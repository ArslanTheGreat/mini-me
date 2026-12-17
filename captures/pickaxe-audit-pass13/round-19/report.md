# Pickaxe audit pass 13 round 19 - PickaxeCarry.resolve rejects a tool whose ToolId is no longer pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** resolve only checked the Tool's parent, so a reused Tool whose ToolId changed away from pickaxe kept its carry animation state and blended out slowly instead of releasing at once.
- **Fix:** resolve now returns nil when the Tool's ToolId is not pickaxe, so step restores the rest grip and clears the carry flags.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
