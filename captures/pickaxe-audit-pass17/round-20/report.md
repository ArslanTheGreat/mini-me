# Pickaxe audit pass 17 round 20 - PickaxeJuiceClient.onCorePop ignores a NaN or infinite drop point

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** onCorePop checked only typeof(at) == Vector3, so a NaN or infinite CorePop point became a pendingKey and ran five fruitless coreNear retries instead of being ignored like onImpact does.
- **Fix:** onCorePop now rejects a Vector3 whose X, Y or Z is NaN or positive or negative infinity right after the typeof check and before it builds pendingKey.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round20` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 543 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
