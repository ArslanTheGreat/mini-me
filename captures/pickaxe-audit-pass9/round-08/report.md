# Pickaxe audit pass 9 round 08 - A lag frame that jumps over contact shows the contact pose first

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** PickaxeSwing PreSimulation sampled the pose at the late elapsed time after a big dt jump, skipping the contact frame; it now clamps to contactTime when a lag frame overshoots by more than one frame and the swing has not fired.
- **Fix:** applied in the source and proved by the focused test below.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass9_round08.py` (1 test method(s))
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass9_round08` plus focused older tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)

