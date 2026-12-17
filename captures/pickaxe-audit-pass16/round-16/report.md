# Pickaxe audit pass 16 round 16 - MineLifeClient.startStrike early refusal clears the click cooldown

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** When startStrike refused a dead or seated body it reset the pattern but left nextSwingAt set by the caller, so later clicks stayed blocked by a cooldown for a swing that never started.
- **Fix:** The early invalid-body return in startStrike now clears nextSwingAt before returning.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round16` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
