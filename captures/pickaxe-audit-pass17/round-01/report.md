# Pickaxe audit pass 17 round 1 - PickaxeHit.powerOf rejects an infinite power or requirement

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeHit.powerOf let positive infinity through the `n >= 1` check, so an infinite pick level or seam requirement was read as infinite power instead of the base power 1.
- **Fix:** powerOf now returns 1 for positive or negative infinite values after the existing finite check, matching the NaN fallback.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round01` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 524 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
