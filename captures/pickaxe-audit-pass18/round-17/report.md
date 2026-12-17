# Pickaxe audit pass 18 round 17 - ToolOwn.equip rechecks invalid Health after the wait

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The equip post-wait live health check refused dead and NaN numeric health only, so a non-number or infinite Health after the wait could still get a tool.
- **Fix:** equip now returns dead humanoid when liveHum.Health is not a number or is positive or negative infinity after the existing post-wait guard and before ToolOwn.equipped.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round17` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
