# Pickaxe audit pass 21 round 7 - PickaxeJuice summaries sanitize sparkCount before formatting

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeJuice.fxSummary and feelSummary passed raw CONFIG.sparkCount through math.floor into a %d format, so a NaN or infinite spark count errored or printed a broken number. Fix: a sparkCount helper reads a finite non-negative whole spark count with a 0 fallback and both summaries use it.
- **New vs earlier passes:** This round guards a spot not covered by passes 9 to 20, 335 to 337 or pickaxe feel passes 1 to 8, as listed in the pass 21 section of `docs/PICKAXE-AUDIT-20.md`.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass21_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass21_round07` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `48c964ae` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
