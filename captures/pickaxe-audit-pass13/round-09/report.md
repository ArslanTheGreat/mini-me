# Pickaxe audit pass 13 round 9 - PickaxeCarry drops the carry state for a hidden handle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** targetFor ignored Handle transparency, so a hidden pickaxe still reported a shoulder carry pose as if it were visible.
- **Fix:** targetFor now returns 0 when Handle.Transparency or Handle.LocalTransparencyModifier is 1 or more, so a hidden pickaxe does not claim carry state.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
