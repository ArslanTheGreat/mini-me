# Pickaxe audit pass 19 round 3 - PickaxeCarry.targetFor and attach require a Tool instance

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.targetFor and attach accepted any instance with an Enabled field and a Handle child, so a non-Tool model could claim the carry state and death listener.
- **Fix:** targetFor now returns 0 and attach returns nil when tool is not a Tool instance, before the Enabled check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round03.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round03` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
