# Pickaxe audit pass 14 round 16 - PickaxeClip resets an active stage above the pattern count

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** patternTap and patternStep accepted any finite activeStage at or above zero, so a corrupted stage above 3 stayed busy or ended with an invalid stage number.
- **Fix:** Both functions now reset activeStage to 0 when it is above the number of strikes after the floor normalization.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round16` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
