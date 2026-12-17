# Pickaxe audit pass 19 round 1 - PickaxeCarry.step defines the clamped step its swing lean and lift blends use

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.step passed the undefined global stepClamped to the swingLean and swingLift smoothValue calls, so both blends silently used the 1/60 fallback and ignored the clamped frame dt.
- **Fix:** step now declares local stepClamped = step right after the sanitized step, so swingLean and swingLift smooth with the clamped frame dt.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round01` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
