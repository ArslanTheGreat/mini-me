# Pickaxe audit pass 25 round 19 - PickaxeSwing.faceAim refuses a non-number Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeSwing.faceAim let a non-number Health body pass as living and turn on a click. Fix: faceAim returns false for a non-number Health Humanoid before the seated check.
- **New vs earlier passes:** Pass 21 round 4 and pass 17 round 8 guarded infinite Health in faceAim; a non-number Health body still passed as living.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass25_round19.py`
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `a33c50cd` (round 19 fix commit: test, source, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
