# Pickaxe audit pass 17 round 17 - PhysicalMining.strike resets an infinite seam Pick requirement to 1

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The seam Pick guard refused NaN and negative requirements but let positive infinity through, and math.floor(math.huge) kept the requirement infinite so the seam could never be cut.
- **Fix:** strike now falls back need to 1 when the seam Pick requirement is positive or negative infinity, before it floors need.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round17` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 540 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
