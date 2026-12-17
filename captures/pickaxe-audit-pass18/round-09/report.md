# Pickaxe audit pass 18 round 9 - MineLife.swingGap rejects infinite tool Cooldown and infinite or NaN config gap

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** swingGap accepted an infinite tool Cooldown and an infinite or NaN config gap through > 0, blocking every creature swing forever.
- **Fix:** swingGap now requires the tool Cooldown and the config fallback to be finite (NaN and positive or negative infinity rejected) before using them, falling through to the next finite source or gap base.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round09` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
