# Pickaxe audit pass 16 round 2 - Pickaxe.cooldown rejects a non-finite or non-positive tier gap

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Pickaxe.cooldown returned a tier record gap even when it was NaN, infinity or non-positive, so the click cooldown broke or blocked every swing.
- **Fix:** cooldown now checks the tier gap as a finite positive number and falls back to a finite positive HIT_INTERVAL, or 0.66 as the last resort.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round02` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
