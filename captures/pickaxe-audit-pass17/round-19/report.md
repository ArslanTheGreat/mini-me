# Pickaxe audit pass 17 round 19 - PickaxeJuiceClient.shake stops on an infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The camera shake loop broke on a dead or NaN Health Humanoid but not on a positive infinite Health Humanoid, so the shake kept writing Humanoid.CameraOffset for a corrupted body.
- **Fix:** The shake loop now reads the live Health first and breaks when it is positive or negative infinity, before the existing token, parent and NaN check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round19` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 542 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
