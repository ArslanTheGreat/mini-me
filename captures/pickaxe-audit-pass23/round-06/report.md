# Pickaxe audit pass 23 round 6 - PickaxeClip.normalizeStage rejects an infinite stage

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeClip.normalizeStage accepted +inf through n >= 1 and clamped it to the last pattern swing. Fix: normalizeStage resets an infinite stage to 1 before the clamp.
- **New vs earlier passes:** Pass 8 round 3 guarded NaN stage in normalizeStage; +inf passing n >= 1 was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round06.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round06` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `d843b66b` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
