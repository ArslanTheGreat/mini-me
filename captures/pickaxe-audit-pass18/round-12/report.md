# Pickaxe audit pass 18 round 12 - MineLife.playerHit refuses a non-finite or non-number Health player

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** playerHit treated only a missing Humanoid or numeric Health <= 0 as dead, so NaN, infinite or non-number Health could be hit.
- **Fix:** playerHit now returns false, dead player when the Humanoid Health is not a number, is NaN or is positive or negative infinity after the existing dead-player guard and before scanning creatures.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round12` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
