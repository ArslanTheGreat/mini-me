# Pickaxe audit pass 24 round 14 - Mining.gradeName falls back on a non-finite grade

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Mining.gradeName clamped a NaN grade into a nil Config.gradeNames index and errored on non-number input. Fix: gradeName reads the grade with tonumber and falls back to grade 1 for non-number, NaN or infinite input.
- **New vs earlier passes:** Pass 149 noted gradeName; non-finite, NaN or non-number grade indexed nil or errored math.floor.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round14.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round14.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `afdef799` (rounds 14-17 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
