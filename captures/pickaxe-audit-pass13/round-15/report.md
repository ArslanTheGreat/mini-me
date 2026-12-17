# Pickaxe audit pass 13 round 15 - PickaxeSwing.playR6 rejects a non-number Health before comparing

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playR6 compared hum.Health <= 0 before checking the type, so a non-number Health could raise a comparison error out of a click instead of refusing the swing.
- **Fix:** playR6 now refuses a Humoid whose Health is not a number before the existing dead-health check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass13_round15.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass13_round15` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
