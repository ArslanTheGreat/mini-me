# Pickaxe audit pass 19 round 9 - PickaxeJuice.trailWindow sanitizes a non-finite clip FPS

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeJuice.trailWindow accepted any PickaxeClip.FPS value, so a zero FPS divided by zero and a NaN or infinite FPS poisoned both trail window times.
- **Fix:** trailWindow now reads FPS as a number and falls back to 30 when it is non-finite or not positive before dividing the window frames.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round09.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round09` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 743 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
