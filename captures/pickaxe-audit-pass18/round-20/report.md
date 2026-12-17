# Pickaxe audit pass 18 round 20 - PickaxeJuiceClient.shake stops on a non-number Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The shake loop stopped for dead, NaN and positive or negative infinite numeric Health, but a non-number Health skipped the guard and the loop kept writing CameraOffset.
- **Fix:** shake now breaks when shakeHealth is not a number after the existing infinite-health guard and before the token and parent check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round20` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
