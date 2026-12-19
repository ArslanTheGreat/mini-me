# Pickaxe audit pass 25 round 9 - PickaxeCarry.swingDropFor refuses a non-table SWING_DROP

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeCarry.swingDropFor indexed a non-table SWING_DROP and errored before its fallback. Fix: swingDropFor resets a non-table SWING_DROP to an empty table before the stage lookup.
- **New vs earlier passes:** Pass 24 round 18 guarded a non-table RHYTHM_RETURN; SWING_DROP was still read without a table check.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass25_round09.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `87799949` (round 9 fix commit: test, source, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
