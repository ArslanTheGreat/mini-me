# Pickaxe audit pass 24 round 3 - PickaxeClip.sampleR6Keys sanitizes a non-finite wrist angle

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeClip.sampleR6Keys returned a non-finite wrist joint angle from WRIST_DEG into the R6 pose. Fix: sampleR6Keys wraps the row wrist in the angle guard so a non-finite wrist reads as 0.
- **New vs earlier passes:** Pass 21 round 3 guarded key angle fields; the wristOf value from WRIST_DEG was not passed through the angle guard.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round03.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round03.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `4f938b4a` (round 3 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
