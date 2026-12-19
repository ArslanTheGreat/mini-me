# Pickaxe audit pass 23 round 11 - MineLife Swing listener refuses a non-finite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: MineLife Swing listener accepted a NaN or infinite Health body as living and hit creatures. Fix: the listener refuses a body whose Health is not finite before the seated check.
- **New vs earlier passes:** Pass 4 round 2 guarded dead body in the MineLife Swing listener; NaN or infinite Health was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round11.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round11` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `35f5e5f3` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
