# Pickaxe audit pass 34 round 3 - PickaxeSwing.camShake uses the guarded liveHealth value

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** PickaxeSwing.camShake re-read live.Health in its death check, disagreeing with the pass 8 round 11 pin and the liveHealth guard.
- **Fix:** The camera shake loop now tests not (liveHealth > 0) on the already type-checked Health value, and the pass 8 round 11 test pin now checks that same expression instead of the old live.Health read.
- **New vs earlier passes:** Pass 29 round 1 added the liveHealth guard but left the trailing live.Health read; the pass 8 pin stayed red.
- **Proof method:** the new test was run first on the pre-fix tree and failed (exit 1), then the fix was applied and the same test plus the focused pass 34 tests passed (exit 0). This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass34_round03.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pass 34 tests 20 of 20 pass
- **Map copy:** synced byte-identical under `projects/hidden-gems` for the changed BETA file.
- **Commit:** `0fee5528` (round fix commit).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
