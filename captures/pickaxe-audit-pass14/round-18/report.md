# Pickaxe audit pass 14 round 18 - MineLifeClient contact refuses non-number and infinite Health

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The contact callback only checked dead numeric Health and NaN, so a non-number or infinite Health at frame 7 still sent the server blow.
- **Fix:** The contact callback now returns before sending when live Humanoid Health is not a number or is infinite.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round18` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
