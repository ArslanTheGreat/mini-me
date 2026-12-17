# Pickaxe audit pass 14 round 15 - PickaxeSwing and MineLifeClient refuse a hidden pickaxe Handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** toolOf and toolOnCharacter accepted a Handle with Transparency or LocalTransparencyModifier of 1, so a hidden pickaxe could still start and land a swing.
- **Fix:** Both tool lookups now require Handle.Transparency < 1 and Handle.LocalTransparencyModifier < 1 before returning the pickaxe.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
