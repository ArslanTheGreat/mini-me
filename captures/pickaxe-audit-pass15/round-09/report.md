# Pickaxe audit pass 15 round 9 - PickaxeSwing.camShake cancels on non-number or infinite Health

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** camShake cancelled dead or NaN Health, but a non-number or positive infinite Health passed and the loop kept writing CameraOffset.
- **Fix:** camShake now reads live.Health into liveHealth after the old guard and returns when it is non-number or infinite before the shake write.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round09` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
