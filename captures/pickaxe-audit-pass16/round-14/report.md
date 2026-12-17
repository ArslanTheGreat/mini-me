# Pickaxe audit pass 16 round 14 - PickaxeClient.pickaxeIn refuses a disabled or hidden pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeClient.pickaxeIn accepted a pickaxe with a disabled Tool or hidden Handle, so the no-pick notice stayed hidden and bindTool ran even though swing and carry refused it.
- **Fix:** pickaxeIn now returns a pickaxe only when Tool.Enabled is not false and the Handle is a visible BasePart.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round14` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
