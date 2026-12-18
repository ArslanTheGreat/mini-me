# Pickaxe audit pass 23 round 20 - MineLifeClient.startStrike refuses an infinite Health body

- **Status:** `TEST ONLY`. Studio Play is not reachable from this cloud chat.
- **Play proof:** none claimed. No Studio Play frame was captured, no side-by-side Play comparison was made, and no fake frame or Play claim is stored in this round.
- **Fault found:** Fault: MineLifeClient.startStrike accepted an infinite Health body as living and started a swing. Fix: startStrike resets the pattern and returns for an infinite Health body before the pattern loop.
- **New vs earlier passes:** Pass 8 round 6 guarded dead and NaN Health in startStrike; +inf passing hum.Health > 0 was not guarded.
- **Proof method:** the new test was run first on the pre-fix tree and failed, then the fix was applied and the same test (plus the focused pickaxe suite) passed. This is a code/test proof, not Play proof.
- **Test:** `scripts/test/test_pickaxe_pass23_round20.py` (1 test method)
- **Command:** `python3 -m unittest scripts.test.test_pickaxe_pass23_round20` plus the focused pickaxe unittest suite
- **Before fix:** exit 1 (expected fail)
- **After fix:** exit 0 (pass); focused pickaxe suite passed, exit 0
- **Map copy:** synced byte-identical under `projects/hidden-gems` for every changed BETA file.
- **Commit:** `fc26659f` - test, ledger row and board heading.
- **Rules kept:** TEST ONLY, 0 done, no Studio work, no save or publish; clip 8860 shape unchanged; hit stays stat-driven; pick head position stays visual only; R6 C0 only, no RightShoulder.Transform, no R15.
