# Pickaxe audit pass 19 round 20 - MiningService.onPrompt sanitizes the Regrow attribute

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** onPrompt added the raw Regrow attribute to os.clock, so a string, NaN or non-positive value pushed respawnAt to an invalid time and could break the ore respawn.
- **Fix:** onPrompt now reads Regrow as a number, falls back to 45 seconds when it is non-finite or not positive, and sets respawnAt from that sanitized regrow value.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round20` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
