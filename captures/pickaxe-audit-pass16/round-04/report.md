# Pickaxe audit pass 16 round 4 - PickaxeSwing.attach re-anchors when the shoulder joint is replaced

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeSwing.attach kept the first shoulder anchor for the character even after Right Shoulder was replaced, so the next swing used the old joint's rest C0.
- **Fix:** attach now remembers which joint each anchor came from, clears a stale anchor when the joint object changes, and records the new joint with the anchor.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round04` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
