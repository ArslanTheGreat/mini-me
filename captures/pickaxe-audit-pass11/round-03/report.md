# Pickaxe audit pass 11 round 3 - PickaxeClip.patternStep sanitizes corrupted elapsed and idle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** A corrupted NaN or infinite elapsed or idle counter stayed poisoned and stalled the pattern clock for ever.
- **Fix:** patternStep now normalizes elapsed, idle, loops and resets to finite non-negative whole values before stepping.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass11_round03.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass11_round03` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
