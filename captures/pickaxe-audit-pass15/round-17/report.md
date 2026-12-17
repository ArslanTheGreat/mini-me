# Pickaxe audit pass 15 round 17 - MineLifeClient.swingGap sanitizes a bad HIT_INTERVAL fallback

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** swingGap ended with PickaxeTiers.HIT_INTERVAL or 0.66, so a NaN, zero, negative or infinite HIT_INTERVAL removed or poisoned the swing cooldown.
- **Fix:** swingGap now reads tonumber(PickaxeTiers.HIT_INTERVAL) first and returns 0.66 when that fallback is missing, NaN, non-positive or infinite, while keeping the old final return line for valid values.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round17` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
