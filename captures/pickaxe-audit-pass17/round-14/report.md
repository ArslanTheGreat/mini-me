# Pickaxe audit pass 17 round 14 - PhysicalMining.strike rejects an aim whose Magnitude overflows to infinity

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** The infinite component check only looked at X, Y and Z. A huge finite aim vector passed it, then aim.Magnitude overflowed to infinity and aim.Unit returned a broken direction instead of the safe forward fallback.
- **Fix:** strike now reads aim.Magnitude after the component check and falls back to Vector3.new(0, 0, -1) when it is not at least 0.1, infinite or NaN before aim.Unit.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass17_round14.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass17_round14` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 537 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
