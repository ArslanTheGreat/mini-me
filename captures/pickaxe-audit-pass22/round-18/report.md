# Pickaxe audit pass 22 round 18 - PickaxeCarry.attach requires the grip joint to bind the real arm

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PickaxeCarry.attach accepted a grip joint when Right Arm was missing or not a BasePart, or when the joint Part0 was some other part. Fix: attach requires a BasePart arm and joint.Part0 equal to that arm. Fix: attach requires a BasePart arm and joint.Part0 equal to that arm.
- **New vs earlier passes:** Pass 19 round 2 guarded joint.Part1; the Right Arm type and joint.Part0 binding were never checked.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass22_round18.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass22_round18` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `e1d1b387` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
