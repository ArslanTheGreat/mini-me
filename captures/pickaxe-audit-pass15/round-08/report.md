# Pickaxe audit pass 15 round 8 - PickaxeSwing.PreSimulation releases a swing when infinite Health appears mid-swing

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The PreSimulation health guards handled non-number, zero or negative and NaN Health, but a positive infinite Health passed and kept the swing active.
- **Fix:** PreSimulation now releases and clears the active swing for an infinite Health after the zero-or-negative guard and before the NaN guard.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round08` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
