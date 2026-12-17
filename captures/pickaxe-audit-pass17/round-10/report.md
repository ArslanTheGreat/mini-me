# Pickaxe audit pass 17 round 10 - MineLifeClient.swing bare-hand refusal clears the click cooldown

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The bare-hand branch in swing reset the pattern and stopped the loop but left nextSwingAt from an earlier click, so a click right after picking the pickaxe up was ignored by a stale cooldown.
- **Fix:** The bare-hand refusal now clears nextSwingAt = 0 after it publishes the idle pattern and before it returns.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round10.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round10` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 533 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
