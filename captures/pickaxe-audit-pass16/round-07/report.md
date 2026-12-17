# Pickaxe audit pass 16 round 7 - PickaxeSwing.attach and PickaxeCarry.attach refuse a dead or non-finite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Both attach functions bound a swing anchor or carry state to a Humanoid whose Health was dead, NaN, non-number or infinite, unlike their target and play gates.
- **Fix:** Both attach functions now read the Humanoid Health when present and return nil before anchoring or storing carry state unless Health is a finite positive number.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass16_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass16_round07` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
