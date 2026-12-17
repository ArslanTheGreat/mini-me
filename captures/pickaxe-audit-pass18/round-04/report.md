# Pickaxe audit pass 18 round 4 - PickaxeLadder.row maps an infinite index to row 1

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeLadder.row checked not (n >= 1) only, so math.huge passed and math.clamp(math.floor(math.huge), 1, #rows) returned the top uranium row instead of the first rung.
- **Fix:** row now resets n to 1 when n is positive infinity after the existing guard and before clamping.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round04.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round04` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
