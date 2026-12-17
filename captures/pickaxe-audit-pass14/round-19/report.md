# Pickaxe audit pass 14 round 19 - MineLifeClient swingGap rejects an infinite or NaN tier gap

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** swingGap only guarded the tool Cooldown attribute, so an infinite tier record gap set nextSwingAt to infinity and blocked every later click.
- **Fix:** swingGap now clears an infinite or NaN record.gap before the positive gap check so it falls back to the tier hit interval.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass14_round19.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass14_round19` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
