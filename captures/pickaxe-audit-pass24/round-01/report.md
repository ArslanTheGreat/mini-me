# Pickaxe audit pass 24 round 1 - PickaxeJuiceClient.shake neutralizes a non-table shake row

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeJuiceClient.shake read .seconds and .amplitude from a non-table shake row, so a malformed CONFIG.shakeHeavy or shakeLight errored before the fallback. Fix: shake clears a non-table row to nil before the field reads.
- **New vs earlier passes:** Pass 19 round 12 sanitized shake seconds and amplitude; non-table CONFIG.shakeHeavy or shakeLight row reads were not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round01.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round01.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `828bd785` (round 1 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
