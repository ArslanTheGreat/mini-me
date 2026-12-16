# Pickaxe audit pass 1 round 07 - Fix swapped left and right diagonal rolls in the three-swing pattern

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** PickaxeClip.STRIKES gave the stage 2 left diagonal a negative roll and the stage 3 right diagonal a positive roll. On the R6 arm a positive roll turns the arm toward character -X (left), so the left/right diagonal shapes were swapped against Master's three-swing pattern.
- **Fix:** applied in the source and proved by the focused test below.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass1_round07.py` (1 test method(s))
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass1_round07` plus focused older tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)

