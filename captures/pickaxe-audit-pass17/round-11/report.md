# Pickaxe audit pass 17 round 11 - MineLifeClient.startStrike normalizes a non-number or infinite swing length

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The rollback guard `if not swingLength or swingLength <= 0 then` let a NaN, infinite or non-number swingArm result through, so a refused play could still consume the pattern stage and cooldown.
- **Fix:** startStrike now normalizes a non-number, NaN or infinite swingLength to 0 before the existing rollback guard, so the rollback runs.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round11` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 534 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
