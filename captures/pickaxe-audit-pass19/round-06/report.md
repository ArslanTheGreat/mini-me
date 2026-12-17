# Pickaxe audit pass 19 round 6 - PickaxeSwing.measure ignores a non-BasePart Right Arm hand

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was
  made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeSwing.measure checked the Handle is a BasePart but cast the Right Arm hand to BasePart without checking, so a non-BasePart child named Right Arm errored the swing proof measure.
- **Fix:** measure now returns early unless both Handle and hand are BaseParts before it reads their CFrame positions.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied
  and the same test (plus the full focused pickaxe/carry suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass19_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass19_round06` plus the pickaxe/carry unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); pickaxe/carry suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
