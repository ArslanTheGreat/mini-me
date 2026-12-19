# Pickaxe audit pass 23 round 17 - PhysicalMining.strike resets an infinite MineStr count to 0

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: PhysicalMining.strike accepted an infinite MineStr attribute through hits >= 0, so the seam broke at once. Fix: strike resets an infinite MineStr count to 0 before the floor.
- **New vs earlier passes:** Pass 5 round 10 and pass 10 round 15 guarded NaN, negative and fractional MineStr in strike; +inf was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round17.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round17` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `60f6ca1f` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
