# Pickaxe audit pass 15 round 7 - PickaxeSwing.playR6 refuses a detached character

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playR6 accepted a character whose Parent was nil and could start a swing state on a body no longer in the world.
- **Fix:** playR6 now returns 0 after the nil-character guard and before tool lookup or the living-Humanoid checks when character.Parent is nil.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round07` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
