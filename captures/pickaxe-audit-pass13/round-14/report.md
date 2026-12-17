# Pickaxe audit pass 13 round 14 - PickaxeClip rejects an infinite stage and next-stage value

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** normalizeStage and patternTap treated an infinite stage or nextStage as a valid number, so math.floor/math.clamp chose a diagonal swing instead of the straight-down fallback.
- **Fix:** normalizeStage and patternTap now map infinite stages and next-stage values to 1 before clamping.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round14` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
