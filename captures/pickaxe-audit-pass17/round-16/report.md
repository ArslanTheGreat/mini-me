# Pickaxe audit pass 17 round 16 - PhysicalMining.strike resets an infinite seam MineStr to 0

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The MineStr guard refused NaN and negative counts but let positive infinity through, so math.min(math.huge, needed) broke the seam on the first hit.
- **Fix:** strike now resets hits to 0 when the MineStr count is positive or negative infinity, before it floors hits and adds a point.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round16.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round16` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 539 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
