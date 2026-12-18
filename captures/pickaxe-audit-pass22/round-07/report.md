# Pickaxe audit pass 22 round 7 - MineLife.pickaxeInHand ignores a disabled or hidden pickaxe

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: MineLife.pickaxeInHand accepted a disabled tool or a Hidden Handle as a pickaxe in hand. Fix: pickaxeInHand requires Enabled ~= false and finite Handle and LocalTransparencyModifier below 1. Fix: pickaxeInHand requires Enabled ~= false and finite Handle and LocalTransparencyModifier below 1.
- **New vs earlier passes:** Carry rounds checked hidden handles for the carry attach, not MineLife.pickaxeInHand's bare-hand gate.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass22_round07.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass22_round07` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `d121bb22` - fix, test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
