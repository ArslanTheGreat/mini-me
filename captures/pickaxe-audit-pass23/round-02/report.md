# Pickaxe audit pass 23 round 2 - Pickaxe.build refuses a non-finite template Handle Size

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Pickaxe.build wrote GripC0 and GripC1 from a non-finite or zero template Handle Size. Fix: build checks the Handle Size longest for NaN, infinite or non-positive and returns nil before grip frames.
- **New vs earlier passes:** Pass 22 round 1 guarded Pickaxe.grip Handle Size; Pickaxe.build's gripFrames call on a template Handle Size was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round02.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round02` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `6e7f5255` - test, ledger row and board heading. The Pickaxe.luau source hunk landed in round 1 commit `f7837dd7` because that file was staged whole for round 1; this round commit adds the test, ledger row and heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
