# Pickaxe audit pass 18 round 14 - MineLife clears an infinite HG_RootUntil root timer

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** hitCreature, loopCritter and startBatBites read HG_RootUntil as a number and accepted positive or negative infinity, rooting creatures or bats forever.
- **Fix:** Each root timer read is now reset to 0 when NaN or positive or negative infinity (hitCreature rootedUntil after its existing guard; loopCritter and startBatBites rootUntil once per read) before the clock comparison.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round14` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
