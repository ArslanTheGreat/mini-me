# Pickaxe audit pass 15 round 12 - PickaxeClip pattern functions refuse a non-table state

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** patternReset, patternTap and patternStep only checked for nil state, so a truthy non-table state raised when they indexed or assigned fields.
- **Fix:** All three pattern functions now use type(state) ~= "table" guards, returning a fresh pattern, ignore or idle exactly as they do for nil.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus focused older pickaxe and carry tests) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass15_round12.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass15_round12` plus focused older pickaxe tests
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass)
