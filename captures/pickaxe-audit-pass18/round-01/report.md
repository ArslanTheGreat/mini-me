# Pickaxe audit pass 18 round 1 - PickaxeCarry refuses a Handle with a non-finite Transparency

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeCarry.targetFor and attach only checked Transparency and LocalTransparencyModifier >= 1, so a NaN or non-number transparency skipped the hidden-handle guard and let an invisible or corrupt Handle claim the shoulder carry and death listener.
- **Fix:** targetFor and attach now read both transparency properties and require numbers with no NaN after the existing hidden-handle guard, returning 0 from targetFor and nil from attach.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass18_round01.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass18_round01` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite 563 tests, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
