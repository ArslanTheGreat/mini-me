# Pickaxe audit pass 17 round 13 - PhysicalMining.strike refuses an infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PhysicalMining.strike refused dead and NaN Health Humanoids but accepted a positive infinite Health Humanoid, so a corrupted body could cut a seam or ore node.
- **Fix:** strike now refuses a numeric Health of positive or negative infinity as a dead hand right after the existing dead and NaN guards.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round13.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round13` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 536 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
