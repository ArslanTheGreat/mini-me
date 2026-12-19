# Pickaxe audit pass 24 round 18 - PickaxeCarry.returnRhythmFor refuses a non-table RHYTHM_RETURN

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeCarry.returnRhythmFor indexed a non-table RHYTHM_RETURN and errored before its fallback. Fix: returnRhythmFor resets a non-table RHYTHM_RETURN to an empty table before the stage lookup.
- **New vs earlier passes:** Feel pass 4 round 8 pinned RHYTHM_RETURN; a non-table constant errored the stage lookup.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round18.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round18.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `ec5f41ba` (round 18 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
