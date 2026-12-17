# Pickaxe audit pass 11 round 6 - PickaxeSwing.playR6 refuses a nil character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playR6 called toolOf(character) before checking character, so a nil character crashed on GetChildren.
- **Fix:** playR6 now returns 0 for a nil character before it looks for a tool.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
