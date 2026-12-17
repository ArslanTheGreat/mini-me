# Pickaxe audit pass 17 round 18 - PickaxeJuiceClient.onImpact ignores a non-number or infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** onImpact compared humanoid.Health <= 0 directly and its NaN guard only covered numeric health, so a non-number Health could error and a positive infinite Health still played hit juice.
- **Fix:** onImpact now returns before the dead check when the Humanoid Health is not a number, is NaN or is positive or negative infinity.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round18` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 541 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
