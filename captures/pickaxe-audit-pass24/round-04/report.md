# Pickaxe audit pass 24 round 4 - Pickaxe.grip refuses a non-Tool instance

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: Pickaxe.grip accepted a non-Tool child of the character as the tool for HGGrip. Fix: grip returns nil unless the child is a Tool before finding the arm and handle.
- **New vs earlier passes:** Passes 10 to 23 guarded grip arm, Handle Size and Right Arm type; Pickaxe.grip never required a Tool.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass24_round04.py`
- **Command:** `python3 scripts/test/test_pickaxe_pass24_round04.py` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `1d127ad2` (rounds 4 and 5 commit: test, source where new, map copy, ledger row and board heading).
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
