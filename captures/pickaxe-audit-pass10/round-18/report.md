# Pickaxe audit pass 10 round 18 - PickaxeHit.inRange rejects negative and non-finite inputs

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Reference:** Master's clip files `captures/p124/swing.mp4` and `captures/p124/swing-01..04.jpg`
  plus the measured reference tables in `docs/` were read as reference numbers only.
- **Fault found:** A negative distance or infinite reach, distance or facing passed the nil check and could count as a hit.
- **Fix:** inRange now falls back to the default reach when reach is infinite and returns false for negative, NaN or infinite distance or facing before the hit comparisons.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass10_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass10_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
