# Pickaxe audit pass 18 round 10 - MineLife creature swing refuses a non-number, NaN or infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The creature swing listener dead-body check covered only numeric Health <= 0, so non-number Health skipped the check and infinite Health passed it.
- **Fix:** The listener now refuses a Humanoid whose Health is not a number, is NaN or is positive or negative infinity right after the existing dead check and before the seated check, with the same dead body swing refused return.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round10` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
