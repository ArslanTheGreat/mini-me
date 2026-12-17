# Pickaxe audit pass 12 round 2 - PickaxeCarry.isSwinging ends when HG_SwingDone is true

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A stale HG_SwingFrameNow or active combo phase kept the swing gate true even after HG_SwingDone was set, so the pickaxe never returned to the shoulder carry.
- **Fix:** isSwinging now returns false first when HG_SwingDone is true.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass12_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass12_round02` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
