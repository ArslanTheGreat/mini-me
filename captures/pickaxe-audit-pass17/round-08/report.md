# Pickaxe audit pass 17 round 8 - ToolUse.onUse refuses a non-number or infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** ToolUse.onUse checked dead and NaN numeric Health, but a non-number Health skipped both checks and a positive infinite Health passed both, so the tool use was allowed for a body with no valid living Health.
- **Fix:** onUse now refuses a character whose Humanoid Health is not a number or is positive or negative infinity before it reads the Cooldown.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round08.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round08` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 531 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
