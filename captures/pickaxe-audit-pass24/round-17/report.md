# Pickaxe audit pass 24 round 17 - Mining.rollTier and rollGrade fall back from a non-finite roll

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Mining.rollTier and rollGrade passed a non-finite or out-of-range roll into pick and tripped its assert. Fix: safeRoll normalizes bad rolls to 0 before both weighted picks.
- **New vs earlier passes:** No earlier pass guarded Mining.rollTier or rollGrade before the pick assert.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round17.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round17.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `afdef799` (rounds 14-17 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
