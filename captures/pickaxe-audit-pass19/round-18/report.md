# Pickaxe audit pass 19 round 18 - PickaxeJuiceClient.bannerWidth falls back on a non-finite viewport width

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** bannerWidth only rejected a non-number or non-positive screen width, so a NaN or infinite ViewportSize.X reached math.min and math.max and produced an invalid banner size.
- **Fix:** bannerWidth now also treats NaN and infinite widths as invalid and uses the 320 fallback before sizing the rare banner.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round18` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
