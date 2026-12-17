# Pickaxe audit pass 10 round 6 - PickaxeClip patternTap and patternStep normalize corrupted activeStage

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** A corrupted activeStage value such as NaN, infinite, negative or fractional bypassed the zero check and could report busy, crash the step or skip a swing.
- **Fix:** Both patternTap and patternStep now convert activeStage, reset it to 0 when missing, NaN, negative or infinite, and floor it before the busy check and idle timer.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round06` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
