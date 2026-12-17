# Pickaxe audit pass 19 round 5 - PickaxeClip.patternStep sanitizes a corrupted resets counter

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeClip.patternStep incremented state.resets with (state.resets or 0) + 1, so a string counter errored on the pause reset and a NaN or infinite counter was published as the reset count.
- **Fix:** patternStep now reads resets as a finite non-negative whole number, falling back to 0, then adds 1.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round05.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round05` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
