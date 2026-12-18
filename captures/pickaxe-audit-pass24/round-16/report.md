# Pickaxe audit pass 24 round 16 - Mining.coreRoll rejects a non-finite roll

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Mining.coreRoll returned true for an infinite or negative roll and errored on non-number input. Fix: coreRoll accepts only a finite roll in [0, 1) and returns false otherwise.
- **New vs earlier passes:** test_core_chance covered valid rolls; a non-finite or negative roll returned true and non-number input errored.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round16.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round16.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `afdef799` (rounds 14-17 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
